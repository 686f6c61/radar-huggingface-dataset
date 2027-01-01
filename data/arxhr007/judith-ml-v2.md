# arxhr007/judith-ml-v2

## Resumen

judith-ml-v2 es un modelo de decisión multilingüe de tipo encoder, afinado a partir de jhu-clsp/mmBERT-base (Center for Language and Speech Processing, Universidad Johns Hopkins), desarrollado por Aaron Thomas (arxhr007). Su función no es generar texto, sino responder preguntas tipadas (`choice`, `noul`/sí-no y `score`) sobre un texto o un JSON de entrada en una sola pasada, devolviendo una probabilidad calibrada para cada opción. Está diseñado para enrutamiento de tickets, tría de correo, controles de seguridad (guardrails) y clasificación zero-shot.

El modelo cubre 23 idiomas según los metadatos del Hub y se entrenó con 614.363 casos de decisión procedentes de conjuntos de datos públicos reencuadrados como preguntas tipadas. Con 308.720.641 parámetros y un repositorio de 0,7 GB, está pensado para desplegarse en hardware modesto: el propio autor indica que el ajuste se realizó durante 4,6 horas en la GPU de un portátil. Su relevancia actual radica en que ofrece una alternativa abierta, ligera y multilingüe a los clasificadores zero-shot de gran tamaño para decisiones operativas de baja latencia.

La arquitectura sigue el esquema de marcadores de vela3.1-fast y requiere la librería `judith` (Python 3.10+, PyTorch 2.4+). El modelo lee únicamente texto; la librería puede convertir previamente imágenes, audio y vídeo a palabras, pero el modelo en sí no procesa otras modalidades ni razona en varios pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-base, afinado) con esquema de tokens marcadores al estilo de vela3.1-fast |
| Parametros totales | 308.720.641 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (se han probado documentos de 500 a 13.500 tokens; rendimiento lento en textos muy largos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 23: ar, bg, zh, nl, en, fr, de, el, hi, id, it, ja, ko, pl, pt, ru, es, sw, ta, th, tr, ur, vi (las preguntas y opciones se escriben en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

judith-ml-v2 parte de mmBERT-base, un encoder multilingüe entrenado primero por inferencia en 29 idiomas. Sobre esa base se ha afinado durante 4,6 horas en la GPU de un portátil con 614.363 casos de decisión, todos formulados como preguntas tipadas. El diseño emplea tokens marcadores para codificar pregunta y opciones, siguiendo el enfoque de vela3.1-fast. No se menciona en la información disponible el uso de RLHF, DPO u otras técnicas de alineación por preferencias.

Los datos de entrenamiento provienen de conjuntos públicos reencuadrados: la mezcla general de `tasksource/tasksource-jev-typed-decisions` (unas 570 etiquetas de tarea en inglés y 151 en otros idiomas), clasificación de temas e intenciones (AG News, DBpedia, Yahoo Answers, Web of Science, CLINC150, Bitext customer support, tickets de Tobi-Bueck y cngchis), correo y seguridad (SMS spam, email spam de UniqueData, Enron, CEAS-08, TREC-05/06, Ling, colecciones de phishing, Civil Comments y conjuntos de jailbreak e inyección de prompt como deepset, neuralchemy, SPML, In-The-Wild Jailbreak Prompts, PromptShield y WildGuardMix), sentimiento y emociones (Yelp, IMDB, Amazon reviews, GoEmotions, TweetEval, SemEval-2018, EmpatheticDialogues), inferencia y relevancia (MultiNLI, PAWS, STS-B, SQuAD v2, BoolQ, HotpotQA, ARC, OpenBookQA, CommonsenseQA, MS MARCO), documentos largos de 500 a 13.500 tokens (CUAD, LEDGAR, Wikipedia, HotpotQA) y otros idiomas mediante pares de inferencia traducidos (XNLI, MTOP, SIB-200, TyDi QA, MLSUM, decisions-de y traducciones automáticas de casos propios en inglés).

## Capacidades

- Clasificación zero-shot con tres tipos de pregunta: `choice` (elección entre varias opciones), `noul` (sí/no) y `score` (niveles ordenados).
- Respuesta a varias preguntas en una sola pasada sobre el mismo texto, con probabilidad por cada respuesta.
- Entrada de texto plano o JSON, con preguntas y criterios escritos en inglés y texto en cualquiera de los 23 idiomas soportados.
- Enrutamiento y tría: asignación de mensajes, tickets o correos a equipos y categorías.
- Detección de spam, phishing, jailbreak e inyección de prompt dentro de un flujo de guardrails.
- Análisis de sentimiento, emoción e inferencia (NLI, relevancia, QA de respuesta corta) como casos reencuadrados a preguntas tipadas.
- Procesamiento de documentos largos (hasta 13.500 tokens en las pruebas del autor), aunque con latencia alta.
- No soporta tool calling, agentes ni razonamiento multi-paso; solo juzga sobre lo que aparece en el texto.
- Soporte miltimodial indirecto: la librería `judith` puede convertir imágenes, grabaciones y vídeo a texto antes de la inferencia.

## Casos de uso

- Enrutamiento de tickets de soporte multilingüe: recibir un mensaje en alemán, español o hindi y asignarlo a facturación, soporte técnico o ventas mediante una pregunta `choice` con criterios en inglés; su entrenamiento con Bitext, Tobi-Bueck y cngchis lo hace adecuado para este escenario.
- Triage de correo y bandejas compartidas: clasificar entradas de correo en categorías operativas y marcar sospecha de phishing, spam o inyección de prompt con preguntas `noul`, evaluando cada mensaje por separado para evitar que se diluya la señal.
- Guardrails en aplicaciones de chat: comprobar si una entrada de usuario contiene un intento de jailbreak o inyección de prompt antes de pasarla a un LLM generativo, usando las colecciones de seguridad con las que se entrenó.
- Moderación de reseñas y comentarios: clasificar reseñas de aplikaciones o comercio electrónico por tema, sentimiento y emoción con una única llamada que agrupa varias preguntas.
- Clasificación documental en contratos y artículos: etiquetar cláusulas o secciones de documentos largos (CUAD, LEDGAR, Wikipedia) mediante preguntas `choice` sobre el texto completo, teniendo en cuenta la latencia en entradas muy extensas.
- Filtrado previo en pipelines RAG: evaluar la relevancia de un fragmento respecto a una consulta con preguntas `noul` o `score` antes de construir el contexto del generador, aprovechando su entrenamiento en MS MARCO, SQuAD v2 y BoolQ.
- Tareas de inferencia y coherencia en 23 idiomas: comprobar si una afirmación se sigue de una premisa o si dos textos son equivalentes, útil en validación de traducciones y control de calidad de contenido multilingüe.
- Clasificación de noticias y temas: asignar secciones o tópicos a artículos y publicaciones en varios idiomas mediante etiquetas definidas en inglés.

## Benchmarks y rendimiento

Porcentaje de acierto medio sobre los conjuntos de prueba, comparado con el modelo multilingüe de Laya (en negrita donde la diferencia es estadísticamente significativa según el autor):

| Conjunto de evaluación | judith-ml-v2 | Laya |
|---|---|---|
| Secciones de noticias y reseñas de apps publicadas después del 4 de diciembre de 2026 (44 conjuntos) | **65,9** | 50,1 |
| Documentos largos nuevos en 12 idiomas (12 conjuntos) | **64,2** | 53,8 |
| Intenciones, inferencia y reseñas de apps en hasta 16 idiomas (75 conjuntos) | **66,9** | 48,6 |

Resultados adicionales declarados por el autor: en preguntas sí/no nuevas, alrededor del 81 % de las respuestas aceptadas por defecto fueron correctas en textos cortos y el 68 % en textos largos, frente al 90 % esperado; en valoraciones de 1 a 5 estrellas, el 42 % de las respuestas fueron exactas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,7 GB en safetensors con 308,7 M de parámetros, por lo que la inferencia en precisión completa ronda 1,3 GB de pesos; no se especifican cifras de VRAM oficiales.
- GPU recomendadas: no disponible. El autor indica que el ajuste se hizo en la GPU de un portátil, lo que sugiere que cualquier GPU consumer con un par de GB libres es suficiente para inferencia.
- Cabe en GPU consumer: sí, previsiblemente en cualquier RTX con más de 2 GB de VRAM; no se dan modelos concretos.
- Opciones de despliegue: la librería oficial `judith` (Python 3.10+, PyTorch 2.4+) es la vía documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 12.000 tokens tardan 1,4 segundos en la GPU de un portátil y más de un minuto en CPU. No se da throughput para textos cortos.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Rendimiento en los conjuntos del autor |
|---|---|---|---|---|---|
| judith-ml-v2 | 308,7 M | 23 | No disponible (probado hasta 13.500 tokens) | Apache-2.0 | 65,9 / 64,2 / 66,9 |
| Laya (multilingüe) | No disponible | No disponible | No disponible | No disponible | 50,1 / 53,8 / 48,6 |
| judith-v2 | No disponible | Inglés (según la model card) | No disponible | No disponible | No disponible |
| jhu-clsp/mmBERT-base (base) | No disponible | 29 idiomas de entrenamiento | No disponible | MIT | No disponible (no es un modelo de decisión) |

judith-v2 es la variante en inglés del mismo proyecto; el autor recomienda usar `judith.Router` para enviar cada texto al modelo adecuado según el idioma. Laya es un modelo abierto multilingüe para la misma tarea, según la model card.

## Limitaciones y advertencias

- Puede pasar por alto una frase maliciosa entre muchas inocuas: en una prueba, la probabilidad de phishing bajó de 0,96 para la frase aislada a 0,23 tras añadir treinta frases inocuas. Conviene evaluar cada mensaje por separado.
- No es un filtro anti-phishing autónomo.
- Exceso de confianza en preguntas sí/no nuevas: con los umbrales por defecto, el 81 % de las respuestas aceptadas fueron correctas en textos cortos y el 68 % en textos largos, por debajo del 90 % esperado. Ajustar umbrales con `fit_thresholds`.
- Las preguntas de tipo `score` (por ejemplo, estrellas de 1 a 5) son su punto débil: 42 % de exactitud.
- Lento en textos muy largos: 12.000 tokens tardan 1,4 s en GPU de portátil y más de un minuto en CPU.
- Solo lee texto; no razona en varios pasos y únicamente conoce lo que aparece en la entrada.
- Las preguntas y opciones deben escribirse en inglés; solo el texto puede estar en los otros idiomas.
- Riesgo de alucinación y sesgos: no se detallan sesgos específicos en la información disponible.
- Licencias de los datos de entrenamiento: varios conjuntos son no comerciales (Tobi-Bueck, CC BY-NC 4.0), uno impide obras derivadas (UniqueData email spam, CC BY-NC-ND 4.0, 82 casos), otros son share-alike (SQuAD, HotpotQA, BoolQ, Dolly, DBpedia) y muchos no declaran licencia o no se verificaron (colección tasksource). La consecuencia legal para los pesos entrenados no está resuelta; revisar la lista antes de uso comercial.
- El propio modelo tiene licencia Apache-2.0, pero las partes de terceros mantienen sus licencias (ver NOTICE).
- En producción, los umbrales de decisión deben calibrarse y las decisiones sensibles requieren revisión humana o un segundo filtro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arxhr007/judith-ml-v2
- Repositorio, guía y resultados completos: https://github.com/arxhr007/judith
- Resultados completos: https://github.com/arxhr007/judith/blob/main/docs/results.md
- Variante en inglés judith-v2: https://huggingface.co/arxhr007/judith-v2
- Modelo base mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo de referencia del esquema de marcadores vela3.1-fast: https://huggingface.co/vllm-sr/vela3.1-fast
- Laya (modelo comparable): https://github.com/NandhaKishorM/laya
- Autor: https://github.com/arxhr007
- Dataset de mezcla general: https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions
