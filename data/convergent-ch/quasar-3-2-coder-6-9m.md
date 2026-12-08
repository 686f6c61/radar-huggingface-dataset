# Convergent-ch/Quasar-3.2-Coder-6.9M

## Resumen

Quasar 3.2-Coder-6.9M es un modelo de lenguaje de 6,9 millones de parámetros desarrollado por Convergent-ch, especializado en la generación de fragmentos cortos de código Python y páginas HTML sencillas. Se trata de un ajuste fino (fine-tune) del modelo Pico 1.3 Coding Large, del mismo autor, entrenado desde cero y orientado a un caso de uso muy acotado: la escritura de funciones breves y estructuras HTML básicas cuando la petición incluye la palabra clave `codingPico`. Sin esa palabra, el modelo mantiene una conversación breve y, si se le solicita código, indica al usuario que añada el término de activación.

La relevancia de este modelo no reside en su capacidad bruta, sino en su naturaleza extrema: es un experimento de "small language model" que demuestra hasta qué punto se puede comprimir un modelo de código en menos de siete millones de parámetros. La arquitectura es un decoder estilo Llama con 6 capas, tamaño oculto de 256, 4 cabezas de atención (con 4 cabezas KV) y activación SwiGLU de dimensión 704, usando RoPE. El contexto es de solo 1.024 tokens y el vocabulario de 8.192 tokens, heredado del modelo base.

La versión 3.2 incorpora mejoras medibles sobre su predecesor: la tasa de tareas Python que pasan sus tests sube del 76 % al 82 %, las páginas HTML con estructura válida del 90 % al 96,7 %, y las comprobaciones de identidad del 3/6 al 6/6. Está publicado bajo licencia Apache 2.0 y disponible en formatos safetensors (bf16) y GGUF (F16, 14,1 MB), lo que lo hace desplegable en prácticamente cualquier hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama-style decoder, 6 capas, hidden size 256, 4 heads / 4 KV heads, SwiGLU 704, RoPE |
| Parametros totales | 6.917.376 (embeddings de entrada y salida atados) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | GGUF F16 (14,1 MB); safetensors en bf16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (F16) |
| Vocabulario | 8.192 tokens (mismo tokenizer que Pico-1.3-Coding-Large) |
| Fecha de publicacion | 2026-12-08 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de tipo Llama con 6 capas, dimensión oculta de 256, 4 cabezas de atención y 4 cabezas KV (sin GQA efectivo, ya que el número de cabezas de query y de KV coincide), activación SwiGLU con dimensión intermedia de 704 y codificación posicional rotatoria (RoPE). Los embeddings de entrada y salida están atados, lo que reduce el recuento total a 6.917.376 parámetros. El vocabulario de 8.192 tokens es el mismo que el del modelo base Pico-1.3-Coding-Large.

El entrenamiento parte del modelo Pico 1.3 Coding Large y consiste en un fine-tune de todos los pesos durante 567 pasos, con 16,7 millones de tokens y secuencias de 1.024 tokens. Se mantuvo la mezcla original de código (tareas Python y HTML con el disparador `codingPico`, pistas de activación y chats generales), renombrada con el nuevo nombre, y se amplió con una pequeña proporción de chats Quasar 3.2 sin código y con los chats de identidad de la versión 3.2 reescritos para este modelo. La pérdida de validación sobre el conjunto original bajó de 1,322 a 1,263. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de funciones cortas de Python cuando la petición contiene la palabra `codingPico`.
- Generación de páginas HTML sencillas con estructura válida bajo el mismo disparador.
- Conversación breve en inglés (chats cotidianos, empatía, instrucciones, edición, consejos) sin el disparador.
- Respuesta de identidad: el modelo se identifica correctamente en las pruebas de identidad de la versión 3.2 (6/6).
- Resolución de problemas verbales (word problems) muy básicos: 6/24 comprobaciones superadas.
- No soporta tool calling ni function calling (no disponible en la información).
- No soporta agentes ni razonamiento multi-paso (no disponible en la información).
- Capacidades multilingües limitadas al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Generación de utilidades Python de una sola función: el modelo escribe funciones cortas (por ejemplo, comprobar si un número es par) cuando se le pasa el disparador `codingPico`; encaja en scripts de prototipado rápido o en entornos educativos donde se enseña estructura de funciones.
- Maquetación HTML básica: puede producir páginas HTML con estructura válida (96,7 % de acierto en la prueba del autor) para demos, plantillas mínimas o ejercicios de iniciación al desarrollo web.
- Asistente de chat ligero en inglés: al no requerir el disparador para conversar, puede usarse como chatbot de respuestas breves en aplicaciones de bajo consumo (38-42 palabras por respuesta de media).
- Pruebas de identidad y personalidad en agentes conversacionales: con 6/6 en la prueba de identidad, sirve como base para experimentos de personificación controlada en modelos pequeños.
- Despliegue en dispositivos de recursos muy limitados: con 14,1 MB en GGUF F16, cabe en Raspberry Pi, routers o microcontroladores con suficiente RAM, lo que permite inferencia local sin GPU.
- Investigación sobre modelos de código ultracomprimidos: como caso de estudio de hasta dónde se puede reducir un modelo de código manteniendo una tasa de éxito del 82 % en tareas Python con tests.
- Generación de fragmentos de código en pipelines de CI/CD de bajo coste: para tareas de autocompletado o generación de snippets en entornos donde no se justifica un modelo grande.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible):

| Prueba | Pico 1.3 Coding Large | Quasar 3.2-Coder-6.9M |
|---|---:|---:|
| Tareas Python que pasan sus tests | 76 % | 82 % |
| Páginas HTML con estructura válida | 90 % | 96,7 % |
| Comprobaciones de chat superadas (de 111) | 14 | 21 |
| Identidad | 3/6 | 6/6 |
| Respuestas con bucles (de 180) | 5 | 11 |
| Conocimiento | 0/36 | 1/36 |
| Problemas verbales | 3/24 | 6/24 |
| Instrucciones | 6/30 | 6/30 |
| Edición | 2/15 | 2/15 |
| Palabras medias por respuesta | 38 | 42 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en cualquier cuantización; en F16 el archivo GGUF ocupa 14,1 MB, por lo que la RAM necesaria es mínima (del orden de decenas de MB incluyendo el contexto de 1.024 tokens).
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) lo ejecuta sin problema, pero no es necesaria.
- Cabe en cualquier GPU consumer y en dispositivos de placa única (Raspberry Pi, etc.).
- Opciones de despliegue: Ollama (con el Modelfile proporcionado), llama.cpp (formato GGUF), transformers con safetensors, text-generation-inference (el tag `text-generation-inference` está presente en el repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, la latencia en CPU debería ser de milisegundos por token, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo base Pico 1.3 Coding Large (mismo autor, mismos 6,9 M de parámetros y misma arquitectura) es el comparable más directo, y los resultados de la tabla anterior muestran la mejora de la versión 3.2. Para alternativas de otros autores en el rango de menos de 10 M de parámetros orientadas a código, no hay datos disponibles en la información suministrada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Quasar 3.2-Coder-6.9M | 6,9 M | 1.024 | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Pico 1.3 Coding Large | 6,9 M | 1.024 | Apache 2.0 | Hugging Face |
| Otros modelos <10 M orientados a codigo | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo a menudo escribe un fragmento estándar en lugar de lo que se le pide (por ejemplo, una página de lista de tareas en vez de una página con un encabezado concreto); hay que probar cada programa generado.
- Solo cubre Python y HTML, y únicamente programas cortos.
- Bucles en las respuestas: 11 de 180 respuestas de chat se repiten (frente a 5 del modelo anterior), lo que supone un empeoramiento en este aspecto.
- El conocimiento factual es prácticamente nulo (1/36 en la prueba de conocimiento); es un modelo de código, no un asistente general.
- Las respuestas de chat son cortas (42 palabras de media) y en inglés.
- Contexto muy limitado (1.024 tokens), insuficiente para conversaciones largas o código extenso.
- Licencia Apache 2.0: permite uso comercial, pero los datos de entrenamiento provienen de la mezcla de chat Quasar 3.2, cuyas fuentes se listan en la model card de Quasar 3.2 Max y cada una se usa bajo su propia licencia; conviene revisar esas fuentes antes de un uso comercial.
- Riesgo de alucinación en las respuestas de chat y en la generación de código que no cumple la instrucción; no se han publicado evaluaciones de sesgos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Quasar-3.2-Coder-6.9M
- Modelo base Pico 1.3 Coding Large: https://huggingface.co/Convergent-ch/Pico-1.3-Coding-Large
- Model card de Quasar 3.2 Max (fuentes de datos): https://huggingface.co/Convergent-ch/Quasar-3.2-Max-800M
