# cminst/vocabular-qwen3.5-superbpe

## Resumen
Vocabular es un conjunto de checkpoints de investigación publicados por el usuario cminst que amplía la tokenización de entrada de Qwen3.5 mediante 100 000 tokens adicionales de entrada, sin modificar el vocabulario de salida. Comparte tokenizador entre las variantes de 2B y 9B, y está pensado para cargarse sobre el Qwen3.5 original (que actúa como backbone) en lugar de sustituirlo. El problema que aborda es la asimetría entre el coste de codificación de entrada y la salida del modelo: aumenta la granularidad de la entrada para representar mejor secuencias largas o específicas sin tocar el head de generación.

Los artefactos están separados por tamaño y por fase de entrenamiento: `shared-td.safetensors` contiene las 100 000 filas de embeddings de entrada añadidas, generadas por un generador compartido de ancho 2048 tras destilación de tokens, y `joint-kd.safetensors` contiene además las capas finales de lenguaje, la normalización final y los embeddings nuevos tras 9 987 actualizaciones sobre 1 000 017 721 posiciones de predicción del asistente. La descarga de pesos y el uso del tokenizador extendido requieren aplicar los supermerges de BoundlessBPE v2 sobre los pretokens completos del contenido del usuario, preservando los IDs originales de plantilla, tokens especiales y turnos del asistente.

Su relevancia es experimental: el repositorio ocupa 19,1 GB, no tiene pipeline declarado ni descargas registradas, y la model card advierte de que se trata de checkpoints de investigación que necesitan las revisiones exactas del modelo original indicadas en `backbones.json`.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer condicional derivado de Qwen3.5 (backbone de lenguaje + visión en el modelo original) |
| Parametros totales | No disponible de forma independiente; 2B y 9B según el backbone Qwen3.5 elegido |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se publican en safetensors y la carga de referencia se describe en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`shared-td.safetensors`, `joint-kd.safetensors`) |

| Parametro adicional | Valor |
|---|---|
| Tokens de entrada añadidos | 100 000 |
| IDs nativos nuevos | 248044 a 348043 (mapean a IDs de entrada 248320 a 348319) |
| Vocabulario de salida | Sin cambios respecto a Qwen3.5 |
| Repositorio | 19,1 GB |
| Modelos base | Qwen/Qwen3.5-2B y Qwen/Qwen3.5-9B |
| Fecha de creación | 2026-12-26 |
| Fecha de actualización | 2026-12-26 |

## Arquitectura y entrenamiento
El modelo reutiliza la arquitectura de generación condicional de Qwen3.5 y solo sustituye el módulo de embeddings de entrada y, en la variante `joint-kd`, las capas finales de lenguaje y la normalización final. El generador compartido que produce las 100 000 filas nuevas tiene ancho 2048; las filas están ordenadas por IDs de entrada 248320 a 348319 y se concatenan a las embeddings originales de 248 320 filas, cuyos embeddings de salida y head quedan intactos. La carga se realiza mediante `inputs_embeds`: la función `load_vocabular` del README carga el estado, valida que las claves cuelguen de `body.` y que la única clave ausente sea `embed_tokens.weight`, y devuelve la concatenación de embeddings antiguas y nuevas.

El entrenamiento descrito consta de dos fases. Primero, destilación de tokens para generar las filas de embeddings del generador de ancho 2048 (`shared-td.safetensors`). Después, entrenamiento conjunto durante 9 987 actualizaciones sobre 1 000 017 721 posiciones de predicción del asistente, que produce `joint-kd.safetensors` con embeddings nuevas, capas finales de lenguaje y normalización final. Los exports no incluyen estado de entrenamiento ni la red generadora. La tokenización utiliza la plantilla de chat original de Qwen y un `tokenizer.json` original, y aplica supermerges de BoundlessBPE v2 (`tokenizer.model`) solo a pretokens completos dentro del contenido del usuario, preservando los IDs originales de plantilla, tokens especiales y turnos del asistente.

## Capacidades
- Generación condicional de texto sobre la arquitectura base Qwen3.5 (2B o 9B), con codificación de entrada ampliada a 100 000 tokens adicionales.
- Tokenización asimétrica para entrada: el vocabulario de salida permanece igual y se decodifica con el tokenizador original.
- Inserción de embeddings mediante `inputs_embeds`, con tokenizador extendido compartido entre las variantes de 2B y 9B.
- Reutilización de la plantilla de chat original de Qwen y preservación de tokens de plantilla, especiales y del asistente.
- Variante `shared-td` para conservar el backbone de lenguaje de serie y añadir solo los embeddings nuevos.
- Variante `joint-kd` con capas finales de lenguaje, normalización y embeddings nuevas entrenadas conjuntamente.
- Capacidades de visión conservadas del modelo Qwen3.5 original (los pesos de visión no se modifican).
- Soporte de tool calling, agentes, razonamiento o modo thinking: no detalles disponibles en la información proporcionada; depende del backbone Qwen3.5 utilizado.

## Casos de uso
- Investigación de tokenización asimétrica: usar el checkpoint para estudiar cómo influye ampliar el vocabulario de entrada con tokens super-BPE sobre el coste y la calidad de un backbone Qwen3.5 congelado.
- Evaluación de compresión de contexto de entrada: aprovechar los 100 000 tokens adicionales para representar secuencias largas o vocabulario de dominio sin cambiar el head de salida.
- Mediciones de adaptación del backbone: la variante `joint-kd` permite comparar el efecto de afinar las capas finales y los embeddings nuevos frente a mantener el backbone de serie.
- Prototipos de sistemas de atención al cliente o procesado de documentos con Qwen3.5: la variante de 2B cabe en GPUs de consumo y permite pruebas de codificación de entradas específicas antes de escalar al modelo de 9B.
- Reproducción de experimentos: el README y `backbones.json` permiten fijar revisiones exactas de Qwen3.5 y comparar resultados de forma reproducible en pipelines de investigación.
- Integración en pipelines de generación condicional: la API `load_vocabular` devuelve las embeddings concatenadas, por lo que puede combinarse con el modelo Qwen3.5 cargado en BF16 para usar el tokenizador extendido sin modificar el modelo de salida.
- Estudio de fusión de tokens de dominio: aplicar BoundlessBPE v2 sobre contenido de usuario para analizar si reduce la longitud de entrada en dominios técnicos, manteniendo los IDs de conversación y especiales sin cambios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el modelo base Qwen3.5-2B en BF16 ronda los 4-5 GB de pesos y el de 9B en BF16 ronda los 18 GB, valores derivados del número de parámetros y no confirmados en la documentación publicada.
- GPU recomendadas: no especificadas en la información disponible; la carga de referencia usa un único dispositivo en BF16, por lo que es aplicable a GPU con VRAM suficiente para 2B o 9B en BF16.
- Compatibilidad con GPU de consumo: la variante 2B en BF16 puede caber en GPUs de consumo de 8-12 GB si se añade margen para activaciones; la variante 9B en BF16 requiere una GPU de clase profesional o varias de consumo; no se proporcionan requisitos confirmados.
- Despliegue: solo se documenta la carga con PyTorch y `safetensors.torch.load_file` y el paso de vectores vía `inputs_embeds`; no se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Vocabulario de entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cminst/vocabular-qwen3.5-superbpe (2B) | 2B (backbone) | 348 320 (base + 100 000) | No disponible | Apache 2.0 | Hugging Face, 19,1 GB |
| cminst/vocabular-qwen3.5-superbpe (9B) | 9B (backbone) | 348 320 (base + 100 000) | No disponible | Apache 2.0 | Hugging Face, 19,1 GB |
| Qwen/Qwen3.5-2B | 2B | 248 320 | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B | 9B | 248 320 | No disponible | Apache 2.0 | Hugging Face |

La comparativa con otras obras de tokenización asimétrica no está disponible en la información proporcionada.

## Limitaciones y advertencias
- Son checkpoints de investigación: requieren el Qwen3.5 original con las revisiones exactas de `backbones.json` y no funcionan como modelos autónomos.
- Cargar el tokenizador original por sí solo nunca selecciona las filas nuevas: es imprescindible aplicar los supermerges de BoundlessBPE v2 solo a pretokens completos del contenido de usuario.
- No se publican datos de contexto, idiomas, benchmarks, cuantizaciones, latencia ni latencia de inferencia; cualquier cifra al respecto no está confirmada.
- Los exports no incluyen estado de entrenamiento ni la red generadora, lo que limita la reproducibilidad del entrenamiento completo.
- El vocabulario de salida no cambia: los nuevos tokens solo se usan en entrada y las salidas se decodifican con el tokenizador original.
- La licencia Apache 2.0 cubre el modelo original y sus derivados, pero debe verificarse el cumplimiento de las condiciones de distribución y los posibles usos adicionales del proveedor.
- El repositorio tiene 0 descargas y 0 likes registrados en el momento de la publicación, por lo que no hay evidencia comunitaria de estabilidad o rendimiento en producción.
- Riesgo de alucinación y sesgos: no hay información específica del modelo; dependen del backbone Qwen3.5 y de la calidad de los datos de entrenamiento conjunto.
- La tokenización extendida puede degradar la coherencia si los supermerges se aplican fuera del contenido de usuario o rompen tokens de plantilla.

## Enlaces
- Hugging Face: https://huggingface.co/cminst/vocabular-qwen3.5-superbpe
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada.
