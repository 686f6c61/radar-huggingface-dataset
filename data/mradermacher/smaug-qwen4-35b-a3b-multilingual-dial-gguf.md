# mradermacher/Smaug-Qwen4-35B-A3B-Multilingual-Dial-GGUF

## Resumen

Smaug-Qwen4-35B-A3B-Multilingual-Dial-GGUF es la coleccion de cuantizaciones estaticas en formato GGUF, producida por mradermacher, del modelo abacusai/Smaug-Qwen4-35B-A3B-Multilingual-Dial, un modelo de lenguaje de tipo Mixture of Experts (MoE) con capacidad de vision, orientado a corregir la confusion de idiomas en escenarios multilingues. El modelo base declara soporte explicito para ingles, aleman, japones, polaco y ruso, y se distribuye bajo licencia Apache 2.0.

La relevancia de esta publicacion radica en dos factores. Primero, ofrece una bateria amplia de cuantizaciones (desde Q2_K hasta Q8_0, ademas de IQ4_XS y los ficheros mmproj para la parte multimodal) que permiten desplegar un modelo MoE de mas de 56.000 millones de parametros totales en hardware de consumo, reduciendo el peso de 25,7 GB a 60,4 GB segun la precision elegida. Segundo, el repo acumula 2.140 descargas en apenas unos dias desde su creacion el 23 de diciembre de 2026, lo que indica interes activo de la comunidad por variantes GGUF de modelos MoE multilingues.

El ID se corresponde con 56.376.690.560 parametros totales segun los metadatos del Hub, y el autor etiqueta el modelo con los descriptores "language-confusion" y "multilingual-fix", lo que sugiere que el ajuste del modelo base esta orientado a evitar mezclas de idioma en la generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun los tags "qwen4" y "moe"; detalle de capas y atencion no disponible |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub); la denominacion del modelo indica 35B-A3B |
| Parametros activos | 3B (segun la convencion de nombre "A3B"); no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; ficheros multimodales mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | ingles (en), aleman (de), japones (ja), polaco (pl), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |
| Tarea / pipeline | Conversacional; pipeline del Hub no disponible |
| Tamanio del repositorio | 413,0 GB |

## Arquitectura y entrenamiento

El modelo base es una arquitectura Mixture of Experts etiquetada como "qwen4", con vision integrada (en el repo GGUF se aprecia mediante los ficheros mmproj, que se acompanan al fichero de pesos principal) y con un esquema de parametros activos de aproximadamente 3B frente a los 56,4B totales del checkpoint. Esto implica que en cada paso de inferencia solo se computa una fraccion de los parametros, lo que reduce el coste computacional frente a un modelo denso equivalente, aunque el requisito de memoria para cargar los pesos completos sigue siendo elevado.

La model card de este repositorio no documenta datos de entrenamiento: no se indica numero de tokens, composicion del corpus ni la existencia de fases de RLHF o DPO. Si se explicita que el modelo base es un ajuste orientado a corregir la confusion linguistica ("multilingual-fix"), es decir, a evitar que el modelo responda en un idioma distinto al del usuario cuando se manejan varias lenguas. La cuantizacion la realiza mradermacher mediante conversiones estaticas generadas a partir del modelo en formato Hugging Face; existen tambien variantes con imatrix (mapa de importancia de pesos) en un repositorio separado, que suelen ofrecer mejor calidad por bit en los niveles bajos.

## Capacidades

- Generacion de texto conversacional en multiples turnos, con los idiomas declarados en la model card: ingles, aleman, japones, polaco y ruso.
- Capacidad multimodal (vision) a traves de los ficheros mmproj, que actuan como suplemento del modelo principal en llama.cpp y derivados.
- Correccion de confusion de idiomas: el modelo base esta etiquetado como "multilingual-fix" y "language-confusion", indicando un ajuste especifico para mantener la coherencia linguistica.
- Ejecucion de inferencia eficiente gracias al esquema MoE con alrededor de 3B de parametros activos.
- Soporte de tool calling y function calling: no declarado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no declarado en la informacion disponible.
- Modo de razonamiento ("thinking mode"): no declarado en la informacion disponible.
- Soporte de audio: no declarado en la informacion disponible.

## Casos de uso

- Atencion al cliente multilingue: la combinacion de ajuste frente a la confusion de idiomas y soporte declarado para ingles, aleman, japones, polaco y ruso lo hace adecuado para atender consultas de usuarios en cinco idiomas sin que el modelo cambie de lengua a mitad de la conversacion, un fallo frecuente en modelos multilingues.
- Despliegue en hardware de consumo con llama.cpp: la existencia de cuantizaciones Q4_K_M (36,7 GB) e incluso Q2_K (25,7 GB) permite ejecutar el modelo en equipos con GPU de 48 GB o, con las cuantizaciones menores y reparto CPU/GPU, en estaciones de trabajo domesticas con 32 GB de VRAM, algo inviable en el checkpoint original en alta precision.
- Procesamiento de documentos con imagenes: mediante los ficheros mmproj es posible pasar capturas, diagramas o paginas escaneadas junto con texto para extraer informacion o resumir su contenido, siempre que la aplicacion cliente soporte modelos multimodales en GGUF.
- Traduccion y localizacion asistida entre los cinco idiomas soportados: util en equipos que producen documentacion para mercados germanoparlantes, polacos, rusos o japoneses, con un unico modelo en lugar de varios modelos por idioma.
- Asistentes internos con requisitos de privacidad: la licencia Apache 2.0 y el formato GGUF permiten ejecutar el modelo completamente en local, sin enviar datos a servicios externos, algo habitual en entornos de desarrollo o soporte tecnico con datos sensibles.
- Prototipado de agentes conversacionales con vision: como paso previo a un despliegue en servidor con vLLM o TGI, las cuantizaciones GGUF permiten validar prompts, flujos y calidad de respuesta en una estacion de trabajo antes de invertir en GPU de datacenter.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye desde Q2_K hasta Q8_0, lo que permite medir en la practica el degradado de calidad y la ganancia de velocidad por nivel de cuantizacion en tareas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun la cuantizacion (pesos, sin contar la cache KV, que depende del contexto y no ha sido publicada): Q2_K, 25,7 GB; Q3_K_S, 27,9 GB; Q3_K_M, 29,6 GB; Q3_K_L, 31,0 GB; IQ4_XS, 31,8 GB; Q4_K_S, 35,3 GB; Q4_K_M, 36,7 GB; Q5_K_S, 40,8 GB; Q5_K_M, 41,6 GB; Q6_K, 51,8 GB; Q8_0, 60,4 GB. A esto hay que sumar 0,7 GB (mmproj-Q8_0) o 1,0 GB (mmproj-f16) si se usa la parte multimodal.
- GPU recomendadas: para Q4_K_M y siguientes, GPUs de 48 GB en adelante (A6000, A40, L40S, RTX 6000 Ada) o configuraciones multi-GPU. Para Q8_0, H100 (80 GB) o A100 80 GB caben con margen para contexto.
- GPU de consumo: una RTX 4090 o RTX 5090 (24 GB) no puede cargar los pesos completos de ninguna cuantizacion, ya que la mas pequena ocupa 25,7 GB; es necesario repartir capas entre GPU y CPU (offload parcial) con llama.cpp, aceptando menor velocidad. Alternativamente, dos GPUs de 24 GB en paralelo cubren Q4_K_M con margen justo.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio y similares) para GGUF; el modelo base en formato Hugging Face puede servirse con vLLM o TGI, pero no consta documentacion especifica en este repositorio.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Multilingual-Dial-GGUF (este) | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Multimodal via mmproj; ajuste multilingue |
| abacusai/Smaug-Qwen4-35B-A3B-Multilingual-Dial | misma arquitectura que el modelo GGUF | no disponible | Apache 2.0 | Hugging Face (original) | Requiere GPU de datacenter o cuantizacion propia |
| mradermacher/Smaug-Qwen4-35B-A3B-Multilingual-Dial-i1-GGUF | misma arquitectura | no disponible | Apache 2.0 | GGUF con imatrix | Mejor calidad por bit en niveles bajos, segun el autor |
| Otros modelos MoE de tamano similar (p. ej. familias Qwen MoE) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | No se dispone de datos de comparacion en la informacion buscada |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; los modelos multilingues suelen presentar mayor calidad en ingles que en idiomas con menos presencia en el corpus de entrenamiento.
- Riesgo de alucinacion: intrínseco a todos los modelos de lenguaje; no hay evaluacion publicada en este repositorio que permita acotarlo.
- Limitaciones de idioma: la model card solo declara ingles, aleman, japones, polaco y ruso; no se garantiza calidad en castellano ni en otros idiomas.
- El uso de cuantizaciones bajas (Q2_K, Q3_K_S) degrada de forma perceptible la calidad, especialmente en tareas de razonamiento y en el mantenimiento de la lengua; el propio autor recomienda Q4_K_S o Q4_K_M como compromiso rapido y funcional.
- Requisito de memoria: incluso la cuantizacion mas pequena (25,7 GB) excede las GPUs de consumo de 24 GB, por lo que el despliegue completo en una sola GPU domestica no es posible sin offload a CPU.
- Licencia: Apache 2.0 permite uso comercial y modificaciones, pero conviene conservar los avisos de licencia y atribucion del modelo base y del cuantizador.
- El repositorio es una cuantizacion de terceros: no se muestran metricas de evaluacion de calidad tras la cuantizacion ni notas del autor sobre el comportamiento del modelo base.
- No hay documentacion del proceso de entrenamiento del modelo base en la informacion disponible, por lo que no puede evaluarse la trazabilidad de los datos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Smaug-Qwen4-35B-A3B-Multilingual-Dial-GGUF
- Modelo base: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Multilingual-Dial
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Smaug-Qwen4-35B-A3B-Multilingual-Dial-i1-GGUF
- Vista general y lista de descargas del autor: https://hf.tst.eu/model#Smaug-Qwen4-35B-A3B-Multilingual-Dial-GGUF
- Grafico de calidad de cuantizaciones (ikawa​rakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
