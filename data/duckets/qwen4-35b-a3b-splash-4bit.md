# Duckets/Qwen4-35B-A3B-Splash-4bit

## Resumen

Qwen4-35B-A3B-Splash-4bit es un empaquetado del checkpoint Qwen4-35B-A3B, un modelo multimodal de arquitectura MoE (mixture of experts) desarrollado originalmente por el equipo Qwen, preparado por el usuario Duckets para el runtime de decodificación especulativa Splash de Inco AI. El paquete mantiene los pesos del checkpoint original convertido a MLX y cuantizado en formato MXFP4 (4,346 bits por peso), con routers y compuertas en 8 bits afines, y añade únicamente un fichero lateral `splash-prep.json` que define la familia, el modelo borrador y los parámetros de muestreo.

El modelo resuelve el despliegue eficiente de un MoE multimodal de gran tamaño en hardware Apple Silicon mediante el motor Splash (Metal), que combina cuantización agresiva con decodificación especulativa usando el borrador RadixArk/Qwen4-35B-A3B-Dflash2. Según la model card, la prueba en vivo alcanzó 194,6 tok/s en decodificación en streaming sobre 400 tokens con especulación activa (945 tokens borrador, 255 aceptados), sirviendo el contexto completo de 1M (1024K) tokens.

Es relevante ahora porque demuestra un patrón de empaquetado reproducible para modelos MoE multimodales en entornos locales, separando pesos objetivo y borrador, y porque documenta explícitamente las limitaciones del ecosistema (por ejemplo, la incapacidad de LM Studio para cargar `qwen4_moe` con su backend mlx-vlm a fecha de 2026-12-04). El repo ocupa 88,6 GB, con pesos reales de 55.964.637.075 parámetros totales según safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe), transformer de 40 capas, 256 expertos con 8 activos por token, torre de visión |
| Parametros totales | 55.964.637.075 (según safetensors) |
| Parametros activos | 8 de 256 expertos por token (el nombre comercial indica 35B-A3B; el recuento exacto de activos no está disponible) |
| Longitud de contexto | 1M (1024K) tokens, según prueba en vivo de la model card |
| Tipos de cuantizacion | MXFP4 (4,346 bits/peso) con routers y compuertas en 8 bits afines; existe variante MXFP8 en repo hermano |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos sujetos a la licencia de Qwen; borrador DFlash2 de RadixArk) |
| Formato de pesos | safetensors (layout mlx_vlm, 6 shards, 30,4 GB de pesos) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal con 40 capas y 256 expertos, de los cuales se activan 8 por token. Incluye una torre de visión con 333 claves en el layout de pesos y un total de 2.449 claves de peso (2.116 bajo `language_model.`, 240 en `switch_mlp`). No se conservan los pesos MTP (multi-token prediction): Splash empareja su propio borrador DFlash2 en su lugar.

La conversión se realizó desde el checkpoint oficial `Qwen/Qwen4-35B-A3B` en BF16 usando mlx_vlm 0.8.1 con el parche `patch_qwen4_moe()` de Unsloth, seguida de cuantización MXFP4. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La innovación destacable del paquete es la integración con decodificación especulativa de Splash: el borrador RadixArk DFlash2 se selecciona automáticamente por familia (Splash 1.7.6, `install/families.py`) y se sirve junto al objetivo, con muestreo por defecto temperature 1.0, top_p 0.95 y top_k 20.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables mediante la plantilla del modelo: low, high, xhigh y off (no existe nivel medium).
- Procesamiento multimodal de imágenes: la prueba en vivo identificó correctamente el color "light red" en una imagen de rojo sólido.
- Razonamiento matemático: la batería de matemáticas del smoke test obtuvo 391/13 correctas (formato de la model card; interpretación exacta no disponible).
- Decodificación especulativa con borrador DFlash2, que acelera la generación en streaming.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo de razonamiento por niveles sugiere uso en tareas multi-paso.
- Modo thinking: sí, mediante etiquetas think gestionadas por la plantilla del modelo con niveles de esfuerzo.

## Casos de uso

- Despliegue local en Apple Silicon: servir el modelo con `splash serve` sobre Metal permite ejecutar un MoE multimodal de ~56B parámetros totales en un equipo local con 30,4 GB de pesos cuantizados, útil para prototipado sin depender de la nube.
- Asistentes multimodales con contexto largo: gracias a la ventana de 1M tokens, se puede procesar documentación extensa junto con imágenes en una sola conversación, por ejemplo para análisis de informes con gráficos.
- Razonamiento matemático asistido: el modo de esfuerzo xhigh permite tareas de cálculo y verificación paso a paso, adecuado para entornos educativos o de auditoría de cálculos.
- Investigación en decodificación especulativa: el paquete sirve como referencia reproducible para medir tasas de aceptación de borradores (255 aceptados de 945 propuestos en la prueba) y comparar MXFP4 frente a MXFP8.
- Procesamiento de imágenes en pipelines locales: la torre de visión integrada permite clasificación y descripción de imágenes sin salir del equipo, por ejemplo en catalogación de archivos fotográficos.
- Evaluación comparativa de cuantizaciones: al existir un repo hermano en MXFP8, se pueden comparar latencia (194,6 tok/s en 4 bits frente a 140,9 tok/s en 8 bits) y calidad para elegir el compromiso adecuado.
- Servicio concurrente en estación de trabajo: la prueba en vivo mantuvo el modelo servido mientras Unsloth Studio lo retenía para otras aplicaciones, lo que sugiere viabilidad en flujos de trabajo compartidos.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la prueba en vivo del autor, no benchmarks estándar:

| Prueba | Resultado (MXFP4) | Resultado (MXFP8, repo hermano) |
|---|---|---|
| Decodificación en streaming (400 tokens, especulación activa) | 194,6 tok/s | 140,9 tok/s |
| Tokens borrador / aceptados | 945 / 255 | no disponible |
| Batería de matemáticas | 391 / 13 correctas | 391 / 13 correctas |
| Sonda de visión (imagen roja sólida) | correcta ("light red") | no disponible |
| Contexto servido | 1M (1024K) | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/espacio de pesos: 30,4 GB en MXFP4 (6 shards); el repo completo ocupa 88,6 GB, por lo que se necesita espacio en disco para el borrador y artefactos adicionales.
- GPU recomendadas: el runtime Splash usa Metal, por lo que el objetivo es Apple Silicon (memoria unificada); no se especifican modelos concretos de GPU NVIDIA en la información disponible.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para 30,4 GB de pesos más el borrador y el contexto; el modelo concreto de chip no está disponible.
- Opciones de despliegue: Splash 1.7.6 o superior (standalone, `splash serve`), LM Studio con motor MLX (con la salvedad de que su mlx-vlm empaquetado no carga `qwen4_moe` a fecha de 2026-12-04), y MLX plano para generación.
- Latencia y throughput: 194,6 tok/s en decodificación en streaming con especulación activa sobre 400 tokens (MXFP4); 140,9 tok/s en MXFP8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Splash-4bit (este) | 55.964.637.075 totales, MoE 8/256 | 1M | MXFP4 | Apache-2.0 | Hugging Face, runtime Splash |
| Qwen4-35B-A3B-Splash-8bit | mismos pesos base | 1M (según prueba del repo hermano) | MXFP8 | Apache-2.0 | Hugging Face, runtime Splash |
| Qwen4-35B-A3B-MLX-mxfp4 (base) | mismos pesos base | no disponible | MXFP4 | Apache-2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-Dflash2 (borrador) | no disponible | no disponible | no disponible | RadixArk | Hugging Face, usado por Splash |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El paquete no incluye el borrador DFlash2; es necesario que Splash lo descargue o apuntar `--draft-model` a una copia local.
- LM Studio no puede cargar `qwen4_moe` con su backend mlx-vlm empaquetado a fecha de 2026-12-04; es una limitación del backend, no del paquete, y obliga a usar Splash standalone.
- El formato de pesos es específico de MLX/Splash; no hay conversión a GGUF ni soporte documentado para llama.cpp, vLLM u Ollama.
- No se conservan los pesos MTP, lo que impide usar esa cabeza de predicción multi-token fuera del esquema de borrador de Splash.
- Los datos de rendimiento provienen de una única prueba del autor (2026-12-04), sin repetición independiente ni benchmarks estándar.
- No hay información sobre sesgos, riesgo de alucinación ni cobertura idiomática; debe evaluarse empíricamente antes de producción.
- La licencia Apache-2.0 del empaquetado no sustituye a la licencia de los pesos originales de Qwen ni a la del borrador de RadixArk; verificar términos para uso comercial.
- El contexto de 1M tokens requiere memoria proporcional al tamaño de la caché KV; el consumo real no está documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Duckets/Qwen4-35B-A3B-Splash-4bit
- Repo hermano MXFP8: https://huggingface.co/Duckets/Qwen4-35B-A3B-Splash-8bit
- Modelo base MLX: https://huggingface.co/Duckets/Qwen4-35B-A3B-MLX-mxfp4
- Borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de Splash (Inco AI): https://github.com/incoai/splash
