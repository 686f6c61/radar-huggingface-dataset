# mradermacher/Goetia-31B-v1-i1-GGUF

## Resumen
Goetia-31B-v1-i1-GGUF es la version cuantizada en formato GGUF del modelo Goetia-31B-v1, un modelo de lenguaje de 30.697.345.596 parametros (~30,7 B) orientado a escritura creativa, narrativa de ficcion y roleplaying. La cuantizacion la mantiene el desarrollador mradermacher bajo el identificador mradermacher/Goetia-31B-v1-i1-GGUF, mientras que el modelo base original es Naphula-Archives/Goetia-31B-v1.

El modelo esta disenado para tareas de generacion de prosa vivida, desarrollo de tramas y subtramas, continuacion de escenas, storytelling en todos los generos (ciencia ficcion, romance, terror) y conversaciones de rol. Su origen es un merge construido con mergekit a partir de modelos de la familia Mistral, y se ha calibrado mediante una matriz de importancia (imatrix) derivada del dataset OccultAI/illuminati_imatrix_v1 para mejorar la calidad de las cuantizaciones de baja precision.

Su relevancia actual reside en que permite ejecutar localmente un modelo de ~31 B con calidad de cuantizacion optimizada (variantes i1 con imatrix) en un abanico de tamanos que va de 7,3 GB (IQ1_S) a 25,3 GB (Q6_K), lo que lo hace accesible en GPU de consumo y estaciones de trabajo. La licencia declarada es Apache 2.0, aunque la model card enlaza tambien a los terminos de Gemma, una discrepancia que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mistral, resultado de un merge con mergekit (detalles concretos de capas y atencion no disponibles) |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; tambien disponible fichero imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (la model card enlaza adicionalmente a la licencia de Gemma) |
| Formato de pesos | GGUF; el modelo base esta en transformers (safetensors/float32 segun metadatos) |

## Arquitectura y entrenamiento
La informacion disponible indica que el modelo base Goetia-31B-v1 se construyo mediante tecnicas de merge con mergekit, partiendo de modelos de la familia Mistral. Los tags de la model card incluyen "mistral", "mergekit" y "merge", lo que confirma un enfoque de fusion de pesos mas que un entrenamiento desde cero. No se detallan el numero de capas, dimensiones de atencion, mecanismos de atencion lineal ni si existe decodificacion especulativa.

En cuanto a datos de entrenamiento, la unica referencia explicita es el dataset OccultAI/illuminati_imatrix_v1, utilizado para generar la matriz de importancia que guia las cuantizaciones i1 de este repositorio. No se informa del volumen total de tokens, la composicion del dataset ni la existencia de fases de RLHF, DPO o preferencia. La model card menciona tambien tags como "della" y "swearing" que apuntan a un ajuste conversacional orientado a roleplay y narrativa sin filtros estrictos, pero sin documentacion tecnica adicional.

## Capacidades
- Generacion de texto creativo en prosa vivida y detallada, orientada a ficcion.
- Generacion de tramas y subtramas para historia narrativa.
- Continuacion y desarrollo de escenas de ficcion.
- Storytelling en multiples generos: ciencia ficcion, romance, terror y "all genres" segun tags.
- Roleplaying y roleplay conversacional (tag "rp" y "conversational").
- Escritura con contenido adulto o soez (tag "swearing"), orientada a contextos de ficcion.
- Capacidad de vision: la model card indica que se trata de un modelo con vision y que los ficheros mmproj, si existen, estan en el repositorio estatico (mradermacher/Goetia-31B-v1-GGUF).
- Soporte en formato GGUF mediante llama.cpp y ecosistemas compatibles; se indica "endpoints_compatible".
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso.

## Casos de uso
- Escritura de ficcion asistida en local: el modelo puede recibir un prompt con premisa, personajes y tono, y generar prosa en castellano o ingles segun la entrada; su ajuste por merge y orientacion creativa lo hace adecuado para autores que necesitan borradores rapidos sin enviar textos confidenciales a la nube.
- Narrativa interactiva y juegos de rol: su vertiente conversacional y sus tags de roleplay y swearing permiten mantener sesiones de rol multi-turno con personajes, escenas y giros argumentales, ejecutandose en una GPU de consumo mediante llama.cpp con cuantizaciones Q4_K_M o Q5_K_M.
- Generacion de tramas y subtramas para guiones o novelas: el modelo esta orientado explicitamente a "plot generation" y "sub-plot generation", por lo que puede generar sinopsis, arcos de personaje y giros a partir de una premisa breve en una sola pasada de inferencia.
- Continuacion de escenas en pipelines editoriales: con una ventana de contexto de longitud no disponible en la documentacion, se puede integrar en un flujo de trabajo que reciba el texto previo y solicite continuaciones coherentes, validadas por un editor humano antes de su publicacion.
- Prototipado de sistemas de chat conversacional para nichos creativos: al ser compatible con endpoints y con GGUF, se puede servir con herramientas como llama.cpp o Ollama en una maquina local para demos de chatbots narrativos sin coste de API.
- Generacion de descripciones atmosfericas y contenido de terror o romance: sus tags especificos de horror y romance permiten generar materiales para juegos de mesa, mods o podcasts de ficcion en local, ajustando el prompt al tono requerido.
- Evaluacion comparativa de cuantizaciones: los multiples ficheros i1 (de IQ1_S a Q6_K) permiten a investigadores medir el impacto de la precision en tareas creativas manteniendo constante el modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de perplejidad. Unicamente se referencia una grafica comparativa externa de tipos de cuantizacion (enlace a nethype.de) y unas notas de Artefact2 sobre cuantizacion, que no son resultados del modelo en si.

## Requisitos de hardware
- VRAM estimada para inferencia: el tamano del fichero GGUF da una aproximacion directa al peso en memoria. Las cuantizaciones van de 7,3 GB (i1-IQ1_S) a 25,3 GB (i1-Q6_K). Para decodificacion comoda en GPU conviene anadir margen para la cache KV, cuyo coste depende de la longitud de contexto (dato no disponible).
- GPU recomendadas: cuantizaciones Q4_K_M (18,8 GB) o Q5_K_M (21,9 GB) encajan en GPU de 24 GB como RTX 4090, RTX 3090 Ti o A10G. Las cuantizaciones IQ3_S (13,9 GB) o IQ4_XS (16,8 GB) encajan en GPU de 16 GB como RTX 4080 o A4000. Para el maximo Q6_K (25,3 GB) se recomienda A100 40 GB, H100 o L40S; en GPUs de 24 GB habria que recurrir a offload parcial a CPU.
- Cabe en GPU de consumo: si, con cuantizaciones IQ1_S a IQ4_XS (7,3 a 16,8 GB) en tarjetas de 8 a 16 GB, y con Q4_K_M o Q5_K_M en tarjetas de 24 GB. Las variantes IQ1 e IQ2 estan marcadas en la model card como de baja calidad ("for the desperate" y "mostly desperate"), por lo que se recomienda al menos IQ3_S o IQ4_XS para uso real.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, llama-cpp-python, text-generation-webui) son el ecosistema natural para GGUF. vLLM y TGI no soportan GGUF directamente; para esos motores habria que usar el modelo base en formato transformers/safetensors. La model card tambien menciona compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles. No hay datos publicados de tokens por segundo para este modelo en ninguna configuracion.
- Vision: si se requiere el modulo de vision, los ficheros mmproj estan en el repositorio estatico mradermacher/Goetia-31B-v1-GGUF, segun indica la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| Goetia-31B-v1-i1-GGUF | ~30,7 B | No disponible | Apache 2.0 (con enlace a licencia Gemma) | GGUF i1 | Orientado a ficcion, roleplay y prosa vivida; cuantizaciones i1 con imatrix |
| Goetia-31B-v1 (base) | ~30,7 B | No disponible | Apache 2.0 | transformers / safetensors | Version original en alta precision; requeriria mucha mas VRAM (float32 ~120 GB segun metadatos) |
| Goetia-31B-v1-GGUF (static) | ~30,7 B | No disponible | Apache 2.0 | GGUF static | Cuantizaciones estaticas del mismo modelo sin imatrix; alternativa directa al repositorio i1 |
| Otros modelos Mistral de ~30 B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada para una comparativa cuantitativa |

No se dispone en la informacion proporcionada de resultados de rendimiento de alternativas que permitan una comparacion numerica. La comparativa se limita a aspectos de formato, licencia y disponibilidad de cuantizaciones.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados. Un modelo orientado a ficcion y roleplay con tag "swearing" puede reproducir lenguaje soez y contenido adulto si el prompt lo fomenta; conviene definir politicas de contenido si se despliega de cara al publico.
- Riesgo de alucinacion: inherente a modelos de ~30 B sin fases de alineacion documentadas. La model card no menciona RLHF ni DPO, por lo que no hay garantias publicadas sobre fidelidad factual. No se debe usar para tareas que requieran precision factica sin verificacion.
- Limitacion de idioma: el modelo esta declarado solo en ingles ("language: en"). Aunque los modelos basados en Mistral suelen manejar otros idiomas con calidad variable, el castellano no esta certificado y puede producir traducciones o calcos; no se recomienda para produccion en castellano sin evaluacion previa.
- Contexto: la longitud de contexto no esta documentada. No debe asumirse una ventana concreta; conviene medirla antes de disenar flujos con documentos largos.
- Restricciones de licencia: el campo license declara apache-2.0, pero license_link apunta a https://ai.google.dev/gemma/docs/gemma_4_license, lo que introduce ambiguedad sobre los terminos reales de uso comercial. Es imprescindible aclarar con el autor del modelo base (Naphula-Archives) antes de un despliegue comercial.
- Calidad de cuantizaciones extremas: las variantes IQ1_S, IQ1_M e IQ2_* estan explicitamente marcadas como de baja calidad en la model card; no son adecuadas para generacion de prosa donde importe la coherencia. Se recomienda IQ3_S, IQ4_XS o Q4_K_M como minimo.
- Formato: el repositorio GGUF no es directamente compatible con vLLM o TGI; si se necesita esos motores hay que partir del modelo base.
- Modelo con vision: la model card lo etiqueta como vision model, pero los ficheros mmproj estan en un repositorio separado y no se detalla su disponibilidad; la funcionalidad multimodal no esta garantizada en este repositorio.
- Origen por merge: al ser un merge con mergekit, el comportamiento puede presentar degradaciones de coherencia o capacidades hibridas dificiles de predecir; se recomienda evaluacion cualitativa propia.

## Enlaces
- Repositorio Hugging Face (GGUF i1): https://huggingface.co/mradermacher/Goetia-31B-v1-i1-GGUF
- Modelo base: https://huggingface.co/Naphula-Archives/Goetia-31B-v1
- Repositorio estatico GGUF (incluye mmproj): https://huggingface.co/mradermacher/Goetia-31B-v1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Goetia-31B-v1-i1-GGUF
- Fichero imatrix: https://huggingface.co/mradermacher/Goetia-31B-v1-i1-GGUF/resolve/main/Goetia-31B-v1.imatrix.gguf
- Dataset de imatrix: OccultAI/illuminati_imatrix_v1 (referenciado en la model card)
- Enlace a licencia indicado por la model card: https://ai.google.dev/gemma/docs/gemma_4_license
- Guia de uso de GGUF referenciada por el autor (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
