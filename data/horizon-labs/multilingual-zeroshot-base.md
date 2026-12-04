# Horizon-Labs/multilingual-zeroshot-base

## Resumen

Horizon-Labs/multilingual-zeroshot-base es un clasificador de texto multilingue de tipo zero-shot desarrollado por Horizon Labs. Se construye sobre mmBERT-base (jhu-clsp/mmBERT-base), una variante multilingue de la arquitectura ModernBERT, y se afina como modelo de inferencia de lenguaje natural (NLI) para permitir clasificar texto en cualquier conjunto de etiquetas definido por el usuario sin necesidad de entrenamiento adicional. Con 307.531.778 parametros, ocupa un punto intermedio entre alternativas pequenas y grandes del ecosistema zero-shot.

El modelo resuelve el problema de la clasificacion de texto flexible en mas de 30 idiomas: el texto de entrada puede estar en cualquiera de los idiomas soportados, mientras que las etiquetas y la plantilla de hipotesis se mantienen en ingles. Es compatible con el pipeline `zero-shot-classification` de transformers, igual que facebook/bart-large-mnli, pero con una ventana de contexto de 8k tokens (afinado hasta 1.024 tokens) y un tamano reducido que permite su despliegue en CPU y en el navegador mediante ONNX y transformers.js.

Su relevancia actual reside en tres factores: licencia Apache-2.0 limpia para uso comercial (entrenado solo con datos que permiten uso comercial, sin XNLI ni ANLI), soporte de 30+ idiomas y un formato ligero que incluye pesos ONNX para inferencia en el navegador. Ademas, forma parte de la coleccion de modelos abiertos de Horizon Labs orientada a guardas de entrada/salida para agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (mmBERT, multilingue) |
| Parametros totales | 307.531.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (afinado hasta 1.024 tokens) |
| Tipos de cuantizacion | ONNX incluido (CPU y navegador); cuantizaciones adicionales no disponibles |
| Idiomas soportados | 30+ idiomas: en, de, fr, es, pt, it, nl, pl, ru, uk, cs, tr, ar, fa, he, hi, bn, zh, ja, ko, vi, id, th, sw, el |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT en su variante multilingue mmBERT, un transformer encoder con atencion eficiente y soporte nativo de secuencias largas. Se afina como modelo NLI: para cada etiqueta candidata, puntua si el texto implica la hipotesis "This example is {label}." (o la plantilla configurada por el usuario). Las etiquetas de salida son `not_entailment` (0) y `entailment` (1), lo que permite tanto clasificacion de etiqueta unica como multi-etiqueta.

El entrenamiento utiliza los datasets nyu-mll/multi_nli, stanfordnlp/snli, alisawuffles/WANLI y un dataset sintetico propio (Horizon-Labs/multilingual-zeroshot-synthetic). La model card destaca que se entrenó exclusivamente con datos que permiten uso comercial, excluyendo XNLI, ANLI y otros conjuntos con licencias no comerciales. Los datos sinteticos incluyen taxonomias genericas de etiquetas (temas, secciones de noticias, topicos de preguntas, emociones, sentimiento) cuyos nombres solapan con los conjuntos de evaluacion de algunos benchmarks, lo que la model card advierte explicitamente al interpretar los resultados.

## Capacidades

- Clasificacion de texto zero-shot con etiquetas arbitrarias definidas por el usuario, sin entrenamiento adicional.
- Clasificacion multi-etiqueta (`multi_label=True`) para casos en los que varias etiquetas aplican simultaneamente.
- Soporte de plantillas de hipotesis personalizables (`hypothesis_template`) para adaptar la tarea.
- Inferencia NLI directa mediante pipeline `text-classification` con `text` y `text_pair`.
- Cobertura multilingue de 30+ idiomas en el texto de entrada; etiquetas y plantillas en ingles.
- Contexto de hasta 8.192 tokens (afinado hasta 1.024), adecuado para documentos y conversaciones largas.
- Inferencia en CPU y en navegador gracias a los pesos ONNX y transformers.js.
- Integracion con el ecosistema transformers y endpoints compatibles.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar mensajes entrantes en categorias como "refund request", "shipping question" o "account problem" en cualquiera de los 30+ idiomas soportados, sin entrenar un clasificador por idioma.
- Moderacion de contenido: etiquetar comentarios y publicaciones con categorias de toxicidad, spam o tematica usando etiquetas definidas en tiempo de inferencia y plantillas adaptadas.
- Analisis de sentimiento y emociones: clasificar resenas de producto o feedback de clientes con etiquetas como "positive", "negative", "frustration" o "satisfaction", aprovechando la ventana de contexto para resenas largas.
- Clasificacion de noticias y topicos: asignar secciones (politica, deportes, negocios, ciencia) a articulos multilingues en pipelines de agregacion de contenido.
- Deteccion de intenciones en asistentes conversacionales: identificar la intencion del usuario ("set an alarm", "play music", "weather") en sistemas de voz o chat, con soporte multi-etiqueta cuando el mensaje contiene varias peticiones.
- Guardas de entrada/salida para agentes: filtrar y clasificar prompts y respuestas en aplicaciones de agentes, parte de la coleccion agent-i-o-guards de Horizon Labs.
- Etiquetado de datos para entrenamiento: pre-anotar grandes corpus multilingues con taxonomias personalizadas antes de una revision humana, reduciendo el coste de anotacion.

## Benchmarks y rendimiento

Resultados de exactitud en clasificacion de etiqueta unica, con plantillas y etiquetas en ingles, ejecutados por el autor con el mismo script y plantillas para todos los modelos.

| Benchmark | Este modelo (308M) | small (141M) | large (568M) | bge-m3-zeroshot-v2.0-c (568M) | mDeBERTa-v3-base-xnli (278M) | xlm-roberta-large-xnli (560M) | bge-m3-zeroshot-v2.0 (568M) |
|---|---|---|---|---|---|---|---|
| MASSIVE intents (60 etiquetas), 16 idiomas | 0.505 | 0.418 | 0.535 | 0.411 | 0.351 | 0.404 | 0.611 |
| MTOP intents (88 etiquetas), 6 idiomas | 0.420 | 0.350 | 0.424 | 0.303 | 0.353 | 0.386 | 0.442 |
| SIB-200 topics (7 etiquetas), 16 idiomas | 0.826 | 0.797 | 0.834 | 0.782 | 0.654 | 0.526 | 0.837 |

Exactitud por idioma (media de MASSIVE y SIB-200):

| Idioma | Este modelo (308M) | small (141M) | large (568M) | bge-m3-zeroshot-v2.0-c (568M) | mDeBERTa-v3-base-xnli (278M) | xlm-roberta-large-xnli (560M) | bge-m3-zeroshot-v2.0 (568M) |
|---|---|---|---|---|---|---|---|
| Ingles | 0.713 | 0.681 | 0.716 | 0.596 | 0.537 | 0.504 | 0.752 |
| Aleman | 0.675 | 0.600 | 0.685 | 0.607 | 0.527 | 0.472 | 0.748 |
| Frances | 0.703 | 0.653 | 0.704 | 0.617 | 0.526 | 0.487 | 0.753 |
| Espanol | 0.645 | 0.596 | 0.658 | 0.561 | 0.488 | 0.456 | 0.742 |
| Portugues | 0.692 | 0.640 | 0.679 | 0.585 | 0.491 | 0.446 | 0.713 |
| Ruso | 0.671 | 0.633 | 0.663 | 0.597 | 0.497 | 0.453 | 0.724 |
| Polaco | 0.679 | 0.639 | 0.712 | 0.640 | 0.533 | 0.486 | 0.756 |
| Turco | 0.671 | 0.592 | 0.680 | 0.605 | 0.491 | 0.455 | 0.713 |
| Arabe | 0.620 | 0.554 | 0.666 | 0.559 | 0.476 | 0.433 | 0.681 |
| Hindi | 0.641 | 0.563 | 0.675 | 0.589 | 0.511 | no disponible | no disponible |

Nota: los resultados marcados con § en la model card original (SIB-200) corresponden a nombres de etiquetas vistos en los datos sinteticos de entrenamiento, por lo que no son estrictamente zero-shot respecto a los nombres de las etiquetas. El modelo bge-m3-zeroshot-v2.0 (sin sufijo -c) se entreno parcialmente con datos de licencia no comercial.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB en FP16 para los 308M parametros; en torno a 0,6-0,8 GB con cuantizacion INT8.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU.
- Cabe holgadamente en GPU consumer e incluso en dispositivos de gama baja gracias a su tamano reducido.
- Opciones de despliegue: transformers (pipeline `zero-shot-classification`), ONNX Runtime para CPU, transformers.js para navegador, y servidores de inferencia compatibles con transformers. vLLM, llama.cpp, Ollama y TGI no estan indicados en la informacion disponible para este modelo encoder.
- Latencia y throughput: no se han publicado mediciones concretas en la informacion disponible; el tamano de 308M y la disponibilidad de ONNX sugieren inferencia en CPU viable para lotes moderados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Rendimiento relativo |
|---|---|---|---|---|---|
| Horizon-Labs/multilingual-zeroshot-base | 308M | 8.192 tokens | Apache-2.0 | ModernBERT multilingue, NLI zero-shot | Intermedio; supera a mDeBERTa y xlm-roberta-xnli en los benchmarks reportados |
| mDeBERTa-v3-base-xnli | 278M | 512 tokens | MIT | DeBERTa-v3 multilingue, NLI | Inferior en los benchmarks del autor (p. ej. 0.351 vs 0.505 en MASSIVE) |
| xlm-roberta-large-xnli | 560M | 512 tokens | MIT | XLM-R large, NLI | Inferior en los benchmarks del autor (p. ej. 0.404 vs 0.505 en MASSIVE) |
| bge-m3-zeroshot-v2.0-c | 568M | no disponible | Apache-2.0 (variante -c) | BGE-M3, zero-shot | Menor en MASSIVE (0.411) y MTOP (0.303); mayor en SIB-200 (0.782 vs 0.826) |

## Limitaciones y advertencias

- Las etiquetas y la plantilla de hipotesis deben formularse en ingles; el texto de entrada puede estar en cualquier idioma soportado.
- Riesgo de alucinacion y de puntuaciones poco calibradas en etiquetas muy solapadas o con vocabulario especializado no visto en entrenamiento.
- Los resultados en SIB-200, Yahoo Answers, AG News y parcialmente CLINC150 no son estrictamente zero-shot respecto a los nombres de etiqueta, ya que estos aparecen en los datos sinteticos de entrenamiento; la model card advierte de comparar con cautela.
- El contexto esta afinado hasta 1.024 tokens aunque la arquitectura soporte 8.192; el rendimiento en secuencias muy largas puede degradarse.
- Sesgos conocidos: no se documentan analisis de sesgo especificos en la informacion disponible; al ser un modelo NLI entrenado con datos en ingles, puede heredar sesgos de esos corpus.
- Licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar que sus propios datos de etiquetas y plantillas cumplen los requisitos de su aplicacion.
- Para produccion, conviene validar el modelo con un conjunto de evaluacion propio en el dominio y los idiomas objetivo, dado que los benchmarks publicados son limitados y ejecutados por el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-zeroshot-base
- Demo en el navegador: https://huggingface.co/spaces/Horizon-Labs/multilingual-zeroshot
- Leaderboard de clasificacion zero-shot multilingue: https://huggingface.co/spaces/Horizon-Labs/multilingual-zeroshot-leaderboard
- Coleccion de modelos de Horizon Labs: https://huggingface.co/collections/Horizon-Labs/agent-i-o-guards-6ab403c49494bc2b71ca7669
- Codigo fuente: https://github.com/horizon-ai-labs/agent-io-guards
- Modelo base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset MultiNLI: https://huggingface.co/datasets/nyu-mll/multi_nli
- Dataset SNLI: https://huggingface.co/datasets/stanfordnlp/snli
- Dataset WANLI: https://huggingface.co/datasets/alisawuffles/WANLI
- Dataset sintetico de entrenamiento: https://huggingface.co/datasets/Horizon-Labs/multilingual-zeroshot-synthetic
