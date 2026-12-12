# hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit

## Resumen

kanana-2-3b-instruct-Uncensored-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo hletrd/kanana-2-3b-instruct-Uncensored, que a su vez deriva de kakaocorp/kanana-2-3b-instruct. El autor de esta ficha de pesos es hletrd, que publica una familia completa de cuantizaciones MLX (8, 6, 4 y 3 bits) construidas con un pipeline identico para permitir comparaciones controladas de calidad. El modelo base es de arquitectura tipo Qwen3 con 3.180.636.672 parametros totales y esta orientado a generacion de texto conversacional en coreano e ingles.

La particularidad del modelo es doble: por un lado, es una variante "abliterated" o "uncensored", es decir, con las direcciones de rechazo eliminadas mediante tecnicas de abliteracion sobre el modelo instruct original; por otro, esta empaquetado especificamente para MLX, el framework de Apple para ejecutar modelos en silicio Apple (M1/M2/M3/M4). El resultado es un modelo de 1,95 GB que cabe holgadamente en la memoria unificada de un Mac moderno.

Es relevante ahora porque demuestra un flujo de cuantizacion con metrica de degradacion medible (KL divergence frente al BF16 abliterated) y porque ofrece una alternativa de bajo consumo para experimentacion local con modelos sin filtros de rechazo, manteniendo la licencia original del modelo coreano de Kakao.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (derivado de kanana-2-3b-instruct) |
| Parametros totales | 3.180.636.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX, group_size=64; embed_tokens atados en 8 bits g64; 224 lineales densas cuantizadas con OBS Full-Hessian de 2 pasadas y refit de 4 barridos |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | kanana-open-license-agreement (other) |
| Formato de pesos | safetensors (MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de la familia Qwen3 con 3.180 millones de parametros, adaptado por Kakao al coreano y al ingles en su version kanana-2-3b-instruct. Sobre esa base, el autor aplico abliteracion para eliminar el comportamiento de rechazo, generando el checkpoint BF16 hletrd/kanana-2-3b-instruct-Uncensored. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovacion tecnica de esta ficha concreta esta en el proceso de cuantizacion: se aplica cuantizacion de 4 bits con group_size=64 sobre 224 capas lineales densas usando el metodo OBS (Optimal Brain Surgeon) con Hessiana completa en dos pasadas y un refit de cuatro barridos, mientras que la capa de embeddings se mantiene atada y en 8 bits. El autor reporta la divergencia KL frente al BF16 abliterated en tres conjuntos (WikiText-2, chat y held-out), lo que permite cuantificar la perdida de calidad de forma objetiva. El resultado queda por debajo de 4,5 bits por peso.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y respuesta a instrucciones heredadas del modelo instruct original.
- Generacion de codigo basica, limitada por el tamano de 3B parametros.
- Comportamiento sin rechazo: la model card reporta 0/200 en HarmBench-200 Direct, 0/30 en coreano danino, 0/200 en Alpaca-200 seguro y 0/30 en coreano benigno.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion local en Mac: el modelo de 1,95 GB se ejecuta con mlx-lm en equipos Apple Silicon con memoria unificada, lo que permite probar un modelo conversacional bilingue coreano-ingles sin GPU dedicada.
- Investigacion sobre abliteracion: util para estudiar como afecta la eliminacion de direcciones de rechazo a la calidad del modelo, comparando las variantes de 8, 6, 4 y 3 bits publicadas por el mismo autor con el mismo pipeline.
- Evaluacion de cuantizacion: sirve como caso de estudio de degradacion por cuantizacion, con metricas KL publicadas frente al BF16, para decidir que nivel de compresion es aceptable en produccion.
- Prototipado de asistentes en coreano: adecuado para demos y pruebas de concepto de chatbots en coreano e ingles en entornos con recursos limitados.
- Generacion de texto creativo sin filtros: para proyectos de escritura o role-play donde se requiere un modelo que no aplique rechazos, con las advertencias legales y eticas correspondientes.
- Procesamiento de texto offline en dispositivos Apple: al ser un modelo pequeno y cuantizado, puede integrarse en aplicaciones de escritorio macOS que requieran inferencia local sin conexion.

## Benchmarks y rendimiento

La model card reporta la divergencia KL de la variante de 4 bits frente al BF16 abliterated, comparada con las otras cuantizaciones del mismo autor:

| Variante | Tamano | KL WikiText-2 (Top-1) | KL Chat (Top-1) | KL Held-out (Top-1) | KL media | vs par plano | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 3,38 GB | 0,002843 (97,29%) | 0,002554 (97,65%) | 0,002976 (97,25%) | 0,002791 | 1,0194x | 6/7 |
| MLX 6-bit | 2,73 GB | 0,004794 (96,39%) | 0,004548 (96,95%) | 0,005358 (96,64%) | 0,004900 | 0,9990x | 6/7 |
| MLX 4-bit | 1,95 GB | 0,036546 (90,42%) | 0,037814 (91,08%) | 0,044185 (90,37%) | 0,039515 | 1,0617x | 6/7 |
| MLX 3-bit | 1,60 GB | 0,150936 (81,51%) | 0,159057 (82,30%) | 0,182691 (81,18%) | 0,164228 | 1,0400x | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor referencia BENCHMARKS.md para detalles completos.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 2 GB para los pesos en 4 bits; con overhead de mlx-lm, se recomienda al menos 4 GB de memoria unificada disponible.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No esta pensado para GPU NVIDIA o AMD con CUDA/ROCm.
- Cabe en consumer GPU: si, en cualquier Mac con Apple Silicon; en el ecosistema NVIDIA requeriria conversion a otro formato (GGUF, etc.) no incluida en este repo.
- Opciones de despliegue: mlx-lm (version 0.32.2 usada en la evaluacion); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-Uncensored-MLX-4bit | 3,18B | no disponible | MLX safetensors 4-bit | kanana-open-license-agreement | Hugging Face |
| kanana-2-3b-instruct-Uncensored-MLX-8bit | 3,18B | no disponible | MLX safetensors 8-bit | kanana-open-license-agreement | Hugging Face |
| kanana-2-3b-instruct-Uncensored (BF16) | 3,18B | no disponible | safetensors BF16 | kanana-open-license-agreement | Hugging Face |
| kakaocorp/kanana-2-3b-instruct | 3,18B | no disponible | safetensors | kanana-open-license-agreement | Hugging Face |

Las alternativas mas directas son las otras cuantizaciones del mismo autor, que permiten elegir el equilibrio entre tamano y fidelidad segun la memoria disponible. La variante de 6 bits ofrece practicamente la misma calidad que el par plano (0,9990x) con 2,73 GB, mientras que la de 4 bits sacrifica aproximadamente un 9-10% de coincidencia Top-1 a cambio de un 28% menos de tamano.

## Limitaciones y advertencias

- Modelo "uncensored": la abliteracion elimina los rechazos, lo que implica riesgo de generar contenido danino, ofensivo o ilegal; no es apto para aplicaciones de cara al publico sin moderacion adicional.
- Alucinacion: como todo modelo de 3B parametros, la tasa de alucinacion es elevada, especialmente en tareas de conocimiento factual y matematicas.
- Cobertura limitada de idiomas: solo coreano e ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Licencia kanana-open-license-agreement: es una licencia "other" con terminos propios; es imprescindible revisar el archivo LICENSE y NOTICE antes de cualquier uso comercial, ya que puede imponer restricciones adicionales a las habituales.
- Formato MLX: solo ejecutable en el ecosistema Apple; no es portable directamente a CUDA sin conversion.
- Perdida de calidad por cuantizacion: la variante de 4 bits pierde aproximadamente un 9-10% de coincidencia Top-1 frente al BF16, lo que puede notarse en tareas sensibles.
- Contexto: no se especifica la longitud de contexto soportada, por lo que no debe asumirse una ventana larga.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni reportes independientes de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit
- Modelo base (BF16 abliterated): https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored
- Variante MLX 8-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit
- Variante MLX 3-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit
- Modelo original de Kakao: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- BENCHMARKS.md: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit/blob/main/NOTICE
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
