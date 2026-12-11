# Alhasan/camelbert-egyptian-arabic-nlu

## Resumen

CAMeLBERT Egyptian Arabic NLU es un encoder BERT de 110 millones de parámetros con dos cabezas de clasificación, desarrollado por Alhasan Abdellatif y publicado bajo licencia Apache 2.0. Resuelve una tarea concreta: la comprensión de lenguaje natural (NLU) para asistentes de voz en árabe egipcio, combinando clasificación de intención sobre el token `[CLS]` y etiquetado de slots en formato BIO sobre la secuencia de tokens. El modelo parte de `CAMeL-Lab/bert-base-arabic-camelbert-da` y se ha ajustado fino sobre el corpus Amazon MASSIVE en su variante `ar-SA`, complementado con 6.500 reescrituras egipcias generadas por LLM y filtradas por reglas.

Su relevancia actual reside en la comparación que el propio autor publica: frente a alternativas basadas en LLM con LoRA (Qwen3-1.7B, Qwen3-0.6B) o modelos propietarios en modo few-shot (Claude Sonnet 5), este encoder obtiene el mejor exact match en el conjunto de test egipcio (0,625) con una latencia p50 de 8 ms en un Apple M4, es decir, 43 veces más rápido que la variante de 4 bits del modelo de 1.700 millones de parámetros. Al predecir spans del texto de entrada en lugar de generar valores libres, el modelo no puede inventar un slot, lo que resulta determinante en un esquema cerrado de intenciones y entidades.

El repositorio ocupa 0,4 GB e incluye pesos en formato `model.pt` (state dict de PyTorch), un `meta.json` con la lista de intenciones, la lista de etiquetas BIO y la longitud máxima, además del tokenizador. La arquitectura de dos cabezas es personalizada, por lo que requiere el código del proyecto para su carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT con dos cabezas (clasificación de intención sobre `[CLS]` y etiquetado BIO de slots) |
| Parametros totales | 110M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Árabe (egipcio; el ajuste parte de datos `ar-SA`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (state dict de PyTorch) más `meta.json` y tokenizador |

## Arquitectura y entrenamiento

El modelo es un encoder BERT base (12 capas, 110M de parámetros) inicializado desde `CAMeL-Lab/bert-base-arabic-camelbert-da`, un checkpoint preentrenado en árabe dialectal. Sobre la representación del token `[CLS]` se añade una cabeza de clasificación de intención con 60 clases, y sobre cada token una cabeza de etiquetado en formato BIO con 55 tipos de slot. Ambas cabezas se entrenan conjuntamente, de modo que la pérdida total combina la clasificación de secuencia y el etiquetado token a token.

El ajuste fino se realizó durante 4 épocas con AdamW, learning rate 5e-5, batch de 32, longitud máxima de 64 y warmup lineal, conservando la mejor época según exact match en validación. Los datos de entrenamiento combinan Amazon MASSIVE `ar-SA` con 6.500 reescrituras egipcias generadas por LLM y filtradas por reglas; según el autor, esta adición aportó +6,0 puntos de exact match (IC 95% [+1,5, +10,5], bootstrap emparejado), la única mejora significativa del proyecto. El propio autor advierte que la validación seguía mejorando en la época 4, por lo que el checkpoint probablemente está infraentrenado y más épocas deberían mejorar los resultados.

## Capacidades

- Clasificación de intención en árabe egipcio sobre un conjunto fijo de 60 intenciones (por ejemplo, `alarm_set`, `weather_query`).
- Etiquetado de slots en formato BIO con 55 tipos de entidad (fecha, hora, lugar, nombre de canción, artista, etc.).
- Extracción de valores por span: el modelo señala fragmentos del texto de entrada y no genera texto libre, lo que evita valores de slot inventados.
- Comprensión de frases coloquiales egipcias con mezcla de árabe estándar y dialecto.
- Inferencia de muy baja latencia (8 ms p50 en Apple M4), apta para pipelines en tiempo real.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento; es un modelo discriminativo de NLU, no generativo.

## Casos de uso

- Asistentes de voz en dispositivos: el modelo recibe la transcripción ASR de una frase egipcia y devuelve intención y slots en una sola pasada de 8 ms, lo que permite ejecutar el enrutado de comandos en local sin llamadas a API.
- Domótica y control por voz: frases como activar alarmas, luces o temporizadores se resuelven con intenciones como `alarm_set` y slots de fecha y hora, extrayendo los valores directamente del texto transcrito.
- Consultas meteorológicas: la intención `weather_query` con slots `place_name` y `date` permite construir la petición a un servicio meteorológico sin postprocesado generativo.
- Reproducción de música: aunque es el punto más débil (exact match 0,25 en `music` y 0,40 en `play`), el modelo identifica canción y artista como spans, útil como primera etapa de un pipeline con verificación posterior contra un catálogo.
- Enrutado previo a un LLM: al ser un clasificador barato y determinista, puede actuar como filtro que decide qué intenciones requieren un modelo mayor, reduciendo coste y latencia en producción.
- Investigación en dialectología árabe: sirve como línea base reproducible para comparar estrategias de adaptación dialectal (datos sintéticos frente a datos nativos) en tareas conjuntas de intención y slots.
- Prototipado de asistentes en mercados de habla egipcia: el tamaño de 0,4 GB y la licencia Apache 2.0 facilitan su despliegue en entornos con recursos limitados.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card; el conjunto de evaluación es el test egipcio con métrica de exact match.

| Modelo | Parámetros | Test egipcio (exact match) | Latencia p50 (M4) |
|---|---:|---:|---:|
| Este encoder | 110M | 0,625 | 8 ms |
| Qwen3-1.7B + LoRA, fp16 (MLX) | 1,7B | 0,595 | 881 ms |
| Qwen3-1.7B + LoRA, 4-bit (MLX) | 1,7B | 0,555 | 345 ms |
| Qwen3-0.6B + LoRA | 596M | 0,510 | 550 ms |
| Claude Sonnet 5, 5-shot | no disponible | 0,435 | ~1 s (API) |

El autor indica que la diferencia frente al modelo de 1,7B en precisión completa (+3,5 puntos) no es estadísticamente significativa, mientras que frente a la variante de 4 bits —la que se desplegaría en dispositivo— la mejora es de +7,0 puntos (IC 95% [+1,5, +12,5]) con 43 veces menor latencia y una cuarta parte del espacio en disco. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5 GB en fp32 para 110M de parámetros; menos de 0,3 GB en fp16. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencias de milisegundos. Para lotes grandes, una RTX 4090, A100 o H100 quedan sobredimensionadas para este modelo.
- GPU de consumo: sí, en cualquier tarjeta con al menos 1 GB de memoria; también en Apple Silicon mediante MLX o PyTorch MPS (la latencia de 8 ms se midió en un M4).
- Opciones de despliegue: la arquitectura de dos cabezas es personalizada, por lo que requiere el paquete `lahja` del repositorio del autor (`EncoderPredictor`). No es compatible directamente con vLLM, TGI, llama.cpp ni Ollama, que esperan arquitecturas estándar de Hugging Face Transformers.
- Latencia y throughput: 8 ms p50 por petición en Apple M4 según el autor; el throughput en lote no está publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Test egipcio (exact match) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Este encoder | 110M | 64 tokens | 0,625 | Apache 2.0 | Hugging Face + GitHub |
| Qwen3-1.7B + LoRA fp16 | 1,7B | no disponible | 0,595 | según modelo base | Adaptador LoRA del proyecto |
| Qwen3-1.7B + LoRA 4-bit | 1,7B | no disponible | 0,555 | según modelo base | Adaptador LoRA del proyecto |
| Qwen3-0.6B + LoRA | 596M | no disponible | 0,510 | según modelo base | Adaptador LoRA del proyecto |
| Claude Sonnet 5 (5-shot) | no disponible | no disponible | 0,435 | propietaria | API |

La comparación es específica de la tarea de intención y slots en egipcio; en tareas generativas abiertas los LLM de la tabla superan ampliamente a este encoder, que no genera texto.

## Limitaciones y advertencias

- Solo cubre árabe egipcio; otros dialectos árabes no han sido evaluados.
- Esquema fijo de 60 intenciones y 55 tipos de slot: añadir una intención nueva exige reentrenar, mientras que un LLM solo requeriría cambiar el prompt.
- Rendimiento más bajo en las intenciones `music` (0,25) y `play` (0,40), donde los slots son nombres de canciones y artistas.
- Checkpoint probablemente infraentrenado: la validación seguía mejorando al final de las 4 épocas.
- Longitud máxima de 64 tokens, insuficiente para entradas largas o conversaciones multi-turno sin truncar.
- Riesgo de alucinación bajo en los valores de slot, ya que se extraen como spans del texto; el riesgo se traslada a la clasificación de intención cuando la frase es ambigua o contiene ruido de ASR.
- No se han publicado evaluaciones de sesgo en la información disponible.
- Licencia Apache 2.0, que permite uso comercial con atribución y sin garantías; conviene revisar las condiciones del modelo base CAMeLBERT y de los datos MASSIVE empleados en el ajuste.
- La carga requiere código propio del proyecto; no es un modelo plug-and-play con `transformers` estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alhasan/camelbert-egyptian-arabic-nlu
- Repositorio del proyecto: https://github.com/Alhasan-Abdellatif/Egyptian-Arabic-understanding-for-voice-assistants
- Dataset Amazon MASSIVE: https://github.com/alexa/massive
- Modelo base CAMeLBERT DA: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-da
