# mradermacher/maple-26b-i1-GGUF

## Resumen

`maple-26b-i1-GGUF` es la version cuantizada en formato GGUF del modelo `standardgaussian/maple-26b`, publicada por el usuario mradermacher. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con capacidad de vision, etiquetado como `gemma4` en la model card, lo que sugiere que deriva de la familia Gemma 4 de Google. El modelo base cuenta con aproximadamente 25.233 millones de parametros totales y esta orientado a inferencia local y conversacional.

La relevancia de esta publicacion radica en que ofrece cuantizaciones con imatrix (metodo que reduce la perdida de calidad en modelos MoE al calibrar los pesos con datos representativos) en un amplio rango de precisiones, desde Q2_K hasta Q6_K, lo que permite desplegar el modelo en hardware de consumo con distintas restricciones de VRAM. El modelo base esta bajo licencia Apache 2.0, lo que facilita su uso comercial y modificacion.

La model card indica que es un modelo de vision (requiere archivos mmproj, disponibles en el repositorio estatico `mradermacher/maple-26b-GGUF`) y que fue entrenado con tecnicas de RLVR (Reinforcement Learning with Verifiable Rewards), lo que sugiere capacidades mejoradas de razonamiento. No obstante, la informacion publicada sobre el modelo base es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), etiquetada como `gemma4` en la model card |
| Parametros totales | 25.233.142.046 (~25,2 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (y variantes small-IQ4_NL); imatrix incluido |
| Idiomas soportados | ingles (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base `standardgaussian/maple-26b` emplea una arquitectura MoE (Mixture of Experts) con aproximadamente 25.233 millones de parametros totales. La etiqueta `gemma4` indica que probablemente se basa en la arquitectura de la familia Gemma 4 de Google, aunque no se dispone de detalles tecnicos especificos sobre el numero de expertos, la dimension de la capa oculta ni la estrategia de enrutamiento. La model card menciona que el modelo fue entrenado con RLVR (Reinforcement Learning with Verifiable Rewards), una tecnica de aprendizaje por refuerzo que utiliza recompensas verificables automaticamente, habitualmente empleada para mejorar el razonamiento en dominios como matematicas y programacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas adicionales como RLHF o DPO. La cuantizacion i1 de mradermacher utiliza un archivo imatrix (matriz de importancia) para calibrar la cuantizacion, lo que mejora la calidad respecto a cuantizaciones estaticas, especialmente en arquitecturas MoE donde algunos expertos pueden verse mas afectados por la perdida de precision.

## Capacidades

- Generacion de texto en ingles y conversacion multi-turno (etiqueta `conversational`).
- Capacidad de vision: el modelo acepta entradas de imagen, segun la etiqueta `vision` y la indicacion de que los archivos mmproj estan en el repositorio estatico.
- Razonamiento mejorado mediante RLVR, orientado a tareas verificables como matematicas y programacion.
- Arquitectura MoE, que permite activar solo un subconjunto de parametros por token, reduciendo el coste computacional de inferencia respecto a un modelo denso del mismo tamano.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y orientado a inferencia local (`local-ai`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede gestionar conversaciones multi-turno en entornos de escritorio o servidores locales gracias a su formato GGUF y a las multiples cuantizaciones disponibles, que permiten ajustar el consumo de VRAM al hardware disponible.
- Analisis de imagenes en local: al ser un modelo de vision, puede utilizarse para describir imagenes, extraer texto de capturas o responder preguntas sobre contenido visual, siempre que se cargue el archivo mmproj correspondiente del repositorio estatico.
- Prototipado de aplicaciones de razonamiento: el entrenamiento con RLVR sugiere utilidad en tareas de matematicas y logica verificable, adecuado para experimentar con pipelines de razonamiento en entornos de investigacion.
- Despliegue en hardware de consumo: las cuantizaciones Q2_K (10,7 GB) y superiores permiten ejecutar el modelo en GPUs consumer con 12-24 GB de VRAM mediante llama.cpp u Ollama, facilitando pruebas sin infraestructura de servidor.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye un amplio conjunto de cuantizaciones (i1, IQ y Q), lo que permite a investigadores medir el impacto de la precision en la calidad de salida de un modelo MoE con vision.
- Integracion en pipelines de inferencia local con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse a traves de APIs compatibles con OpenAI, util para integrarlo en aplicaciones existentes sin reescribir el cliente.
- Generacion de codigo asistida: aunque no hay datos especificos de benchmarks, el entrenamiento con RLVR y la naturaleza MoE lo hacen candidato para tareas de generacion de codigo en local, sujeto a validacion empirica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. La cuantizacion i1-Q2_K ocupa 10,7 GB en disco, por lo que requiere aproximadamente 12 GB de VRAM para cargarse completa en GPU. Las cuantizaciones Q4_K_M y superiores requeriran del orden de 16-20 GB, y Q6_K alrededor de 22-24 GB (estimaciones basadas en el tamano de los archivos, no en datos oficiales).
- GPU recomendadas: para cuantizaciones bajas (Q2_K, IQ3), GPUs consumer como RTX 3060 12 GB o RTX 4070; para cuantizaciones medias (Q4_K_M), RTX 4090 (24 GB) o A6000; para cuantizaciones altas (Q6_K), A100 40 GB o H100.
- Cabe en GPU consumer: si, en cuantizaciones Q2_K a Q4_K_M segun la VRAM disponible (12-24 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base que permitan una comparativa rigurosa con alternativas de la misma categoria (modelos MoE de ~25B con vision). Se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| maple-26b-i1-GGUF | ~25,2B (MoE) | no disponible | Apache 2.0 | GGUF | Vision, RLVR, cuantizaciones i1 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar entrenado principalmente en ingles, es probable que presente sesgos propios de los datos anglosajones, aunque no se documentan.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, existe riesgo, especialmente en cuantizaciones muy bajas (Q2_K, IQ1/IQ2) donde la perdida de precision puede degradar la fidelidad.
- Limitaciones de contexto o idioma: el modelo solo soporta ingles segun los metadatos; la longitud de contexto no esta documentada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene verificar la licencia del modelo base `standardgaussian/maple-26b` por si difiere.
- Caveats para produccion: el modelo es una cuantizacion GGUF de terceros (mradermacher), no la version oficial; para produccion se recomienda validar la calidad de la cuantizacion elegida frente al modelo base. La model card no documenta parametros activos, contexto ni benchmarks, lo que limita la evaluacion previa al despliegue. Los archivos mmproj necesarios para vision estan en el repositorio estatico, no en este repositorio i1, por lo que hay que descargarlos por separado.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/maple-26b-i1-GGUF
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/maple-26b-GGUF
- Modelo base: https://huggingface.co/standardgaussian/maple-26b
- Pagina de resumen y descargas: https://hf.tst.eu/model#maple-26b-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
