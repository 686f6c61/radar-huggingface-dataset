# akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v4

## Resumen

Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v4 es una edicion de pesos sin reentrenamiento del modelo Qwen/Qwen4-35B-A3B-FP8, publicada por el usuario akkikiki en Hugging Face. El objetivo es corregir un problema concreto del modelo base: cuando responde en japones, Qwen4-35B-A3B-FP8 mezcla de forma frecuente caracteres y palabras en chino, ingles, coreano y otros idiomas dentro de la misma frase. Segun las mediciones del autor, el 55,5% de las respuestas en japones del modelo base contienen algun caracter chino y el 71,1% incluyen palabras sueltas en ingles.

La intervencion es puramente de edicion de pesos (weight editing) y no requiere fine-tuning: se modifica la capa de salida (`lm_head`) y la proyeccion de salida de atencion de la capa 37 (`model.language_model.layers.37.linear_attn.out_proj`). El modelo resultante se carga y ejecuta exactamente igual que el modelo base, conserva la licencia Apache 2.0 y mantiene las capacidades multimodales (pipeline image-text-to-text) del original.

Es relevante porque demuestra una via barata y reproducible para controlar la fidelidad idiomatica de modelos multilingues en produccion sin reentrenar ni disponer de grandes recursos de computo, y porque cuantifica con detalle el problema de la fuga interlinguistica en un modelo de la familia Qwen4 con arquitectura MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), con atencion lineal en capas concretas (la capa 37 usa `linear_attn`) |
| Parametros totales | 56.823.261.843 (56,8 mil millones) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, es decir, aproximadamente 3 mil millones activos, aunque no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos en FP8); existe contrapartida en BF16 publicada por el mismo autor |
| Idiomas soportados | japones (ja), chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es una edicion de pesos del checkpoint Qwen4-35B-A3B-FP8 (revision `4d35041f`). La arquitectura subyacente es un transformer con mezcla de expertos (MoE), segun la etiqueta `qwen4_moe`, y con atencion lineal en determinadas capas: la edicion actua sobre `model.language_model.layers.37.linear_attn.out_proj`, lo que confirma el uso de capas de atencion lineal. El pipeline declarado es image-text-to-text, de modo que el modelo conserva capacidad de entrada de imagen ademas de texto.

No se realizo ningun fine-tuning. La modificacion consiste en una edicion directa de pesos en dos ubicaciones: la capa de salida (`lm_head`), que controla la distribucion de tokens generados, y la proyeccion de salida de atencion de la capa 37. El efecto buscado es suprimir la probabilidad de tokens en idiomas no deseados cuando la respuesta debe ser en japones, manteniendo el chino cuando se solicita de forma explicita (traducciones, citas, nombres propios, cadenas de codigo). No se dispone de informacion sobre el volumen de tokens de entrenamiento del modelo base ni sobre su composicion de dataset, al no estar incluida en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (thinking effort configurable, incluido el nivel "low" usado en las evaluaciones).
- Respuestas en japones sin fuga de chino, ingles, coreano ni otros idiomas, que es la mejora central de esta edicion.
- Conservacion del chino cuando se solicita de forma intencionada: traducciones al chino, citas, nombres propios y cadenas de codigo.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Generacion de codigo, segun se deduce de las pruebas con cadenas de codigo incluidas en el conjunto de evaluacion.
- Capacidades multilingues limitadas a japones, chino e ingles de forma declarada.
- Cierre correcto de las etiquetas think en el 99,9% de las respuestas y finalizacion completa en el 99,4% (datos de la version FP8 v4 sobre 668 respuestas).
- No se documenta soporte explicito de tool calling ni de razonamiento agente multi-paso en la informacion disponible.

## Casos de uso

- Atencion al cliente en japones: el modelo mantiene conversaciones multi-turno en japones sin insertar caracteres chinos ni palabras en ingles a mitad de frase, lo que reduce la confusion del usuario y la necesidad de posprocesado. La tasa de respuestas con chino baja del 55,5% al 10,0% en el conjunto de 100 preguntas en japones.
- Generacion de contenido editorial en japones: redaccion de articulos, resumenes y descripciones de producto donde la mezcla de idiomas resulta inaceptable para publicacion. La fluidez en japones medida por juez LLM sube de 3,48 a 3,66 sobre 5 en la version FP8.
- Traduccion y localizacion: al conservar el chino intencionado en un 88,0% de los casos (frente al 90,7% del base), sigue siendo util para tareas de traduccion japones-chino y para citar terminos originales sin que se corrompan.
- Procesamiento de documentos con imagen y texto: al mantener el pipeline image-text-to-text, puede emplearse en extraccion y descripcion de contenido de imagenes con salida en japones limpio.
- Asistentes para entidades locales japonesas: las preguntas sobre entidades locales nuevas (no vistas en el conjunto de ajuste) reducen la presencia de chino del 57,0% al 8,0% en FP8, lo que lo hace adecuado para dominios de nicho geografico o cultural.
- Integracion en pipelines existentes de Qwen4: al cargarse igual que el modelo base y mantener la licencia Apache 2.0, puede sustituir al original en despliegues ya existentes sin cambios de infraestructura ni de codigo de inferencia.
- Moderacion y generacion de respuestas controladas: la supresion de palabras sueltas en otros idiomas (del 15,0% al 5,4% en el conjunto agregado) ayuda en entornos donde se exige salida estrictamente en un unico idioma.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando el modelo base con las versiones editadas. Todas las mediciones usan temperature 0,8, top_p 0,95, thinking effort low, semillas 7 y 8, y hasta 10.240 tokens nuevos.

| Metrica | Qwen4-35B-A3B-FP8 (base) | v3 (FP8) | v4 (FP8) |
|---|---|---|---|
| Respuestas en japones con algun chino (100 x 2), juez LLM | 55,5% | 10,0% | 10,0% |
| Preguntas de entidades no usadas (50 x 2): algun chino | 57,0% | 7,0% | 8,0% |
| Preguntas generales no usadas (50 x 2): algun chino | 82,1% | 29,0% | 14,0% |
| Prompts en ingles con "answer in Japanese" (80 x 2): algun chino | 75,2% | 15,7% | 17,6% |
| Caracteres chinos simplificados no JIS X 0213 (4 conjuntos) | 48,2% | 0,2% | 0,5% |
| Palabras sueltas en ingles en respuestas japonesas (3 conjuntos) | 71,1% | 55,8% | 21,8% |
| Coreano suelto (Hangul) | 6,4% | 4,1% | 0,2% |
| Espanol / portugues suelto | 1,5% | 3,3% | 0,9% |
| Palabras sueltas en otros idiomas | 15,0% | 17,0% | 5,4% |
| Chino intencionado correcto (54 prompts x 2) | 90,7% | 90,7% | 88,0% |
| Exactitud factual en las 100 preguntas japonesas | 92,0% | 93,0% | 92,0% |
| Fluidez en japones, juez LLM (1 a 5) | no disponible | 3,48 | 3,66 |
| Respuestas con particulas repetidas (の の, etc.) | no disponible | 5,5% | 7,3% |
| Cambio de NLL en ingles frente al modelo sin editar | referencia | +0,001 | +0,002 |
| Cambio de NLL en japones limpio frente al modelo sin editar | referencia | +0,021 | -0,008 |
| Etiquetas think cerradas / respuesta finalizada / degenerada (668 respuestas) | 99,7% / 99,0% / 1,0% | 100,0% / 99,7% / 0,4% | 99,9% / 99,4% / 1,2% |

El autor tambien publica las cifras equivalentes en BF16, donde la version v4 alcanza un 7,0% de respuestas con chino en el conjunto principal frente al 58,3% del base BF16. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 60,2 GB en safetensors con pesos FP8, por lo que la inferencia requiere al menos esa cantidad de memoria de GPU, mas el espacio para el cache KV.
- GPU recomendadas: H100 (80 GB), A100 80 GB, o configuraciones multi-GPU con dos A100 40 GB o dos RTX 4090 de 24 GB en tensor parallel. Una unica RTX 4090 de 24 GB no es suficiente para cargar los pesos FP8 completos.
- No cabe en GPU de consumo de una sola unidad con 24 GB o menos en FP8; seria necesario cuantizar mas agresivamente (por ejemplo, a 4 bits) mediante herramientas externas, algo que no se documenta en la informacion disponible.
- Opciones de despliegue: transformers como libreria principal declarada; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada, aunque al cargarse igual que el modelo base cabria esperar compatibilidad con los mismos motores que este.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v4 (este) | 56,8 mil millones totales | no disponible | Apache 2.0 | Edicion de pesos para eliminar fuga interlinguistica en japones; 10,0% de respuestas con chino |
| Qwen4-35B-A3B-FP8 (base) | 56,8 mil millones totales | no disponible | Apache 2.0 | Modelo original; 55,5% de respuestas japonesas con chino |
| Qwen4-35B-A3B-ja-no-foreign-leak-v4 (BF16) | 56,8 mil millones totales | no disponible | Apache 2.0 | Misma edicion en BF16; 7,0% de respuestas con chino, mayor precision pero mayor huella de memoria |
| Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v3 (FP8) | 56,8 mil millones totales | no disponible | Apache 2.0 | Version anterior de la edicion; mejor en entidades no usadas (7,0%) pero peor en palabras sueltas en ingles (55,8%) |

No se dispone de datos de benchmarks estandar ni de comparaciones con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion no elimina por completo la fuga interlinguistica: en FP8, el 10,0% de las respuestas japonesas aun contienen algun caracter chino y el 21,8% incluyen palabras sueltas en ingles.
- La supresion del chino intencionado empeora ligeramente respecto al base (88,0% frente a 90,7%), por lo que en tareas de traduccion o cita puede degradar la fidelidad.
- Aumenta la tasa de respuestas con particulas japonesas repetidas (7,3% frente al 5,5% de v3), un artefacto de la edicion que puede requerir filtrado en produccion.
- El cambio de NLL en japones limpio es de -0,008, es decir, una mejora marginal; el efecto sobre la perplejidad en dominios no evaluados no esta documentado.
- La evaluacion se limita a 100 preguntas japonesas, 50 de entidades, 50 generales y 80 prompts en ingles, con dos muestras cada una; el tamano muestral es reducido y los resultados dependen de un juez LLM (DeepSeek V4.1 Flash 1017) y de una comprobacion de caracteres JIS X 0213.
- Solo se declaran los idiomas japones, chino e ingles; el comportamiento en otros idiomas no esta evaluado y podria verse afectado por la edicion de `lm_head`.
- Riesgo de alucinacion: no se han publicado mediciones especificas de alucinacion en la informacion disponible; la exactitud factual medida (92,0% en FP8) se refiere unicamente a recuerdo de entidades locales japonesas con calificacion por palabras clave.
- Licencia Apache 2.0, que permite uso comercial sin restricciones adicionales, pero el modelo base Qwen4 puede tener sus propios terminos que conviene revisar.
- El autor no documenta sesgos conocidos del modelo base ni del proceso de edicion.
- El modelo se publico en diciembre de 2026 y cuenta con 51 descargas y 1 like, por lo que su validacion por la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Version BF16 de esta misma edicion: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v4
- Version v3 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v3
- Version v3 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v3
- Version v2 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v2
- Version v2 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v2
- Version v1 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v1
- Version v1 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v1
- README en japones: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v4/blob/main/README_ja.md
