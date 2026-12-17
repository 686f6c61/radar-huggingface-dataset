# bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ4e-ngram-mtp

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-oQ4e-ngram-mtp es una cuantizacion en formato oQ4e para MLX del modelo OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored, publicado por el usuario bspar. No es un modelo original: es una conversion del release FP4/FP8 de OpenUncensored (que a su vez deriva del DeepSeek-V4.1-Flash-1214) al formato de oMLX, una implementacion de MLX para Apple Silicon. El checkpoint completo ocupa 511,9 GB en disco y contiene 763.205 millones de parametros logicos entre el modelo de lenguaje, las tablas Engram, la torre de vision y la cabeza MTP.

La relevancia de esta ficha es doble. Por un lado, documenta una variante "uncensored" que elimina el comportamiento de rechazo del modelo base, lo que tiene implicaciones legales y de seguridad importantes. Por otro, muestra una cuantizacion mixta agresiva (4,365 bits por peso de media excluyendo las tablas Engram) que permite ejecutar un modelo de mas de 700.000 millones de parametros en un Mac Studio de 512 GB mediante offload de las tablas Engram a SSD. El modelo incluye vision, modo de razonamiento (etiquetas think) y una cabeza MTP para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tablas Engram (N-gram) y cabeza MTP; arquitectura deepseek_v41 |
| Parametros totales | 763.205 millones (logicos, incluyendo Engram, vision y MTP); 288.809.299.154 en metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e mixta: MXFP4 grupo 32 (73,0% de los pesos), MXFP8 grupo 32 (0,78%), BF16 (0,45%), FP32 (0,006%), Engram MXFP8 grupo 32 (25,76%); media efectiva 5,366 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato oMLX / MLX) |

## Arquitectura y entrenamiento

La arquitectura declarada es deepseek_v41, un transformer con dos componentes distintivos: tablas Engram (N-gram) de 196.614 millones de parametros logicos almacenadas en MXFP8 y una cabeza MTP (Multi-Token Prediction) de 14.225 millones de parametros logicos que se conserva en la cuantizacion. El modelo de lenguaje propiamente dicho suma 551.881 millones de pesos logicos y la torre de vision 0,485 millones. El desglose de almacenamiento es: lenguaje 279,520 GiB, Engram 188,833 GiB, vision 0,904 GiB y MTP 7,495 GiB, para un total de 476,751 GiB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La cuantizacion se realizo con oQ (oMLX v0.8.6rc2) en modo mixto con `oq_level` 4 y `enhanced`, preservando las tablas Engram en FP8 (`preserve_ngram_table`) y la cabeza MTP (`preserve_mtp`). La edicion "uncensored" es de OpenUncensored y elimina el comportamiento de rechazo; bspar solo realizo la conversion de formato.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento controlable mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Procesamiento de vision: incluye torre de vision de 0,485 millones de parametros logicos.
- Decodificacion especulativa mediante cabeza MTP conservada en el checkpoint.
- Tablas Engram (N-gram) para memoria asociativa a largo plazo, con offload a SSD.
- Comportamiento sin filtros de rechazo (edicion uncensored): no rechaza peticiones que el modelo base rechazaria.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un modelo sin rechazos, comparando sus respuestas con las del base DeepSeek-V4.1-Flash-1214 en tareas de evaluacion de seguridad.
- Despliegue local en Apple Silicon de gran capacidad: en un Mac Studio de 512 GB con offload de Engram a SSD, el modelo carga en 37 s y genera a 48,5 tokens/s en respuestas de 795 tokens con el modo de pensamiento desactivado.
- Experimentos de decodificacion especulativa: la cabeza MTP conservada permite medir ganancias de throughput frente a decodificacion autoregresiva estandar.
- Analisis de documentos con vision: la torre de vision integrada permite procesar imagenes junto con texto en un unico modelo, util para extraccion de informacion de capturas o documentos escaneados.
- Evaluacion de cuantizacion mixta: sirve como referencia para medir el impacto de mantener tablas Engram en FP8 y el resto en MXFP4 sobre la calidad de salida.
- Generacion de contenido sin restricciones en entornos controlados: util para pruebas de red teaming y generacion de datos adversarios, con las advertencias legales correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento medido es el del autor: carga en 37 s y 48,5 tokens/s de decodificacion en un Mac Studio de 512 GB con offload de Engram a SSD, sobre una respuesta de 795 tokens con el modo de pensamiento desactivado.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 290 GB de memoria cableada para el modelo con offload de Engram a SSD; sin offload, las tablas Engram suman 189 GiB adicionales.
- Almacenamiento: 511,9 GB de tamano de repositorio; se recomienda SSD rapido para el offload de Engram.
- GPU recomendadas: Apple Silicon con memoria unificada de 512 GB (Mac Studio); no esta pensado para GPUs NVIDIA.
- Cabe en consumer GPU: no; el checkpoint completo de 476,751 GiB excede cualquier GPU de consumo.
- Opciones de despliegue: oMLX 0.8.6rc2 o superior, con el ajuste `deepseek_v41_engram_ssd_offload` activado antes de la primera carga. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 48,5 tokens/s de decodificacion en Mac Studio de 512 GB con offload; carga en 37 s.

## Comparativa con modelos similares

| Modelo | Parametros logicos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ4e-ngram-mtp | 763.205 M | no disponible | MIT | safetensors (oMLX) | Hugging Face, 0 descargas |
| mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp | no disponible | no disponible | no disponible | safetensors (MLX) | Hugging Face; misma configuracion oQ pero sin edicion uncensored |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | no disponible | FP4/FP8 (release original) | Hugging Face; modelo base de esta cuantizacion |

## Limitaciones y advertencias

- La edicion uncensored elimina los rechazos: las salidas no estan filtradas y el usuario es responsable de su uso. Riesgo legal y reputacional en produccion.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimar la degradacion introducida por la cuantizacion MXFP4.
- La cuantizacion a 4,365 bits/peso de media (excluyendo Engram) puede degradar tareas de razonamiento y codigo respecto al release FP4/FP8 original; no hay datos que lo confirmen.
- Requiere oMLX 0.8.6rc2 o superior y activar `deepseek_v41_engram_ssd_offload` antes de la primera carga; sin ello, las tablas Engram consumen 189 GiB de memoria cableada.
- Exclusivo de Apple Silicon: no hay soporte documentado para CUDA, vLLM, llama.cpp ni Ollama.
- Contexto e idiomas no disponibles en la informacion proporcionada.
- Licencia MIT heredada del release upstream; conviene verificar las condiciones del modelo base de DeepSeek antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bspar/DeepSeek-V4.1-Flash-1214-Uncensored-oQ4e-ngram-mtp
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Version equivalente sin uncensoring: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-ngram-mtp
- oMLX (herramienta de cuantizacion y ejecucion): https://github.com/jundot/omlx
