# mradermacher/Euphoria-9B-i1-GGUF

## Resumen

Euphoria-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo ProjectEuphoria/Euphoria-9B, un modelo de lenguaje de 8,95 mil millones de parametros especializado en escritura creativa y razonamiento aplicado a la generacion literaria. La cuantizacion la realiza mradermacher, un autor conocido por publicar versiones GGUF de modelos open source con metodos de cuantizacion con imatrix (i1) que preservan mejor la calidad que las cuantizaciones estaticas equivalentes.

El modelo base ha sido entrenado mediante continued pretraining sobre el corpus Euphoria-Writing-Corpus-70M y ajustado con tecnicas de reinforcement learning guiado por rubricas (rubric-guided RL) sobre el dataset Euphoria-Creative-Writing-Reasoning-SFT-300k. Esto lo orienta hacia tareas de generacion de texto creativo con coherencia narrativa y razonamiento estructurado, un nicho poco cubierto por los modelos generalistas.

La relevancia de esta ficha radica en que el repositorio i1-GGUF ofrece un rango muy amplio de cuantizaciones (desde IQ1_S de 3,0 GB hasta Q6_K de 7,5 GB), lo que permite ejecutar un modelo de 9B en hardware de consumo con distintos compromisos de calidad y velocidad, y desplegarlo con llama.cpp, Ollama o cualquier runtime compatible con GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante concreta) |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (segun model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (imatrix i1); modelo base en safetensors/transformers |
| Tamano del repo | 112,0 GB (todas las cuantizaciones) |
| Modelo base | ProjectEuphoria/Euphoria-9B |
| Libreria | transformers (base), llama.cpp/Ollama (GGUF) |
| Fecha de creacion | 2026-12-20 |
| Descargas | 4.249 |

## Arquitectura y entrenamiento

No se dispone de detalles tecnicos de la arquitectura interna del modelo base en la informacion proporcionada: no se indica si emplea atencion estandar, atencion lineal, GQA, RoPE u otras innovaciones, ni el numero de capas, dimensiones de hidden state o cabezas de atencion. Los metadatos del Hub indican 8.953.803.264 parametros totales, lo que corresponde a un modelo denso de aproximadamente 9B.

El entrenamiento del modelo base combina tres fases identificables a partir de los tags y datasets: continued pretraining sobre ProjectEuphoria/Euphoria-Writing-Corpus-70M (corpus de escritura creativa de 70 millones de tokens o muestras, no se especifica la unidad), ajuste supervisado sobre ProjectEuphoria/Euphoria-Creative-Writing-Reasoning-SFT-300k (300.000 ejemplos de SFT con razonamiento), y reinforcement learning guiado por rubricas (rubric-guided RL). Esta combinacion sugiere un pipeline de alineacion orientado a evaluar y mejorar la calidad literaria mediante criterios explicitos, en lugar de RLHF clasico con preferencias humanas. No se especifica si se empleo DPO, PPO u otra variante de RL.

La cuantizacion i1-GGUF aplica cuantizacion con matriz de importancia (imatrix) generada a partir de datos de calibracion, lo que segun el autor produce cuantizaciones de menor perplexidad que las estaticas equivalentes. El repositorio incluye el fichero imatrix (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto creativo: narrativa, ficcion, dialogos y prosa, segun los tags creative-writing y los datasets de entrenamiento.
- Razonamiento aplicado a escritura: el tag rubric-guided-rl y el dataset de SFT con reasoning indican capacidad de razonamiento estructurado orientado a mejorar la calidad del texto generado.
- Conversacion multi-turno: el tag conversational sugiere soporte de chat, aunque no se detalla el formato de prompt.
- Continued pretraining sobre dominio especifico: el modelo esta especializado en escritura creativa, no es un generalista.
- Capacidades multilingues: limitadas al ingles segun la model card (language: en).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible.
- Vision: la model card menciona "This is a vision model - mmproj files (if any) will be in the static repository", lo que indica que el modelo base podria tener capacidad de vision con ficheros mmproj en el repo estatico Euphoria-9B-GGUF; no se confirma en los metadatos del i1-GGUF.
- Modo thinking: no disponible.

## Casos de uso

- Generacion de ficcion y narrativa asistida: el modelo puede redactar capitulos, relatos cortos o dialogos con coherencia estilistica gracias a su entrenamiento especifico en escritura creativa sobre un corpus de 70M y SFT de 300k ejemplos. Adecuado para autores que necesitan borradores rapidos o variaciones de escenas.
- Escritura de guiones y storyboards: la capacidad conversacional y de razonamiento permite iterar sobre tramas, personajes y estructura narrativa en conversaciones multi-turno, manteniendo consistencia en la caracterizacion.
- Generacion de contenido para videojuegos: dialogo ramificado para NPCs, descripciones de objetos y misiones, con la ventaja de que las cuantizaciones Q4_K_M (5,8 GB) o IQ4_XS (5,4 GB) caben en GPUs de consumo para inferencia local de baja latencia.
- Asistencia editorial y reescritura: el modelo puede reescribir pasajes con criterios de estilo, tono o longitud, aprovechando el entrenamiento con rubricas para evaluar y mejorar la calidad del texto.
- Prototipado de aplicaciones de escritura en local: al estar en GGUF, puede desplegarse con llama.cpp u Ollama en estaciones de trabajo sin GPU dedicada (cuantizaciones Q2/Q3 de 4-5 GB) para demos o entornos con requisitos de privacidad.
- Generacion de prompts y textos creativos para marketing: la capacidad de razonamiento y el ajuste por rubricas permiten generar variantes de copy con criterios de calidad explicitos, aunque el soporte solo en ingles limita su uso en mercados hispanohablantes sin traduccion previa.
- Fine-tuning posterior: el fichero imatrix y el modelo base en safetensors permiten a investigadores generar cuantizaciones propias o continuar el ajuste sobre dominios especificos de escritura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente 3,0-7,5 GB segun cuantizacion (IQ1_S 3,0 GB; Q4_K_M 5,8 GB; Q6_K 7,5 GB). Anadir 1-2 GB adicionales para KV cache y buffers segun longitud de contexto.
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores, una RTX 3060 12 GB, RTX 4070 12 GB o RTX 4090 24 GB permite inferencia completa en GPU con contexto amplio. Para cuantizaciones IQ3/IQ2 (3,3-4,6 GB), caben en GPUs de 6-8 GB como RTX 2060 6 GB o RTX 3060 Ti 8 GB.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con 6 GB o mas usando cuantizaciones IQ3_S o Q4_K_S; en GPUs de 4 GB solo con cuantizaciones IQ2/IQ1 (con perdida notable de calidad).
- Opciones de despliegue: llama.cpp (runtime nativo GGUF), Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI mediante llama.cpp server o vLLM si se convierte el modelo base. El repo base es compatible con transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Como referencia orientativa para un 9B en Q4_K_M en RTX 4090, se esperan decenas de tokens por segundo, pero no hay datos medidos para este modelo concreto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, se compara con modelos de tamano y orientacion similares, pero los valores de rendimiento no estan disponibles para Euphoria-9B.

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Euphoria-9B-i1-GGUF | 8,95 B | no disponible | Escritura creativa, rubric-guided RL | no disponible | Hugging Face (GGUF i1 y estatico) |
| Modelos 9B generalistas (p. ej. familia Llama/Qwen de ~8-9B) | ~8-9 B | no disponible en esta ficha | Proposito general | variable | Hugging Face |
| Modelos de escritura creativa de 7-13B | 7-13 B | no disponible | Escritura creativa | variable | Hugging Face |

No se han identificado en la informacion proporcionada modelos comparables concretos con datos verificables de rendimiento; la comparativa detallada queda pendiente de benchmarks publicados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al estar entrenado sobre un corpus de escritura creativa en ingles, es previsible sesgo hacia estilos y tematicas del corpus, pero no hay analisis publicado.
- Riesgo de alucinacion: no evaluado en la informacion disponible. En tareas factuales fuera del dominio creativo el riesgo es alto por la especializacion del modelo.
- Limitaciones de contexto e idioma: solo ingles segun la model card; la longitud de contexto no esta documentada, lo que impide planificar aplicaciones con ventanas largas sin verificar experimentalmente.
- Restricciones de licencia: la licencia no esta disponible en los metadatos del repo i1-GGUF ni en la model card proporcionada. Antes de uso comercial es imprescindible consultar la licencia del modelo base ProjectEuphoria/Euphoria-9B, ya que la cuantizacion hereda las restricciones del original.
- Caveats de cuantizacion: las cuantizaciones IQ1/IQ2 (3,0-4,0 GB) tienen perdida de calidad significativa segun las notas del propio autor ("for the desperate", "very low quality"); para produccion se recomienda Q4_K_M o superior.
- Caveat de vision: la model card menciona que es un modelo de vision y que los ficheros mmproj estan en el repo estatico Euphoria-9B-GGUF, pero no se confirma que el i1-GGUF incluya soporte multimodal; verificar antes de asumir capacidades de vision.
- El pipeline declarado en el Hub es reinforcement-learning, lo que puede indicar que el modelo no esta optimizado para generacion directa sin el prompt o formato de chat adecuado; no se documenta la plantilla de prompt.
- El repositorio ocupa 112 GB por incluir todas las cuantizaciones; descargar solo el fichero GGUF deseado, no el repo completo.

## Enlaces

- Repositorio Hugging Face (i1-GGUF): https://huggingface.co/mradermacher/Euphoria-9B-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Euphoria-9B-GGUF
- Modelo base: https://huggingface.co/ProjectEuphoria/Euphoria-9B
- Dataset de continued pretraining: https://huggingface.co/datasets/ProjectEuphoria/Euphoria-Writing-Corpus-70M
- Dataset de SFT con razonamiento: https://huggingface.co/datasets/ProjectEuphoria/Euphoria-Creative-Writing-Reasoning-SFT-300k
- Pagina de descargas del autor: https://hf.tst.eu/model#Euphoria-9B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
