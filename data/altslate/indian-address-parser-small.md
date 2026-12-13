# altslate/indian-address-parser-small

## Resumen

Indian Address Parser (small) es un modelo de clasificación de tokens (token classification) especializado en descomponer direcciones postales de la India en sus componentes estructurados: número de vivienda, calle, localidad, punto de referencia, ciudad, estado y código postal. Lo desarrolla el usuario altslate y se construye sobre jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT con 140.647.311 parámetros. Su pipeline es `token-classification` y está pensado para ejecutarse con rapidez incluso en CPU, lo que lo hace apto para integraciones de alto volumen en logística, comercio electrónico o validación de datos.

El modelo aborda un problema concreto: las direcciones indias rara vez siguen un formato canónico. Llegan en inglés, en hindi con escritura devanagari, en hinglish (mezcla romanizada de hindi e inglés), con abreviaturas de courier, con el orden de los campos alterado o como notas de WhatsApp. Un parser genérico o un LLM grande suele fallar en estos casos o resulta caro de operar. Este modelo, al ser un tagger compacto, devuelve spans copiados literalmente del texto de entrada sin reescribir ni normalizar nada.

La relevancia actual reside en su relación coste-rendimiento: según la model card, supera en su conjunto de test retenido a todos los parsers abiertos de direcciones indias que localizaron (12 evaluados), incluido un LLM de 1.5B, con una licencia Apache-2.0 y datos de entrenamiento de fuentes permisivas. No obstante, el propio autor advierte que en un segundo conjunto etiquetado por otro anotador no logra superar a todos, por lo que la ventaja depende del régimen de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base jhu-clsp/mmBERT-small |
| Parametros totales | 140.647.311 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo incluye safetensors y ONNX) |
| Idiomas soportados | en, hi (incluye hinglish romanizado y devanagari) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un token tagger basado en mmBERT-small, un encoder transformer de la familia ModernBERT adaptado a multilingüismo. Con 140M de parámetros, la arquitectura es la de un encoder bidireccional que asigna una etiqueta BIO a cada token de la dirección de entrada, y la decodificación se realiza típicamente con `aggregation_strategy="simple"` en el pipeline de transformers para agrupar spans contiguos por entidad. El repo incluye pesos en safetensors y una exportación ONNX, lo que facilita el despliegue en entornos sin PyTorch o con aceleración específica.

El entrenamiento parte del dataset gagan1985/indian-addresses-raw, con etiquetas derivadas de fuentes permisivas. La model card indica que los conjuntos de test se construyeron específicamente para la comparación, con 600 direcciones limpias procedentes del registro mercantil MCA y listas de sucursales bancarias (sin filas usadas en entrenamiento) y 300 direcciones "sucias" reescritas por Qwen3.8-27B en cuatro estilos: nota de courier, hinglish de WhatsApp, devanagari completo y orden alterado. Las etiquetas de test se generaron con el mismo modelo, conservando solo las copiadas literalmente de la dirección. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO (no aplicable a un tagger de este tipo).

## Capacidades

- Extracción de entidades de dirección en siete campos: house, street, locality, landmark, city, state y pincode.
- Procesamiento de direcciones limpias, estilo courier, estilo WhatsApp en hinglish, con orden alterado y en escritura devanagari.
- Manejo de abreviaturas y variantes ("mh" para Maharashtra, "opp." para "opposite", "near" como indicador de landmark).
- Salida basada en spans literales del texto de entrada: no reescribe, no normaliza y no traduce.
- Capacidad multilingüe limitada a inglés, hindi y hinglish romanizado.
- No soporta tool calling ni function calling (es un modelo de clasificación, no generativo).
- No soporta razonamiento multi-paso ni modo thinking.
- No tiene capacidades de visión ni audio.

## Casos de uso

- Normalización de direcciones en logística y última milla: el modelo descompone direcciones de courier con abreviaturas y notas ("metro station ke paas", "opp. SBI Bank") en campos estructurados para enrutamiento y geocodificación.
- Validación de direcciones en comercio electrónico: al extraer city, state y pincode por separado, permite comprobar la coherencia entre estado y código postal antes de confirmar un pedido.
- Enriquecimiento de bases de datos de clientes: procesar lotes de direcciones heterogéneas (registro mercantil, listas bancarias) para poblar columnas estructuradas sin intervención manual.
- Procesamiento de mensajes de WhatsApp en atención al cliente: el modelo lee direcciones escritas en hinglish coloquial ("bhaiya ghar ka address: 23 gali no 4...") y extrae los campos útiles para crear una entrega.
- Digitalización de direcciones en devanagari: convierte direcciones en escritura hindi a campos etiquetados para sistemas que operan en inglés, sin necesidad de traducción previa.
- Preprocesamiento para geocodificación: al aislar locality, city y pincode, se pueden construir consultas más precisas contra APIs de mapas y reducir falsos positivos.
- Despliegue en CPU a bajo coste: al ser un modelo de 140M parámetros, puede ejecutarse en servidores sin GPU para validación en tiempo real dentro de formularios web.

## Benchmarks y rendimiento

La model card reporta exact match (EM) medio sobre siete campos, con F1 por campo promediado. Los conjuntos de test son: Clean (600), Messy (300) y Devanagari (subconjunto del messy). La columna "gagan gold" corresponde a un conjunto con anotación humana.

| Modelo | Tamano | Licencia | Clean | Messy | Devanagari | gagan gold |
|---|---|---|---|---|---|---|
| Este modelo | 140M | Apache-2.0 | 0.649 | 0.707 | 0.650 | 0.516 |
| abr-6024/indian-address-parser-1.5B (LLM) | 1.5B | Apache-2.0 | 0.509 | 0.403 | 0.164 | 0.506 |
| gagan1985/qwen3-0.6b-indian-address-parser (LLM) | 0.6B | Apache-2.0 | 0.502 | 0.354 | 0.350 | 0.812 |
| shiprocket-ai/open-tinybert-indian-address-ner | 66M | Apache-2.0 | 0.455 | 0.446 | 0.115 | 0.369 |
| sandstromPL/muril-indian-address-parser | 237M | Apache-2.0 | 0.361 | 0.487 | 0.451 | 0.348 |
| shiprocket-ai/open-indicbert-indian-address-ner | 33M | no indicada | 0.354 | 0.481 | 0.269 | 0.302 |
| gagan1985/tinybert-4l-312d-indian-address-parser | 14M | Apache-2.0 | 0.374 | 0.296 | 0.177 | 0.675 |
| gagan1985/flan-t5-small-indian-address-parser | 77M | Apache-2.0 | 0.374 | 0.173 | 0.115 | 0.669 |

La model card menciona además cinco modelos encontrados tras la publicación, de los que se evaluaron cuatro en los mismos conjuntos; el quinto (howdoiuse-keyboard/indian-address-parser-model) no pudo ejecutarse por usar una cabeza CRF sin código de carga. Los resultados de esos cuatro no están completos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 140M parámetros; en fp32 ocupa aproximadamente 560 MB de pesos, en fp16 unos 280 MB y en int8 unos 140 MB. La VRAM total dependerá del batch y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior permite lotes grandes. Para producción de alto throughput, una T4 o L4 es adecuada.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: pipeline de transformers, exportación ONNX (incluida en el repo), ONNX Runtime, y potencialmente llama.cpp/Ollama no aplican al no ser un modelo generativo. vLLM y TGI no están orientados a token classification de este tipo.
- Latencia y throughput: no disponibles de forma numérica en la información proporcionada; la model card afirma que "runs fast on CPU" al ser un modelo de 140M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (clean/messy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 140M | no disponible | 0.649 / 0.707 | Apache-2.0 | Hugging Face |
| abr-6024/indian-address-parser-1.5B | 1.5B | no disponible | 0.509 / 0.403 | Apache-2.0 | Hugging Face |
| gagan1985/qwen3-0.6b-indian-address-parser | 0.6B | no disponible | 0.502 / 0.354 | Apache-2.0 | Hugging Face |
| sandstromPL/muril-indian-address-parser | 237M | no disponible | 0.361 / 0.487 | Apache-2.0 | Hugging Face |
| shiprocket-ai/open-tinybert-indian-address-ner | 66M | no disponible | 0.455 / 0.446 | Apache-2.0 | Hugging Face |

La comparación se limita a los datos de la model card; no se dispone de información sobre longitud de contexto ni sobre latencia comparada de estos modelos.

## Limitaciones y advertencias

- Error frecuente: el número de vivienda se pierde cuando es corto ("No 7", "मकान नंबर 45") o se fusiona con la calle ("23 gali no 4"). Esto afecta a la precisión en direcciones con numeración minimalista.
- El modelo devuelve spans literales: no normaliza "mh" a "Maharashtra" ni traduce devanagari; cualquier normalización debe hacerse en postprocesado.
- En el conjunto "gagan gold" con anotación humana, el modelo (0.516) queda por debajo de gagan1985/qwen3-0.6b (0.812) y de otros modelos pequeños, lo que sugiere que su ventaja depende del régimen de datos y no es universal.
- Los conjuntos de test fueron etiquetados por Qwen3.8-27B, no por anotadores humanos, salvo el conjunto "gagan gold"; esto puede introducir sesgo en la evaluación.
- Idiomas limitados a inglés, hindi y hinglish romanizado; no cubre otras lenguas indias (tamil, telugu, bengala, etc.) pese a que la India es multilingüe.
- Riesgo de alucinación bajo en un tagger extractivo, pero puede asignar etiquetas incorrectas a tokens ambiguos (por ejemplo, un landmark que parece una calle).
- Licencia Apache-2.0 permite uso comercial, pero el autor indica que los datos de entrenamiento provienen de fuentes permisivas; conviene verificar la procedencia del dataset gagan1985/indian-addresses-raw para cumplimiento estricto.
- El modelo tiene 0 descargas y 0 likes en el momento de la información; es un artefacto reciente (creado en diciembre de 2026) sin validación comunitaria amplia.
- No se especifica la longitud máxima de secuencia soportada, lo que puede ser relevante para direcciones muy largas con múltiples líneas.

## Enlaces

- Hugging Face: https://huggingface.co/altslate/indian-address-parser-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de entrenamiento: https://huggingface.co/datasets/gagan1985/indian-addresses-raw
- Modelo comparado (LLM 1.5B): https://huggingface.co/abr-6024/indian-address-parser-1.5B
- Modelo comparado (Qwen3 0.6B): https://huggingface.co/gagan1985/qwen3-0.6b-indian-address-parser
- Modelo comparado (TinyBERT): https://huggingface.co/shiprocket-ai/open-tinybert-indian-address-ner
- Modelo comparado (MuRIL): https://huggingface.co/sandstromPL/muril-indian-address-parser
- Modelo comparado (IndicBERT): https://huggingface.co/shiprocket-ai/open-indicbert-indian-address-ner
- Modelo comparado (TinyBERT 4L): https://huggingface.co/gagan1985/tinybert-4l-312d-indian-address-parser
- Modelo comparado (Flan-T5): https://huggingface.co/gagan1985/flan-t5-small-indian-address-parser
- Modelo no ejecutable (CRF): https://huggingface.co/howdoiuse-keyboard/indian-address-parser-model
