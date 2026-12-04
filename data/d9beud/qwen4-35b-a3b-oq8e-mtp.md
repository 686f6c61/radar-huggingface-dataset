# d9beuD/Qwen4-35B-A3B-oQ8e-mtp

## Resumen

Qwen4-35B-A3B-oQ8e-mtp es una cuantización de 8 bits en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollada por el usuario d9beuD mediante la herramienta oQe (oMLX v0.8.5) con cuantización de precisión mixta ponderada por matriz de importancia (imatrix). El modelo base es un transformer de tipo mezcla de expertos (MoE) de Qwen, con 35.000 millones de parámetros nominales y 3.000 millones activos por token, y capacidad de entrada imagen-texto. Esta versión preserva la cabeza de predicción multi-token (MTP), el codificador de visión y la tabla de embeddings N-gram del modelo original.

La relevancia de esta ficha reside en que permite ejecutar un MoE multimodal de gran tamaño en hardware Apple Silicon con memoria unificada, algo imposible con los pesos en bfloat16. El compromiso es una huella de aproximadamente 62 GB en disco y un tamaño efectivo de 8,74 bits por peso, lo que exige un Mac con al menos 96 GB de memoria unificada. No es una cuantización de propósito general: depende de oMLX v0.8.5 o superior, ya que `mlx-lm` y `mlx-vlm` estándar todavía no soportan la arquitectura `qwen4_moe`.

El modelo conserva la licencia Apache 2.0 del original y está pensado para desarrolladores que necesitan inferencia local de un MoE multimodal con decodificación especulativa MTP en el ecosistema MLX. Al tratarse de una cuantización derivada, sus capacidades y limitaciones heredan las del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (tipo `qwen4_moe`), con codificador de visión y cabeza MTP |
| Parametros totales | 56.823.261.843 (según safetensors); nominal 35B-A3B en el nombre del modelo base |
| Parametros activos | 3.000 millones (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (100% de los parámetros cuantizados), group size 64 por defecto (algunos módulos 32 o 128), tamaño efectivo ~8,74 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (dtype bfloat16 para pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con enrutamiento disperso: de los 35.000 millones de parámetros nominales, solo unos 3.000 millones se activan por token. Incluye un codificador de visión que lo habilita para tareas image-text-to-text, una cabeza de predicción multi-token (MTP) con `mtp_num_hidden_layers: 1` que permite decodificación especulativa, y una tabla de embeddings N-gram. Esta cuantización preserva los tres componentes.

El proceso de cuantización oQe se realizó con una matriz de importancia calculada sobre el checkpoint bf16 original, transmitiendo una capa decodificadora a la vez (sin modelo proxy). El conjunto de calibración fue `oqe_code_multilingual`, con 1.024 muestras de 512 tokens y esquema adaptativo de 8 rondas (entre 128 y 1.024 muestras). Se activaron 31.476 de los 31.488 expertos enrutados (99,96%); los 12 expertos sin tokens de calibración usan cuantización oQ estándar. El mapa de sensibilidad por capa se midió directamente sobre el checkpoint bf16. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas de imagen y texto (pipeline `image-text-to-text`).
- Procesamiento de código y multilingüe: el conjunto de calibración `oqe_code_multilingual` sugiere orientación a código y varios idiomas, aunque no se detallan los idiomas soportados.
- Decodificación especulativa mediante la cabeza MTP preservada, que acelera la generación al predecir varios tokens por paso.
- Integración con el tokenizador oficial Qwen4 y su plantilla de chat, cargable con `trust_remote_code=True`.
- Compatibilidad con tool calling y agentes: no disponible en la información proporcionada (se hereda del modelo base, sin confirmación explícita).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local multimodal en Mac: ejecutar un MoE de 35B con entrada de imagen en un Mac Studio o MacBook Pro con 96 GB o más de memoria unificada, usando oMLX como servidor.
- Asistentes de código en local: aprovechar la calibración orientada a código multilingüe para autocompletado y revisión en entornos sin conexión, con la ventaja de privacidad de no enviar código a la nube.
- Análisis de documentos con imágenes: procesar capturas, diagramas o páginas escaneadas junto con texto gracias al codificador de visión incluido.
- Prototipado de agentes con decodificación especulativa: la cabeza MTP permite reducir la latencia en bucles multi-paso, adecuado para experimentación con pipelines agénticos en MLX.
- Evaluación comparativa de cuantizaciones: al existir una versión oQ estándar (d9beuD/Qwen4-35B-A3B-oQ8-mtp), sirve para medir el impacto de la ponderación imatrix frente a la cuantización uniforme.
- Despliegue de investigación en Apple Silicon: servir el modelo vía oMLX para estudios de rendimiento de MoE cuantizados en memoria unificada, sin depender de GPUs NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 62 GB de pesos; se recomienda un Mac con más de 62 GB, por ejemplo 96 GB de memoria unificada.
- GPU: hardware Apple Silicon con memoria unificada (no aplica a A100, H100 ni RTX 4090, ya que el formato es MLX).
- Consumer GPU: no es compatible con GPUs de consumo tipo RTX; requiere Mac con memoria unificada elevada.
- Despliegue: oMLX v0.8.5 o superior (motor Qwen4 con soporte de texto, imagen y decodificación especulativa MTP). `mlx-lm` y `mlx-vlm` estándar no soportan aún esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8e-mtp (este) | 56,8B totales / 3B activos | no disponible | MLX safetensors 8-bit | Apache 2.0 | Hugging Face, requiere oMLX |
| Qwen4-35B-A3B-oQ8-mtp | mismo base | no disponible | MLX safetensors 8-bit (oQ estándar) | Apache 2.0 | Hugging Face, requiere oMLX |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales / 3B activos | no disponible | bf16 safetensors | Apache 2.0 | Hugging Face |

La diferencia principal entre las dos cuantizaciones es el método: oQe usa ponderación imatrix con calibración adaptativa, mientras que oQ aplica cuantización uniforme. El modelo base en bf16 ocupa considerablemente más memoria y no cabe en configuraciones de 96 GB con holgura.

## Limitaciones y advertencias

- Solo funciona en oMLX v0.8.5 o superior; no es compatible con `mlx-lm` ni `mlx-vlm` estándar, lo que restringe su portabilidad.
- Requiere `trust_remote_code=True` por el tokenizador personalizado de Qwen4, con el riesgo de seguridad que implica ejecutar código remoto.
- Huella de 62 GB: inviable en equipos con menos de 96 GB de memoria unificada.
- Al ser una cuantización de 8 bits, puede presentar degradación respecto al bf16 en tareas sensibles; no se han publicado evaluaciones que lo cuantifiquen.
- Doce expertos enrutados no recibieron tokens de calibración y usan cuantización estándar, lo que podría introducir sesgos locales en rutas poco frecuentes.
- Sesgos, alucinaciones y limitaciones idiomáticas: no disponibles en la información proporcionada; se heredan del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del tokenizador.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay validación comunitaria del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ8e-mtp
- Versión oQ estándar: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ8-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oQe / oMLX: https://github.com/jundot/omlx
- Informe de matriz de importancia: `oq_imatrix_report.json` (en el repositorio)
- Documentación del tokenizador: `README-tokenizer.md` (en el repositorio)
- Licencia: `LICENSE` (en el repositorio)
