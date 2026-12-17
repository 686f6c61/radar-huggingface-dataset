# 0xrsydn/nuansa-base

## Resumen

Nuansa Base es un clasificador de sentimiento de tres clases (`negative`, `neutral`, `positive`) para indonesio, desarrollado por 0xrsydn. Se construye sobre el backbone `indolem/indobertweet-base-uncased` (110,5 millones de parametros) y esta disenado especificamente para lenguaje real de redes sociales y comercio electronico: jerga casual, cambio de codigo entre indonesio, ingles, javanes y sondanes, preguntas neutras de compradores, resenas contrastivas, quejas educadas y pistas basadas en emojis.

Forma parte de la familia Nuansa v1.0, compuesta por este modelo base (110M) y un companero de mayor capacidad, `nuansa-large` (335M). El modelo base busca el mejor equilibrio entre precision y velocidad de inferencia, con especial enfasis en despliegue local en CPU (aproximadamente 53-61 comentarios por segundo segun el autor).

Su relevancia actual radica en que cubre un nicho poco atendido: la clasificacion de sentimiento multilingue en idiomas indonesios con vocabulario informal de plataformas como TikTok, Instagram, Threads y marketplaces, donde los modelos genericos entrenados en indonesio formal pierden precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (backbone `indolem/indobertweet-base-uncased`) |
| Parametros totales | 110.560.515 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo incluye pesos ONNX y safetensors) |
| Idiomas soportados | Indonesio (id), javanes (jv), sondanes (su), ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `indolem/indobertweet-base-uncased`, un transformer BERT de 12 capas y 110M de parametros preentrenado sobre tweets en indonesio. Sobre esa base se anade una cabeza de clasificacion de secuencia para tres etiquetas: `negative` (0), `neutral` (1) y `positive` (2).

El autor declara un entrenamiento "clean-room": los datos provienen exclusivamente de benchmarks academicos publicos y de comentarios sociales y de producto curados de fuentes publicas, sin datos propietarios ni texto social redistribuido. Los conjuntos de datos citados en la model card son IndoNLU (configuracion SmSA), NusaX-senti (indonesio, javanes y sondanes), SEACrowd/indolem_sentiment y un dataset de sentimiento de comercio electronico en indonesio (`jakisjis/e-commerce-sentiment-bahasa-indonesia`). No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, que en un modelo BERT de clasificacion no serian el procedimiento habitual.

La innovacion principal no es arquitectonica, sino de dominio: el modelo esta ajustado para fenomenos linguisticos concretos del indonesio informal, como sarcasmo deadpan, quejas educadas, preguntas neutras de compradores y cambio de codigo entre idiomas.

## Capacidades

- Clasificacion de sentimiento en tres clases (`negative`, `neutral`, `positive`) sobre texto en indonesio, javanes, sondanes e ingles.
- Manejo de jerga de redes sociales y lenguaje informal de plataformas como TikTok, Instagram, Threads y marketplaces.
- Reconocimiento de cambio de codigo entre indonesio, ingles, javanes y sondanes.
- Deteccion de sentimiento en preguntas neutras de compradores (clase `neutral`).
- Tratamiento de resenas de producto contrastivas y quejas educadas.
- Uso de pistas basadas en emojis para inferir polaridad.
- Capacidad de deteccion de sarcasmo deadpan (el autor reporta casos de ejemplo en la model card, aunque sin metrica especifica para este modelo base).
- No dispone de tool calling, capacidad de agentes, razonamiento multi-paso ni generacion de texto: es un modelo exclusivamente de clasificacion.

## Casos de uso

- Moderacion y analisis de sentimiento en redes sociales: el modelo clasifica comentarios en indonesio informal, javanes y sondanes, lo que permite monitorizar la percepcion de marca en plataformas como TikTok o Threads donde el lenguaje formal no es la norma.
- Analisis de resenas en marketplaces: con una precision reportada del 84,1% en un conjunto golden de marcas indonesias no vistas, es adecuado para clasificar comentarios de producto en tiempo real y detectar quejas frente a preguntas neutras.
- Enrutamiento de atencion al cliente: la clase `neutral` permite separar preguntas de compradores (por ejemplo, consultas de talla o stock) de quejas reales, reduciendo falsos positivos en sistemas de escalado.
- Deteccion temprana de crisis de reputacion: la capacidad de reconocer quejas educadas y sarcasmo deadpan ayuda a identificar sentimiento negativo que un clasificador ingenuo podria etiquetar como positivo.
- Analisis de opinion multilingue en Indonesia: al cubrir indonesio, javanes y sondanes, sirve para estudios de opinion regional donde el cambio de codigo es frecuente.
- Despliegue en CPU para procesamiento por lotes: con aproximadamente 53-61 comentarios por segundo en CPU local, es viable para pipelines de analisis masivo sin GPU.
- Filtrado previo en pipelines de datos: puede usarse como primer filtro para etiquetar grandes volumenes de comentarios antes de pasarlos a un modelo mayor o a un LLM.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Dataset | Configuracion | Accuracy | Macro F1 |
|---|---|---|---|
| IndoNLU SmSA | smsa, test | 0,942 | 0,924 |
| NusaX-senti (indonesio) | ind, test | 0,918 | 0,905 |
| NusaX-senti (javanes) | jav, test | 0,910 | 0,900 |
| NusaX-senti (sondanes) | sun, test | 0,850 | 0,840 |
| IndoLEM Sentiment (2 clases) | test | 0,913 | 0,896 |
| Product Golden Test (marcas ID no vistas, n=842) | test | 0,841 | 0,827 |

El autor reporta ademas, en el texto de la model card, una tasa de falsos negativos de queja del 3,5% en comentarios de producto y una precision de 0,792 (Macro F1 de 0,752) en hilos sociales fuera de dominio no vistos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para un BERT de 110M en fp32 se situa en torno a 0,5-1 GB, y en ONNX o cuantizado puede reducirse por debajo de 0,5 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) es mas que suficiente.
- Cabe en GPU consumer: si, con amplio margen, en cualquier GPU con al menos 1-2 GB de VRAM.
- Opciones de despliegue: transformers (libreria principal), ONNX Runtime (el repo incluye pesos ONNX), Text Embeddings Inference (el tag `text-embeddings-inference` aparece en el repo), y endpoints compatibles. No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: aproximadamente 53-61 comentarios por segundo en CPU local, segun el autor. No se proporcionan datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| 0xrsydn/nuansa-base | 110M | No disponible | CC BY-SA 4.0 | Clasificador de sentimiento indonesio informal, 3 clases |
| 0xrsydn/nuansa-large | 335M | No disponible | No disponible en la informacion | Companero de la familia, orientado a sarcasmo y razonamiento |
| indolem/indobertweet-base-uncased | 110M | No disponible | Apache 2.0 | Backbone base, sin cabeza de clasificacion de sentimiento |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas externas.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index).
- La licencia CC BY-SA 4.0 es copyleft: obliga a compartir bajo la misma licencia las obras derivadas, lo que puede ser restrictivo para uso comercial propietario.
- El modelo esta limitado a clasificacion de sentimiento en tres clases; no genera texto ni razona.
- La cobertura linguistica se limita a indonesio, javanes, sondanes e ingles; otros idiomas indonesios no estan soportados.
- La longitud de contexto no esta documentada, lo que dificulta planificar el procesamiento de textos largos.
- El rendimiento cae en dominios no vistos: el autor reporta 0,792 de accuracy en hilos sociales fuera de dominio frente a 0,942 en SmSA.
- El rendimiento en sondanes (0,850) es notablemente inferior al de indonesio (0,918) y javanes (0,910).
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea en sarcasmo y quejas educadas, fenomenos que el propio autor senala como dificiles.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a adversariales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xrsydn/nuansa-base
- Modelo companero: https://huggingface.co/0xrsydn/nuansa-large
- Backbone: https://huggingface.co/indolem/indobertweet-base-uncased
- Codigo y benchmarks completos: https://git.rasyidanaf.com/0xrsydn/nuansa
- Dataset IndoNLU: https://huggingface.co/datasets/indonlp/indonlu
- Dataset NusaX-senti: https://huggingface.co/datasets/indonlp/NusaX-senti
- Dataset IndoLEM Sentiment: https://huggingface.co/datasets/SEACrowd/indolem_sentiment
- Dataset de sentimiento de comercio electronico: https://huggingface.co/datasets/jakisjis/e-commerce-sentiment-bahasa-indonesia
