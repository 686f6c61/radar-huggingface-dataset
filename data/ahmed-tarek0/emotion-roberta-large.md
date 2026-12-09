# Ahmed-Tarek0/emotion-roberta-large

## Resumen

emotion-roberta-large es un modelo de clasificación de texto desarrollado por Ahmed-Tarek0 que fine-tunea roberta-large para la detección de seis emociones básicas según el modelo de Paul Ekman: alegría, tristeza, ira, miedo, sorpresa y asco. El modelo parte de los pesos preentrenados de roberta-large (355 millones de parámetros) y se ajusta como clasificador de etiqueta única de seis clases, transformando las 27 emociones finas de GoEmotions en las seis categorías de Ekman.

El problema que resuelve es concreto: ofrecer una clasificación emocional ligera y desplegable en entornos con recursos limitados, sin necesidad de un LLM generativo. Frente a alternativas basadas en modelos de lenguaje de gran tamaño, este modelo ofrece inferencia rápida y determinista sobre textos cortos en inglés, con una ventana de entrada de 64 tokens. Es relevante para proyectos de análisis de sentimiento matizado, investigación en psicología computacional y prototipos de moderación o atención al cliente.

La arquitectura es un transformer encoder RoBERTa en configuración large, con 24 capas y 355.365.894 parámetros totales. El autor lo presenta explícitamente como un proyecto de estudiante/investigación, no como una herramienta de producción para decisiones clínicas o de alto riesgo. El repositorio ocupa 1,4 GB y los pesos están en formato safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-large) para clasificación de secuencias |
| Parámetros totales | 355.365.894 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens (truncado en entrenamiento e inferencia) |
| Tipos de cuantización | No disponible (pesos safetensors en fp32; cuantización no documentada) |
| Idiomas soportados | Inglés (declarado en la model card; el campo `languages` de HF está vacío) |
| Licencia | MIT |
| Formato de pesos | safetensors (también compatible con PyTorch vía transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de roberta-large como clasificador de secuencias con cabeza de seis salidas (una por emoción de Ekman). RoBERTa es un transformer encoder basado en BERT con entrenamiento mejorado (más datos, batches mayores, sin NSP, tokenización byte-level BPE). La entrada se trunca a 64 tokens, lo que condiciona el diseño hacia textos cortos: comentarios de Reddit y narrativas emocionales autoinformadas.

El entrenamiento combina dos fuentes. Por un lado, GoEmotions, cuyas 27 etiquetas finas se mapean a las seis de Ekman; los ejemplos sin emoción objetivo se descartan y los que abarcan más de una emoción se resuelven hacia la más rara solo en el split de entrenamiento, mientras que validación y test mantienen el descarte para preservar una verdad de referencia inequívoca. Por otro, ISEAR, del que se añaden ejemplos reales de asco y miedo al split de entrenamiento, al ser las clases más escasas en GoEmotions. La configuración incluye batch size 8 con acumulación de gradiente 4 (batch efectivo 32), learning rate 1e-5 con warmup lineal, early stopping sobre macro F1 de validación y una pérdida ponderada por clase amortiguada con alpha=0,5 (raíz del conteo en lugar de inverso de frecuencia), ya que la ponderación inversa completa sobrecorregía la clase asco con recall muy alto y precisión muy baja. El autor compara el modelo con tres arquitecturas secuenciales personalizadas (LSTM, GRU y BiLSTM con atención) entrenadas sobre el mismo split, y roberta-large supera a todas en cada métrica.

## Capacidades

- Clasificación de texto en seis emociones de Ekman: alegría, tristeza, ira, miedo, sorpresa y asco.
- Salida de probabilidades por clase (softmax sobre seis logits), apta para umbrales ajustables.
- Integración directa con `transformers` mediante `AutoModelForSequenceClassification` y `pipeline("text-classification")`.
- Funciona sobre textos cortos en inglés, con truncado a 64 tokens.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No tiene capacidades multilingües declaradas más allá del inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de sentimiento matizado en redes sociales: clasificar comentarios de Reddit o foros en las seis emociones para agregar tendencias emocionales por comunidad, aprovechando que el modelo fue entrenado precisamente sobre GoEmotions.
- Enrutamiento de tickets de soporte: detectar ira o frustración en el primer mensaje de un cliente y priorizar o escalar la conversación a un agente humano, usando las probabilidades por clase para definir umbrales.
- Moderación de contenido asistida: marcar mensajes con alta probabilidad de ira o asco para revisión humana, sin automatizar decisiones disciplinarias dado el carácter de investigación del modelo.
- Investigación en psicología computacional: etiquetar corpus de narrativas emocionales autoinformadas (tipo ISEAR) para estudios sobre expresión emocional en texto.
- Análisis de experiencia de cliente: procesar encuestas abiertas y reseñas cortas en inglés para cuantificar la distribución emocional de la respuesta y correlacionarla con métricas de negocio.
- Filtrado previo en pipelines de datos: primera etapa barata que descarta o etiqueta textos neutros antes de pasarlos a un modelo generativo más costoso, reduciendo el cómputo total.
- Monitorización de comunidades online: seguimiento en tiempo casi real de la carga emocional de un foro o canal de soporte, desplegando el modelo en CPU para volúmenes moderados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre un split de test de GoEmotions con ejemplos ambiguos o solo neutros descartados:

| Métrica | Valor |
|---|---|
| Accuracy | 0,813 |
| Macro F1 | 0,716 |

Desglose por emoción:

| Emoción | Precisión | Recall | F1 |
|---|---|---|---|
| joy | 0,92 | 0,89 | 0,90 |
| sadness | 0,64 | 0,72 | 0,68 |
| anger | 0,72 | 0,69 | 0,71 |
| fear | 0,68 | 0,76 | 0,72 |
| surprise | 0,72 | 0,77 | 0,74 |
| disgust | 0,51 | 0,58 | 0,55 |

No se han publicado en la información disponible resultados comparativos con otros modelos de clasificación emocional más allá de la comparación cualitativa con LSTM, GRU y BiLSTM con atención del propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,4-1,6 GB para los pesos, más activaciones; en la práctica cabe en GPU de 4 GB o menos con batch pequeño.
- En fp16 la huella de pesos baja a unos 0,7 GB, aunque no hay cuantizaciones documentadas por el autor.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) funciona con solvencia; también A100/H100 para despliegues de alto throughput.
- Cabe en CPU para volúmenes moderados, dado el tamaño y la ventana de 64 tokens.
- Opciones de despliegue: `transformers` con PyTorch, `pipeline` de Hugging Face, TorchServe o FastAPI con batching; vLLM y llama.cpp no aplican de forma nativa a un encoder de clasificación, aunque es posible exportar a ONNX para inferencia optimizada.
- Latencia y throughput estimados: no disponibles en la información proporcionada; con 64 tokens de entrada y 355 M de parámetros, se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emotion-roberta-large (este) | 355 M | 64 tokens | 6 emociones Ekman | MIT | Hugging Face |
| roberta-base fine-tuned para GoEmotions (variantes comunitarias) | ~125 M | 512 tokens típicos | 27 emociones o mapeos | Variable (MIT/Apache) | Hugging Face |
| DistilRoBERTa emotion (j-hartmann) | ~82 M | 512 tokens típicos | 7 emociones | MIT/Apache | Hugging Face |

No se dispone de datos de rendimiento verificables de las alternativas en la información proporcionada para establecer una comparación cuantitativa fiable; la comparativa se limita a parámetros, contexto y licencia. El modelo destaca por su licencia MIT permisiva y por un contexto deliberadamente corto (64 tokens), lo que lo hace más rápido pero menos versátil que alternativas con ventanas de 512 tokens.

## Limitaciones y advertencias

- El autor lo declara explícitamente como proyecto de estudiante/investigación, no apto para decisiones clínicas, diagnósticas o de alto riesgo.
- La clase asco es la más débil (F1 0,55) por escasez de ejemplos; se esperan más errores en ella.
- La ventana de 64 tokens trunca textos largos, lo que puede perder contexto emocional relevante.
- Entrenado solo con texto en inglés de primera persona (Reddit e ISEAR); el rendimiento fuera de ese dominio o idioma no está validado.
- Riesgo de sesgo: los datos de Reddit e ISEAR no representan a la población general, y las emociones se mapean de forma simplificada a seis categorías de Ekman, perdiendo matices.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en textos ambiguos o irónicos.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar sobre el dominio objetivo antes de producción.
- No hay resultados de benchmarks verificados de forma independiente; las métricas son declaradas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/Ahmed-Tarek0/emotion-roberta-large
- Dataset GoEmotions: https://huggingface.co/datasets/go_emotions
- Dataset ISEAR: https://www.unige.ch/cisa/research/materials-and-online-research/research-material/
- Repositorio GitHub con código de entrenamiento y comparativa: enlace no disponible (la model card contiene un placeholder sin URL)
