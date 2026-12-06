# j4n4/Qwen4-35B-A3B-Uncensored-MLX-oQ5e-MTP

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-oQ5e-MTP es una cuantizacion mixta de precision en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva de Qwen/Qwen4-35B-A3B. Lo publica el usuario j4n4 y esta pensado para ejecutarse en Apple Silicon mediante la libreria MLX y la herramienta oMLX. El checkpoint conserva el backbone de lenguaje con arquitectura MoE (35B parametros totales, 3B activos), la tabla de embeddings n-gram PLE, el codificador de vision y la cabeza de prediccion multi-token (MTP).

El modelo resuelve el problema de desplegar un MoE multimodal de gran tamano en hardware de consumo Apple con un presupuesto de almacenamiento y memoria contenido: el checkpoint completo ocupa 41,86 GB (38,98 GiB) y puede reducirse a 26,50 GB (24,68 GiB) activando la descarga de la tabla n-gram a SSD. La cuantizacion oQ5e aplica precision mixta por capas con una media efectiva de 5,893 bits por peso en el checkpoint completo y 5,706 en el backbone de lenguaje.

Es relevante ahora porque combina tres elementos poco habituales en un mismo artefacto: cuantizacion MLX con busqueda de sensibilidad por capa, soporte de decodificacion especulativa mediante la cabeza MTP y una variante "uncensored/abliterated" que elimina los rechazos del modelo base. La licencia Apache 2.0 facilita su uso comercial, aunque la naturaleza del ajuste plantea consideraciones eticas y de seguridad que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision encoder y cabeza MTP; formato MLX |
| Parametros totales | 56.823.261.843 (56,823B logicos) |
| Parametros activos | 3B (backbone MoE de 35B totales) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ5e mixta: affine 5-bit grupo 64, n-gram affine 5-bit grupo 32, affine 8-bit grupo 64 y 128, affine 6-bit grupo 64, BF16; media efectiva 5,893 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con codigo Python de tokenizer y processor incluido |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) en el que el backbone de lenguaje concentra 35,038B parametros logicos con 3B activos por token. Ademas del backbone, el checkpoint incluye una tabla de embeddings n-gram PLE de 20,480B parametros (15,36 GB), un codificador de vision de 0,447B y una cabeza de prediccion multi-token (MTP) de 0,859B. Esta cabeza MTP habilita decodificacion especulativa, lo que permite generar varios tokens por paso de verificacion y mejorar el throughput en inferencia.

La cuantizacion se realizo con oMLX v0.8.5 mediante cuantizacion en streaming oQ con `preserve_mtp=True`. oQ5e asigna bits por capa midiendo la sensibilidad sobre los pesos BF16 originales y cuantiza cada grupo con una matriz de importancia (1024 muestras x 512 tokens, `oqe_code_multilingual`) mediante busqueda de clipping ponderada y refit por minimos cuadrados ponderados (LSQ). La tabla n-gram se cuantiza bajo su propia politica de descarga, con un minimo de 4 bits fuera del presupuesto residente. Los tensores no cuantizados, escalas y sesgos se almacenan en BF16. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento sobre el backbone MoE de 35B con 3B activos.
- Procesamiento multimodal imagen-texto: pipeline declarado `image-text-to-text` con codificador de vision de 0,447B.
- Decodificacion especulativa mediante la cabeza MTP, orientada a reducir latencia por token.
- Capacidades de codigo y matematicas heredadas del modelo base Qwen4, aunque no se documentan resultados concretos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la matriz de importancia se denomina `oqe_code_multilingual`, lo que sugiere cobertura de codigo en varios idiomas, pero no se detalla.
- Modo "uncensored/abliterated": el ajuste elimina los rechazos del modelo base, lo que amplia el rango de respuestas generadas.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta disenado para MLX y oMLX, de modo que se puede ejecutar en un Mac con memoria unificada suficiente (41,86 GB con la tabla n-gram en memoria o 26,50 GB con descarga a SSD) sin GPU dedicada.
- Prototipado de asistentes multimodales: el codificador de vision permite procesar imagenes junto a texto para tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre documentos escaneados.
- Generacion de codigo en local: la matriz de importancia `oqe_code_multilingual` y la herencia de Qwen4 apuntan a un uso en autocompletado y generacion de codigo, con la ventaja de no enviar datos a servicios externos.
- Investigacion sobre cuantizacion: el checkpoint documenta con detalle la distribucion de bits por capa y el bpw efectivo, lo que lo convierte en un caso de estudio para evaluar tecnicas oQ/oQe frente a cuantizaciones uniformes.
- Evaluacion de decodificacion especulativa: la cabeza MTP permite medir el impacto de la generacion multi-token en latencia y throughput dentro de MLX.
- Experimentacion con modelos sin censura: para investigadores que estudian el comportamiento de modelos abliterated en tareas de red teaming, evaluacion de sesgos o generacion de contenido creativo sin restricciones.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en hardware local y con licencia Apache 2.0, encaja en flujos donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 41,86 GB (38,98 GiB) con la tabla n-gram en memoria; 26,50 GB (24,68 GiB) con SSD N-gram Offload activado. El KV cache y los buffers de runtime se suman a estas cifras.
- Hardware objetivo: Apple Silicon con MLX; se requiere memoria unificada suficiente para el checkpoint mas el KV cache. No se documentan requisitos para GPU NVIDIA.
- Cabe en consumer GPU: no disponible; el formato MLX esta orientado a Apple Silicon, no a CUDA.
- Opciones de despliegue: oMLX (con Trust Remote Code activado y, opcionalmente, `qwen4_ple_ssd_offload`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la cabeza MTP esta pensada para mejorar el throughput mediante decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-oQ5e-MTP | 56,823B logicos (3B activos) | no disponible | Apache 2.0 | MLX safetensors, 5,893 bpw | Cuantizacion mixta con MTP y vision |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B backbone (3B activos) | no disponible | Apache 2.0 | BF16 | Modelo base sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | Apache 2.0 | safetensors | Modelo original con censura |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored/abliterated" elimina los rechazos del modelo base, lo que incrementa el riesgo de generar contenido danino, sesgado o inexacto; no es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad.
- Longitud de contexto e idiomas soportados no estan especificados, lo que impide garantizar su comportamiento en tareas de contexto largo o en idiomas distintos del ingles.
- Requiere `trust_remote_code=True`: el tokenizer y el processor ejecutan codigo Python incluido en el repositorio (`tokenization_qwen4.py`, `processing_qwen4.py`, `encoding_qwen4.py`), lo que supone un riesgo de seguridad si no se audita.
- Dependencia de MLX y oMLX: no es portable a ecosistemas CUDA sin reconversion.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por la variante sin censura recae en el desplegador.
- El modelo tiene muy poca traccion (16 descargas, 0 likes) y no cuenta con validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/j4n4/Qwen4-35B-A3B-Uncensored-MLX-oQ5e-MTP
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oMLX: https://github.com/jundot/omlx
