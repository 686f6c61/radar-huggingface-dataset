# LatentAILabs/sankalpa-intent-hinglish

## Resumen

Sankalpa-intent-hinglish es un modelo encoder de clasificación de intenciones y extracción de slots (joint intent-slot) desarrollado por LatentAILabs, especializado en comandos cortos escritos en hinglish, es decir, hindi romanizado con mezcla de inglés tal y como se teclea en el móvil en la India. Se construye sobre XLM-RoBERTa large (560M parámetros) con dos cabezas: una de clasificación de intención sobre el esquema MASSIVE 1.1 (60 intenciones) y otra de etiquetado BIO de slots (55 tipos). El modelo lee directamente texto en script latino, sin paso intermedio de transliteración, y también procesa hindi nativo en devanagari e inglés.

La propuesta diferencial es evitar la transliteración romanizado→devanagari antes de la inferencia, que es el enfoque habitual en pipelines de asistentes de voz para hindi. Según el autor, ese paso es donde se pierde la mayor parte del rendimiento en texto code-mixed. El modelo está pensado para asistentes de voz tipo Alexa (alarmas, calendario, música, domótica, clima, transporte, listas, email, recetas, pedidos de comida).

Es relevante para equipos que construyen asistentes conversacionales o interfaces de voz para el mercado indio, donde el hinglish es la forma dominante de escritura informal. Con licencia Apache 2.0, ~560M parámetros y una latencia declarada de ~1,2 ms por comando en batch sobre una GPU L4, es un componente ligero y desplegable en infraestructura modesta. El modelo tiene 77 descargas y ningún like en el momento de redactar esta ficha, por lo que su validación por la comunidad es todavía muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) con cabeza de clasificación de intención y cabeza de etiquetado BIO de slots |
| Parametros totales | 559.890.432 (~560M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Máximo de entrenamiento: 96 tokens; longitud máxima del encoder XLM-R: 512 tokens (no confirmada como contexto efectivo para esta tarea) |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32/fp16 según repo; no se documentan GGUF ni otras) |
| Idiomas soportados | Hindi romanizado (hinglish), hindi en devanagari, inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un XLM-RoBERTa large fine-tuneado con dos cabezas en paralelo: una de clasificación sobre 60 intenciones del esquema MASSIVE 1.1 y otra de slot filling con etiquetado BIO sobre 55 tipos de slot. La entrada se divide por espacios en blanco y los slots se devuelven como spans de palabras de esa división, lo que simplifica el post-proceso pero limita la granularidad a nivel de palabra. El paquete incluye un wrapper `Sankalpa` con métodos `parse` y `parse_batch` que devuelve intención, confianza, top-3 y lista de slots.

El entrenamiento parte de los splits train/dev de MASSIVE 1.1 en hi-IN y en-US en script nativo, más hasta tres copias romanizadas por fila de hi-IN generadas con Gemma 4 26B siguiendo una guía de escritura casual de chat (sin diacríticos, palabras inglesas en ortografía inglesa, corchetes de slot preservados) y filtradas automáticamente (mismas palabras en cada corchete de slot, sin script nativo residual, longitud razonable). Se entrenó 4 épocas con AdamW, learning rate 1,5e-5, batch 32 y máximo 96 tokens, seleccionando época sobre un dev mix reservado (la mejor fue la última). No se usó ningún dato de test para entrenamiento ni selección de modelo. La innovación principal no es arquitectónica sino de datos: entrenar directamente sobre romanizado sintético de alta calidad para evitar el pipeline transliteración + modelo nativo.

## Capacidades

- Clasificación de intención entre 60 etiquetas MASSIVE 1.1 (alarm_set, iot_hue_lightoff, weather_query, play_music, calendar_set, etc.).
- Extracción de slots con tipología MASSIVE (fecha, hora, lugar, persona, canción, dispositivo, etc.) mediante etiquetado BIO.
- Procesamiento directo de hinglish y hindi romanizado sin transliteración previa.
- Procesamiento de hindi nativo en devanagari e inglés.
- Devuelve confianza y top-3 de intenciones, útil para umbrales de rechazo o fallback.
- Inferencia por lotes (`parse_batch`) para throughput en producción.
- Ejecución en GPU o CPU (la ruta CPU no está medida).
- No soporta tool calling, generación de texto, razonamiento multi-paso ni capacidades multimodales: es un clasificador, no un modelo generativo.

## Casos de uso

- Asistentes de voz para el mercado indio: el modelo convierte comandos dictados o tecleados en hinglish ("kal subah 6 baje ka alarm laga do") en intención estructurada y slots, eliminando el paso de transliteración que degrada el reconocimiento en texto code-mixed.
- Enrutado de intenciones en chatbots: con 60 intenciones de dominio asistente, sirve como primera capa de clasificación para derivar la conversación al flujo adecuado, usando el top-3 y la confianza para decidir si se pide aclaración.
- Domótica y control IoT por voz: intenciones como `iot_hue_lightoff` con slots de dispositivo y habitación permiten mapear comandos romanizados a acciones sobre dispositivos sin exigir al usuario escribir en devanagari.
- Música y entretenimiento: `play_music`, `play_radio` y slots de canción o artista habilitan selección de contenido a partir de peticiones informales en hinglish.
- Recordatorios, calendario y alarmas: las intenciones `calendar_*` y `alarm_set` con slots de fecha y hora permiten crear eventos a partir de frases naturales; el autor reporta 0,92–0,96 de accuracy en recordatorios sobre texto humano.
- Consultas de información: `weather_query`, `qa_*` y consultas de tráfico se resuelven con alta precisión (0,97 declarado en clima y tráfico sobre Hinglish-TOP), útiles como pre-clasificador antes de llamar a un servicio externo.
- Preprocesado en pipelines de voz a texto: dado su tamaño (~560M) y latencia (~1,2 ms por comando en batch sobre L4), puede colocarse detrás de un ASR para estructurar la transcripción antes de un LLM o de un motor de diálogo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Test | Filas | Metrica | Sankalpa | Alternativa reportada |
|---|---|---|---|---|
| Hinglish-TOP humano, 11 intenciones mapeadas 1:1 a MASSIVE | 3.491 | Accuracy de intención | 0,952 | No disponible |
| Hinglish-TOP "get event" → `recommendation_events` (mapeo laxo) | 448 | Accuracy de intención | 0,688 | No disponible |
| Hoja tecleada por una persona, 60 intenciones | 68 | Accuracy de intención | 0,971 | No disponible |
| MASSIVE hi test, romanizado por 3 romanizadores LLM (media) | 3 × 560 | Accuracy / slot micro-F1 | 0,858 / 0,713 | Pipeline transliteración primero: 0,776 / 0,57; Gemma 4 26B few-shot: 0,809 / 0,48 |
| MASSIVE hi test, romanizado con grafías humanas (Dakshina) | 310 | Accuracy / slot micro-F1 | 0,784 / 0,695 | No disponible |
| MASSIVE hi test, devanagari nativo | 560 | Accuracy / slot micro-F1 | 0,900 / 0,742 | Modelo solo nativo: 0,879 |
| Comandos romanizados nuevos, escritos y revisados por LLM | 175 | Accuracy / slot micro-F1 | 0,966 / 0,804 | No disponible |

Notas del autor: el pipeline de transliteración primero usa IndicXlit romanizado→devanagari y luego un XLM-R base entrenado en hindi nativo, por lo que parte de la diferencia se debe al tamaño del tronco (base vs large). El coste del romanizado frente al script nativo es de ~4 puntos de accuracy de intención y ~3 puntos de F1 de slot. Los conjuntos romanizados fueron generados por LLM, no por personas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1,1–1,5 GB para los pesos; con overhead de activaciones y batch, entre 2 y 4 GB.
- En fp32: ~2,2 GB solo de pesos; con batch y activaciones, 4–6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. El autor reporta ~1,2 ms por comando en batch sobre una NVIDIA L4. A100, H100, L4, L40S o T4 son sobredimensionadas para el modelo pero válidas para alto throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060, RTX 4090 y similares; también en GPUs integradas o CPU, aunque el autor indica que la ruta CPU no está medida.
- Opciones de despliegue: transformers (>=4.56) con torch y safetensors, tal y como documenta el autor; el tag `text-embeddings-inference` sugiere compatibilidad con TEI, aunque no se detalla configuración. No se documentan GGUF, llama.cpp, Ollama ni vLLM para este modelo.
- Latencia y throughput: ~1,2 ms por comando en batch sobre una L4 según el autor; el throughput agregado depende del tamaño de batch y no se publica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Accuracy intención (MASSIVE hi nativo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sankalpa-intent-hinglish | ~560M | 96 tokens de entrenamiento | XLM-R large fine-tuneado con romanizado sintético | 0,900 | Apache 2.0 | Hugging Face |
| Pipeline transliteración + XLM-R base nativo | ~280M + transliterador | No disponible | IndicXlit + modelo nativo | 0,879 (nativo); 0,776 en romanizado | Depende de componentes | Referencia del autor |
| Gemma 4 26B few-shot | 26B | No disponible | LLM generativo con prompt few-shot | 0,809 en romanizado / 0,48 slot F1 | Apache 2.0 (según autor) | Pesos abiertos |
| XLM-R large nativo (sin fine-tune específico hinglish) | ~560M | 512 tokens | Encoder multilingüe | No disponible | MIT | Hugging Face |

La comparativa se limita a los sistemas que el propio autor reporta; no hay evaluación independiente frente a otros clasificadores de intención para hinglish.

## Limitaciones y advertencias

- Conjunto de etiquetas fijo: las 60 intenciones MASSIVE son de asistente de voz; la mayoría de aplicaciones necesitan sus propias etiquetas y requerirían reentrenamiento o una capa de mapeo.
- Sesgo de los datos de evaluación: los conjuntos romanizados usados en los benchmarks fueron escritos por LLM, no por personas, y los conjuntos humanos (Hinglish-TOP) se redactaron a partir de prompts en inglés, lo que puede sobrerrepresentar palabras inglesas frente al tecleo espontáneo.
- Cobertura limitada de intenciones en la evaluación humana: Hinglish-TOP solo cubre 11 de las 60 intenciones, por lo que la accuracy de 0,952 no es directamente comparable con la de 0,858 sobre las 60.
- Riesgo de error en intenciones próximas: el autor señala que la mayoría de errores en `play_music` (0,85) van a `play_radio`.
- Segmentación por espacios en blanco: los slots se devuelven como spans de palabras de un split por espacios, lo que puede fallar con puntuación adjunta o palabras compuestas.
- Longitud de entrada limitada a 96 tokens en entrenamiento; comandos más largos quedan fuera de la distribución.
- Sin verificación independiente: los resultados del model-index están marcados como `verified: false` y el modelo tiene 77 descargas y 0 likes, sin validación de la comunidad.
- No es un modelo generativo: no sirve para diálogo libre, tool calling ni razonamiento; solo clasifica y etiqueta.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene evaluar en el dominio propio antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LatentAILabs/sankalpa-intent-hinglish
- Repositorio MASSIVE (esquema de 60 intenciones y 55 slots): https://github.com/alexa/massive
- Dataset MASSIVE en Hugging Face: https://huggingface.co/datasets/AmazonScience/massive
- Dataset Hinglish-TOP: https://github.com/google-research-datasets/Hinglish-TOP-Dataset
- Modelo base XLM-RoBERTa large: https://huggingface.co/FacebookAI/xlm-roberta-large
