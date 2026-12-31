# mradermacher/InnoSpark3.3-27B-1230-i1-GGUF

## Resumen
InnoSpark3.3-27B-1230 es un modelo de lenguaje de 26.896 millones de parametros orientado a educacion y tutoria, desarrollado por sii-research. Esta ficha corresponde a la cuantizacion GGUF del modelo realizada por mradermacher, que anade archivos imatrix para poder ejecutar el modelo en hardware consumer mediante llama.cpp y forks compatibles. La model card original destaca que el modelo se ha entrenado con supervisión fina, aprendizaje por refuerzo y destilacion de conocimiento sobre una base Qwen, segun las etiquetas del repositorio.

La relevancia de esta variante es doble: por un lado, permite desplegar localmente un modelo de ~27B de parametros con licencia Apache 2.0; por otro, los archivos imatrix (i1) proporcionan cuantizaciones optimizadas que reducen el error de perplejidad frente a cuantizaciones estaticas para el mismo tamano. El modelo base esta etiquetado como vision-language (mencion a los mmproj), lo que indica capacidades multimodales, aunque la cuantizacion GGUF prioriza los pesos de texto. El repositorio acumula 64,6 GB de archivos y esta soportado por transformers y endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen); el repo indica pipeline de reinforcement-learning y etiqueta qwen sin detallar si es densa o MoE |
| Parametros totales | 26.895.998.464 (aproximadamente 26,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S/M/L, Q4_0, Q4_1, Q4_K_S/M, Q5_K_S/M, Q6_K, IQ1_S/M, IQ2_XXS/XS/S/M, IQ3_XXS/XS/S/M, IQ4_XS/NL (variantes i1 con imatrix); tambien archivo imatrix |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado por mradermacher); origen en formato Hugging Face |

## Arquitectura y entrenamiento
El modelo base InnoSpark3.3-27B-1230 de sii-research esta construido sobre un backbone tipo Qwen de aproximadamente 27B de parametros, aunque la model card no detalla si es un transformer denso o una arquitectura Mixture of Experts. Las etiquetas del repositorio indican un entrenamiento en tres fases: supervised fine-tuning (SFT), reinforcement learning (RL) y knowledge distillation. El pipeline declarado es `reinforcement-learning`, lo que sugiere que la alineacion se ha hecho con metodos de RL, aunque no se especifica el algoritmo concreto (PPO, DPO, GRPO, etc.) ni la composicion del dataset.

La variante publicada aqui es una cuantizacion GGUF con cuantizacion ponderada por imatrix (prefijo `i1`), realizada con el binario de llama.cpp y usando una matriz de importancia generada sobre el propio modelo. Este metodo conserva mejor las capas sensibles y reduce la perdida de calidad en cuantizaciones agresivas (Q2 a Q4). La model card recomienda para este tamano mantener al menos i1-Q3 o superiores por la perdida de perplejidad en Q2. No se han publicado en la informacion disponible detalles de hiperparametros de entrenamiento, composicion del corpus ni longitudes de secuencia durante la fase de preentrenamiento.

## Capacidades
- Generacion de texto y conversacion multi-turno en chino e ingles.
- Foco especifico en educacion y tutoria, segun las etiquetas `education` y `tutoring`.
- Razonamiento y generacion de codigo: capacidad estandar de los modelos tipo Qwen base, no detallada en la model card.
- Soporte de vision: la model card indica que es un modelo de vision y que los archivos `mmproj` estan en el repositorio estatico, por lo que puede procesar imagenes si se empareja con el proyector multimodal.
- Soporte de tool calling y function calling: no disponible (no confirmado en la informacion proporcionada).
- Modo de pensamiento: no disponible (no se menciona).
- Capacidades de agentes y razonamiento multi-paso: no disponible de forma explicita.

## Casos de uso
- Tutoria educativa local: el modelo puede usarse como asistente de estudio en equipos sin conexion utilizando un runtime llama.cpp compatible (Ollama, LM Studio, koboldcpp), con las cuantizaciones Q4_K_M o superiores para equilibrar velocidad y calidad.
- Plataformas de aprendizaje en linea con costes de inferencia controlados: al disponer de cuantizaciones i1-Q3/IQ4, se puede servir en GPUs de gama media sin recurrir a la API de un proveedor externo, manteniendo la licencia Apache 2.0 para productos comerciales.
- Asistente de razonamiento en chino e ingles: para flujos conversacionales bilingues (explicaciones de conceptos, resumenes, generacion de guiones didacticos) en aplicaciones cuyo publico principal sea chino.
- Integracion multimodal en entornos sin GPU de gran memoria: si se dispone del `mmproj` del repositorio estatico, el modelo puede responder preguntas sobre imagenes en un entorno de desarrollo local.
- Investigacion sobre pipelines de RL y destilacion: el modelo sirve como caso de estudio reproducible para experimentos de alineacion educativa con licencia permisiva.
- Prototipado de chatbots de soporte educativo: el tamaño ~27B permite desplegarse en una sola GPU A100 40GB en BF16 o en RTX 4090 con Q4/Q5, lo que facilita entornos de desarrollo y staging.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el repo tiene 64,6 GB totales, pero cada cuantizacion ocupa distinto. Q2_K aproximadamente 11,2 GB; Q3_K_S/M en el rango 11-14 GB; Q4_K_M en el rango 16-18 GB; Q5_K_M alrededor de 19-20 GB; Q6_K alrededor de 23-25 GB (estimaciones por tamano tipico, no verificadas en la informacion).
- GPU recomendadas: para Q4_K_M, RTX 4090 (24 GB) o A6000/RTX A6000 (48 GB) son suficientes; para calidad maxima sin cuantizar, A100 40/80 GB o H100.
- Cabe en GPU consumer: si, en RTX 4090 24 GB con cuantizaciones Q4_K_M o inferiores, y en RTX 3090 24 GB con margen; en GPUs de 12-16 GB solo entran Q2_K o IQ3 agresivas, con perdida notable de calidad.
- Opciones de despliegue: llama.cpp y sus frontends (Ollama, LM Studio, koboldcpp); tambien servidores compatibles con GGUF que carguen el `imatrix`; para el modelo base sin cuantizar, transformers/vLLM.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| InnoSpark3.3-27B-1230 (esta ficha, GGUF i1) | 26,9B | no disponible | Apache 2.0 | Hugging Face (mradermacher) | Variante cuantizada por imatrix; base sii-research |
| InnoSpark3.3-27B-1230 (base, sin cuantizar) | 26,9B | no disponible | Apache 2.0 | Hugging Face (sii-research) | Pesos completos en transformers, para inferencia en servidor |
| Variante estatica GGUF del mismo modelo | 26,9B | no disponible | Apache 2.0 | Hugging Face (mradermacher) | Mismo modelo con cuantizaciones estaticas, sin imatrix |
| Qwen2.5-32B-Instruct | 32,5B | 128K (segun Qwen) | Apache 2.0 | Hugging Face | No es equivalente en entrenamiento ni datos; solo referencia de tamaño categorico |

La comparativa se limita a variantes del propio modelo por no existir en la informacion proporcionada benchmarks ni parientes directos con entrenamiento equivalente. Cualquier comparacion cuantitativa requeriria ejecutar los modelos en las mismas tareas.

## Limitaciones y advertencias
- Sesgos y alucinacion: no hay informacion publicada sobre evaluaciones de sesgo ni sobre tasas de alucinacion; se recomienda evaluar en el dominio de uso antes de produccion.
- Idioma: solo chino e ingles declarados; el uso en castellano no esta garantizado ni documentado.
- Licencia: Apache 2.0 permite uso comercial, pero al ser una cuantizacion derivada del modelo base hay que conservar los avisos de licencia y atribucion.
- Cuantizaciones agresivas (Q2, IQ1, IQ2) pueden degradar significativamente la calidad; la model card advierte de que Q2_K es inferior a IQ3_XXS para tamaños similares.
- Vision: las cuantizaciones i1 del repositorio principal solo contienen pesos de texto; para multimodalidad hay que descargar el `mmproj` del repositorio estatico y emparejarlo manualmente, lo que anade requisitos de memoria.
- Modelo generado por la comunidad: el repositorio es una cuantizacion de tercero, sin validacion oficial del autor original del modelo base.
- Es un modelo recien publicado (creado el 2026-12-31) con 0 descargas y 0 likes en el momento de la ficha; falta validacion comunitaria.

## Enlaces
- Repositorio GGUF i1: https://huggingface.co/mradermacher/InnoSpark3.3-27B-1230-i1-GGUF
- Repositorio GGUF estatico: https://huggingface.co/mradermacher/InnoSpark3.3-27B-1230-GGUF
- Modelo base: https://huggingface.co/sii-research/InnoSpark3.3-27B-1230
- Archivador y lista de descargas: https://hf.tst.eu/model#InnoSpark3.3-27B-1230-i1-GGUF
- FAQ y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
