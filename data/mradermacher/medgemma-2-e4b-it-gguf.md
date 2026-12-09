# mradermacher/medgemma-2-E4B-it-GGUF

## Resumen

MedGemma-2-E4B-it es un modelo multimodal especializado en el dominio sanitario, desarrollado por Google bajo la familia Health AI Developer Foundations. Se trata de la version instructiva (it) del modelo base google/medgemma-2-E4B-it, disenado para tareas de comprension y generacion de contenido clinico a partir de texto e imagenes medicas. El repositorio aqui descrito es una coleccion de cuantizaciones GGUF estaticas producidas por mradermacher, que permiten ejecutar el modelo en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

El modelo declara 7.518.069.290 parametros totales en sus pesos safetensors, lo que lo situa en la categoria de modelos de aproximadamente 7.500 millones de parametros. A pesar de la nomenclatura "E4B" del identificador, los datos reales de safetensors indican ese tamano total; no se dispone de informacion sobre parametros activos, por lo que no se confirma una arquitectura de mezcla de expertos. El contexto maximo, la composicion del dataset de entrenamiento y los detalles de alineacion no estan disponibles en la informacion proporcionada.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo medico de Google en hardware de consumo, algo poco habitual en el ambito sanitario, donde los modelos especializados suelen requerir infraestructura dedicada. La licencia Health AI Developer Foundations impone condiciones especificas de uso que conviene revisar antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con soporte de imagen via mmproj; detalles del transformer no disponibles) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible (no se confirma MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | health-ai-developer-foundations (other) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base google/medgemma-2-E4B-it en la documentacion proporcionada. Los metadatos indican que se trata de un modelo multimodal: el repositorio GGUF incluye archivos mmproj (multi-modal supplement) en cuantizacion Q8_0 y f16, lo que confirma soporte de entrada de imagenes ademas de texto. El numero real de parametros en safetensors es de 7.518.069.290, aunque el identificador "E4B" sugiere una posible configuracion con parametros activos reducidos; no se confirma ni se detalla esta circunstancia.

Tampoco estan disponibles el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. La model card del repositorio de cuantizacion no incluye informacion sobre innovaciones tecnicas como decodificacion especulativa o mecanismos de atencion alternativa. Las cuantizaciones son estaticas (no ponderadas con imatrix), segun indica el autor, y se generaron con convert_type hf y quantize_version 2.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en terminologia y razonamiento clinico.
- Procesamiento de imagenes medicas como entrada, gracias a los archivos mmproj incluidos (radiografias, dermatologia, histologia y otras modalidades, segun la orientacion del modelo base).
- Respuesta a preguntas sobre contenido sanitario y explicacion de conceptos medicos.
- Soporte de conversaciones multi-turno en formato instructivo.
- Capacidad multimodal texto-imagen para tareas de descripcion y analisis visual.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o modos de razonamiento extendido (thinking).
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.

## Casos de uso

- Asistencia en triaje clinico: el modelo puede procesar descripciones textuales de sintomas y, con la entrada de imagen correspondiente, apoyar la priorizacion de casos en entornos con escasez de personal, siempre con supervision facultativa.
- Analisis preliminar de imagenes medicas: integrado en un pipeline local con llama.cpp, permite generar descripciones iniciales de radiografias o fotografias dermatologicas para segundas opiniones o formacion.
- Formacion y docencia sanitaria: genera explicaciones de conceptos medicos y casos clinicos simulados en ingles, util para materiales educativos interactivos.
- Documentacion clinica asistida: redacta resumenes de notas o informes a partir de texto estructurado, con la ventaja de ejecutarse en hardware de consumo para entornos con requisitos de privacidad.
- Investigacion en procesamiento de lenguaje medico: sirve como linea base cuantizada para experimentos de NLP clinico en ingles, con despliegue reproducible en estaciones de trabajo.
- Prototipado de asistentes sanitarios en local: al caber en GPUs de consumo con cuantizaciones Q4, permite validar productos de salud digital sin enviar datos a la nube.
- Traduccion conceptual y apoyo a la lectura de literatura medica: resume articulos o guias en ingles para profesionales no nativos, con la advertencia de verificar siempre las fuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3-5,4 GB con Q4_K_S o Q4_K_M; 8,1 GB con Q8_0; 15,1 GB con f16. Los archivos mmproj anaden 0,7 GB (Q8_0) o 1,1 GB (f16).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, con cuantizaciones Q4 o Q5 en tarjetas de 8 GB o mas; Q8_0 requiere al menos 10-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; el modelo base puede servirse con transformers, vLLM o TGI si se dispone de los pesos safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma-2-E4B-it (este) | 7.518.069.290 | no disponible | si (mmproj) | health-ai-developer-foundations | GGUF y safetensors |
| Meditron-7B | 7B | no disponible | no | Llama 2 (uso comercial restringido) | safetensors, GGUF |
| BioMistral-7B | 7B | no disponible | no | Apache 2.0 | safetensors, GGUF |
| Llama-3-8B-Instruct | 8B | 8.192 tokens | no | Llama 3 (uso comercial condicionado) | safetensors, GGUF |

La comparativa se limita a parametros, licencia y disponibilidad, ya que no se dispone de datos de rendimiento del modelo evaluado. MedGemma-2-E4B-it se diferencia por su caracter multimodal y su orientacion especifica al dominio sanitario, mientras que BioMistral-7B y Meditron-7B son alternativas unimodales con licencias mas permisivas o restrictivas segun el caso.

## Limitaciones y advertencias

- Modelo entrenado y evaluado principalmente en ingles; el uso en castellano no esta respaldado por los metadatos y puede degradar la calidad.
- Riesgo de alucinacion en contenido clinico: no debe utilizarse como sustituto del juicio medico ni para decisiones diagnosticas o terapeuticas sin supervision profesional.
- Sesgos potenciales derivados de los datos de entrenamiento medico, no documentados en la informacion disponible.
- Licencia health-ai-developer-foundations: revisar los terminos de Google antes de cualquier uso comercial o despliegue en produccion; no es una licencia de codigo abierto permisiva.
- Las cuantizaciones son estaticas y no ponderadas con imatrix, lo que puede suponer una perdida de calidad mayor que las versiones imatrix en tamanos equivalentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del rendimiento de estas cuantizaciones.
- No se dispone de informacion sobre el contexto maximo real ni sobre el comportamiento en conversaciones largas.
- La fecha de creacion del repositorio (2026-12-08) y la ausencia de benchmarks publicados impiden contrastar su rendimiento frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/medgemma-2-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Pagina de descargas del autor: https://hf.tst.eu/model#medgemma-2-E4B-it-GGUF
- Terminos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
