# j4n4/Qwen4-35B-A3B-Uncensored-MLX-oQ4e-MTP

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-oQ4e-MTP es una cuantizacion en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva de Qwen/Qwen4-35B-A3B. El checkpoint lo publica el usuario j4n4 en Hugging Face y esta pensado para ejecucion en hardware Apple Silicon mediante la libreria MLX. Se trata de una variante "abliterated" (sin los rechazos habituales del alineamiento) del modelo base, con soporte multimodal image-text-to-text.

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros en el backbone de lenguaje, de los cuales unos 3.000 millones estan activos por token. El checkpoint completo declara 56.823 millones de parametros logicos porque incorpora una tabla de embeddings n-gram PLE de 20.480 millones de pesos, un encoder de vision de 447 millones y una cabeza de prediccion multi-token (MTP) de 859 millones. La cuantizacion oQ4e es de precision mixta: combina capas en 4, 6, 8 y 16 bits segun la sensibilidad medida de cada capa, con un promedio efectivo de 4,958 bits por peso.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion poco comun (oQ con imatrix, busqueda de clipping ponderada y refit LSQ) aplicada a un MoE multimodal; por otro, muestra el estado del ecosistema MLX para servir modelos de decenas de miles de millones de parametros en un Mac con 32-64 GB de memoria unificada. El modelo se publica con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con encoder de vision, tabla de embeddings n-gram PLE y cabeza MTP |
| Parametros totales | 56.823.261.843 (logicos, incluyendo tabla n-gram y vision) |
| Parametros activos | ~3.000 millones (backbone de lenguaje 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (precision mixta: affine 4-bit grupo 64, n-gram affine 4-bit grupo 32, affine 6-bit grupo 64, affine 8-bit grupo 64 y 128, BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx), con codigo Python de tokenizer y processor incluido |
| Bits por peso efectivos | 4,958 (checkpoint completo); 4,797 (backbone de lenguaje) |
| Tamano del repo | 35,2 GB |
| Requiere trust_remote_code | Si |

## Arquitectura y entrenamiento

El backbone de lenguaje es un MoE de 35.000 millones de parametros totales con unos 3.000 millones activos por token, lo que lo situa en la familia de modelos eficientes en inferencia. Sobre ese backbone se anaden tres componentes: una tabla de embeddings n-gram PLE de 20.480 millones de pesos logicos (12,80 GB en almacenamiento), un encoder de vision de 447 millones de parametros (0,89 GB) y una cabeza de prediccion multi-token (MTP) de 859 millones (0,51 GB). La MTP permite decodificacion especulativa nativa, acelerando la generacion al predecir varios tokens por paso.

La cuantizacion oQ4e se aplico con la herramienta oMLX v0.8.5 en modo streaming, midiendo la sensibilidad de cada capa sobre los pesos BF16 originales y asignando bits por grupo. Las capas se cuantizaron con una matriz de importancia (imatrix) generada con 1024 muestras de 512 tokens del dataset `oqe_code_multilingual`, mediante busqueda de clipping ponderada y refit por minimos cuadrados ponderados (LSQ). Los tensores no cuantizados, escalas y sesgos se conservan en BF16. La tabla n-gram se cuantiza bajo su propia politica de offload (minimo 4 bits, fuera del presupuesto de bits residente). No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo original ni sobre el proceso de alineamiento (RLHF/DPO) aplicado antes de la ablacion.

## Capacidades

- Generacion de texto y razonamiento multi-turno sobre el backbone MoE de 35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al encoder de vision de 447 millones de parametros.
- Prediccion multi-token (MTP) para decodificacion especulativa y mayor throughput.
- Capacidades de codigo y matematicas heredadas del modelo base Qwen4 (no se detallan en la informacion disponible).
- Modelo "abliterated": se han eliminado los rechazos del alineamiento, por lo que responde a peticiones que el modelo original rechazaria.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles en la model card; la imatrix se genero con un dataset llamado `oqe_code_multilingual`, lo que sugiere cobertura de codigo en varios idiomas, pero no se especifican idiomas concretos.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta disenado para MLX y oMLX, de modo que puede ejecutarse en un Mac con memoria unificada suficiente (32,80 GiB residentes o 20,88 GiB con SSD N-gram Offload), sin GPU dedicada.
- Investigacion sobre cuantizacion: sirve como referencia practica de la tecnica oQ4e con imatrix y refit LSQ, permitiendo comparar la calidad frente al modelo BF16 original en tareas de codigo y texto.
- Experimentacion con modelos sin censura: util para estudiar el efecto de la ablacion sobre el comportamiento del modelo en tareas de red teaming y evaluacion de seguridad.
- Prototipado multimodal: al conservar el encoder de vision, permite construir demos de image-text-to-text en local para pruebas de concepto.
- Generacion de codigo asistida: el dataset de calibracion `oqe_code_multilingual` sugiere un enfasis en codigo; puede usarse como asistente de programacion en entornos de desarrollo sobre Mac.
- Evaluacion de decodificacion especulativa: la cabeza MTP permite medir ganancias de throughput frente a decodificacion autoregresiva estandar en MLX.
- Despliegue con offload a SSD: el ajuste `qwen4_ple_ssd_offload` permite servir el modelo en equipos con menos RAM, mapeando solo las filas de la tabla n-gram que cada token necesita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 35,22 GB (32,80 GiB) con la tabla n-gram en memoria; 22,41 GB (20,88 GiB) con SSD N-gram Offload activado. El KV cache y los buffers de runtime se suman a estas cifras.
- Hardware objetivo: Apple Silicon con MLX (la model card menciona oMLX v0.8.5 y el ajuste de offload a SSD). No se documenta soporte para GPU NVIDIA.
- Cabe en consumer GPU: no hay informacion sobre versiones GGUF o CUDA; en el ecosistema Apple, requiere un Mac con memoria unificada de al menos 32 GB en modo offload y 48-64 GB para mantener la tabla n-gram residente con margen para KV cache.
- Opciones de despliegue: MLX y oMLX (con Trust Remote Code activado en los ajustes avanzados del modelo). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La cabeza MTP deberia mejorar el throughput frente a decodificacion estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| j4n4/Qwen4-35B-A3B-Uncensored-MLX-oQ4e-MTP | 56,8B logicos (35B backbone, 3B activos) | no disponible | oQ4e MLX (4,958 bpw) | Apache 2.0 | Hugging Face, 43 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B backbone (3B activos) | no disponible | BF16 original | Apache 2.0 | Hugging Face (modelo base) |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | BF16 original | Apache 2.0 | Hugging Face (modelo upstream) |

La comparativa se limita a la cadena de derivacion del propio checkpoint, ya que no se dispone de datos de rendimiento ni de contexto de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": se han eliminado los rechazos del alineamiento, por lo que puede generar contenido danino, ofensivo o ilegal. No es apto para produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion a 4-8 bits puede incrementarlo respecto al BF16 original, especialmente en capas con 4 bits.
- Requiere `trust_remote_code=True`: el tokenizer y el processor se ejecutan desde archivos Python incluidos en el repositorio (`tokenization_qwen4.py`, `processing_qwen4.py`, `encoding_qwen4.py`), lo que supone un riesgo de seguridad si no se audita el codigo.
- Limitaciones de contexto e idioma: no se documentan la longitud de contexto ni los idiomas soportados, lo que impide garantizar su comportamiento en produccion multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la naturaleza "uncensored" puede incumplir politicas de plataformas y legislacion sobre contenido.
- Dependencia de hardware Apple: el formato MLX no es portable a GPUs NVIDIA ni a entornos CUDA sin reconversion.
- El checkpoint incluye una tabla n-gram de 12,80 GB que, si se mantiene residente, eleva el consumo de memoria por encima de lo habitual para un modelo de 35B en 4 bits.
- Solo 43 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/j4n4/Qwen4-35B-A3B-Uncensored-MLX-oQ4e-MTP
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion oMLX: https://github.com/jundot/omlx
