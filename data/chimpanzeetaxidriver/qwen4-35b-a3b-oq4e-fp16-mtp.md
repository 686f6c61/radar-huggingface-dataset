# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ4e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-fp16-mtp es una cuantizacion mixta del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. Esta version concreta la publica el usuario chimpanzeetaxidriver en Hugging Face usando la herramienta oQ (oMLX v0.8.5), que aplica precision mixta por tensor en lugar de una cuantizacion uniforme. El resultado es un checkpoint de 56.823 millones de parametros logicos almacenados en 36,1 GB, con una media efectiva de 5,084 bits por peso.

El modelo base combina 35.038 millones de parametros en el modelo de lenguaje con 20.480 millones en una tabla de embeddings N-gram, 447 millones en un modulo de vision y 859 millones en una cabeza MTP (multi-token prediction). La presencia de vision y de decodificacion especulativa mediante MTP sugiere un modelo multimodal con generacion acelerada, aunque la model card no detalla la arquitectura interna del modelo original.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion mixta orientada a Mac con MLX, y por otro advierte de que se trata de un artefacto derivado con cero descargas y sin informacion sobre licencia, idiomas o benchmarks. Es util para quien quiera evaluar el formato oQ, no como sustituto de la documentacion oficial del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), con modulo de vision y cabeza MTP; detalles internos no disponibles |
| Parametros totales | 56.823.261.843 (35.038B en LM, 20.480B en embeddings N-gram, 0.447B en vision, 0.859B en MTP) |
| Parametros activos | no disponible (el nombre indica A3B, es decir, 3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64, affine 6-bit grupo 64, affine 8-bit grupo 64 y 128, FP16, FP32, N-gram affine 4-bit grupo 32; media 5,084 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors con cuantizacion MLX (libreria `mlx`), 36,1 GB en repo |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion, no un entrenamiento nuevo. La model card indica que se genero con oQ (oMLX v0.8.5) aplicando precision mixta: las capas mas sensibles se mantienen en 8 bits o FP16/FP32, mientras que el grueso de los pesos del LM va en 4 bits (33.018B parametros, 58,1% del total, a 4,50 bits efectivos). La tabla de embeddings N-gram, con 20.480 millones de parametros, se almacena en 4 bits con grupo 32, lo que arroja 5,00 bits efectivos y ocupa 11,921 GiB. Los tensores FP32 (0.447B) corresponden al modulo de vision y ocupan 1,664 GiB.

El nombre del modelo incluye el sufijo MTP, y el desglose de almacenamiento confirma una cabeza de multi-token prediction de 0.859B parametros en 0.510 GB. Esta cabeza se usa habitualmente para decodificacion especulativa y prediccion de varios tokens por paso, lo que reduce la latencia de generacion. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento: el modelo base Qwen4-35B-A3B es un LM de gran escala, aunque esta ficha no documenta resultados concretos.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 447 millones de parametros en FP32, lo que indica capacidad multimodal de entrada de imagen.
- Decodificacion especulativa: la cabeza MTP de 859 millones de parametros permite predecir varios tokens por paso y acelerar la inferencia.
- Embeddings N-gram: la tabla de 20.480 millones de parametros sugiere un esquema de representacion aumentada, aunque su funcion exacta no se detalla.
- Tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible.

## Casos de uso

- Inferencia local en Mac con MLX: el formato safetensors cuantizado y la libreria `mlx` permiten cargar el modelo en Apple Silicon con memoria unificada; los 36,1 GB de repo encajan en equipos con 64 GB o mas.
- Evaluacion de tecnicas de cuantizacion mixta: util para comparar la perdida de calidad de oQ frente a cuantizaciones uniformes de 4 bits en el mismo modelo base.
- Prototipado de pipelines multimodales: el modulo de vision en FP32 permite experimentar con entrada de imagen sin cuantizar esa parte, preservando calidad.
- Aceleracion de generacion con MTP: la cabeza de multi-token prediction sirve para medir ganancias de latencia en decodificacion especulativa sobre MLX.
- Investigacion sobre embeddings N-gram a gran escala: la tabla de 20.480 millones de parametros es un caso de estudio para representaciones aumentadas.
- Despliegue de bajo consumo en estaciones de trabajo Apple: al no requerir GPU NVIDIA, el checkpoint es adecuado para entornos donde no hay CUDA disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 36,1 GB; se recomienda al menos 48 GB de memoria unificada en Apple Silicon para dejar margen al contexto y a los buffers de inferencia.
- GPU recomendadas: Apple Silicon con memoria unificada (M2 Ultra, M3 Max, M4 Max o superiores). No esta pensado para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple con 64 GB o mas; en GPUs NVIDIA de consumo no es viable por el formato MLX.
- Opciones de despliegue: `mlx` y `mlx-lm` son las librerias indicadas; llama.cpp, vLLM, Ollama y TGI no soportan directamente este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-fp16-mtp | 56.823B (35B LM) | no disponible | MLX safetensors 5,08 bits/peso | no disponible | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (original) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |
| Cuantizaciones 4-bit uniformes del mismo base | no disponible | no disponible | GGUF / MLX | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Artefacto derivado: no es un modelo oficial de Alibaba Qwen; la calidad depende del proceso de cuantizacion de oQ y del checkpoint base.
- Licencia no declarada: no se puede asumir uso comercial sin verificar la licencia del modelo original.
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad.
- Idiomas no documentados: no se puede garantizar soporte multilingue.
- Formato exclusivo MLX: no portable a ecosistemas CUDA sin conversion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluacion publicada para este checkpoint.
- La cuantizacion mixta puede degradar tareas sensibles (matematicas, codigo) respecto al modelo en FP16, aunque el autor no publica metricas.
- La fecha de creacion (2026-12-04) y el nombre Qwen4 deben tratarse con cautela: no hay confirmacion oficial del modelo base en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ4e-fp16-mtp
- Repositorio de la herramienta de cuantizacion oQ: https://github.com/jundot/omlx
