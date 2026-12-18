# guobin0539/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una versión cuantizada en NVFP4 del modelo multimodal Qwen4-35B-A3B de Qwen, producida por RadixArk mediante NVIDIA Model Optimizer (v0.48.0, commit `56e8d564`). Se trata de un transformer híbrido con atención dispersa y mezcla de expertos (MoE) nativamente multimodal, que acepta texto, imagen y vídeo como entrada y genera texto, con una longitud de contexto nativa de hasta 1.048.576 tokens.

El modelo conserva los 35.000 millones de parámetros totales del original, de los cuales aproximadamente 3.000 millones se activan por token, más 20.000 millones en el embedding n-gram PLE y 2.000 millones en la capa MTP/NextN. La cuantización reduce el checkpoint de 113,6 GB (33 shards) a 46,9 GB (11 shards), lo que facilita su despliegue en hardware Blackwell.

Su relevancia radica en que permite ejecutar un modelo multimodal de contexto extremadamente largo con decodificación especulativa NEXTN funcional (la capa MTP se mantiene en BF16), pensado para flujos agénticos, programación, razonamiento de contexto largo y uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: atención lineal Gated DeltaNet + Qwen Sparse Attention, MoE disperso, multimodal nativo (`Qwen4MoeForConditionalGeneration`) |
| Parametros totales | 35B (más 20B de embedding n-gram PLE y 2B de MTP) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos enrutados, grupo 16), FP8-E4M3 (PLE n-gram embedding), BF16 nativo en atención, routers, shared experts, visión y MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 46,9 GB) |

## Arquitectura y entrenamiento

La arquitectura consta de 40 capas de lenguaje organizadas en 10 bloques de `3 × (Gated DeltaNet → MoE) + 1 × (Qwen Sparse Attention → MoE)`: 30 capas de atención lineal GDN y 10 de atención completa QSA. Cada capa MoE tiene 256 expertos enrutados (top-8) más 1 experto compartido. Incluye residuales con hiperconexiones de 4 flujos (rango de cuello de botella 256), un embedding n-gram PLE de 128 shards con 10 millones de bigramas/trigramas en la capa 2, un codificador de visión de 27 bloques y 1 capa MTP/NextN nativa.

RadixArk no entrenó ni ajustó el modelo: la información de entrenamiento se hereda del modelo original Qwen4-35B-A3B. La cuantización se calibró con 512 muestras empaquetadas con relleno de ceros a longitud 2.048, procedentes de `nvidia/Nemotron-Post-Training-Dataset-v3`, usando `local_hessian` y propagación QDQ por capas. Los expertos enrutados (30.720 entradas lineales) se cuantizaron a NVFP4 W4A4 con escalas de bloque FP8-E4M3 y escalas de activación estáticas por tensor; el embedding PLE se cuantizó a FP8-E4M3. Los 1.258 tensores restantes (atención, hiperconexiones, expertos compartidos, routers, normas, embeddings de tokens, `lm_head`, codificador de visión y los 31 tensores MTP/NextN) permanecen en BF16 byte a byte. La caché KV no está cuantizada.

## Capacidades

- Generación de texto y razonamiento de contexto largo (hasta 1.048.576 tokens).
- Entrada multimodal: texto, imagen y vídeo.
- Modo de razonamiento (thinking mode) con parser `qwen4`.
- Soporte de tool calling / function calling con parser `qwen4`.
- Flujos agénticos y razonamiento multi-paso.
- Decodificación especulativa NEXTN funcional gracias a la capa MTP en BF16.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1.048.576 tokens) sin truncar historiales extensos, y con tool calling para consultar sistemas internos.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de pruebas y corrección de errores con razonamiento multi-paso.
- Agentes autónomos de terminal: evaluado en Terminal-Bench 2.1, adecuado para tareas agénticas que requieren ejecutar comandos y razonar sobre resultados.
- Análisis de documentos extensos con imágenes: al aceptar imagen y texto con contexto de un millón de tokens, sirve para extraer información de informes, facturas o manuales técnicos largos.
- Razonamiento matemático asistido: evaluado en GSM8K y AIME 2025, útil para resolución de problemas matemáticos con modo de razonamiento.
- Despliegue de bajo coste en Blackwell: la cuantización NVFP4 reduce el checkpoint a 46,9 GB, permitiendo servir el modelo en 2 GPU GB300 con TP=2 y decodificación especulativa.
- Procesamiento de vídeo para resumen o etiquetado: la entrada de vídeo permite generar descripciones y resúmenes de contenido audiovisual.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación parcialmente truncada. Los datos disponibles:

| Benchmark | Protocolo | NVFP4 | Referencia BF16 |
|---|---|---:|---:|
| GSM8K | 200 ejemplos (protocolo truncado en la información) | no disponible | no disponible |
| AIME 2025 | no disponible | no disponible | no disponible |
| Terminal-Bench 2.1 | no disponible | no disponible | no disponible |

Los resultados se obtuvieron con el checkpoint NVFP4 en 2× NVIDIA GB300 usando SGLang (TP=2, NEXTN 3/1/4). No se han publicado en la información disponible las puntuaciones numéricas completas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 46,9 GB en disco; con 2 GPU GB300 y TP=2 se reparte entre ambas. No se proporciona una estimación de VRAM por GPU.
- GPU recomendadas: NVIDIA Blackwell (validado en GB300). No se mencionan otras arquitecturas soportadas.
- Cabe en consumer GPU: no disponible; el modelo está validado solo en Blackwell y requiere al menos 2 GPU según la configuración de ejemplo.
- Opciones de despliegue: SGLang (runtime soportado). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuración de ejemplo usa decodificación especulativa NEXTN (3 pasos, topk 1, 4 tokens draft) para acelerar la generación.
- Sistema operativo: Linux.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 35B totales, ~3B activos | 1.048.576 | Apache 2.0 | Hugging Face (RadixArk) |
| Qwen4-35B-A3B (BF16 original) | 35B totales, ~3B activos | 1.048.576 | Apache 2.0 | Hugging Face (Qwen) |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible |

La comparación principal es con el modelo base sin cuantizar: misma arquitectura y contexto, pero el checkpoint NVFP4 ocupa 46,9 GB frente a 113,6 GB del BF16. No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; se remite al model card del modelo base Qwen4-35B-A3B.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles. El contexto nativo es de 1.048.576 tokens, pero no se detalla el rendimiento degradado en longitudes extremas.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y avisos de licencia.
- Caveats para producción: el modelo solo está validado en NVIDIA Blackwell y con SGLang; no se menciona soporte en otras GPUs ni runtimes. La cuantización NVFP4 W4A4 puede introducir pérdida de precisión frente al BF16 (no se publican las puntuaciones completas de benchmarks para cuantificarla). La caché KV no está cuantizada, por lo que el consumo de memoria en contexto largo puede ser elevado. El recuento de parámetros no está verificado según la información de Hugging Face.
- El modelo es una derivación cuantizada de terceros (RadixArk), no desarrollado por Qwen.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/guobin0539/Qwen4-35B-A3B-NVFP4
- Hugging Face (modelo original RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del modelo base citado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- SGLang: https://github.com/sgl-project/sglang
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Dataset de calibración: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v3
