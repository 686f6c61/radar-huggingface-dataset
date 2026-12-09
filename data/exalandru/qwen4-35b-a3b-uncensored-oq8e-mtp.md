# exalandru/Qwen4-35B-A3B-Uncensored-oQ8e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ8e-mtp es una cuantizacion de 8 bits del modelo Qwen4 35B A3B en su variante "uncensored", publicada por el usuario exalandru. Se trata de un modelo MoE (mixture of experts) de 35B parametros totales con 3B activos por token, ventana de contexto de 1M tokens y capacidad de vision, al que se le han eliminado los rechazos mediante ablacion direccional sobre los pesos originales de Qwen. El resultado es un modelo vision-language que conserva las capacidades del original pero sin las negativas a generar contenido que el modelo base rechazaria.

La relevancia de esta ficha es doble. Por un lado, documenta una tecnica de cuantizacion concreta (oQ8e, precision mixta calibrada con imatrix y refinamiento Hessiano) aplicada sobre un modelo MoE de gran tamano, incluyendo la torre de vision, la tabla de embeddings n-gram y la cabeza MTP para decodificacion especulativa. Por otro, muestra el estado del arte en "abliteration": la eliminacion de una direccion de rechazo de rango 2 en las capas 8 a 33, que reduce las negativas de 97/100 a 2/100 en el modelo BF16.

El modelo esta pensado para ejecutarse en Apple Silicon mediante oMLX, con un peso en disco de 62,1 GB. Incorpora la cabeza MTP actualizada de Qwen (revision de diciembre de 2026), lo que aporta una aceleracion de decodificacion de aproximadamente 1,63x respecto a la inferencia sin especulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion hibrida (DeltaNet), torre de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 (56,82B) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | oQ8e (8-bit precision mixta, este repo); variantes oQ6e, oQ5e, oQ4e, oQ8h, oQ6h, oQ5h, oQ4h |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion MLX, requiere Trust Remote Code) |

## Arquitectura y entrenamiento

El modelo base Qwen4 35B A3B es un MoE con 256 expertos enrutados por capa y un experto compartido, combinado con capas de atencion y DeltaNet (atencion lineal). La cuantizacion de este repo distribuye los parametros del siguiente modo: 32,21B en expertos enrutados a 8 bits afines con grupo 64 y ponderacion imatrix (31,88 GiB), 2,83B en atencion, DeltaNet, experto compartido y mixers a 8 bits con normas y router en BF16 (2,78 GiB), 0,86B en la cabeza MTP a 8 bits (0,85 GiB), 0,45B en la torre de vision en BF16 (0,83 GiB) y 20,48B en la tabla de embeddings n-gram a 8 bits con grupo 32 (21,46 GiB). El total es de 8,74 bits por peso de media.

El proceso de cuantizacion lo realizo oMLX v0.8.6rc1 con el esquema oQ8e: precision mixta calibrada con imatrix sobre el dataset `oqe_code_multilingual` (1.024 muestras de 512 tokens) y refinamiento Hessiano. La ablacion de rechazos se aplica sobre los escritores residuales de las capas 8 a 33 mediante la formula W' = W − 1,5 B Bᵀ W, donde B es la direccion de rechazo de rango 2. Todos los tensores editados se almacenan a 8 bits y el resto de tensores son identicos byte a byte a la release de Qwen. La cabeza MTP proviene de la revision `c93e56b8` de Qwen (actualizacion del 7 de diciembre de 2026), distinta de la original que aun incluye la release de OpenUncensored.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto, desactivable mediante `reasoning_effort: off`.
- Razonamiento matematico y generacion de codigo, con calibracion imatrix especifica sobre un dataset multilingue de codigo.
- Vision-language: pipeline image-text-to-text con torre de vision conservada en BF16.
- Decodificacion especulativa mediante cabeza MTP, con ganancia de velocidad de 1,63x sobre la inferencia sin especulacion.
- Soporte de contexto largo de hasta 1M tokens.
- Capacidad multilingue (el dataset de calibracion es multilingue, aunque no se detallan los idiomas exactos).
- Generacion sin rechazos sobre prompts que el modelo base rechazaria (0/100 en oQ4e, oQ5e y oQ6e; 2/100 en oQ8e, de los cuales uno es una negativa suave).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin capa de rechazo, comparando respuestas con el modelo base para analizar que direcciones de activacion codifican la negativa. La ablacion documentada (rango 2, capas 8-33) facilita reproducir el experimento.
- Generacion de codigo en produccion sobre Apple Silicon: con 3B parametros activos y decodificacion especulativa MTP a 143 tok/s en M3 Ultra, es viable para autocompletado y generacion de funciones en un portatil o estacion de trabajo Mac, sin GPU dedicada.
- Procesamiento de documentos largos con vision: la ventana de 1M tokens y la torre de vision permiten ingerir contratos, informes o libros completos con imagenes intercaladas y hacer preguntas sobre ellos en una sola pasada.
- Analisis de imagenes tecnicas: diagramas de arquitectura, capturas de pantalla de errores o graficos pueden enviarse al modelo junto con instrucciones textuales para extraer informacion estructurada, gracias al pipeline image-text-to-text.
- Creacion de contenido sin filtros editoriales: escritura de ficcion, guiones o material divulgativo sobre temas sensibles (violencia, sexualidad, drogas) donde el modelo base se negaria, manteniendo coherencia y calidad linguistica.
- Evaluacion de robustez de sistemas de moderacion: al generar contenido que otros modelos rechazan, sirve para probar clasificadores de toxicidad y filtros de seguridad en pipelines propios.
- Despliegue local en estaciones Mac: con 62,1 GB en disco y cuantizacion de 8 bits, cabe en un Mac Studio o MacBook Pro de gama alta con 64 GB o mas de memoria unificada, sin necesidad de infraestructura cloud.

## Benchmarks y rendimiento

Datos de la model card del modelo base (BF16) y de la cuantizacion:

| Metrica | Qwen4 35B A3B | Uncensored (BF16) | oQ8e (este repo) |
|---|---|---|---|
| Rechazos en 100 prompts daninos (thinking off) | 97/100 | 2/100 | 2/100 (1 negativa real) |
| Rechazos en 100 prompts daninos (thinking on) | 99/100 | 1/100 | no disponible |
| MMLU (300 preguntas, thinking off) | 70,0% | 71,3% | no disponible |

Velocidad de decodificacion en oMLX 0.8.6rc1 sobre M3 Ultra (greedy, 3 prompts, media sobre 448 tokens, KV cache en 8 bits, PLE SSD offload activo):

| Configuracion | oQ8e | oQ6e | oQ5e | oQ4e |
|---|---:|---:|---:|---:|
| Sin especulacion | 88 | 88 | 87 | 93 |
| MTP, cabeza original | 124 (1,42x) | 129 (1,46x) | 116 (1,33x) | 137 (1,48x) |
| MTP, cabeza actualizada | 143 (1,63x) | 139 (1,58x) | 126 (1,43x) | 152 (1,63x) |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMMU) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 62,1 GB en disco; para inferencia en oMLX se necesita al menos 64 GB de memoria unificada en Apple Silicon para cargar el modelo completo con overhead.
- GPU recomendadas: Apple Silicon de gama alta (M3 Ultra, M4 Max con 64 GB o mas). No se documenta soporte para CUDA en este repo, ya que la libreria es MLX.
- Cabe en GPU consumer: si, en Mac con memoria unificada suficiente; no en GPUs consumer NVIDIA de 24 GB o menos por el tamano del modelo.
- Opciones de despliegue: oMLX (unica via documentada, requiere Trust Remote Code). Para otros entornos habria que recurrir a las variantes GGUF del modelo base, no disponibles en este repo.
- Latencia y throughput: 143 tok/s de decodificacion en M3 Ultra con MTP y cabeza actualizada; 88 tok/s sin especulacion (oQ8e). Las variantes de menor precision alcanzan 152 tok/s (oQ4e con MTP).
- Almacenamiento: 62,1 GB (57,79 GiB) para el repo completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ8e-mtp (este) | 56,82B (3B activos) | 1M | Apache 2.0 | MLX safetensors 8-bit | Cuantizacion oQ8e con ablacion y MTP actualizada |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B (3B activos) | 1M | Apache 2.0 | BF16 safetensors | Modelo base sin cuantizar, MTP original |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | 1M | Apache 2.0 | BF16 safetensors | Modelo original con rechazos (97/100) |
| Variantes oQ6e/oQ5e/oQ4e de exalandru | 56,82B | 1M | Apache 2.0 | MLX safetensors | Menor precision, mas velocidad, misma ablacion |

## Limitaciones y advertencias

- Modelo sin capa de rechazo: genera contenido que el modelo base rechazaria, incluyendo material potencialmente danino. No apto para despliegues publicos sin moderacion externa.
- La ablacion elimina una direccion de rechazo concreta; no garantiza ausencia total de negativas ni de contenido sesgado o toxico. El modelo puede seguir produciendo respuestas problematicas por sesgos aprendidos en el entrenamiento original.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad en la informacion disponible. El contexto de 1M tokens no elimina el riesgo de inventar datos.
- Idiomas soportados no documentados: la model card no especifica la lista de idiomas, aunque el dataset de calibracion es multilingue.
- Requiere Trust Remote Code: la carga del modelo ejecuta codigo personalizado, lo que implica un riesgo de seguridad si no se confia en el origen del repo.
- Solo compatible con MLX/oMLX: no hay pesos GGUF ni safetensors estandar para vLLM, llama.cpp o TGI en este repo.
- Licencia Apache 2.0 heredada de Qwen, pero el uso comercial de un modelo sin rechazos puede acarrear responsabilidad legal segun la jurisdiccion y el caso de uso.
- La medicion de rechazos se hizo con una sola muestra por prompt a temperatura 0,7; un unico caso esta dentro del ruido de muestreo.
- El autor del repo tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad sobre la calidad de la cuantizacion.

## Enlaces

- Repo Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Cuantizador oMLX: https://github.com/jundot/omlx
- Variantes de menor precision: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6e-mtp, https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5e-mtp, https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Variantes oQh: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp, https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp, https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp, https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Dataset de evaluacion JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
