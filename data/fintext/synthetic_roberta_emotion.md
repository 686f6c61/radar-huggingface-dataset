# FinText/Synthetic_RoBERTa_Emotion

## Resumen

FinText/Synthetic_RoBERTa_Emotion es un clasificador de emociones a nivel de frase para texto financiero en ingles, desarrollado por FinText. Se obtiene mediante fine-tuning de FacebookAI/roberta-base sobre el conjunto sintetico FinText/Synthetic_Emotion (4.000 frases, 8 clases, 500 por clase) y predice una de ocho emociones (Anger, Anticipation, Disgust, Fear, Joy, Sadness, Surprise, Trust) con una puntuacion de confianza.

El modelo resuelve el problema de la escasez de etiquetas humanas en analisis de texto financiero: en lugar de anotar manualmente, los autores aplican un procedimiento generate-tag-consensus con cuatro LLM (GPT-4 Turbo, Gemini 1.5 Pro, Claude 3 Sonnet y Mistral Large), reteniendo solo las frases en las que tres modelos coinciden en una etiqueta valida. Es relevante ahora porque forma parte de una familia de 30 clasificadores comparados bajo el mismo protocolo (paper arXiv 2612.48738), lo que permite evaluar el impacto de la supervision sintetica frente a datos etiquetados por humanos.

Arquitectura transformer encoder (RoBERTa base, 12 capas, hidden size 768) con cabeza de clasificacion de 8 clases, disenado para inferencia ligera sobre frases individuales en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa base, 12 capas, hidden size 768) con cabeza de clasificacion de 8 clases |
| Parametros totales | no disponible (base_model FacebookAI/roberta-base; roberta-base tiene ~125M, dato no explicitado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por roberta-base; la model card indica entrada de una frase por vez) |
| Tipos de cuantizacion | no disponible (pesos safetensors de transformers; admite cuantizacion dinamica con herramientas estandar, no documentada por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers; repositorio de 1,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/roberta-base, un encoder transformer de 12 capas con hidden size 768 preentrenado con texto general en ingles. Sobre esa base se anade una cabeza de clasificacion de 8 clases y se realiza fine-tuning supervisado sobre FinText/Synthetic_Emotion.

El conjunto de entrenamiento se construye con un procedimiento generate-tag-consensus: uno de los cuatro LLM (GPT-4 Turbo, Gemini 1.5 Pro, Claude 3 Sonnet, Mistral Large) genera cada frase financiera y los otros tres la etiquetan de forma independiente; solo se conserva la frase si los tres coinciden en una etiqueta valida. El dataset resultante tiene 4.000 frases (500 por clase) con particion estratificada de 3.240 frases de entrenamiento, 360 de validacion y 400 de seleccion interna. El fine-tuning usa learning rate 2e-5, batch size 32 y hasta 5 epocas; para cada una de 10 semillas se selecciona un checkpoint con el conjunto de validacion y despues se elige el final con el conjunto de seleccion interna. El checkpoint publicado corresponde a la epoca 5 (step 510). Los cinco encoders comparados en el estudio usan exactamente la misma particion.

## Capacidades

- Clasificacion de emociones a nivel de frase en texto financiero en ingles, con 8 etiquetas: 0 Anger, 1 Anticipation, 2 Disgust, 3 Fear, 4 Joy, 5 Sadness, 6 Surprise, 7 Trust.
- Devuelve una etiqueta y una puntuacion de confianza relativa por frase.
- Uso directo con `transformers` mediante `pipeline("text-classification")`, incluyendo `text-embeddings-inference` y endpoints compatibles.
- Entrada de una frase por vez, disenada para oraciones de divulgaciones financieras y comunicados corporativos.
- No es un modelo generativo: no produce texto ni razona de forma multi-paso.
- No incorpora tool calling, function calling ni soporte para agentes.
- No dispone de clases neutral ni de emocion mixta.
- Monolingue en ingles.

## Casos de uso

- Analisis de tono en comunicados de resultados: clasificar frases de notas de prensa y transcripciones de llamadas de resultados para detectar senales de miedo, preocupacion o confianza en el lenguaje de la direccion.
- Investigacion academica en finanzas: etiquetar corpus de divulgaciones (10-K, 8-K, informes anuales) para construir variables de sentimiento emocional en estudios sobre retornos o volatilidad de precios.
- Monitorizacion de riesgo reputacional: procesar comunicados y noticias financieras para detectar aumento de la frecuencia de clases Fear, Anger o Sadness como aviso temprano.
- Filtrado previo en pipelines de informes automatizados: etiquetar frases de un documento largo antes de agregarlas en un resumen de sentimiento, reduciendo el coste frente a usar un LLM para cada frase.
- Analisis de riesgo crediticio y cumplimiento: extraer señales emocionales de informes de emisores y documentos regulatorios como feature para modelos de scoring.
- Analisis de transcripciones de earnings calls: segmentar y clasificar intervenciones de directivos y analistas por emocion para estudiar su relacion con la reaccion del mercado.
- Investigacion sobre supervision sintetica: usar este checkpoint (y los otros 29 de la familia) como linea base de comparacion para medir la calidad de datos generados por LLM frente a etiquetado humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye metricas numericas (F1, accuracy, etc.) del checkpoint publicado; remite al paper (arXiv 2612.48738) y a la comparativa de los 30 clasificadores de la familia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-1,5 GB en fp16/fp32 para roberta-base (~125M parametros). El repositorio ocupa 1,5 GB, coherente con la cabeza y posibles archivos auxiliares.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3090, RTX 4090) o incluso GPU de gama baja tipo GTX 1660/T4 ejecutan el modelo con holgura. Para alto throughput en servidor, A100 o H100 resultan sobredimensionadas pero validas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual y tambien en CPU para volumen bajo.
- Opciones de despliegue: `transformers` (`pipeline`), `text-embeddings-inference` (etiqueta presente), endpoints compatibles de Hugging Face, y en general ONNX/vLLM no estan documentados por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, la inferencia por frase en GPU es de orden de milisegundos, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinText/Synthetic_RoBERTa_Emotion | roberta-base (~125M, no explicitado) | no disponible | Clasificacion de emociones financieras (8 clases) | no disponible | Hugging Face, 23 descargas, 0 likes |
| FacebookAI/roberta-base (base sin fine-tuning) | ~125M | 512 tokens (estandar roberta-base) | Mascara LM / representaciones generales | MIT (fuente publica) | Hugging Face, muy extendido |
| FinText Synthetic_* (otros 29 clasificadores de la familia) | variados (cinco encoders) | no disponible | Misma tarea, mismo protocolo sintetico | no disponible | Hugging Face (FinText/models) |
| RoBERTa fine-tuneado en emociones generales (por ejemplo GoEmotions) | ~125M | 512 tokens | Clasificacion de emociones generales, no financiera | variable | Hugging Face |

No se dispone de comparativas numericas de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sin clase neutral ni de emocion mixta: una frase sin emocion clara recibe igualmente una etiqueta, lo que puede inflar artificialmente la deteccion de emocion.
- La puntuacion de confianza debe tratarse como medida relativa; la model card advierte que puede estar mal calibrada en fuentes nuevas.
- Los datos de entrenamiento son sinteticos: pueden no reflejar el vocabulario y las frecuencias de clase de las divulgaciones reales. Se recomienda validar el modelo sobre una muestra etiquetada por humanos del mismo origen y periodo.
- La clasificacion describe el lenguaje de la frase y no la intencion ni el estado emocional real del emisor.
- Monolingue en ingles: no cubre otros idiomas sin fine-tuning adicional.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Sesgos potenciales derivados de los LLM generadores (GPT-4 Turbo, Gemini 1.5 Pro, Claude 3 Sonnet, Mistral Large), cuyas distribuciones linguisticas pueden sesgar las frases y etiquetas.
- Muestra pequena (4.000 frases, 3.240 de entrenamiento): el rendimiento en dominios (por ejemplo, notas de prensa regulatorias, idioma coloquial de foros) puede degradarse.
- El repositorio tiene 23 descargas y 0 likes: escaso grado de validacion comunitaria hasta la fecha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FinText/Synthetic_RoBERTa_Emotion
- Dataset: https://huggingface.co/datasets/FinText/Synthetic_Emotion
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Paper (arXiv): https://arxiv.org/abs/2612.48738
- Paper (SSRN): https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7825304
- ResearchGate: https://www.researchgate.net/publication/419862776_When_Labels_Are_Scarce_Synthetic_Supervision_for_Financial_Text_Analysis
- Project page FinText: https://fintext.ai/?page_id=826
- Podcast: https://soundcloud.com/eghbal-rahimikia/when-labels-are-scarce
- Familia de 30 clasificadores: https://huggingface.co/FinText/models?search=synthetic_
- Coleccion de seis datasets: https://huggingface.co/collections/FinText/synthetic-datasets
- Protocolo de fine-tuning: https://arxiv.org/html/2612.48738v1#A2
- Prompts de generacion y etiquetado: https://arxiv.org/html/2612.48738v1#A1a
