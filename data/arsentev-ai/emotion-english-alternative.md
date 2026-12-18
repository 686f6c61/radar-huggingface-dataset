# arsentev-ai/emotion-english-alternative

## Resumen

`emotion-english-alternative` es un modelo de clasificacion de emociones en texto en ingles desarrollado por Evgenii Arsentev (arsentev-ai). Clasifica cada texto en las seis emociones basicas de Ekman mas una clase neutra: anger, disgust, fear, joy, neutral, sadness y surprise. Se presenta explicitamente como una alternativa abierta y comercialmente utilizable a `j-hartmann/emotion-english-distilroberta-base`, cuyo uso comercial no esta cubierto por una licencia clara.

El modelo es un fine-tuning de `answerdotai/ModernBERT-base` (Apache-2.0), con aproximadamente 149,6 millones de parametros y pesos en formato safetensors. Se entreno sobre GoEmotions (Apache-2.0), el split en ingles de XED (CC BY 4.0) y frases sinteticas, lo que permite publicar los pesos bajo Apache-2.0. Mantiene exactamente las mismas siete etiquetas y la misma llamada `pipeline("text-classification", ...)` que el modelo de j-hartmann, de modo que la migracion se reduce a cambiar el identificador del modelo.

Su relevancia practica es doble: por un lado ofrece una ruta legalmente limpia para uso comercial en analisis de sentimiento emocional; por otro, reporta un Macro-F1 superior al del modelo original en cuatro de los cinco conjuntos de evaluacion publicos (GoEmotions, tweet_eval, MELD y DailyDialog), quedando por detras solo en dair-ai/emotion, un dataset sobre el que el modelo original fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atencion de contexto largo y capas rotatorias), fine-tuning de `answerdotai/ModernBERT-base` |
| Parametros totales | 149.610.247 (~150M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base ModernBERT soporta contexto largo, pero la ficha no declara el valor exacto) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF, ONNX ni cuantizaciones oficiales) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 (uso comercial permitido) |
| Formato de pesos | safetensors |
| Tarea | text-classification (clasificacion de emociones, 7 clases) |
| Libreria / version | transformers >= 4.48, Python 3.10+ |
| Tamano del repositorio | 0,6 GB |
| Etiquetas | anger, disgust, fear, joy, neutral, sadness, surprise |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer de la familia ModernBERT que sustituye la atencion clasica por atencion rotatoria con RoPE y combina capas de atencion global y local para manejar contextos largos con eficiencia computacional. Sobre esa base se anade una cabeza de clasificacion de secuencia con siete salidas correspondientes a las emociones de Ekman mas la clase neutra.

El entrenamiento se realizo con datos de tres fuentes: el dataset GoEmotions de Google Research (configuracion simplificada, licencia Apache-2.0), el split en ingles del corpus XED de Helsinki-NLP (licencia CC BY 4.0) y frases sinteticas generadas para ampliar la cobertura. La model card no detalla el numero total de tokens de entrenamiento, la composicion exacta del conjunto sintetico, la funcion de perdida ni si se aplicaron tecnicas de balanceo de clases o calibracion de umbrales. Tampoco se documenta el uso de RLHF o DPO, algo poco habitual en un modelo discriminativo de clasificacion.

La innovacion principal no es arquitectonica sino de licenciamiento y compatibilidad: reproduce la interfaz y el orden de etiquetas de `j-hartmann/emotion-english-distilroberta-base` con pesos entrenados desde cero sobre datos de licencia permisiva, lo que elimina la ambiguedad legal del modelo de referencia para productos comerciales.

## Capacidades

- Clasificacion de texto en ingles en siete clases de emocion: anger, disgust, fear, joy, neutral, sadness y surprise.
- Compatibilidad directa con el pipeline `text-classification` de transformers y con la API de `j-hartmann/emotion-english-distilroberta-base` (mismas etiquetas y mismo orden).
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y con endpoints de Hugging Face (tag `endpoints_compatible`).
- Procesamiento de texto corto y medio (publicaciones de Twitter, comentarios de Reddit, turnos de dialogo).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni uso como agente: es un modelo puramente discriminativo.
- Capacidad multilingue limitada al ingles; no se declaran capacidades en otros idiomas.

## Casos de uso

- Moderacion de comunidades en linea: clasificar comentarios de foros y redes sociales en las siete emociones para priorizar revision humana de mensajes con alta probabilidad de anger o disgust, usando el modelo como filtro previo en un pipeline de moderacion.
- Analisis de sentimiento emocional en redes sociales: procesar tuits y publicaciones de Reddit para medir la distribucion de emociones por campana, marca o evento, aprovechando el rendimiento reportado sobre tweet_eval (Macro-F1 0,757).
- Atencion al cliente automatizada: etiquetar el tono emocional de tickets y conversaciones de soporte para enrutar casos de frustracion o anger a agentes senior o a colas prioritarias.
- Analisis de conversaciones de dialogo: clasificar turnos de dialogo en sistemas de analisis de calidad (call centers, asistentes conversacionales) usando el modelo sobre los datasets de dialogo evaluados (MELD, DailyDialog).
- Investigacion en psicologia computacional y ciencias sociales: anotar corpus en ingles con emociones de Ekman de forma reproducible y con licencia Apache-2.0, evitando restricciones de uso derivadas de modelos sin licencia clara.
- Monitorizacion de salud mental en foros: detectar senales de sadness o fear en comunidades de apoyo para activar protocolos de intervencion, siempre con supervision humana y cumplimiento de privacidad.
- Clasificacion por lotes en produccion: integrar el modelo en servicios de inferencia (TEI, endpoints de Hugging Face) para etiquetar grandes volumenes de texto con un modelo de 150M de parametros, adecuado para despliegue en CPU o GPU de gama media.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Dataset (split test) | Macro-F1 | Accuracy |
|---|---|---|
| GoEmotions (simplified) | 0,538 | 0,644 |
| tweet_eval (emotion) | 0,757 | 0,759 |
| MELD | 0,368 | 0,503 |
| DailyDialog | 0,305 | 0,631 |
| dair-ai/emotion (split) | 0,679 | 0,736 |

La model card afirma que el modelo supera a `j-hartmann/emotion-english-distilroberta-base` en Macro-F1 en cuatro de los cinco conjuntos (GoEmotions, tweet_eval, MELD y DailyDialog) y queda por detras en dair-ai/emotion, dataset sobre el que el modelo original fue entrenado. Los valores concretos del modelo de referencia no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32 para los pesos (149,6M de parametros), alrededor de 0,3 GB en fp16/bf16; el consumo real depende del tamano de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluidas RTX 3060, RTX 4090 o GPUs integradas con soporte CUDA; tambien es viable en CPU para cargas por lotes moderadas.
- Cabe en GPU consumer: si, con amplio margen, incluso en GPUs de gama baja o en Apple Silicon via MPS.
- Opciones de despliegue: transformers (>= 4.48), Text Embeddings Inference (TEI), endpoints de Hugging Face, y servidores de inferencia compatibles con el pipeline de clasificacion de transformers. No se documentan conversiones a GGUF ni soporte en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 tweet_eval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arsentev-ai/emotion-english-alternative` | ~150M | no disponible | 0,757 | Apache-2.0 | Hugging Face, safetensors |
| `j-hartmann/emotion-english-distilroberta-base` | no disponible en la informacion | no disponible | no disponible en la informacion (el autor afirma que es inferior) | sin licencia declarada (uso comercial no cubierto) | Hugging Face |
| `answerdotai/ModernBERT-base` (modelo base) | ~149M | no disponible | no aplica (no es clasificador de emociones) | Apache-2.0 | Hugging Face |

La comparativa se limita a estos modelos porque la informacion proporcionada solo menciona explicitamente al modelo de j-hartmann como alternativa y a ModernBERT-base como base. No se dispone de datos de otros clasificadores de emociones en ingles en la fuente consultada.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta evaluado ni declarado.
- El Macro-F1 en MELD (0,368) y DailyDialog (0,305) es bajo, lo que indica dificultades en texto conversacional y en clases poco representadas; conviene validar el modelo en el dominio concreto antes de usarlo en produccion.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- Riesgo de sesgo: al entrenarse sobre GoEmotions, XED y frases sinteticas, puede heredar sesgos de esos corpus (predominio de texto de redes sociales, sesgos demograficos y culturales del ingles estadounidense).
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea en textos sarcasticos, ironicos o ambiguos, frecuentes en Twitter y Reddit.
- No se documentan la longitud maxima de contexto efectiva, el numero de tokens de entrenamiento ni la composicion del conjunto sintetico, lo que dificulta reproducir el entrenamiento.
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo se distribuye sin garantias y sin soporte del autor; para entornos regulados conviene auditar el comportamiento en el dominio de aplicacion.
- No hay cuantizaciones oficiales ni soporte documentado en llama.cpp u Ollama, por lo que el despliegue en entornos sin Python/transformers requiere trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arsentev-ai/emotion-english-alternative
- Repositorio de codigo y evaluacion: https://github.com/arsentev-ai/emotion-english-alternative
- Changelog: https://github.com/arsentev-ai/emotion-english-alternative/blob/main/CHANGELOG.md
- DOI Zenodo: https://doi.org/10.5281/zenodo.25379591
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Modelo de referencia: https://huggingface.co/j-hartmann/emotion-english-distilroberta-base
- Dataset GoEmotions: https://huggingface.co/datasets/google-research-datasets/go_emotions
- Corpus XED: https://github.com/Helsinki-NLP/XED
