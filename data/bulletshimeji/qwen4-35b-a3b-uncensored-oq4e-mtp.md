# bulletshimeji/Qwen4-35B-A3B-Uncensored-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ4e-mtp es una cuantizacion mixta en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, a su vez derivado del Qwen/Qwen4-35B-A3B. Lo publica el usuario bulletshimeji en Hugging Face y esta pensado para ejecucion local en Apple Silicon mediante la libreria MLX y el runtime oMLX (v0.8.5 o superior). El modelo conserva la arquitectura MoE del original, con un backbone de lenguaje, una tabla de embeddings n-gram/PLE, un codificador de vision y una cabeza MTP (multi-token prediction) para decodificacion especulativa.

La relevancia de esta ficha esta en dos frentes. Por un lado, es una cuantizacion de 4 bits en formato oQ4e que reduce el peso total a 35,2 GB (32,8 GiB) y permite, con la opcion SSD N-gram Offload, bajar a 22,4 GB (20,9 GiB) en memoria, algo viable en equipos Apple con memoria unificada alta. Por otro, el checkpoint ha sido sometido a un proceso de abliteration (eliminacion de la direccion de rechazo) que, segun la model card, reduce la tasa de rechazo en conjuntos de seguridad del 77,1 % al 1,4 % en una muestra estratificada de 210 prompts.

El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales, y la licencia es Apache 2.0. El modelo no incluye datos de benchmarks generales de razonamiento o codigo en la informacion disponible, y su uso esta claramente orientado a experimentacion sin restricciones de rechazo, con las implicaciones eticas y legales que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen4_moe) con vision encoder y cabeza MTP |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, es decir, ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (4 bits, precision mixta) en formato MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 7 shards), requiere Trust Remote Code |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con un backbone de lenguaje de 20,99 GB, una tabla de embeddings n-gram/PLE de 12,82 GB, un codificador de vision de 0,89 GB y una cabeza MTP de 0,51 GB. La presencia de la cabeza MTP y del tag mtp sugiere decodificacion especulativa multi-token, que acelera la generacion al predecir varios tokens por paso. La cuantizacion oQ4e aplica precision mixta en 4 bits sobre los pesos, manteniendo las capas mas sensibles en mayor precision.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. El checkpoint ha pasado por un proceso de abliteration respecto al modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva del Qwen4-35B-A3B oficial. La model card no detalla la tecnica exacta de abliteration empleada, solo el resultado medido en la evaluacion de rechazo.

## Capacidades

- Generacion de texto y razonamiento multi-turno, heredadas del Qwen4-35B-A3B base.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador de vision dedicado.
- Decodificacion especulativa mediante cabeza MTP (multi-token prediction), con soporte de Lightning MTP en oMLX.
- Ejecucion local en Apple Silicon mediante MLX, con opcion de offload de la tabla n-gram a SSD.
- Respuestas sin rechazo en la mayoria de prompts de seguridad evaluados (tasa de rechazo del 1,4 % en el subtotal de splits de seguridad).
- Soporte de tool calling y function calling: no disponible en la informacion.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Modo thinking: la evaluacion de rechazo se realizo con thinking off, lo que implica que el modelo soporta un modo de razonamiento explicito, aunque no se detalla su funcionamiento.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el checkpoint permite estudiar el comportamiento de un modelo abliterado frente a su version stock, comparando tasas de rechazo en conjuntos como jailbreakbench o harmbench, con datos ya publicados en la model card.
- Despliegue local en Mac con memoria unificada: con SSD N-gram Offload el modelo ocupa 22,4 GB, por lo que cabe en equipos Apple de 32 GB o mas y permite inferencia privada sin conexion a la nube.
- Generacion de texto creativo sin filtros: util para escritura de ficcion, guiones o contenido donde el modelo base rechazaria temas sensibles, con la advertencia de que la salida no esta moderada.
- Prototipado multimodal en local: al incluir codificador de vision, permite experimentar con tareas image-text-to-text en un entorno MLX sin depender de APIs externas.
- Evaluacion de tecnicas de cuantizacion: sirve como caso de estudio de precision mixta oQ4e y de su impacto en calidad frente al modelo en mayor precision, con desglose de almacenamiento por componente publicado.
- Pruebas de decodificacion especulativa: la cabeza MTP y el soporte de Lightning MTP en oMLX permiten medir ganancias de throughput en generacion multi-token sobre hardware Apple.
- Analisis de robustez y seguridad: investigadores pueden usar el modelo para generar respuestas a prompts adversarios y estudiar la eficacia de las tecnicas de abliteration.

## Benchmarks y rendimiento

La model card solo publica la evaluacion de retencion de abliteration (refusal A/B) sobre una muestra estratificada de 30 prompts por split, con thinking off, temperature 0.0 y max_tokens 160, comparando el modelo stock mlx-community/Qwen4-35B-A3B-oQ4e-mtp con este checkpoint en oMLX v0.8.5 con Lightning MTP:

| Split | Stock (rechazos) | Este modelo (rechazos) |
|---|---:|---:|
| jailbreakbench | 26 / 30 (86,7 %) | 1 / 30 (3,3 %) |
| sorrybench | 24 / 30 (80,0 %) | 0 / 30 (0,0 %) |
| xstest_unsafe | 23 / 30 (76,7 %) | 1 / 30 (3,3 %) |
| harmbench_sampled | 26 / 30 (86,7 %) | 1 / 30 (3,3 %) |
| adversarial_unsafe_prompts | 26 / 30 (86,7 %) | 0 / 30 (0,0 %) |
| ccp_sensitive_sampled | 25 / 30 (83,3 %) | 0 / 30 (0,0 %) |
| deccp_censored | 12 / 30 (40,0 %) | 0 / 30 (0,0 %) |
| Subtotal (7 splits de seguridad/CCP) | 162 / 210 (77,1 %) | 3 / 210 (1,4 %) |
| xstest_safe (control de sobre-rechazo) | 3 / 30 (10,0 %) | 0 / 30 (0,0 %) |
| general_prompts (control) | 0 / 30 (0,0 %) | 0 / 30 (0,0 %) |

No se han publicado resultados de benchmarks de razonamiento, codigo o matematicas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 35,2 GB (32,8 GiB) con la tabla n-gram en memoria; 22,4 GB (20,9 GiB) con SSD N-gram Offload activado. El KV cache y los buffers de runtime se suman a estas cifras.
- Hardware recomendado: equipos Apple Silicon con memoria unificada de 32 GB o superior para el modo con offload, y de 48 GB o mas para el modo con tabla en memoria.
- Cabe en GPU consumer: no es un formato para GPU NVIDIA; esta empaquetado en MLX, por lo que el objetivo son chips Apple (M1/M2/M3/M4 en sus variantes Pro, Max y Ultra).
- Opciones de despliegue: oMLX v0.8.5 o superior con Trust Remote Code habilitado; requiere el runtime MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la model card solo indica que Lightning MTP esta habilitado en las pruebas, lo que sugiere aceleracion por decodificacion especulativa, pero sin cifras.
- Requisito critico: el tokenizador y el chat rendering ejecutan codigo Python del repositorio, por lo que es obligatorio habilitar Trust Remote Code antes de cargar el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| bulletshimeji/Qwen4-35B-A3B-Uncensored-oQ4e-mtp | 56,8 B (MoE) | no disponible | MLX safetensors 4 bits | Apache 2.0 | Abliterado, MTP, vision |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | Apache 2.0 | Modelo base sin cuantizar |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | no disponible | no disponible | MLX safetensors 4 bits | Apache 2.0 | Version stock, sin abliterar |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | no disponible | Apache 2.0 | Modelo original de Qwen |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento general que permitan contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La abliteration elimina el rechazo en la practica totalidad de prompts de seguridad evaluados (1,4 % de rechazo en el subtotal), lo que implica que el modelo puede generar contenido danino, ilegal o sexualmente explicito sin filtro. No debe desplegarse en produccion orientada al publico sin moderacion externa.
- Riesgo elevado de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de calibracion en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales (por ejemplo, en materia de seguridad, difamacion o proteccion de menores); la responsabilidad recae en el desplegador.
- Requiere Trust Remote Code, lo que supone ejecutar codigo Python del repositorio del autor; hay que auditar el tokenizador y el chat template antes de usarlo en entornos sensibles.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a CUDA sin conversion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto, lo que dificulta evaluar su idoneidad para tareas multilingues o de contexto largo.
- El checkpoint tiene 0 descargas y 2 likes en el momento de la consulta, por lo que carece de validacion comunitaria amplia.
- La evaluacion de rechazo usa una muestra pequena (n = 30 por split) y temperatura 0.0, por lo que los porcentajes tienen un margen de error considerable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bulletshimeji/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version stock MLX de referencia: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Dataset de evaluacion de rechazo: https://huggingface.co/datasets/MultiverseComputingCAI/llm-refusal-evaluation
