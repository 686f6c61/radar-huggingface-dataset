# ImAXISOG/iris-gemma-4-e4b-it-gguf

## Resumen
Iris Gemma 4 E4B es un ajuste fino mediante LoRA del modelo google/gemma-4-E4B-it de Google, publicado por ImAXISOG como parte de Iris, una aplicación de escritorio para corrección gramatical y reescritura de tono que se ejecuta en local. El modelo no es un asistente general: está entrenado específicamente para dos tareas de escritura, "Fix" (corregir ortografía, gramática, mayúsculas y puntuación sin alterar nada más) y "Tones" (reescribir un mensaje como Professional, Friendly, Shorter, Clearer o Funny conservando todos los puntos y las preguntas como preguntas).

El modelo lee inglés, hindi en devanagari y hinglish (hindi escrito con caracteres latinos), pero siempre responde en inglés. Se distribuye en formato GGUF con cuantización Q4_K_M (4,58 GB) y una tabla de embeddings por capa en Q4_K, pensada para ejecutarse en equipos de escritorio con Windows y 16 GB de memoria o más. Es la variante de "mejor calidad" de la familia Iris y la recomendada para hindi y hinglish.

Su relevancia radica en el enfoque de producto: un modelo pequeño (7.463 millones de parámetros reales en safetensors) especializado en una tarea acotada y desplegable en hardware de consumo, con licencia Apache 2.0 y resultados declarados por el autor en pruebas ciegas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base google/gemma-4-E4B-it), ajuste fino con LoRA |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M para los pesos, Q4_K para la tabla de embeddings por capa (per_layer_token_embd) |
| Idiomas soportados | Entrada: inglés, hindi (devanagari), hinglish; salida: solo inglés |
| Licencia | Apache 2.0 (versión modificada de la licencia Gemma 4) |
| Formato de pesos | GGUF (llama.cpp); existe variante MLX en otro repositorio |
| Tamano del repo | 9,9 GB (archivo GGUF principal de 4,58 GB) |
| Modelo base | google/gemma-4-E4B-it |
| Libreria | gguf (llama.cpp) |

## Arquitectura y entrenamiento
El modelo parte de google/gemma-4-E4B-it, un transformer decoder-only de Google, y se ha ajustado con LoRA para dos tareas concretas de escritura. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información no está disponible. El ajuste se orienta a preservar la voz del usuario en la tarea Fix (formas cortas, jerga y registro casual se mantienen) y a reescribir en tonos predefinidos en la tarea Tones, manteniendo todos los puntos del mensaje original, quién hace qué y el formato interrogativo de las preguntas.

La innovación técnica destacable está en el empaquetado para despliegue local: el GGUF usa Q4_K_M para los pesos y Q4_K para la tabla de embeddings por capa (per_layer_token_embd), lo que reduce el peso a 4,58 GB y permite ejecución en CPU en Windows con un conjunto de trabajo de aproximadamente 5,5 GB. Existe una variante MLX de 4,54 GB para Mac con un pico de 3,6 GB de memoria. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades
- Corrección de texto (Fix): ortografía, gramática, mayúsculas y puntuación, sin cambiar nada más; un mensaje sin errores se devuelve sin cambios.
- Reescritura por tono (Tones): Professional, Friendly, Shorter, Clearer y Funny, conservando todos los puntos, las atribuciones de acciones y las preguntas como preguntas.
- Comprensión de entrada multilingüe: inglés, hindi en devanagari y hinglish, con salida siempre en inglés.
- Ejecución en local y en dispositivo (on-device) mediante llama.cpp y MLX.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento; el modelo está entrenado exclusivamente para las dos tareas descritas.

## Casos de uso
- Corrección de correos y mensajes antes de enviarlos: el modelo corrige ortografía y puntuación sin reescribir la voz del usuario, adecuado para quienes escriben rápido y quieren un repaso rápido en local.
- Reescritura de mensajes en tono profesional: convierte un borrador informal en un texto Professional conservando cada punto y cada pregunta, útil en comunicaciones laborales.
- Acortado de textos largos: la tarea Shorter reduce la longitud manteniendo la información y las preguntas, apropiado para resúmenes de mensajes o notas.
- Clarificación de instrucciones: la tarea Clearer reordena y simplifica mensajes ambiguos antes de enviarlos a un equipo o a un cliente.
- Normalización de hinglish a inglés: traduce y corrige mensajes escritos en hindi con caracteres latinos a inglés correcto, con un 95% de aceptación declarada en la prueba ciega del autor.
- Integración en aplicaciones de escritorio: al ser un GGUF de 4,58 GB ejecutable en CPU, puede incrustarse en editores de texto o clientes de correo para ofrecer corrección y reescritura sin enviar datos a la nube.
- Despliegue en equipos con recursos limitados: la variante MLX (3,6 GB de pico) y la GGUF (5,5 GB de conjunto de trabajo) permiten usarlo en Mac de 16 GB y PC Windows de 16 GB o más.

## Benchmarks y rendimiento
Resultados declarados por el autor en pruebas ciegas propias (Iris blind test), no verificados de forma independiente:

| Tarea | Gemma 4 E4B-it sin entrenar | Iris Lighter (E2B) | Iris Best quality (E4B) |
|---|---|---|---|
| English Fix: aceptado (50 borradores) | 52% | 86% | 90% |
| Professional and Friendly: enviaría (100 respuestas) | 86% | 88% | 93% |
| Shorter and Clearer: enviaría (100 respuestas) | 75% | 86% | 90% |
| Funny: enviaría (50 respuestas) | 4% | 56% | 66% |
| Hindi y Hinglish, Fix (a inglés): aceptado (82 borradores) | no disponible | no disponible | 95% |
| Hindi y Hinglish, tonos (a inglés): enviaría (240 respuestas) | no disponible | no disponible | 76% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM/memoria estimada: aproximadamente 5,5 GB de conjunto de trabajo en Windows con el GGUF Q4_K_M (4,58 GB de descarga); en Mac con MLX, 3,6 GB de pico de memoria.
- GPU recomendadas: no se especifican GPU concretas; el modelo está pensado para ejecución en CPU en Windows y para Apple Silicon vía MLX. No se documenta soporte optimizado para A100, H100 o RTX 4090.
- GPU de consumo: cabe en equipos con 16 GB de memoria o más; en Mac de 8 GB el autor recomienda las variantes menores (Qwen 3.5 2B o 0.8B) en lugar de este modelo.
- Opciones de despliegue: llama.cpp (formato GGUF) y MLX (variante específica para Mac). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Iris Gemma 4 E4B (este) | 7.463 M | no disponible | Corrección y tono, EN/HI/Hinglish | Apache 2.0 | GGUF y MLX |
| Iris Lighter (Gemma 4 E2B) | no disponible | no disponible | Mismas tareas, menor calidad | Apache 2.0 | GGUF y MLX |
| Iris Fast (Qwen 3.5 2B) | no disponible | no disponible | Mismas tareas, inglés diario y bajo consumo | no disponible | GGUF y MLX |
| Iris Tiny (Qwen 3.5 0.8B) | no disponible | no disponible | Mismas tareas, equipos de 4 GB | no disponible | GGUF y MLX |

Las alternativas comparables son las otras variantes de la propia familia Iris, ya que no se dispone de datos de modelos externos equivalentes en la información proporcionada.

## Limitaciones y advertencias
- Modelo especializado: solo realiza corrección y reescritura de tono; no es un asistente general ni soporta tool calling, agentes, visión o audio.
- Salida monolingüe: aunque entiende hindi y hinglish, siempre responde en inglés, lo que limita su uso en flujos que requieran salida en hindi.
- Resultados no verificados: todas las métricas proceden de pruebas ciegas del propio autor (verified: false) y no han sido replicadas de forma independiente.
- Riesgo de alucinación: en la tarea Tones puede introducir o alterar matices al reescribir; el autor advierte que la tarea Funny solo convence en el 66% de los casos, por lo que no es fiable para reescrituras humorísticas.
- Licencia: Apache 2.0, pero descrita como versión modificada de la licencia Gemma 4; conviene revisar los términos enlazados antes de uso comercial.
- Contexto: la longitud de contexto no está documentada, lo que dificulta planificar su uso con textos largos.
- Hardware: en equipos con menos de 16 GB de memoria el autor recomienda otras variantes de menor tamaño.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante MLX: https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-mlx
- Variante Gemma 4 E2B: https://huggingface.co/ImAXISOG/iris-gemma-4-e2b-it-gguf
- Variante Qwen 3.5 2B GGUF: https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-gguf
- Variante Qwen 3.5 2B MLX: https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-mlx
- Variante Qwen 3.5 0.8B GGUF: https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-gguf
- Variante Qwen 3.5 0.8B MLX: https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-mlx
- Colección de modelos Iris: https://huggingface.co/collections/ImAXISOG/iris-writing-models-6afd5f1c54a5d9692f56c625
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
