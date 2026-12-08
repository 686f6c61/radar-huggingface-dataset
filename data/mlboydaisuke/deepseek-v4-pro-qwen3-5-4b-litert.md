# mlboydaisuke/DeepSeek-V4-Pro-Qwen3.5-4B-LiteRT

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-LiteRT es una conversión al formato LiteRT-LM del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B, un modelo de razonamiento de 4.000 millones de parámetros destilado a partir de DeepSeek-V4-Pro y publicado por el usuario mlboydaisuke. El objetivo de esta conversión es permitir la inferencia en dispositivo (on-device) en teléfonos Android y portátiles Apple, empaquetando los pesos en formato `.litertlm` con cuantización int8 para ejecutarse mediante el runtime LiteRT-LM de Google AI Edge.

El repositorio contiene dos ficheros con los mismos pesos mayoritariamente int8: uno para LiteRT-LM 0.20.0 (`_v0200`) y otro para la rama 0.19.x (`_v0190`). Ambos incluyen únicamente la parte de texto del checkpoint original, por lo que no aceptan entrada de imágenes. El modelo piensa antes de responder por defecto y cada fichero tiene una ventana de contexto de 4.096 tokens, muy limitada para usos de producción pero suficiente para consultas puntuales en el borde.

La relevancia de esta ficha reside en que documenta un caso real de despliegue de un modelo de razonamiento de 4B en hardware móvil, con cifras concretas de velocidad (9,16 tok/s en la CPU de un Galaxy S26) y con advertencias explícitas sobre incompatibilidades entre versiones del runtime y backend GPU/CPU. Es un artefacto de interés para quienes experimentan con IA local en el borde más que para despliegues en servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet (según tags del autor: hybrid, gated-deltanet, qwen3_5) |
| Parametros totales | 4B (aproximado, según nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | int8 (mayoritariamente int8 según la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (.litertlm), dos ficheros: `_v0200` (4.367.990.784 bytes) y `_v0190` (4.367.794.176 bytes) |

## Arquitectura y entrenamiento

La model card del conversor no detalla la arquitectura interna más allá de las etiquetas que hereda del modelo base: se describe como un transformer híbrido con Gated DeltaNet y linaje Qwen3.5. El modelo original, según el autor de la conversión, es "un modelo de razonamiento ligero de 4B destilado de DeepSeek-V4-Pro en modo Max Effect". No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica de este repositorio no está en el entrenamiento sino en la exportación: los pesos se han convertido con `litert-torch` a un formato compuesto que empaqueta los pesos int8 en una sección TFLiteWeights separada y permite ejecutar el modelo tanto en GPU como en CPU mediante LiteRT-LM. La conversión conserva el comportamiento de razonamiento del modelo original, que emite sus pensamientos entre etiquetas think antes de la respuesta final. Se han generado dos variantes por incompatibilidades de formato de estado de convolución corta entre versiones del runtime (canales primero frente a canales último).

## Capacidades

- Generación de texto con modo de razonamiento explícito: el modelo produce una cadena de pensamiento (etiquetas think) antes de la respuesta, visible en la CLI entre `[thought]` y `[/thought]`.
- Razonamiento de un solo turno orientado a preguntas directas y tareas de conocimiento general.
- Capacidad multilingüe: no documentada en la información disponible.
- Soporte de tool calling: la model card menciona que las versiones de LiteRT-LM anteriores a 0.19.0 devolvían las llamadas a herramientas de Qwen3.5 como texto plano, lo que implica que el modelo base sí soporta tool calling en versiones recientes del runtime.
- Sin capacidad de visión: los ficheros contienen solo la parte de texto del checkpoint original y no aceptan imágenes.
- Sin soporte documentado de audio ni de otras modalidades.

## Casos de uso

- Asistente de consulta rápida en dispositivo: el modelo puede responder preguntas puntuales (por ejemplo, capitales, definiciones o cálculos sencillos) directamente en un teléfono Android o en un Mac sin conexión a red, gracias a su empaquetado LiteRT-LM y a su ventana de 4.096 tokens.
- Prototipado de razonamiento en el borde: investigadores que quieran evaluar cómo se comporta un modelo destilado de 4B con modo de pensamiento en hardware móvil pueden usar los comandos de la model card para lanzar inferencias en CPU o GPU y observar la traza de razonamiento.
- Aplicaciones educativas offline: un cuaderno o aplicación de estudio podría integrar el modelo para explicar conceptos breves o resolver ejercicios simples sin depender de servicios en la nube, siempre que las consultas quepan en 4.096 tokens.
- Demostraciones de inferencia local en ferias o entornos sin conectividad: el modelo se ejecuta desde la CLI de LiteRT-LM con `uvx`, lo que permite montar una demo reproducible en un Pixel 11 Pro o un Galaxy S26 sin infraestructura de servidor.
- Evaluación comparativa de runtimes: el repositorio sirve como banco de pruebas para medir latencia y compatibilidad entre versiones de LiteRT-LM (0.19.x frente a 0.20.0) y entre backends GPU y CPU en distintos dispositivos.
- Filtrado o clasificación de texto breve en el dispositivo: con prompts adecuados y respuestas cortas, el modelo puede etiquetar o resumir fragmentos pequeños de texto localmente, aunque la ventana de contexto limita la longitud de la entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente aporta una medida de velocidad: en la CPU de un Galaxy S26 (SM-S942Q, Android 16), el fichero `_v0190` decodifica a 9,16 tok/s (medición del 2026-11-18). No hay datos de latencia, throughput ni consumo de memoria para el resto de dispositivos, y la velocidad y el uso de memoria del fichero `_v0200` en Mac no se han medido.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Los ficheros pesan aproximadamente 4,37 GB cada uno, por lo que se necesita al menos esa cantidad de memoria libre (RAM unificada o VRAM) para cargarlos en int8.
- GPU recomendadas: la model card documenta ejecuciones en la GPU de un Apple M4 Max y en la GPU de un Pixel 11 Pro (Android 17). No se mencionan A100, H100 ni RTX 4090, y el formato LiteRT-LM está orientado a dispositivos, no a servidores.
- Cabe en GPU de consumo: sí, en principio, dado el tamaño de 4,37 GB en int8; sin embargo, la model card no reporta pruebas en GPUs de escritorio NVIDIA.
- Opciones de despliegue: LiteRT-LM 0.20.0 (fichero `_v0200`) y LiteRT-LM 0.19.0 a 0.19.2 (fichero `_v0190`), tanto desde PyPI con `uvx` como con la compilación para Android (`litert_lm_main`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 9,16 tok/s en CPU de Galaxy S26 con el fichero `_v0190`. Sin datos para GPU móvil, Mac o Pixel 11 Pro más allá de que la ejecución fue posible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-LiteRT | 4B | 4.096 | LiteRT-LM int8 | Apache 2.0 | Conversión on-device del modelo de Jackrong; solo texto |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B | 4B | no disponible | safetensors (presumiblemente) | no disponible | Modelo base original; incluye parte multimodal según la conversión |
| Qwen3.5-4B (referencia genérica) | 4B | no disponible | varios | no disponible | Mencionado en la model card como origen del linaje y del soporte de tool calling |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Ventana de contexto muy reducida: 4.096 tokens, insuficiente para conversaciones multi-turno largas, documentos extensos o agentes con historial amplio.
- Solo texto: los ficheros no incluyen la parte de imagen del checkpoint original, por lo que no hay capacidades de visión.
- Incompatibilidades de versión del runtime: el fichero `_v0190` falla en la GPU de LiteRT-LM 0.20.0 por un problema de formato de estado de convolución corta (canales primero frente a canales último, LiteRT #11565); el fichero `_v0200` no se ha probado en LiteRT-LM 0.19.x.
- Fallos en versiones antiguas: LiteRT-LM 0.18.1 produjo una traza de razonamiento de 4.074 caracteres `!` sin respuesta en la GPU de un Mac; las versiones anteriores a 0.19.0 devuelven las llamadas a herramientas como texto plano; las compilaciones Android 0.18.0 y 0.18.1 sufren SIGSEGV en la GPU de un Pixel 8a con pesos en sección TFLiteWeights separada (LiteRT-LM #3986).
- GPU del Galaxy S26 no probada: no se inició ninguno de los ficheros en la GPU de ese teléfono porque un fichero Qwen3.5-4B int8 reinició el dispositivo en un intento con GPU el 2026-08-24; se recomienda usar la CPU en ese modelo.
- Traza de razonamiento ruidosa: en la pregunta de prueba, el pensamiento del fichero `_v0190` termina a menudo con `Paris.cw`, un artefacto heredado del modelo original ejecutado con decodificación greedy.
- Sin datos de sesgos, alucinación ni evaluación de calidad: la model card no reporta evaluaciones de seguridad, sesgo o fidelidad, por lo que no se puede garantizar un comportamiento fiable en producción.
- Licencia Apache 2.0: permite uso comercial, pero al ser una conversión de un modelo base cuyos términos no se detallan en la información disponible, conviene verificar la licencia del checkpoint original antes de un despliegue comercial.
- Idiomas no documentados: no se especifica qué lenguas soporta el modelo, lo que limita su uso en aplicaciones multilingües sin evaluación previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/DeepSeek-V4-Pro-Qwen3.5-4B-LiteRT
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Fichero `_v0200`: https://huggingface.co/mlboydaisuke/DeepSeek-V4-Pro-Qwen3.5-4B-LiteRT/blob/main/DeepSeek-V4-Pro-Qwen3.5-4B_int8_gpu_composite_v0200.litertlm
- Fichero `_v0190`: https://huggingface.co/mlboydaisuke/DeepSeek-V4-Pro-Qwen3.5-4B-LiteRT/blob/main/DeepSeek-V4-Pro-Qwen3.5-4B_int8_gpu_composite_v0190.litertlm
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Commit de la compilación Android usada: https://github.com/google-ai-edge/LiteRT-LM/commit/771b06e1a2c7f70a399a718599109facf37e38fd
- Pull request LiteRT #11565: https://github.com/google-ai-edge/LiteRT/pull/11565
- Issue LiteRT-LM #3986: https://github.com/google-ai-edge/LiteRT-LM/issues/3986
- Herramienta uv: https://github.com/astral-sh/uv
