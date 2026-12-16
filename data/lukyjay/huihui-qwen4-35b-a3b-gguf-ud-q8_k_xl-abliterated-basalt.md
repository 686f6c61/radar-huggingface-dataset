# lukyjay/Huihui-Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-abliterated-BASALT

## Resumen

Huihui-Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-abliterated-BASALT es un empaquetado nativo para el runtime Basalt de una cuantización GGUF UD-Q8_K_XL del modelo Qwen4-35B-A3B, en su variante abliterada (sin censura) publicada por huihui-ai, junto con el proyector de visión oficial en BF16 y un drafter DFlash 2 para decodificación especulativa. Lo mantiene el usuario lukyjay y deriva del modelo base Qwen/Qwen4-35B-A3B, un modelo MoE (mixture of experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B.

El objetivo del paquete es ofrecer una alternativa de alta calidad a las cuantizaciones NVFP4 y MXFP8 oficiales con una velocidad comparable, priorizando precisión y fidelidad al modelo BF16 original. Incluye además una variante abliterada que elimina los mecanismos de rechazo del modelo original, a costa de una ligera pérdida de precisión, y soporte multimodal de imagen y texto (pipeline image-text-to-text). El autor recomienda desplegarlo en configuraciones con 16 GB de VRAM y 128 GB de RAM del sistema, y combinarlo con Qwen Flash Next para flujos de revisión entre agentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer, con proyector de visión |
| Parámetros totales | 35.000 millones (35B) |
| Parámetros activos | 3.000 millones (3B) |
| Longitud de contexto | 262.000 tokens (según las pruebas del autor a ~230k tokens) |
| Tipos de cuantización | GGUF UD-Q8_K_XL (Q8_0); también existe NVFP4 y MXFP8 en versiones oficiales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyector de visión BF16 y drafter DFlash 2) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) que activa aproximadamente 3.000 millones de parámetros por token sobre un total de 35.000 millones. Esta relación de activación permite un rendimiento computacional bajo (comparable a un modelo denso de 3B) manteniendo la capacidad representacional de un modelo de 35B. El paquete incluye el proyector de visión oficial en BF16, lo que habilita la entrada de imágenes junto con texto, y un drafter DFlash 2 para decodificación especulativa, que acelera la generación al proponer tokens que el modelo principal verifica en paralelo.

La variante abliterada de huihui-ai modifica los pesos del modelo original para eliminar los mecanismos de rechazo y censura, lo que introduce una ligera degradación de precisión (el autor indica que la concordancia top-1 con BF16 baja del 95,72% de la versión no abliterada al 92,55% en esta variante). La cuantización UD-Q8_K_XL es una cuantización dinámica de 8 bits de Unsloth. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte de contexto largo de hasta 262.000 tokens.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante el proyector de visión BF16 incluido.
- Decodificación especulativa con el drafter DFlash 2, que acelera la inferencia.
- Capacidades de agente y revisión entre modelos: el autor recomienda combinarlo con Qwen Flash Next (ud-Q5_K_XL o superior) para que los agentes se revisen entre sí.
- Modo sin censura (abliterated): elimina los rechazos del modelo original, útil para aplicaciones que requieren respuestas sin filtros.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 262.000 tokens) gracias a su ventana amplia y a su capacidad de mantener calidad a profundidad de contexto (el autor reporta un 59,4% de acierto en pruebas de recall a 230k tokens con profundidad del 50% y 90%).
- Generación de código en producción: la arquitectura MoE con 3B parámetros activos reduce el coste computacional por token, lo que permite desplegarlo en GPUs de gama alta con throughput de ~174 tokens/s en decodificación (según las pruebas del autor).
- Análisis de documentos extensos con imágenes: al combinar el proyector de visión BF16 y el contexto de 262k tokens, el modelo puede procesar informes, contratos o manuales que incluyan figuras y tablas.
- Agentes autónomos con revisión entre pares: el autor recomienda desplegarlo junto a Qwen Flash Next para que dos modelos se revisen mutuamente en flujos de agentes, aprovechando la gestión de cambios de modelo de Basalt.
- Aplicaciones que requieren respuestas sin filtros: la variante abliterada es adecuada para investigación en seguridad, generación de contenido creativo sin restricciones o entornos donde la censura del modelo base es un obstáculo.
- Despliegue en entornos con VRAM limitada: con 16 GB de VRAM y 128 GB de RAM del sistema, el autor ha validado el funcionamiento del paquete, lo que lo hace viable en estaciones de trabajo con una RTX 4090 o similar.
- Evaluación comparativa de cuantizaciones: el paquete incluye métricas detalladas de eficiencia de cuantización (concordancia top-1, PPL, KLD) que permiten comparar esta cuantización con NVFP4 y MXFP8 oficiales.

## Benchmarks y rendimiento

Los datos provienen de las pruebas del autor en el runtime Basalt con el modelo desplegado, usando NoLiMa (recall no literal de 2 saltos) sobre prompts de ~230k tokens dentro de una ventana de 262k. Las métricas de calidad se miden a profundidad del 50% y del 90% del prompt.

| Métrica | UD-Q8_K_XL (lukyjay) | Huihui-UD-Q8_K_XL (este modelo) | NVFP4 oficial | MXFP8 oficial | QFN-UD-Q6_K_XL (Qwen3.8 Flash-Next) |
|---|---|---|---|---|---|
| Calidad (50% + 90%, n=64) | 59,4% | 57,8% | 51,6% | 56,3% | 37,5% |
| Calidad (50%, n=32) | 56,3% | 59,4% | 50,0% | 68,8% | 53,1% |
| Calidad (90% profundidad, n=32) | 62,5% | 56,3% | 53,1% | 43,8% | 21,9% |
| Cambio a 90% profundidad | +6,3 pp | -3,1 pp | +3,1 pp | -25,0 pp | -31,3 pp |
| Concordancia top-1 con BF16 | 95,72% ± 0,18% | 92,55% ± 0,28% | 93,67% | 95,37% | 95,92%* |
| PPL | 1,1837 ± 0,0068 | 1,2665 ± 0,0112 | n/a | n/a | 2,2856 ± 0,0582* |
| Ratio PPL vs. BF16 | 1,0071 (+0,71%) | 1,0776 (+7,76%) | 1,047 (+4,7%) | 1,012 (+1,2%) | 0,9988 (-0,12%)* |
| KLD media | 0,034050 ± 0,001874 | 0,099878 ± 0,005412 | 0,0711 | 0,0390 ± 0,0020 | 0,02454* |
| KLD mediana | 0,000167 | 0,000565 | n/a | n/a | 0,00198* |
| Prefill vs. MXFP8 | 0,81x (5.731 t/s) | 0,81x (5.731 t/s) | 1,49x (10.601 t/s) | 1,00x (7.108 t/s) | n/a |
| Decode vs. MXFP8 | 1,04x (173,9 t/s) | 1,03x (173,9 t/s) | 1,62x (272,4 t/s) | 1,00x (168,0 t/s) | n/a |

Notas del autor: las métricas de la sección de eficiencia de cuantización no son directamente comparables entre modelos abliterados y modelos originales, porque el modelo sin censura asigna intencionalmente probabilidades distintas a las respuestas del modelo base. Los datos marcados con asterisco corresponden a Qwen3.8 Flash-Next. El autor advierte que Qwen Flash Next degrada rápidamente su rendimiento a contextos largos (cambio de -31,3 pp a 90% de profundidad), mientras que Qwen4 no muestra ese comportamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor ha validado el paquete en una configuración de 16 GB de VRAM más 128 GB de RAM del sistema. Al ser un modelo MoE de 35B con cuantización Q8, se requiere descargar el modelo completo en memoria, pero solo se activan 3B parámetros por token.
- GPU recomendadas: RTX 4090 (24 GB) o superior para una configuración de una sola GPU; A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en GPUs con al menos 16 GB de VRAM (RTX 4090, RTX 4080 Super, RTX 3090) siempre que se combine con suficiente RAM del sistema (el autor usa 128 GB).
- Opciones de despliegue: el paquete es nativo del runtime Basalt (https://github.com/jesdga95/basalt). Al ser GGUF, también puede desplegarse con llama.cpp y Ollama, aunque el paquete incluye el drafter DFlash 2 y el proyector de visión BF16 específicos para Basalt.
- Latencia y throughput estimados: según las pruebas del autor, prefill de 5.731 tokens/s y decode de 173,9 tokens/s en la configuración de referencia (16 GB VRAM + 128 GB RAM).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (50%+90%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-UD-Q8_K_XL (este modelo) | 35B MoE (3B activos) | 262k | 57,8% | Apache 2.0 | Hugging Face (lukyjay) |
| Qwen4-35B-A3B UD-Q8_K_XL (no abliterado) | 35B MoE (3B activos) | 262k | 59,4% | Apache 2.0 | Hugging Face (lukyjay) |
| Qwen4-35B-A3B NVFP4 oficial | 35B MoE (3B activos) | 262k | 51,6% | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B MXFP8 oficial | 35B MoE (3B activos) | 262k | 56,3% | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3.8 Flash-Next UD-Q6_K_XL | no disponible | no disponible | 37,5% | no disponible | Hugging Face |

La comparativa se basa en las métricas del autor en pruebas de recall a 230k tokens. La versión abliterada pierde aproximadamente 1,6 puntos porcentuales de calidad frente a la versión no abliterada y presenta una concordancia top-1 con BF16 inferior (92,55% frente a 95,72%), pero ofrece respuestas sin censura. Frente a las cuantizaciones oficiales NVFP4 y MXFP8, la versión UD-Q8_K_XL logra mejor calidad a 90% de profundidad (62,5% frente a 53,1% y 43,8%), aunque con menor velocidad de prefill (5.731 t/s frente a 10.601 t/s de NVFP4).

## Limitaciones y advertencias

- La abliteración reduce la precisión del modelo: la concordancia top-1 con BF16 baja del 95,72% al 92,55% y el ratio de PPL sube al +7,76% frente a +0,71% de la versión no abliterada. El autor recomienda usar la versión no abliterada si no se necesita eliminar la censura.
- Riesgo de alucinación: no disponible en la información proporcionada, aunque se trata de un modelo de lenguaje generativo con los riesgos habituales.
- Limitaciones de contexto: el modelo mantiene calidad a 90% de profundidad (+6,3 pp en la versión no abliterada, -3,1 pp en esta variante abliterada), pero el autor advierte que otros modelos comparados (Qwen Flash Next) degradan rápidamente a contextos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la variante abliterada puede no ser adecuada para entornos con requisitos de moderación de contenido.
- Caveat para producción: el paquete está diseñado para el runtime Basalt; su despliegue en otros runtimes (llama.cpp, Ollama) puede no aprovechar el drafter DFlash 2 ni el proyector de visión BF16. La configuración de hardware (16 GB VRAM + 128 GB RAM) es importante para el rendimiento esperado.
- Idiomas soportados: no disponible, por lo que no se puede garantizar el rendimiento multilingüe.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/lukyjay/Huihui-Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-abliterated-BASALT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión no abliterada: https://huggingface.co/lukyjay/Qwen4-35B-A3B-GGUF-UD-Q8_K_XL-BASALT
- Modelo abliterado de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Basalt: https://github.com/jesdga95/basalt
