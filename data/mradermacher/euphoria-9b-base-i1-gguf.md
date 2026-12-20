# mradermacher/Euphoria-9B-Base-i1-GGUF

## Resumen
Euphoria-9B-Base-i1-GGUF es la version cuantizada en formato GGUF del modelo ProjectEuphoria/Euphoria-9B-Base, un modelo de lenguaje de aproximadamente 8.950 millones de parametros orientado a escritura creativa y sometido a continued pretraining sobre un corpus especifico de 70 millones de tokens (ProjectEuphoria/Euphoria-Writing-Corpus-70M). La cuantizacion la realiza mradermacher, un autor conocido en el ecosistema Hugging Face por publicar versiones GGUF de modelos abiertos optimizadas con tecnicas de imatrix (importance matrix) para reducir la perdida de calidad en cuantizaciones agresivas.

El modelo esta pensado para generar texto en ingles con un estilo literario o creativo, y esta disponible en un amplio abanico de niveles de cuantizacion que van desde IQ1_M (3,1 GB) hasta Q6_K (7,5 GB). La relevancia de esta ficha radica en que ofrece un punto de entrada practico para ejecutar un modelo de ~9B en hardware consumer mediante llama.cpp u otros motores compatibles con GGUF, sin necesidad de GPU de datacenter.

No obstante, la informacion publicada es escasa: no se documentan arquitectura detallada, longitud de contexto, licencia, ni resultados de benchmarks, por lo que varios apartados de esta ficha se completan con "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, inferida por el formato transformers/GGUF, sin detalle publicado) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix: IQ1_M, IQ2_XXS, IQ2_XS, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q5_K_S, Q6_K (mas fichero imatrix y variantes estaticas en repo separado) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo cuantizado); modelo base en formato transformers |
| Tamano del repositorio | 97,4 GB (incluye todas las variantes) |
| Modelo base | ProjectEuphoria/Euphoria-9B-Base |

## Arquitectura y entrenamiento
No se ha publicado informacion detallada sobre la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimensiones, uso de GQA o MHA, etc.). Por los metadatos de Hugging Face (libreria transformers, ~8,95B parametros), se trata previsiblemente de un transformer decoder-only de escala 9B, pero no hay confirmacion explicita en la informacion disponible.

En cuanto al entrenamiento, la model card indica que el modelo ha pasado por una fase de continued pretraining sobre el dataset ProjectEuphoria/Euphoria-Writing-Corpus-70M, un corpus de 70 millones de tokens orientado a escritura creativa. No se documenta el numero total de tokens de preentrenamiento original, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La cuantizacion i1 utiliza importance matrix (imatrix) generada con el propio corpus, lo que segun la practica habitual de mradermacher mejora la fidelidad de las cuantizaciones bajas respecto a cuantizaciones estaticas.

## Capacidades
- Generacion de texto en ingles con enfasis en escritura creativa (narrativa, ficcion, prosa literaria), segun las etiquetas `creative-writing` y `continued-pretraining`.
- Generacion de texto conversacional basica (etiqueta `conversational`), aunque al ser un modelo "Base" no se garantiza un formato de chat instruido.
- Capacidad multilingue limitada al ingles (`language: en`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision ni audio en la informacion disponible.
- La model card menciona "This is a vision model - mmproj files (if any) will be in the static repository", pero no se confirma que existan ficheros mmproj ni capacidades de vision reales; debe tratarse como una afirmacion generica de la plantilla del cuantizador, no verificada.

## Casos de uso
- Generacion de ficcion y narrativa: el modelo esta ajustado mediante continued pretraining sobre un corpus de escritura creativa de 70M de tokens, por lo que es adecuado para tareas de redaccion literaria, continuacion de historias y generacion de prosa en ingles.
- Prototipado de asistentes de escritura en local: al disponer de cuantizaciones desde 3,1 GB (IQ1_M) hasta 7,5 GB (Q6_K), se puede ejecutar en un portatil o estacion de trabajo consumer con llama.cpp para experimentar con generacion de texto sin depender de la nube.
- Experimentacion academica con continued pretraining: el modelo y su corpus asociado (Euphoria-Writing-Corpus-70M) sirven como caso de estudio para investigar el efecto del continued pretraining en dominios creativos.
- Evaluacion de tecnicas de cuantizacion: el repositorio ofrece una matriz completa de cuantizaciones i1 con imatrix, util para comparar calidad y tamano entre IQ1_M, Q4_K_M, Q6_K, etc., en tareas de generacion de texto.
- Generacion de texto offline en entornos sin conectividad: al ser GGUF y ejecutable con llama.cpp, puede desplegarse en equipos aislados para tareas de redaccion o generacion de contenido en ingles.
- Base para fine-tuning posterior: al ser un modelo "Base", puede servir como punto de partida para ajuste fino especifico en dominios literarios o editoriales, siempre que la licencia lo permita (no disponible, por lo que debe verificarse antes de uso comercial).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente 3,1 GB con IQ1_M, 4,0 GB con Q2_K, 5,5 GB con Q4_K_S, 5,8 GB con Q4_K_M, 7,5 GB con Q6_K. Hay que anadir overhead de KV cache y runtime, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: no hay datos especificos del autor; por tamano, una RTX 3060 12 GB, RTX 4070 12 GB o RTX 4090 24 GB pueden ejecutar comodamente las cuantizaciones Q4_K_M y Q6_K. GPUs de datacenter como A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 6-8 GB de VRAM para cuantizaciones Q4, y en GPUs de 4 GB para cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama (mediante importacion de GGUF), LM Studio, y servidores compatibles con la API de OpenAI (el tag `endpoints_compatible` sugiere compatibilidad con endpoints). No se documenta soporte en vLLM ni TGI para este repo GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones detalladas (contexto, licencia) que permitan una comparativa rigurosa con alternativas. A modo orientativo por escala (~9B) y orientacion creativa en ingles, podrian considerarse modelos como Mistral 7B, Llama 3.1 8B o Gemma 2 9B, pero no hay informacion en la ficha que permita comparar rendimiento, contexto o licencia de forma verificada. Se indica "no disponible".

## Limitaciones y advertencias
- Sesgos conocidos: no documentados por el autor; al ser un modelo entrenado principalmente en ingles y con un corpus creativo especifico, es previsible sesgo hacia estilos y tematicas del corpus, pero no hay datos publicados.
- Riesgo de alucinacion: no evaluado; al ser un modelo Base sin alineacion documentada, el riesgo de generar contenido factualmente incorrecto es alto en tareas de conocimiento.
- Limitaciones de contexto o idioma: solo ingles; longitud de contexto no disponible, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no puede asumirse uso comercial sin verificarla en el repositorio del modelo base.
- Caveats para produccion: el modelo es "Base" (no instruido), por lo que no se garantiza seguimiento de instrucciones ni formato de chat; las cuantizaciones IQ1/IQ2 estan marcadas por el propio autor como de baja calidad ("mostly desperate", "very low quality"); el repositorio ocupa 97,4 GB por incluir todas las variantes, lo que exige seleccionar cuidadosamente el fichero a descargar; la mencion a "vision model" en la model card no esta verificada y no debe asumirse capacidad multimodal.

## Enlaces
- Repositorio Hugging Face (cuantizacion i1): https://huggingface.co/mradermacher/Euphoria-9B-Base-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Euphoria-9B-Base-GGUF
- Modelo base: https://huggingface.co/ProjectEuphoria/Euphoria-9B-Base
- Dataset de continued pretraining: https://huggingface.co/datasets/ProjectEuphoria/Euphoria-Writing-Corpus-70M
- Pagina de overview del cuantizador: https://hf.tst.eu/model#Euphoria-9B-Base-i1-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
