# bamnlp/emotionhub-deberta-v3-base-po-emo-reader

## Resumen

PO-EMO (reader) es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) dentro del ecosistema EmotionHub, disponible en emotionanalysis.de. El modelo parte de microsoft/deberta-v3-base y se ha ajustado para predecir cuatro emociones estéticas y básicas (anger, fear, joy, sadness) sobre textos en alemán e inglés, con especial foco en poesía. Resuelve el problema del análisis emocional granular en dominios literarios, donde los clasificadores genéricos suelen perder matices.

Técnicamente es un transformer encoder DeBERTa-v3-base con 184,4 millones de parámetros, pesos en float16 y una cabeza de clasificación con activación sigmoide que emite una probabilidad independiente por emoción. Cada etiqueta se activa con un umbral afinado específico (anger 0,50; fear 0,10; joy 0,40; sadness 0,45), lo que permite salidas multi-etiqueta en lugar de una única clase dominante.

Es relevante ahora porque forma parte de una familia de "readers" emocionales estandarizados y reutilizables, con umbrales publicados en card.json y licencia permisiva CC BY 4.0. Con solo 0,4 GB de repositorio y 256 tokens de longitud de entrada en el ejemplo oficial, es ligero y desplegable en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base, atención disentangled) |
| Parametros totales | 184.425.220 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_length en el ejemplo oficial; límite nativo de DeBERTa-v3 no indicado) |
| Tipos de cuantizacion | Pesos publicados en float16; cuantizaciones adicionales no disponibles |
| Idiomas soportados | de, en |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de microsoft/deberta-v3-base, un transformer encoder con atención disentangled y embeddings relativos, adaptado a clasificación de secuencias multi-etiqueta. La cabeza de clasificación emite cuatro logits (una por emoción) y la inferencia aplica una sigmoide para obtener probabilidades independientes; los umbrales por etiqueta están almacenados en card.json y se aplican en post-proceso, con fallback a la emoción más probable si ninguna supera su umbral.

El entrenamiento se realizó sobre el corpus PO-EMO (Haider, Eger, Kim, Klinger y Menninghaus, 2020, LREC), un conjunto anotado de poesía en alemán e inglés con emociones estéticas, en formato unificado de emotionanalysis.de. La model card indica semilla 13 y reporta un macro-F1 de validación de 0,513. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; al tratarse de una tarea de clasificación, lo habitual sería entrenamiento supervisado con pérdida de entropía cruzada binaria, pero este extremo no se confirma.

## Capacidades

- Clasificación multi-etiqueta de emociones: anger, fear, joy, sadness, con una probabilidad independiente por etiqueta.
- Umbrales por emoción afinados y publicados en card.json, con regla de fallback a la etiqueta más probable.
- Procesamiento bilingüe alemán-inglés.
- Análisis de textos literarios y poesía, dominio para el que fue entrenado.
- Entrada de texto corto a medio (hasta 256 tokens en el ejemplo oficial).
- Compatible con text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un clasificador, no un modelo generativo.

## Casos de uso

- Análisis de sentimiento emocional en poesía y literatura: el modelo se entrenó específicamente sobre PO-EMO, por lo que detecta matices afectivos en versos en alemán e inglés mejor que clasificadores genéricos de sentimiento.
- Moderación de contenido con matiz emocional: clasificar mensajes de foros o comentarios según presencia de anger o fear permite priorizar revisiones humanas en comunidades bilingües de, en.
- Investigación en humanidades digitales: etiquetar corpus literarios a escala para estudios de evolución emocional, con umbrales reproducibles definidos en card.json.
- Enrutamiento de atención al cliente: detectar joy o sadness en tickets en alemán o inglés para dirigir casos sensibles a agentes especializados.
- Monitorización de reputación de marca: agregar probabilidades de emoción sobre reseñas y menciones sociales en ambos idiomas para construir series temporales de tono afectivo.
- Anotación asistida de datasets: preetiquetar textos con las cuatro emociones y usar el modelo como primer paso de un pipeline de anotación humana, aprovechando la salida multi-etiqueta.
- Análisis de feedback de producto: clasificar encuestas abiertas en alemán e inglés y cruzar la emoción dominante con métricas de satisfacción.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 de validación (PO-EMO reader) | 0,513 |

No se han publicado en la información disponible resultados comparativos con MMLU, HumanEval, GSM8K ni otros benchmarks estándar, ni cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,4-0,5 GB en float16 para los pesos; menos de 1 GB con overhead de activaciones en lotes pequeños.
- Cabe holgadamente en cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para volúmenes moderados.
- GPU recomendadas para alto throughput: A10, L4, A100 o H100 para procesamiento por lotes a gran escala; para uso individual basta una GPU consumer.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference, endpoints compatibles; también es viable exportar a ONNX o cuantizar a int8 para CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Tarea | Licencia |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-po-emo-reader | 184,4 M | 256 tokens (ejemplo) | de, en | Clasificación multi-etiqueta de 4 emociones | CC BY 4.0 |
| microsoft/deberta-v3-base | 184,4 M | 512 tokens (nativo) | en (principalmente) | Modelo base, sin cabeza de emoción | MIT |
| Clasificadores de sentimiento genéricos (p. ej. cardiffnlp/twitter-roberta-base-sentiment) | ~125 M | 512 tokens | en | Sentimiento positivo/negativo/neutro | Varía |

No se dispone en la información proporcionada de resultados de benchmarks comparativos frente a estos u otros modelos de emoción; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Macro-F1 de validación de 0,513: el rendimiento es moderado y los umbrales afinados (especialmente fear en 0,10) indican desequilibrios de clase que pueden producir falsos positivos en esa emoción.
- Entrenado sobre poesía (PO-EMO): puede generalizar peor a texto conversacional, técnico o de redes sociales que a literatura.
- Solo cubre cuatro emociones; no detecta sorpresa, disgusto, confianza u otras categorías habituales en análisis emocional.
- Solo alemán e inglés: no hay soporte para castellano ni otros idiomas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos o irónicos.
- Licencia CC BY 4.0: permite uso comercial con atribución; la model card pide citar además los papers de los corpus de entrenamiento (PO-EMO, LREC 2020).
- La longitud de contexto efectiva en el ejemplo es de 256 tokens; textos más largos requieren truncado o segmentación.
- Modelo con muy pocas descargas (12) y sin likes: ecosistema de validación comunitaria limitado.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-po-emo-reader
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper PO-EMO (LREC 2020): https://aclanthology.org/2020.lrec-1.205/
- Datasets en formato unificado: https://www.emotionanalysis.de/datasets/#po-emo@reader
- Plataforma EmotionHub: https://www.emotionanalysis.de/
