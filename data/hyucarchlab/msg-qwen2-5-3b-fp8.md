# HYUCarchLab/MSG-Qwen2.5-3B-FP8

## Resumen

MSG-Qwen2.5-3B-FP8 es un checkpoint derivado de Qwen/Qwen2.5-3B-Instruct, publicado por HYUCarchLab, que combina dos transformaciones sobre el modelo original: un ajuste fino orientado a una tarea concreta de recuperacion de informacion (descrita por el autor como "prefetcher" entrenado con search-action distillation, SAD) y una conversion posterior a precision FP8 con esquema W8A8. El checkpoint acompania a los experimentos de RAG del proyecto MSG, por lo que no es un modelo de proposito general sino una pieza de un pipeline de recuperacion aumentada.

El modelo base, Qwen2.5-3B-Instruct, es un transformer denso de aproximadamente 3.400 millones de parametros (3.397.103.616 segun los pesos en safetensors) desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 32.768 tokens y soporte de hasta 8.192 tokens de generacion. La version aqui publicada mantiene esa arquitectura y esos parametros, pero cambia el formato numerico de los pesos a FP8 para reducir el espacio ocupado y acelerar la inferencia en hardware compatible.

Su relevancia es acotada: se trata de un artefacto de investigacion con 25 descargas y sin resultados de benchmarks publicados, cuya utilidad principal es servir como referencia reproducible para quien quiera examinar el efecto de la destilacion de acciones de busqueda y la cuantizacion FP8 sobre un modelo pequeno de instrucciones. No debe confundirse con un modelo afinado para conversacion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (familia Qwen2), derivado de Qwen2.5-3B-Instruct |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en esta ficha; el modelo base Qwen2.5-3B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | FP8 W8A8 (pesos y activaciones en 8 bits); el autor no documenta otras variantes |
| Idiomas soportados | no disponible (no declarados en la model card); el modelo base es multilingue |
| Licencia | qwen-research (etiquetada como "other" en Hugging Face con license_name qwen-research) |
| Formato de pesos | safetensors, con compresion via compressed-tensors |
| Tamano del repositorio | 4,0 GB |
| Libreria | transformers (compatible con text-generation-inference y endpoints_compatible) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only denso con atencion por causalidad, normalizacion RMSNorm, activacion SwiGLU y sesgos de atencion tipo QKV bias, ademas de embeddings ligados entre entrada y salida. Sobre esa base, el autor aplica un proceso de ajuste descrito como "search-action distillation" (SAD) para convertir el modelo en un "prefetcher", es decir, un componente que aprende a decidir acciones de busqueda dentro de un pipeline de recuperacion. La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO adicionales sobre el ajuste supervisado original de Qwen.

La segunda transformacion es la cuantizacion a FP8 con esquema W8A8, realizada con la libreria compressed-tensors. Esto reduce el peso de los parametros a la mitad respecto a BF16/FP16, lo que explica que un modelo de 3.400 millones de parametros ocupe 4,0 GB en el repositorio. La model card no especifica la granularidad de la escala (por tensor, por canal o por bloque), el calibrado utilizado ni el impacto en calidad medido, por lo que no es posible cuantificar la perdida de precision introducida.

## Capacidades

- Generacion de texto conversacional heredada de Qwen2.5-3B-Instruct, incluyendo respuestas multi-turno e instrucciones en formato chat.
- Razonamiento basico y matematicas de nivel medio, limitado por el tamano de 3.400 millones de parametros.
- Generacion de codigo en lenguajes habituales, con calidad propia de un modelo pequeno de instrucciones.
- Seleccion de acciones de busqueda como "prefetcher" dentro de un pipeline RAG, que es la funcion especifica para la que fue ajustado.
- Soporte de tool calling y function calling heredado del modelo base, aunque no verificado en este checkpoint.
- Capacidades multilingues del modelo original (chino e ingles principalmente), sin confirmacion de que se conserven tras el ajuste y la cuantizacion.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think en este checkpoint.

## Casos de uso

- Recuperacion aumentada con prefetch: el modelo puede actuar como planificador que decide que consultas lanzar contra un indice antes de generar la respuesta final, que es exactamente la tarea para la que fue entrenado con SAD. Encaja en pipelines donde la latencia de busqueda domina y conviene anticipar consultas.
- Reproduccion de experimentos academicos: util para investigadores que quieran replicar o auditar los resultados de MSG RAG sin reentrenar el prefetcher, dado que el checkpoint esta publicado de forma abierta.
- Despliegue en hardware modesto: con 4,0 GB de pesos en FP8, cabe en GPUs de consumo con 8-12 GB de VRAM, lo que permite montar un servicio de pruebas de RAG en una sola tarjeta.
- Enrutamiento de consultas en sistemas de busqueda: dado un turno de usuario, el modelo puede clasificar la intencion y emitir la accion de recuperacion adecuada, reduciendo el numero de llamadas innecesarias al retriever.
- Prototipado de asistentes documentales: con 32.768 tokens de contexto en el modelo base, admite pegar varios fragmentos recuperados y sintetizar una respuesta citando las fuentes, siempre que se valide la calidad tras la cuantizacion.
- Evaluacion comparativa de cuantizacion FP8: sirve como caso de estudio para medir la degradacion de un modelo de 3B al pasar a W8A8 en tareas de decision estructurada, no solo en generacion libre.
- Base para ajuste fino posterior: al estar en transformers y safetensors, se puede cargar con PEFT o TRL para tareas de recuperacion especificas, aunque la cuantizacion FP8 limita algunas rutas de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K, recuperacion ni comparaciones con el modelo base sin cuantizar, por lo que no es posible afirmar cuanto rendimiento se conserva tras la destilacion y la conversion a FP8.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 4-5 GB solo para pesos en FP8; con cache KV para contexto largo, entre 6 y 10 GB segun la longitud de secuencia.
- GPU recomendadas: NVIDIA H100, A100 o L40S para produccion con FP8 nativo; en consumer, RTX 4090, RTX 4080 y RTX 3090 funcionan con margen.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti 8 GB, RTX 4060 Ti 16 GB, RTX 4070). En GPUs sin soporte FP8 nativo, la inferencia puede requerir de-cuantizacion a BF16, lo que eleva el requisito a unos 7-8 GB.
- Opciones de despliegue: transformers con compressed-tensors, text-generation-inference (el autor declara compatibilidad con endpoints), y vLLM si soporta el esquema W8A8 concreto. llama.cpp y Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles. No hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MSG-Qwen2.5-3B-FP8 | 3.397 M | no documentado (base: 32.768) | safetensors FP8 W8A8 | qwen-research | Hugging Face, 25 descargas |
| Qwen2.5-3B-Instruct | 3.090 M aprox. | 32.768 tokens | safetensors BF16 | qwen-research | Hugging Face, ampliamente usado |
| Qwen2.5-7B-Instruct | 7.620 M aprox. | 32.768 tokens | safetensors BF16 | qwen-research | Hugging Face |
| Llama-3.2-3B-Instruct | 3.210 M | 131.072 tokens | safetensors BF16 | Llama 3.2 Community License | Hugging Face, Meta |

La comparacion directa mas justa es con Qwen2.5-3B-Instruct, del que este checkpoint es una modificacion: misma arquitectura y mismo numero de parametros, pero con ajuste SAD y cuantizacion FP8. Frente a Llama-3.2-3B-Instruct, el modelo de Meta ofrece una ventana de contexto cuatro veces mayor, aunque con una licencia con restricciones de uso comercial por encima de ciertos umbrales. No hay datos de rendimiento para situar MSG-Qwen2.5-3B-FP8 frente a ninguno de ellos.

## Limitaciones y advertencias

- Ausencia total de evaluacion publicada: no hay benchmarks que respalden la calidad del ajuste SAD ni que cuantifiquen la perdida por FP8.
- Licencia qwen-research: restringe el uso a fines de investigacion y exige revisar los terminos upstream de Qwen antes de cualquier despliegue comercial.
- Proposito muy especifico: es un prefetcher para RAG, no un asistente general; usarlo como chatbot produce resultados inferiores al modelo base.
- Riesgo de alucinacion heredado del modelo base, agravado por la cuantizacion y por el ajuste sobre una tarea estrecha.
- Idiomas no declarados: no se confirma que el ajuste y la cuantizacion preserven el multilinguesmo de Qwen2.5-3B-Instruct.
- Trazabilidad limitada: la model card no documenta dataset, hiperparametros, calibrado de cuantizacion ni semillas, lo que dificulta la reproducibilidad.
- Adopcion practicamente nula (25 descargas, 0 likes) y actualizacion unica: no hay senales de mantenimiento ni de soporte por parte del autor.
- Compatibilidad de tooling incierta: el soporte de FP8 W8A8 varia entre versiones de vLLM y TGI, por lo que conviene validar la carga antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HYUCarchLab/MSG-Qwen2.5-3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del repositorio: https://huggingface.co/HYUCarchLab/MSG-Qwen2.5-3B-FP8/blob/main/LICENSE
- Libreria compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
