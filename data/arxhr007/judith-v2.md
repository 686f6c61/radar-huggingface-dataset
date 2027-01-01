# arxhr007/judith-v2

## Resumen

judith-v2 es un modelo de decisión en inglés desarrollado por el usuario arxhr007, especializado en tareas de clasificación zero-shot como enrutamiento, triaje, guardrails o moderación de contenido. Se trata de un fine-tune de vela3.1-fast (KR Labs y vLLM Semantic Router, Apache-2.0), que a su vez se construye sobre UltraBERT-380M del DMIS Lab. El modelo recibe un texto o JSON y un conjunto de preguntas tipadas (`choice`, `noul` y `score`) y responde a todas en una sola pasada, devolviendo una probabilidad calibrada para cada respuesta.

Con 380 millones de parámetros y una ventana de 16.384 tokens, judith-v2 está pensado para ejecutarse en GPU de portátil (aproximadamente 40 ms por texto corto) y para sustituir llamadas a modelos generativos en tareas de decisión acotada donde la latencia y el coste son críticos. Su relevancia actual radica en que ofrece un enfoque especializado frente a modelos generalistas para problemas de enrutamiento y clasificación en producción, con documentación abierta y resultados comparados frente a un modelo público equivalente (Laya).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder basado en UltraBERT-380M, con marcadores de layout y cabeza de puntuación (ver sección de arquitectura) |
| Parámetros totales | 380.436.225 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 16.384 tokens en una sola pieza |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `judith`) |

## Arquitectura y entrenamiento

judith-v2 hereda la arquitectura de vela3.1-fast, que a su vez deriva de UltraBERT-380M: un modelo encoder con marcadores de layout (marker tokens) para estructurar entradas y una cabeza de puntuación compartida. La modificación principal introducida por el autor respecto al modelo base es que las opciones de una pregunta `choice` comparten posiciones, de modo que el orden de las opciones no puede afectar el resultado. También se ha recalculado la calibración.

El entrenamiento se realizó como un fine-tune adicional de 8,2 horas sobre una GPU de portátil, con 461.046 casos de decisión recastados como preguntas tipadas a partir de datasets públicos. La mezcla de datos incluye: tasksource (typed decisions, en inglés, con alrededor de 570 etiquetas de tarea limitadas por fuente), AG News, DBpedia, Yahoo Answers, Web of Science, CLINC150, Bitext customer support, tickets de soporte (Tobi-Bueck customer-support-tickets, cngchis/Support-Ticket-Router), conjuntos de spam y phishing (SMS spam, Enron, CEAS-08, TREC-05/06, Ling, phishing collections), conjuntos de jailbreak y prompt injection (deepset, neuralchemy, SPML, In-The-Wild Jailbreak Prompts, PromptShield, WildGuardMix), datos de sentimiento y emoción (Yelp, IMDB, Amazon reviews, GoEmotions, TweetEval, SemEval-2018, EmpatheticDialogues), inferencia y relevancia (MultiNLI, PAWS, STS-B, SQuAD v2, BoolQ, HotpotQA, ARC, OpenBookQA, CommonsenseQA, MS MARCO) y documentos largos de 500 a 13.500 tokens (CUAD, LEDGAR, artículos de Wikipedia, HotpotQA). Parte del corpus incluye preguntas sí/no formuladas en ambos sentidos ("¿Es esto spam?" frente a "¿Es este un correo legítimo?"). No se menciona en la información disponible el uso de RLHF o DPO.

## Capacidades

- Clasificación zero-shot con varias preguntas simultáneas en una sola pasada.
- Tres tipos de pregunta: `choice` (elección entre varias opciones, con probabilidad por opción), `noul` (sí/no con probabilidad de "sí") y `score` (niveles ordenados).
- Enrutamiento y triaje: asignación a equipos, colas o categorías (por ejemplo, billing, soporte técnico, ventas).
- Detección de spam, phishing y contenido dañino como tarea de clasificación; guardrails y moderación de contenido.
- Respuesta a preguntas de inferencia y relevancia (NLI, parafraseo, similitud, QA extractivo).
- Clasificación de sentimiento, emoción, temas y puntuaciones por niveles.
- Entrada estructurada en formato JSON además de texto plano.
- Documentos largos procesados en una única pieza (hasta 16.384 tokens).
- No incluye razonamiento multi-paso ni generación de texto libre; no es un modelo conversacional.
- El paquete `judith` puede convertir imágenes, grabaciones y vídeo a texto antes de la inferencia, aunque el modelo en sí solo lee inglés.

## Casos de uso

- Enrutamiento de correo de soporte: el modelo clasifica cada correo entrante entre billing, soporte técnico o ventas con probabilidad asociada; con 16.384 tokens de contexto puede incluir el hilo completo en una sola llamada, reduciendo la latencia frente a modelos generativos.
- Triaje de tickets de ayuda: clasificación en colas y niveles de prioridad (pregunta `score`) en una sola pasada, adecuada para volúmenes altos donde 40 ms por texto en GPU de portátil resulta viable.
- Guardrails y moderación de contenido: detección de jailbreaks, prompt injection y contenido dañino como clasificación `noul`; útil como filtro rápido en pipelines previos a un LLM generador.
- Filtro de spam y phishing: clasificación de correos o SMS; el modelo advierte que no sustituye a un filtro de phishing especializado y falla con estafas sin vocabulario típico.
- Análisis de sentimiento y temas en reseñas: clasificación de reviews de Amazon, Yelp, IMDB y similares, con etiquetas de emoción y sentimiento en la misma llamada.
- Clasificación de documentos largos: contratos, artículos de Wikipedia o informes de hasta 13.500 tokens, para categorización de cláusulas o temas sin trocear el documento.
- Router semántico en stacks RAG o de agentes: decisión de qué herramienta, índice o modelo invocar según el tipo de consulta, con probabilidades calibradas configurables por umbrales.

## Benchmarks y rendimiento

Resultados publicados por el autor (porcentaje de acierto medio sobre los conjuntos) frente a Laya, un modelo abierto para la misma tarea. En negrita los casos donde la diferencia es estadísticamente significativa.

| Benchmark | judith-v2 | Laya |
|---|---|---|
| Textos nuevos publicados después del 4 de diciembre de 2026 (9 conjuntos) | **70,6** | 60,2 |
| Documentos largos nuevos (4 conjuntos) | 63,6 | 58,7 |
| Pruebas cortas públicas: spam, temas, intenciones, tickets, guardrails (18 conjuntos) | **76,5** | 70,2 |
| Elección entre 5 y 77 opciones | **96,6** | 67,2 |
| Preguntas sí/no formuladas al revés | **80,0** | 31,8 |

Advertencias publicadas junto a los resultados: el test de opciones (Banking77) puede haber sido visto por el modelo base del que parte este, y los textos nuevos son posteriores a todos los datos de entrenamiento. El detalle por conjunto está en [docs/results.md](https://github.com/arxhr007/judith/blob/main/docs/results.md).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada; con 380 millones de parámetros y pesos en safetensors el tamaño del repo es de 0,8 GB, por lo que en fp32 ocuparía aproximadamente 1,5 GB y en fp16 alrededor de 0,76 GB.
- GPU recomendadas: no se enumeran modelos concretos; el autor indica que el modelo se entrenó en una GPU de portátil y se ejecuta en GPU de portátil con unos 40 ms por texto corto.
- Compatibilidad con GPU de consumo: sí, según la referencia del autor a GPU de portátil; no se especifican modelos concretos (RTX 4090, etc.).
- Despliegue: el autor documenta la librería `judith` (Python 3.10+, PyTorch 2.4+); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia estimada: aproximadamente 40 ms por texto corto en una GPU de portátil, para una pasada con todas las preguntas incluidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (según tabla del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| judith-v2 | 380,4 M | 16.384 tokens | 70,6 en textos nuevos; 76,5 en pruebas cortas | Apache-2.0 (sujeto a revisión de licencias de datos) | Hugging Face (arxhr007/judith-v2) |
| Laya | No disponible | No disponible | 60,2 en textos nuevos; 70,2 en pruebas cortas | No disponible | Repositorio abierto en GitHub (NandhaKishorM/laya) |
| vela3.1-fast (modelo base) | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face (vllm-sr/vela3.1-fast) |

## Limitaciones y advertencias

- Sobreconfianza en distribuciones nuevas: el autor advierte que deberían acertar el 90 % de las respuestas aceptadas por defecto, pero en datos nuevos se obtiene aproximadamente un 83 % en textos cortos y un 64 % en documentos largos; recomienda fijar umbrales propios con `fit_thresholds` antes de automatizar.
- Puntos débiles documentados: secciones de periódico (57 % de acierto), tickets de soporte con muchas colas similares (39 %), preguntas de tipo "¿hay un X en algún lugar del documento?" (60-65 %), y valoraciones con niveles como 1 a 5 estrellas (45 % exacto).
- No es un filtro de phishing autónomo: falla con estafas que no usan el vocabulario habitual.
- Solo lee inglés; no razona en varios pasos y solo conoce lo que aparece en el texto.
- Licencias de datos: varios conjuntos son no comerciales (Tobi-Bueck, CC BY-NC 4.0), uno prohíbe versiones modificadas (UniqueData email spam, CC BY-NC-ND 4.0, 82 casos), otros son share-alike (SQuAD, HotpotQA, BoolQ, Dolly, DBpedia) y muchos no tienen licencia declarada; el autor admite que el efecto legal de estas condiciones sobre los pesos es discutido y recomienda revisar la lista antes de uso comercial.
- La licencia Apache-2.0 del modelo no modifica las condiciones de los datos de origen.
- Riesgo de alucinación no aplicable en sentido generativo (el modelo no genera texto libre), pero la calibración de probabilidades puede no corresponder a la tasa de acierto real en dominios distintos a los de entrenamiento.

## Enlaces

- [Hugging Face: arxhr007/judith-v2](https://huggingface.co/arxhr007/judith-v2)
- [Repositorio GitHub de Judith](https://github.com/arxhr007/judith)
- [Resultados completos](https://github.com/arxhr007/judith/blob/main/docs/results.md)
- [Modelo base: vllm-sr/vela3.1-fast](https://huggingface.co/vllm-sr/vela3.1-fast)
- [UltraBERT-380M (DMIS Lab)](https://huggingface.co/dmis-lab/UltraBERT-380M)
- [Laya, modelo abierto comparable](https://github.com/NandhaKishorM/laya)
- [judith-ml-v2 (variante multilingüe)](https://huggingface.co/arxhr007/judith-ml-v2)
