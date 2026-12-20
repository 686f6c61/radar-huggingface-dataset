# AndersdoesTech/visk-danglish-formatter

## Resumen

Visk Danglish Formatter es un modelo de lenguaje de 4.022 millones de parámetros derivado de Qwen/Qwen3-4B mediante ajuste fino con LoRA, desarrollado por AndersdoesTech para la aplicación de dictado Visk. Su función es limpiar transcripciones de voz en danés, inglés o mezclas de ambos (danglish) antes de que la aplicación las inserte en el campo de texto activo, adaptando el formato al tipo de aplicación (código, Slack, iMessage, correo electrónico o documento). No traduce: mantiene el idioma original de la transcripción.

El modelo se distribuye como archivo GGUF cuantizado en Q4_K_M (2,5 GB) para ejecución local con llama.cpp, y devuelve la salida en JSON estructurado, con un esquema distinto para correo electrónico (saludo, cuerpo y despedida) frente al resto de modos (campo `text`). Su relevancia radica en que resuelve un problema concreto de los pipelines de dictado: eliminar muletillas, puntuación hablada, falsos puntos por pausas y errores típicos de Whisper, todo ello en un modelo pequeño que cabe en hardware de consumo.

La ficha se basa únicamente en la información publicada en la model card del repositorio de Hugging Face; los datos no disponibles se indican explícitamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-4B; detalles internos no disponibles) |
| Parámetros totales | 4.022.468.096 (4B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (según el comando de ejemplo con `-c 4096`; el modelo base Qwen3-4B soporta más, pero no se documenta el contexto efectivo tras el ajuste) |
| Tipos de cuantización | Q4_K_M (único archivo publicado, 2,5 GB) |
| Idiomas soportados | Danés (da) e inglés (en), incluido texto mezclado danglish |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B y se ajusta mediante LoRA con rango 32, alfa 64 y precisión bf16 sobre 5.860 ejemplos sintéticos. De ellos, 5.200 pares se generaron a partir de plantillas que cubren los cinco modos de salida (code, slack, imessage, email, document) en danés puro, inglés puro y frases mixtas; los 660 pares restantes enseñan al modelo a reparar errores típicos de transcripción de Whisper. Se reservaron 352 ejemplos para evaluación.

El entrenamiento es puramente supervisado sobre datos sintéticos; la model card no menciona RLHF, DPO ni otras fases de alineación. El modelo se distribuye únicamente en GGUF cuantizado Q4_K_M, pensado para inferencia local con `llama-server`. Los prompts y esquemas JSON exactos con los que se entrenó están publicados en el repositorio de GitHub de Visk (`app-macos/crates/codictate-formatter/src/prompts.rs`), y el autor indica que deben usarse esos mismos prompts para obtener los mejores resultados.

## Capacidades

- Formateo de texto dictado: corrige puntuación y mayúsculas, elimina muletillas ("øh", "um") y tartamudeos, y repara falsos puntos generados por pausas del habla.
- Reparación de errores de Whisper, aprendida mediante 660 pares específicos del conjunto de entrenamiento.
- Manejo de puntuación hablada e identificadores de código entre backticks.
- Adaptación del formato al modo de salida: `code`, `slack`, `imessage`, `email` y `document`.
- Salida en JSON estructurado: `{"text": ...}` para la mayoría de modos y `{"greeting", "body", "closing"}` para correo electrónico.
- Generación de saludos y despedidas de correo electrónico.
- Capacidad multilingüe limitada a danés, inglés y frases mezcladas danglish; no traduce entre idiomas.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso; el modelo está especializado en una única tarea de formateo.

## Casos de uso

- Dictado en Slack o mensajería de equipo: el modelo recibe la transcripción bruta y el modo `slack`, y devuelve el mensaje con puntuación, mayúsculas y sin muletillas, listo para insertar en el campo de texto.
- Redacción de correos por voz: en modo `email`, genera el JSON con saludo, cuerpo y despedida, de modo que la aplicación puede insertar cada parte en su posición correspondiente.
- Dictado de código: en modo `code`, conserva identificadores entre backticks y evita que el formateo de prosa altere nombres de variables o rutas.
- Mensajes cortos en iMessage: el modo `imessage` produce texto informal pero limpio, sin falsos puntos por pausas.
- Documentos dictados: el modo `document` aplica puntuación y estructura de prosa para textos más largos, con la advertencia de que dictados muy extensos pueden perder algún detalle por el tamaño de 4B a 4 bits.
- Integración en pipelines de dictado local: al ser un GGUF Q4_K_M de 2,5 GB ejecutable con `llama-server`, puede desplegarse en el propio portátil del usuario sin depender de la nube, manteniendo la transcripción en local.
- Corrección posterior a Whisper: los 660 pares de reparación permiten usarlo como paso de limpieza tras la transcripción, antes de la inserción final en la aplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona 352 ejemplos reservados para evaluación, pero no incluye métricas ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 2,5 GB; con la ventana de 4096 tokens y overhead de llama.cpp, cabe holgadamente en GPUs de 6-8 GB de VRAM. No se publican cifras exactas de consumo.
- GPU recomendadas: no disponibles en la documentación; por tamaño, cualquier GPU consumer con 6 GB o más (RTX 3060, RTX 4060, RTX 4090) es suficiente. No se mencionan A100 ni H100, innecesarias para este tamaño.
- Cabe en GPU consumer: sí, al ser un modelo de 4B en Q4_K_M.
- Opciones de despliegue: llama.cpp mediante `llama-server` (método documentado por el autor, con `-c 4096 --port 8091`); al ser GGUF, también es compatible con otros runners de llama.cpp como Ollama o llama-cpp-python, aunque no se documentan explícitamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Visk Danglish Formatter | 4B | 4096 (configurado) | Formateo de dictado da/en | Apache-2.0 | GGUF Q4_K_M |
| Qwen/Qwen3-4B (base) | 4B | no disponible en esta ficha | Modelo generalista | Apache-2.0 | safetensors y GGUF |
| Visk Danglish Turbo | no disponible | no disponible | Transcripción de voz (modelo previo del mismo autor) | no disponible | no disponible |

El modelo base Qwen3-4B es el punto de partida y sirve como referencia de tamaño y licencia, pero no está especializado en formateo de dictado ni en danglish. Visk Danglish Turbo es el modelo de transcripción que alimenta a este formateador en el pipeline de Visk; sus especificaciones no se detallan en la información disponible.

## Limitaciones y advertencias

- Al ser un modelo de 4B cuantizado a 4 bits, los dictados muy largos pueden perder algún detalle; la aplicación Visk mitiga esto con una pasada de limpieza determinista previa y conservando la transcripción bruta junto al texto formateado.
- Entrenado con ejemplos sintéticos: los estilos de escritura poco habituales se normalizan hacia los patrones de las plantillas.
- Solo cubre danés, inglés y mezclas danglish; no traduce ni está pensado para otros idiomas.
- Depende de usar los prompts y esquemas JSON exactos del repositorio de Visk; con otros prompts el rendimiento puede degradarse.
- Licencia Apache-2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia en producción.
- Riesgo de alucinación no cuantificado en la documentación; al ser una tarea de reescritura con la transcripción como entrada, el riesgo principal es la pérdida o alteración de detalles, no la invención de contenido.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AndersdoesTech/visk-danglish-formatter
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Modelo de transcripción Visk Danglish Turbo: https://huggingface.co/AndersdoesTech/visk-danglish-turbo
- Repositorio de Visk en GitHub: https://github.com/TheAndersMadsen/visk
- Prompts y esquemas JSON de entrenamiento: https://github.com/TheAndersMadsen/visk/blob/main/app-macos/crates/codictate-formatter/src/prompts.rs
- Script de construcción del dataset: https://github.com/TheAndersMadsen/visk/blob/main/training/scripts/build_formatter_dataset.py
