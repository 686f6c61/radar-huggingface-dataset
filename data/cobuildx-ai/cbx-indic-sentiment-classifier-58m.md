# CobuildX-AI/cbx-indic-sentiment-classifier-58M

## Resumen

El cbx-indic-sentiment-classifier-58M es un clasificador de sentimiento desarrollado por CobuildX-AI para 12 lenguas de la India (hindi, bengalí, maratí, tamil, telugu, kannada, malabar, guyaratí, panyabí, oriya, asamés y urdu) y el inglés, en escritura nativa, romanizada o con mezcla de códigos (code-mixed). El modelo recibe un comentario, reseña, publicación o frase y devuelve una de tres etiquetas: `positive`, `negative` o `neutral`, interpretando la postura del propio autor del texto.

Se trata de un fine-tuning de jhu-clsp/mmBERT-small, un transformer encoder de tipo ModernBERT adaptado a lenguas multilingües, con el vocabulario podado a los 40.000 tokens que usan estos idiomas y destilado a partir de un mmBERT-base ya ajustado. El resultado son 57.550.851 parámetros (unos 58M) en formato safetensors, con un repositorio de apenas 0,2 GB, lo que lo hace apto para inferencia en CPU.

Su relevancia actual reside en la cobertura de un nicho poco atendido: el análisis de sentimiento en lenguas indias con texto romanizado y mezcla de idiomas, un formato muy habitual en redes sociales y reseñas reales. El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, y prioriza la eficiencia (13 ms por texto corto en CPU con 8 hilos) frente a modelos multilingües genéricos mucho más grandes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-small, familia ModernBERT) |
| Parámetros totales | 57.550.851 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (texto superior se trunca) |
| Tipos de cuantización | no disponible (pesos safetensors en fp32; el autor no documenta cuantizaciones GGUF/INT8) |
| Idiomas soportados | hi, bn, mr, ta, te, kn, ml, gu, pa, or, as, ur, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT orientado a lenguas multilingües. Sobre esa base se aplicó una poda del vocabulario a los 40.000 tokens efectivamente utilizados por las 13 lenguas cubiertas, lo que reduce el tamaño del modelo hasta los 57,6M de parámetros. Posteriormente se realizó una destilación desde un mmBERT-base ya ajustado para la tarea, lo que permite que el modelo pequeño herede parte del comportamiento del grande.

La tarea es de clasificación de texto con tres etiquetas (`positive`, `negative`, `neutral`) definidas mediante una guía escrita explícita: el sentimiento se refiere a la postura del autor, no al evento descrito; las noticias que solo informan de un suceso son neutras aunque el suceso sea negativo; el sarcasmo se interpreta por su significado intencionado; las opiniones leves cuentan; y en textos con ambas polaridades prevalece la dominante o la conclusión del autor. El entrenamiento se realizó sobre datos propios no especificados en detalle en la model card, y la evaluación se llevó a cabo sobre conjuntos no vistos durante el entrenamiento.

## Capacidades

- Clasificación de sentimiento en tres clases (positiva, negativa, neutra) sobre textos cortos de hasta 256 tokens.
- Cobertura de 12 lenguas indias más inglés en escritura nativa, romanizada y con mezcla de códigos (por ejemplo, hindi escrito en caracteres latinos o frases que combinan inglés e hindi).
- Procesamiento por lotes: la función `classify` acepta una lista de textos y devuelve una lista de resultados.
- Devuelve la etiqueta principal junto con la probabilidad de cada clase, lo que permite umbralizar o comparar solo las puntuaciones positiva y negativa cuando todos los textos son opinativos.
- Indicador de truncamiento (`"truncated": True`) cuando el texto supera los 256 tokens.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador encoder puro.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Moderación y análisis de reseñas de producto en comercio electrónico: el modelo clasifica comentarios en hindi, tamil o bengalí, incluidos los escritos en alfabeto latino, y permite agregar la satisfacción por producto o vendedor sin necesidad de traducir previamente.
- Monitorización de redes sociales en lenguas indias: dado su bajo coste computacional (52 ms por texto de 256 tokens en CPU), puede procesar volúmenes altos de tuits y comentarios en tiempo casi real para detectar crisis de reputación.
- Atención al cliente automatizada: integrado como paso previo de enrutamiento, clasifica el sentimiento de los mensajes entrantes y dirige los negativos a agentes humanos o a colas prioritarias.
- Análisis de opinión en encuestas y formularios abiertos: con textos multilingües y mezcla de códigos, permite explotar respuestas de usuarios que escriben en su lengua materna o en transliteración.
- Investigación en lingüística computacional para lenguas de bajos recursos: sirve como línea base reproducible (Apache 2.0) para experimentos de análisis de sentimiento en asamés, oriya o urdu romanizado.
- Filtrado de contenido en plataformas de noticias y foros: distingue informaciones neutras de opiniones, lo que ayuda a separar hechos de comentarios en flujos de contenido generado por usuarios.
- Procesamiento por lotes en pipelines de datos: al aceptar listas de textos y ejecutarse en CPU, puede integrarse en tareas ETL de limpieza y etiquetado de corpus sin GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados en la model card. La prueba de texto real consta de 2.575 textos (unos 200 por lengua, 53% neutros, 27% positivos, 20% negativos), etiquetados por dos LLM y sin revisión humana. IndicSentiment es una exactitud de dos vías (positivo/negativo) sobre 12.946 reseñas de producto de AI4Bharat.

| Modelo | Texto real (macro F1) | Texto web (macro F1) | IndicSentiment (exactitud) |
|---|---:|---:|---:|
| **este modelo (58M)** | 0,721 | 0,680 | 0,849 |
| 36M (misma familia) | 0,713 | 0,650 | 0,818 |
| TF-IDF + regresión logística | 0,685 | 0,623 | 0,726 |
| cardiffnlp/twitter-xlm-roberta-base-sentiment | 0,601 | – | 0,847 |
| cardiffnlp/twitter-xlm-roberta-base-sentiment-multilingual | 0,606 | – | 0,758 |
| tabularisai/multilingual-sentiment-analysis | 0,524 | – | 0,779 |

F1 por etiqueta en texto real: `positive` 0,74, `negative` 0,61, `neutral` 0,82. Por lengua (texto real, macro F1): hindi 0,67 (199 textos), bengalí 0,87 (200 textos); el resto de lenguas no se detalla en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 57,6M de parámetros en fp32 (unos 230 MB de pesos), cabe holgadamente en cualquier GPU consumer; en fp16 ocuparía aproximadamente 115 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3060, T4 o incluso en iGPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: transformers (librería nativa), text-embeddings-inference (según los tags del repositorio), endpoints compatibles, y el paquete propio `cbx_sentiment` con la clase `SentimentClassifier`. No se documentan pesos GGUF ni soporte explícito de llama.cpp u Ollama.
- Latencia y throughput: en CPU con 8 hilos y fp32, unos 13 ms por texto corto (17 tokens) y unos 52 ms por texto completo de 256 tokens. El throughput en GPU no se especifica en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro F1 (texto real) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbx-indic-sentiment-classifier-58M | 57,6M | 256 tokens | 0,721 | Apache 2.0 | Hugging Face |
| cbx-indic-sentiment-classifier-36M | 36M (no confirmado) | no disponible | 0,713 | no disponible | Hugging Face (misma familia) |
| cardiffnlp/twitter-xlm-roberta-base-sentiment | no disponible | no disponible | 0,601 | no disponible | Hugging Face |
| tabularisai/multilingual-sentiment-analysis | no disponible | no disponible | 0,524 | solo uso no comercial | Hugging Face |

El modelo de 58M supera a las alternativas públicas comparadas en las pruebas de texto real, aunque parte de la diferencia se debe a que esos modelos no fueron entrenados con la misma guía de etiquetado (especialmente en la definición de neutro). Frente al modelo de 36M de la misma familia, la ganancia es modesta (0,721 frente a 0,713) a cambio de un mayor tamaño.

## Limitaciones y advertencias

- Las etiquetas del conjunto de evaluación fueron generadas por LLM (Gemma 4 31B y Claude Sonnet 5.5) con desempate de gpt-5.4-mini y **sin revisión humana**, por lo que contienen errores y los benchmarks deben interpretarse con cautela.
- El F1 de la clase `negative` es el más bajo (0,61), lo que indica mayor dificultad para detectar opiniones negativas, especialmente en textos ambiguos o con sarcasmo.
- El modelo solo ve el texto aislado: no dispone de contexto conversacional, del producto reseñado ni de la publicación a la que responde un comentario, lo que puede degradar la clasificación en hilos de conversación.
- Longitud máxima de 256 tokens; los textos más largos se truncan y pueden perder la parte final donde suele aparecer la conclusión del autor.
- El rendimiento varía notablemente por lengua: el hindi obtiene 0,67 de macro F1 frente a 0,87 del bengalí, y no se publican resultados desglosados para todas las lenguas.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí de falsos positivos/negativos en la clasificación, especialmente en textos irónicos o con opiniones mixtas.
- Sesgos: al entrenarse con datos web y de redes sociales, puede reflejar sesgos de dominio y de registro lingüístico; no se documentan análisis de sesgo en la información disponible.
- Licencia Apache 2.0: permite uso comercial y modificación, pero se recomienda leer la sección "Intended use and disclaimer" de la model card antes de desplegarlo en producción.
- No se documentan cuantizaciones oficiales ni pesos GGUF; el despliegue en llama.cpp u Ollama requeriría conversión propia no soportada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-indic-sentiment-classifier-58M
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Paper de referencia citado en los tags (arXiv:2407.19528): https://arxiv.org/abs/2407.19528
- Dataset IndicSentiment de AI4Bharat (citado en la evaluación): no disponible como enlace directo en la información proporcionada
- Modelo comparable cardiffnlp/twitter-xlm-roberta-base-sentiment: https://huggingface.co/cardiffnlp/twitter-xlm-roberta-base-sentiment
- Modelo comparable tabularisai/multilingual-sentiment-analysis: https://huggingface.co/tabularisai/multilingual-sentiment-analysis
