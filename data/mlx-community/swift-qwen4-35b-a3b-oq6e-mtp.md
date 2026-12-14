# mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ6e-mtp es una cuantizacion mixta en formato MLX del modelo Qwen4-35B-A3B, preparada por la comunidad mlx-community para su ejecucion en hardware Apple Silicon. El checkpoint combina una arquitectura de mezcla de expertos (MoE) con un cabezal de prediccion multi-token (MTP) y un modulo de vision, todo cuantizado con la herramienta oQ (oMLX v0.8.6rc2) en precision mixta que promedia 6.859 bits por peso en el checkpoint completo.

La relevancia de esta publicacion radica en que comprime un modelo de 35.038B parametros logicos en el modelo de lenguaje a 29.192 GB de almacenamiento, anadiendo ademas una tabla de embeddings N-gram de 20.480B parametros (17.920 GB) y un cabezal MTP de 0.859B. El resultado es un artefacto de 48.717 GB en disco que puede ejecutarse con la libreria MLX en equipos con memoria unificada, sin necesidad de GPUs dedicadas.

No se dispone de informacion sobre el modelo base original (Qwen4-35B-A3B) en la documentacion proporcionada: no se detallan la longitud de contexto, los idiomas soportados, la licencia ni los datos de entrenamiento. La ficha se limita a lo que la model card del checkpoint cuantizado expone explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con cabezal MTP y modulo de vision |
| Parametros totales | 56.823B logicos en el checkpoint (35.038B en el modelo de lenguaje) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixed-precision: affine 6-bit group 64, affine 8-bit group 128, affine 8-bit group 64, BF16, N-gram affine 6-bit group 32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |
| Precision media efectiva | 6.859 bits/peso (checkpoint completo); 6.779 bits/peso excluyendo N-gram |
| Tamano del repositorio | 82.3 GB (almacenamiento del checkpoint: 48.717 GB) |

## Arquitectura y entrenamiento

El checkpoint corresponde a un modelo Qwen4-35B-A3B con arquitectura de mezcla de expertos (MoE), segun el tag `qwen4_moe`. Incorpora tres componentes diferenciados: un modelo de lenguaje de 35.038B parametros logicos, una tabla de embeddings N-gram de 20.480B parametros y un cabezal de prediccion multi-token (MTP) de 0.859B, ademas de un modulo de vision de 0.447B. La presencia del cabezal MTP sugiere soporte para decodificacion especulativa o generacion multi-token, aunque la model card no detalla su funcionamiento.

La cuantizacion se realizo con oQ (oMLX v0.8.6rc2) en modo de precision mixta. La distribucion de bits es heterogenea: el 58.106% de los pesos logicos (33.018B) usa affine 6-bit group 64 (6.50 bits/peso efectivos), mientras que la tabla N-gram (36.042% de los pesos, 20.480B) emplea affine 6-bit group 32 (7.00 bits/peso). Solo el 0.827% de los pesos (0.470B) permanece en BF16. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: el modelo de lenguaje de 35.038B parametros soporta tareas generativas generales, aunque no se detallan capacidades especificas en la model card.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 0.447B parametros (0.893 GB de almacenamiento), lo que indica soporte multimodal de entrada de imagenes.
- Prediccion multi-token (MTP): el cabezal de 0.859B parametros sugiere capacidad de decodificacion especulativa o generacion de varios tokens por paso.
- Embeddings N-gram: la tabla de 20.480B parametros anade representaciones N-gram, presumiblemente para mejorar la eficiencia o la calidad en la generacion.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta disenado para la libreria MLX y puede ejecutarse en Macs con memoria unificada suficiente (48.717 GB de almacenamiento del checkpoint), lo que permite desplegar un modelo MoE de 35B sin GPUs dedicadas.
- Prototipado de aplicaciones multimodales: la inclusion del modulo de vision permite experimentar con tareas de imagen a texto en entornos de desarrollo sobre macOS.
- Investigacion en cuantizacion mixta: el checkpoint sirve como referencia para estudiar el impacto de la precision mixta oQ (6.859 bits/peso) en la calidad de un modelo MoE de gran tamano.
- Evaluacion de decodificacion especulativa: el cabezal MTP permite investigar tecnicas de generacion multi-token y su efecto en latencia y throughput.
- Despliegue en estaciones de trabajo con memoria unificada: equipos con 64 GB o mas de RAM unificada pueden cargar el checkpoint completo para tareas de generacion de texto y vision en local.
- Benchmarking de cuantizaciones MLX: util para comparar el rendimiento de oQ frente a otras tecnicas de cuantizacion (GGUF, AWQ, GPTQ) en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 48.717 GB en disco; se requiere al menos esa cantidad de memoria unificada para cargarlo completo, mas overhead de ejecucion.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (M-series Pro, Max o Ultra). No se dispone de informacion sobre GPUs NVIDIA.
- Cabe en consumer GPU: no aplica directamente, ya que el formato MLX esta orientado a Apple Silicon. En GPUs de consumo (RTX 4090, 24 GB) no cabria el checkpoint completo.
- Opciones de despliegue: libreria MLX (mlx-lm). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones del modelo base Qwen4-35B-A3B que permitan una comparacion rigurosa con alternativas.

## Limitaciones y advertencias

- La licencia no esta especificada en la model card, por lo que se desconoce si permite uso comercial.
- No se detallan los idiomas soportados ni la longitud de contexto, lo que impide evaluar su idoneidad para tareas multilingues o de contexto largo.
- Al ser una cuantizacion de 6.859 bits/peso, es previsible cierta perdida de calidad respecto al modelo original en BF16, aunque no se cuantifica en la documentacion.
- El checkpoint esta re-cuantizado con oMLX v0.8.6rc2 (actualizado el 2026-12-13); versiones anteriores deben descartarse.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a ecosistemas CUDA o ROCm sin conversion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad.
- El tamano del repositorio (82.3 GB) supera el almacenamiento del checkpoint (48.717 GB), lo que puede deberse a archivos adicionales o duplicados; conviene verificar antes de la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
