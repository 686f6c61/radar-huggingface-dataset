# kr4ckhe4d/huihui-qwen3.8-27b-abliterated-iq8r-dflash2-radiance

## Resumen

Este repositorio contiene una cuantización en formato `.rad` (contenedor del motor Radiance) del modelo Huihui-Qwen3.8-27B-abliterated, una variante del Qwen3.8-27B de 27.000 millones de parámetros a la que se han ablacionado los mecanismos de rechazo (abliteration) para reducir la censura en las respuestas. La cuantización la ha realizado el usuario kr4ckhe4d usando el formato IQ8R (int8 con rotación Hadamard y escalas por grupo), y añade el drafter de decodificación especulativa DFlash2 de z-lab junto con la torre de visión del modelo original.

El interés de esta ficha radica en que combina tres piezas: un modelo abliterado (sin filtros de seguridad efectivos), una cuantización int8 de alta calidad (KLD de 0,00037 frente al BF16 de referencia) y un esquema de decodificación especulativa que en una Radeon AI PRO R9700 de 32 GB alcanza 91,9 tok/s en decodificación con contexto de 128K. Está pensado exclusivamente para el motor Radiance 2.9.0 sobre ROCm (AMD), no para vLLM, llama.cpp ni Ollama.

El modelo es multimodal (image-text-to-text), con ventana de contexto de 131.072 tokens y licencia Apache-2.0. Su uso está orientado a investigación y experimentación, no a producción ni a aplicaciones comerciales de cara al público.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con delta net (atención híbrida) y torre de visión; drafter DFlash2 para decodificación especulativa |
| Parámetros totales | 27B (según el nombre del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (128K), con caché KV en int8 y una sola secuencia en 32 GB |
| Tipos de cuantización | IQ8R int8 (round-to-nearest) para el tronco y lm_head; drafter a 4 bits; torre de visión, embeddings y normas en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rad` (contenedor Radiance 2.9.0), 28,76 GiB (30,9 GB) |
| Modelo base | huihui-ai/Huihui-Qwen3.8-27B-abliterated y z-lab/Qwen3.8-27B-DFlash2 |
| Motor de inferencia | Radiance 2.9.0 sobre ROCm (AMD) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer de 27B parámetros con atención híbrida que incluye proyecciones de delta net (una arquitectura de memoria asociativa lineal) además de atención estándar. La variante de huihui-ai aplica abliteration: una técnica de edición de pesos que elimina la dirección de rechazo del espacio de activaciones, reduciendo drásticamente la probabilidad de que el modelo se niegue a responder. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

La cuantización IQ8R de este repositorio aplica int8 a todas las capas lineales (atención, proyecciones de la delta net y MLP) con una escala u8 por cada grupo de 256 elementos en la dimensión K, bajo una escala bf16 por fila, y rotación Hadamard de 128 elementos en K antes del redondeo. A diferencia de la receta GPTQ original de StillDeadcode (cuyas Hessianas de calibración no se publican), aquí se usa round-to-nearest, lo que según el autor apenas penaliza la calidad en int8 con rotación. El drafter DFlash2 de z-lab se incluye a 4 bits sobre la misma rejilla rotada, con una copia de 2 bits de la cabeza cuyos top-32 se re-puntúan contra la cabeza real. La conversión tardó 22 minutos en CPU.

## Capacidades

- Generación de texto y razonamiento en modo thinking, con niveles de esfuerzo configurables (low, medium, xhigh; high se mapea a xhigh) y presupuestos de tokens por nivel.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión incluida.
- Decodificación especulativa con DFlash2 integrada en el motor, lo que casi duplica el throughput de decodificación frente a GGUF Q6_K_XL en llama.cpp.
- Contexto largo de 128K tokens con caché KV en int8, adecuado para tareas de agente multi-turno con reutilización de prefijo (checkpoints de estado de la delta net en disco).
- Salidas sin filtrado de seguridad efectivo (abliterated), lo que permite respuestas sobre temas que el modelo original rechazaría.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (no se menciona explícitamente).
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo cambia el comportamiento de un LLM cuando se elimina la dirección de rechazo, comparando respuestas con la versión original de Qwen3.8-27B en tareas sensibles.
- Evaluación de cuantizaciones int8: con una KLD de 0,00037 frente al BF16 y un 99,51% de coincidencia en el token top-1, sirve como banco de pruebas para medir el impacto de IQ8R frente a GPTQ y GGUF Q6_K_XL.
- Análisis de documentos largos con imágenes: la ventana de 128K y la torre de visión permiten procesar informes extensos con figuras o capturas en una sola pasada, útil en auditoría técnica o revisión de contratos.
- Agentes conversacionales de múltiples turnos: el motor guarda checkpoints del estado de la delta net en disco, de modo que los turnos sucesivos de un agente reutilizan el prefijo sin recalcularlo, reduciendo latencia en flujos con contexto acumulado.
- Generación de código sin restricciones temáticas: para proyectos de investigación que necesitan respuestas sobre técnicas de seguridad ofensiva, exploits o análisis de malware, donde un modelo alineado rechazaría la petición.
- Despliegue en hardware AMD de gama profesional: en una Radeon AI PRO R9700 de 32 GB se obtienen 91,9 tok/s de decodificación y unos 3,1K tok/s de prefill a 7K de contexto, lo que lo hace viable para prototipos locales en ROCm sin depender de CUDA.
- Experimentación con decodificación especulativa: el bundle DFlash2 permite medir el impacto de un drafter de 4 bits sobre un tronco int8 en un motor concreto, como caso de estudio de optimización de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización y de velocidad:

| Métrica | Este archivo | UD-Q6_K_XL (llama.cpp) | IQ8R GPTQ stock | Q8_0 (llama.cpp) |
|---|---|---|---|---|
| KLD media vs BF16 de huihui | 0,00037 ± 0,00001 | 0,00058 ± 0,00002 | 0,00030 (vs BF16 stock) | 0,00023 (vs BF16 stock) |
| Coincidencia token top-1 | 99,51% | 99,39% | no disponible | no disponible |

| Rendimiento en Radeon AI PRO R9700 (32 GB), 128K, KV int8, 1 secuencia, greedy | Valor |
|---|---|
| Decodificación con DFlash2 | 91,9 tok/s |
| Decodificación UD-Q6_K_XL en llama.cpp | ~52 tok/s |
| Decodificación IQ8R stock en la misma tarjeta | 92,6 tok/s |
| Prefill a 7K / 30K / 60K | ~3,1K / 2,7K / 2,4K tok/s |
| Decodificación con dos tarjetas (tp: 2) | 163 tok/s (archivo stock) |

## Requisitos de hardware

- VRAM: el archivo pesa 28,76 GiB; con caché KV en int8, una secuencia y 256 MiB de headroom cabe en una GPU de 32 GB con 131.088 tokens de contexto. Con dos secuencias, unos 124K tokens cada una.
- GPU recomendadas: Radeon AI PRO R9700 (32 GB) es la tarjeta de referencia del autor. Con dos tarjetas en `tp: 2` se acelera la decodificación, pero junto a una tarjeta de 16 GB solo quedan unos 25K tokens de caché KV porque Radiance asigna el mismo layout a ambos rangos.
- GPU de consumo: no se documenta compatibilidad con GPUs de consumo; el motor Radiance 2.9.0 sobre ROCm está orientado a hardware AMD profesional.
- Opciones de despliegue: exclusivamente Radiance 2.9.0 en Docker sobre ROCm (`stilldeadcode/radiance:2.9.0`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI con este formato `.rad`.
- Memoria de sistema: bloquea unos 7 GiB de RAM del host.
- Latencia y throughput: 91,9 tok/s de decodificación y ~3,1K tok/s de prefill a 7K en una R9700; el prefill baja a ~2,4K tok/s a 60K de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Rendimiento | Licencia | Notas |
|---|---|---|---|---|---|---|
| Este archivo (huihui Qwen3.8-27B IQ8R DFlash2) | 27B | 128K | IQ8R int8 + drafter 4 bits, `.rad` | 91,9 tok/s dec. (R9700) | Apache-2.0 | Solo Radiance/ROCm; abliterado |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated (BF16) | 27B | 128K (según base) | BF16 | no disponible | Apache-2.0 | Referencia de calidad; sin cuantizar |
| StillDeadcode/qwen3.8-27b-iq8r-dflash | 27B | 128K | IQ8R GPTQ, `.rad` | 92,6 tok/s dec. (R9700) | no disponible | Modelo stock sin abliterar; KLD 0,00030 |
| UD-Q6_K_XL GGUF de huihui (llama.cpp) | 27B | 128K (según base) | GGUF Q6_K_XL | ~52 tok/s dec. (R9700) | Apache-2.0 | Portable a llama.cpp; KLD 0,00058 |

## Limitaciones y advertencias

- Filtrado de seguridad reducido: la abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido sensible o controvertido. El propio autor de la abliteration recomienda revisar las salidas.
- No apto para todas las audiencias: las salidas pueden ser inapropiadas para entornos públicos, menores o aplicaciones que requieran filtrado estricto.
- Responsabilidad legal y ética: el usuario debe asegurarse de que su uso cumple la legislación local y los estándares éticos, y es el único responsable de las consecuencias.
- Uso recomendado solo para investigación y experimentación, no para producción ni aplicaciones comerciales de cara al público.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; al tratarse de un modelo abliterado, la eliminación de la dirección de rechazo puede aumentar la confianza en respuestas incorrectas.
- Dependencia de un único motor: el formato `.rad` solo funciona con Radiance 2.9.0 sobre ROCm; no hay conversión documentada a GGUF ni a safetensors para otros motores.
- Limitaciones de contexto: con dos secuencias en una sola tarjeta de 32 GB el contexto útil baja a ~124K por secuencia; con dos tarjetas y una de ellas de 16 GB, solo quedan ~25K tokens de KV.
- Idiomas soportados no documentados en esta ficha; la cobertura multilingüe depende del modelo base Qwen3.8-27B.
- El drafter DFlash2 se entrenó sobre el Qwen3.8-27B stock, no sobre la versión abliterada; el autor no reporta degradación por ello, pero es un punto a verificar en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de las métricas publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kr4ckhe4d/huihui-qwen3.8-27b-abliterated-iq8r-dflash2-radiance
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Receta IQ8R de referencia: https://huggingface.co/StillDeadcode/qwen3.8-27b-iq8r-dflash
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
