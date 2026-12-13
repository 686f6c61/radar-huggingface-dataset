# hridya423/gary-0.5b-youtube-comments

## Resumen

Gary 0.5B es un ajuste fino completo del modelo base Qwen2.5-0.5B (no la variante instruct) orientado a generar comentarios de YouTube a partir del titulo de un video y un tramo de "me gusta" esperado. Lo desarrolla el autor independiente hridya423 como parte del experimento divulgativo del video "I Trained an AI ONLY on 1,400,000 YouTube Comments", en el que un loro virtual llamado Gary "aprende a hablar" exclusivamente con comentarios reales de YouTube.

El modelo resuelve una tarea muy acotada: dado un prompt con el formato `Video: {titulo}` / `Likes: {tramo}` / `Comment:`, produce un comentario con el estilo y la longitud propios de la seccion de comentarios de YouTube. Se entreno en dos fases: un fine-tune supervisado (SFT) sobre unos 306.000 comentarios y despues DPO con pares extraidos del mismo video, donde un comentario con 25 o mas me gusta se considera preferido frente a uno con 0.

Es relevante como caso de estudio de ajuste fino de bajo coste y de alineacion con DPO sobre datos ruidosos de red social, no como modelo de proposito general. Con 494 millones de parametros y licencia Apache 2.0, es facil de ejecutar en hardware de consumo, pero su utilidad practica se limita a experimentacion, generacion creativa y analisis de estilo. El autor senala que la version de 3B entrenada con datos filtrados esta disponible por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B, no confirmada) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La base es Qwen2.5-0.5B en su variante base (no instruct), un transformer decoder-only denso de 494 millones de parametros. Sobre esa base se aplico un fine-tune completo (SFT) con aproximadamente 306.000 comentarios de YouTube, seguido de una fase de DPO (Direct Preference Optimization) construida con pares del mismo video: el comentario con 25 o mas me gusta actua como respuesta preferida y el comentario con 0 me gusta como respuesta rechazada.

El corpus original consta de 1.411.349 comentarios: dos datasets publicos de Hugging Face (de los usuarios AmaanP314 y akaruineko) mas 89.012 comentarios extraidos por el autor de videos populares de 2025-2026. Se descartaron otros dos datasets por estar corruptos y se filtraron URLs, spam de estafas e insultos. El autor indica que los datos eran mayoritariamente de tutoriales y noticias, lo que sesga el tono hacia lo cortes ("God bless you for sharing"). No se documentan innovaciones arquitectonicas propias: el interes esta en el pipeline de datos y en la fase DPO.

## Capacidades

- Generacion de texto breve con el registro, la puntuacion y el vocabulario de la seccion de comentarios de YouTube.
- Condicionamiento por titulo de video y por tramo de me gusta (`0`, `1-10`, `11-100`, `101-1K`, `1K-10K`, `10K+`), lo que permite pedir estilos de "comentario top" o de comentario ignorado.
- Generacion muestreada con temperatura y top-p ajustables (el autor sugiere temperatura 0.88 y top-p 0.92, max_new_tokens 44).
- Capacidad conversacional limitada: la etiqueta del Hub incluye `conversational`, pero el entrenamiento es de continuacion de prompt, no de dialogo multi-turno.
- No soporta tool calling ni function calling de forma nativa.
- No soporta razonamiento multi-paso ni modo thinking.
- No tiene vision ni audio: nunca ve el video, solo el titulo.
- Multilinguee limitado: solo ingles declarado; el base Qwen2.5 tiene cobertura mas amplia, pero el ajuste fino la reduce al dominio de comentarios en ingles.

## Casos de uso

- Generacion creativa de comentarios simulados: util para prototipos de interfaces, maquetas o demos que necesiten rellenar una seccion de comentarios ficticia con textos verosimiles a partir de titulos de video.
- Investigacion sobre estilos de interaccion en redes: permite estudiar que rasgos linguisticos correlacionan con recibir me gusta, comparando salidas para el tramo `0` frente al tramo `10K+` sobre el mismo titulo.
- Experimentacion con DPO: sirve como ejemplo reproducible de pipeline SFT + DPO sobre datos de preferencia implicita (me gusta como senal), util para docencia o para validar infraestructura de alineacion.
- Clasificacion y aumento de datos: se pueden generar comentarios sinteticos etiquetados por tramo de popularidad para aumentar datasets de deteccion de spam o de analisis de sentimiento, siempre con revision humana.
- Pruebas de robustez y seguridad: su tendencia a producir bromas, emojis, hechos inventados y ocasionalmente tacos lo convierte en un banco de pruebas para filtros de contenido y moderacion.
- Demostraciones y contenido divulgativo: encaja en charlas, videos o articulos que expliquen ajuste fino de LLM en hardware de consumo, dado su tamano reducido y su licencia permisiva.
- Generacion de variantes de titulos y ganchos: aunque no es su tarea principal, puede producir respuestas breves y coloquiales que inspiren copy para redes, con supervision editorial.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Precision en validacion DPO (elegir el comentario con mas me gusta en videos no vistos) | 78,8 % | Reportado por el autor, extraido del video |
| Test ciego con Claude como juez (distinguir comentario real top de comentario de Gary) | Gary enganó al juez en 4 de 25 casos (16 %) | Reportado por el autor, muestra pequena |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son metricas internas del experimento y no comparables con evaluaciones academicas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 1 GB para los pesos (494 M de parametros) mas overhead de activaciones y cache KV; con 2-3 GB de VRAM suele ser suficiente para secuencias cortas.
- En cuantizacion de 8 bits o 4 bits el modelo cabe holgadamente en GPUs integradas y en CPU; no se publican ficheros GGUF oficiales, por lo que habria que convertirlos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o incluso CPU para inferencia por lotes pequenos; A100/H100 no aportan ventaja significativa por el tamano del modelo.
- Cabe en GPU de consumo y en muchos portatiles; tambien en Apple Silicon mediante MPS.
- Opciones de despliegue: transformers (referencia del autor), llama.cpp/Ollama tras conversion a GGUF, vLLM y TGI para servir en lote (compatibles con la arquitectura Qwen2).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera generacion de decenas de tokens por segundo en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gary 0.5B (este modelo) | 494 M | no disponible | Comentarios de YouTube (SFT + DPO) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-0.5B (base) | 494 M | no disponible en esta ficha | Modelo base generalista | Apache 2.0 | Hugging Face, ampliamente usado |
| Gary 3B | no disponible en esta ficha | no disponible | Comentarios de YouTube con datos filtrados | no disponible en esta ficha | Hugging Face (hridya423/gary-3b-youtube-comments) |
| Modelos instruct pequenos de proposito general (p. ej. Qwen2.5-0.5B-Instruct) | 494 M | no disponible en esta ficha | Asistente general | Apache 2.0 | Hugging Face |

La comparacion relevante es con el propio base Qwen2.5-0.5B: Gary sacrifica capacidades generales y multilingues a cambio de especializacion estilistica. Frente a modelos instruct del mismo tamano, no compite en seguimiento de instrucciones ni en codigo. No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo escribe como una seccion de comentarios: esperar bromas, emojis, hechos inventados y tacos ocasionales. No es apto para producir contenido factual.
- Nunca ve el video, solo el titulo, por lo que sus comentarios pueden ser irrelevantes o erroneos respecto al contenido real.
- Sesgo de dominio: los datos provenian sobre todo de tutoriales y noticias, lo que produce un tono educado y poco representativo de otras comunidades.
- Riesgo alto de alucinacion: inventa anecdotas, cifras y referencias con naturalidad.
- Solo ingles declarado; el rendimiento en castellano no esta documentado y probablemente sea pobre.
- El autor advierte explicitamente que es para diversion y experimentos, no para publicar comentarios falsos; usarlo para astroturfing o manipulacion vulnera las normas de las plataformas y puede tener implicaciones legales.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado y sobre los datos de origen recae en el usuario.
- Modelo con 0 descargas y 0 me gusta en el Hub: sin validacion externa ni mantenimiento conocido; la fecha de creacion indicada (2026-12-13) resulta anomala y conviene verificarla.
- No se publican ficheros GGUF ni cuantizaciones oficiales, lo que anade trabajo de conversion para despliegue ligero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hridya423/gary-0.5b-youtube-comments
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Version 3B del mismo autor: https://huggingface.co/hridya423/gary-3b-youtube-comments
- Video del experimento: https://youtu.be/ugrnU_1MTFY
- Dataset de comentarios (AmaanP314): no disponible la URL exacta en la informacion proporcionada
- Dataset de comentarios (akaruineko): no disponible la URL exacta en la informacion proporcionada
