# nativ-community/Muse-Glimmer-1.5-30B-assistant-BF16

## Resumen

Muse-Glimmer-1.5-30B-assistant-BF16 es un modelo auxiliar de decodificacion especulativa (draft model) publicado por nativ-community a partir del asistente DFlash-2 original de Meta. No es un modelo autonomo: propone tokens que un modelo objetivo de la familia Muse Glimmer 1.5 30B verifica, aportando los embeddings de entrada y la cabeza de salida. Su funcion es acelerar la generacion de texto reduciendo el numero de pasos de decodificacion del modelo grande.

El checkpoint se distribuye en BF16 con un total de 2.772.159.744 parametros y un tamano de repositorio de 5,5 GB. Esta etiquetado con arquitectura qwen3 y libreria mlx (mlx-vlm), por lo que su ejecucion esta orientada al ecosistema MLX de Apple Silicon. Incluye soporte para las tecnicas dflash y dflash-2 de decodificacion especulativa, detectadas automaticamente por MLX-VLM.

Su relevancia practica es directa: permite reducir la latencia de inferencia de los modelos Muse Glimmer 1.5 30B en cuantizaciones de 4 a 8 bits, con un coste adicional de memoria de entre 5,5 y 6 GB sobre el checkpoint objetivo. La licencia es Apache 2.0, con una politica de uso adicional del autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3 (modelo asistente de decodificacion especulativa, DFlash-2) |
| Parametros totales | 2.772.159.744 (~2,77 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos distribuidos en bf16); el modelo objetivo admite 4-bit, 5-bit, 6-bit y 8-bit affine, MXFP4, NVFP4 y MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con Muse Glimmer Usage Policy adicional) |
| Formato de pesos | safetensors (BF16), libreria MLX / mlx-vlm |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo transformer etiquetada como qwen3 y actua como drafter dentro de un esquema de decodificacion especulativa DFlash-2. En este esquema, el asistente genera propuestas de tokens de forma autoregresiva y el modelo objetivo de 30B las valida en paralelo, aceptando o rechazando cada propuesta. El asistente no dispone de cabeza de salida ni de embeddings propios en el flujo de inferencia: ambos los suministra el modelo objetivo, lo que explica que el checkpoint sea mucho mas pequeno que el modelo de 30B.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card indica que nativ-community aloja el asistente DFlash-2 original de Meta con sus pesos BF16 y su configuracion sin cambios, por lo que el entrenamiento corresponde al trabajo original de Meta. La innovacion tecnica destacable es precisamente el mecanismo DFlash-2 de decodificacion especulativa, que MLX-VLM detecta de forma automatica al pasar el parametro `--draft-model`.

## Capacidades

- Decodificacion especulativa: propone tokens candidatos para cualquier modelo objetivo de la coleccion Muse Glimmer 1.5 30B (4-bit, 5-bit, 6-bit, 8-bit affine, MXFP4, NVFP4 y MXFP8).
- Generacion de texto asistida: la generacion final la produce el modelo objetivo; el asistente solo acelera el proceso.
- Soporte de razonamiento configurable en el objetivo mediante el parametro `--reasoning-effort` (por ejemplo, `low`), segun el ejemplo de la model card.
- Integracion con MLX-VLM a partir de la version 0.8.6.
- No dispone de capacidades propias de tool calling, agentes, vision o audio documentadas en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: emparejar el asistente BF16 con un objetivo NVFP4 o 4-bit en MLX-VLM reduce el numero de pasos de decodificacion en peticiones individuales, con un sobrecoste de memoria de unos 5,5 GB.
- Asistentes de programacion en estaciones de trabajo Mac: generar funciones o fragmentos de codigo con baja latencia usando el objetivo de 30B y el drafter para acelerar la respuesta, como en el ejemplo de la model card con `--temperature 0` y `--max-tokens 1024`.
- Prototipado de pipelines de generacion con requisitos de latencia estrictos: permite comparar el rendimiento con y sin `--draft-model` para decidir la configuracion optima por carga de trabajo.
- Despliegue de modelos de 30B en equipos con memoria unificada de 32 GB o superior: con el objetivo MXFP4 (18,64 GB) mas el asistente (5,54 GB) el total ronda los 24,19 GB de pesos, dejando margen para la cache KV.
- Evaluacion de tecnicas de decodificacion especulativa: util como referencia reproducible para medir la tasa de aceptacion de propuestas DFlash-2 frente a la generacion sin drafter.
- Servicios de generacion de texto de un solo turno: la model card indica que el asistente ayuda en peticiones individuales, mientras que lotes grandes y contextos largos pueden favorecer al objetivo sin asistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el asistente ocupa 5,54 GB en BF16. El total con el objetivo depende de la cuantizacion: 25,06 GB con 4-bit affine, 24,19 GB con MXFP4, 24,96 GB con NVFP4, 28,54 GB con 5-bit, 32,02 GB con 6-bit, 38,11 GB con MXFP8 y 38,99 GB con 8-bit affine. Hay que anadir memoria para la cache KV y buffers de trabajo.
- GPU recomendadas: el checkpoint esta orientado a MLX, es decir, Apple Silicon con memoria unificada. No se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en consumer GPU: no hay datos para GPU de consumo; en Apple Silicon, las configuraciones MXFP4 y 4-bit con asistente (24-25 GB) encajan en equipos con 32 GB de memoria unificada o mas.
- Opciones de despliegue: MLX-VLM >= 0.8.6 mediante `python -m mlx_vlm generate` con `--model` (objetivo) y `--draft-model` (este asistente). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card solo indica cualitativamente que el asistente ayuda en peticiones individuales y que lotes grandes o contextos largos pueden favorecer al objetivo solo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant-BF16 (este) | 2,77 mil millones | no disponible | Drafter DFlash-2 para objetivos Muse Glimmer 1.5 30B | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B (objetivo, 4-bit a 8-bit) | 30B (nominal) | no disponible | Modelo generativo principal | no disponible en la informacion | Hugging Face, MLX |
| Asistente DFlash-2 original de Meta | no disponible | no disponible | Drafter DFlash-2 | no disponible en la informacion | Hugging Face (meta-models) |

No se dispone de datos de rendimiento ni de otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un checkpoint objetivo de Muse Glimmer 1.5 30B no puede generar texto, ya que el objetivo aporta embeddings y cabeza de salida.
- La ganancia de velocidad depende de la carga: la model card advierte que lotes grandes y contextos largos pueden favorecer al objetivo sin asistente.
- El sobrecoste de memoria de 5,54 GB puede impedir su uso en equipos donde el objetivo ya consume casi toda la memoria disponible.
- Dependencia del ecosistema MLX: la libreria declarada es mlx/mlx-vlm, sin soporte documentado para otros runtimes.
- Sesgos conocidos, riesgo de alucinacion, idiomas soportados y limitaciones de contexto: no disponibles en la informacion proporcionada; se remite a la model card del objetivo de Meta.
- Restricciones de licencia: Apache 2.0, pero el repositorio incluye ademas la Muse Glimmer Usage Policy, que debe revisarse antes de uso comercial o en produccion.
- El campo `inference: false` aparece en los metadatos de la model card, coherente con que el asistente no se usa como modelo independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nativ-community/Muse-Glimmer-1.5-30B-assistant-BF16
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Model card del objetivo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/nativ-community/muse-glimmer-15-6b29afffafedf26f492ec2dc
- Objetivo 4-bit affine: https://huggingface.co/nativ-community/Muse-Glimmer-1.5-30B-4bit
- Objetivo 5-bit affine: https://huggingface.co/nativ-community/Muse-Glimmer-1.5-30B-5bit
- Objetivo 6-bit affine: https://huggingface.co/nativ-community/Muse-Glimmer-1.5-30B-6bit
- Objetivo 8-bit affine: https://huggingface.co/nativ-community/Muse-Glimmer-1.5-30B-8bit
- Objetivo MXFP4: https://huggingface.co/nativ-community/Muse-Glimmer-1.5-30B-MXFP4
- Objetivo NVFP4: https://huggingface.co/nativ-community/Muse-Glimmer-1.5-30B-NVFP4
- Objetivo MXFP8: https://huggingface.co/nativ-community/Muse-Glimmer-1.5-30B-MXFP8
- Sitio de Nativ: https://runnativ.ai/
