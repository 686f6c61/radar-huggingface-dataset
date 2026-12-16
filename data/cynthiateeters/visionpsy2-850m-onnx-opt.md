# cynthiateeters/VisionPsy2-850M-ONNX-OPT

## Resumen

VisionPsy2-850M-ONNX-OPT es una conversión independiente a ONNX del modelo multimodal VisionPsy2-850M (desarrollado por Tether AI Research y el equipo QVAC), empaquetada para ejecutarse íntegramente en el navegador mediante transformers.js y WebGPU. El modelo combina un codificador visual con un decodificador de lenguaje de arquitectura Qwen3.5 de aproximadamente 850 millones de parámetros, y su propósito es la generación de texto a partir de imágenes (image-text-to-text) sin enviar datos a ningún servidor: la imagen nunca sale del equipo del usuario.

La relevancia de esta versión concreta reside en la optimización del grafo: sustituye los bucles paso a paso de las 18 capas de atención lineal del decodificador por operaciones fusionadas (`LinearAttention` con `CausalConvWithState`), reduce el ancho de la caché de convolución de 4 a 3 y añade la entrada `num_logits_to_keep` para devolver solo las posiciones solicitadas. Según el autor, esto reduce el tiempo medio de lectura de imagen y generación de descripción de 10,4 s a 1,2 s (unas 9 veces más rápido) en una prueba con 114 imágenes en Chrome con WebGPU sobre un Mac.

Los pesos no se han reentrenado ni modificado: el decodificador y la tabla de embeddings están cuantizados a 4 bits (`q4f16`) y el codificador visual a 16 bits (`fp16`), con un tamaño de descarga de aproximadamente 808 MB. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con decodificador Qwen3.5 (18 capas de atención lineal) y codificador visual tipo CLIP; grafo ONNX fusionado |
| Parametros totales | Aproximadamente 850M (según el nombre del modelo; no se detalla desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Decodificador y embeddings en `q4f16` (4 bits); codificador visual en `fp16` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con archivos `.onnx_data` externos); librería transformers.js |
| Tamano del repo | 0,8 GB (descarga aproximada de 808 MB) |
| Pipeline | image-text-to-text |
| Modelo base | qvac/VisionPsy2-850M |
| Dispositivo objetivo | WebGPU (navegador) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal estándar de tipo vision-language: un codificador de imagen (vision encoder) que extrae características de la imagen y un decodificador de lenguaje autorregresivo basado en Qwen3.5 que genera la respuesta condicionada por esas características. El decodificador incorpora 18 capas de atención lineal, que en esta conversión ONNX se ejecutan como operaciones fusionadas (`LinearAttention` acompañada de `CausalConvWithState`) en lugar de bucles iterativos. El codificador visual utiliza operaciones `Clip` en lugar de `Max`/`Min`, y según el autor produce características idénticas bit a bit a la versión anterior en pruebas con parches sintéticos en CPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Esta conversión no implica entrenamiento ni ajuste fino: los 694 pesos del decodificador, la tabla de embeddings (`embed_tokens_q4f16.onnx_data`) y los pesos del codificador visual (`vision_encoder_fp16.onnx_data`) son byte a byte idénticos a los de la conversión anterior, que a su vez se derivaron tensor a tensor de los pesos originales de VisionPsy2-850M. La metodología de conversión se validó reconstruyendo los archivos propios de onnx-community a partir de los pesos originales de Qwen. La innovación técnica destacable es la fusión del grafo para eliminar bucles en el decodificador, lo que acelera la inferencia en WebGPU.

## Capacidades

- Generación de texto a partir de imágenes (image-text-to-text): descripción de imágenes, generación de texto alternativo (alt text) y respuestas a preguntas sobre el contenido visual.
- Conversación multimodal: la plantilla de chat y el pipeline `image-text-to-text` permiten diálogos con imágenes como entrada.
- Modo de razonamiento opcional: la plantilla de chat acepta el parámetro `enable_thinking`, lo que indica soporte de un modo de pensamiento (etiquetas think) que puede activarse o desactivarse.
- Ejecución local en navegador: inferencia íntegra en el cliente mediante transformers.js y WebGPU, sin envío de imágenes a servidores externos.
- Generación determinista configurable: soporta decodificación greedy (`do_sample: false`) y límite de tokens nuevos (`max_new_tokens`).
- Capacidades multilingües: no disponible (no se especifican idiomas soportados).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Generación de texto alternativo en el navegador: el modelo puede generar descripciones de imágenes directamente en el cliente para herramientas de accesibilidad web, sin que la imagen abandone el dispositivo del usuario; el ejemplo de la model card usa exactamente esta tarea con `max_new_tokens: 160`.
- Procesamiento privado de imágenes sensibles: aplicaciones de salud, documentos personales o fotos privadas donde la inferencia local en WebGPU evita el envío de datos a la nube, gracias a que el modelo corre íntegramente en el navegador.
- Moderación y etiquetado de contenido en el cliente: clasificación y descripción automática de imágenes subidas por usuarios antes de enviarlas a un servidor, aprovechando la latencia reducida (media de 1,2 s por imagen según el autor).
- Asistentes web sin backend de IA: integración en aplicaciones web estáticas o extensiones de navegador que necesitan comprensión de imágenes sin infraestructura de servidor, usando transformers.js con WebGPU.
- Enriquecimiento de catálogos y galerías: generación automática de descripciones para imágenes de productos o archivos fotográficos en aplicaciones de gestión documental que se ejecutan localmente.
- Búsqueda y accesibilidad en archivos personales: descripción automática de fotos en aplicaciones de álbum o archivo local para mejorar la indexación y la accesibilidad, con la ventaja de privacidad de la ejecución local.
- Prototipado de pipelines multimodales: validación de flujos image-text-to-text en el navegador antes de desplegar modelos mayores en servidor, gracias a que el modelo cabe en 808 MB de descarga y se carga con una API estándar de transformers.js.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento aportados por el autor son mediciones de latencia en una prueba propia: en un Mac, con Chrome y WebGPU, sobre 114 imágenes de test, el tiempo medio de lectura de imagen y generación de descripción pasó de 10,4 s a 1,2 s (aproximadamente 9 veces más rápido), y la mediana de 8,4 s a 1,3 s. Para imágenes de 400 o más tokens de entrada, la media bajó de 18,1 s a 1,8 s. Estas cifras provienen de un único equipo y navegador, y no incluyen la descarga del modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño de descarga es de aproximadamente 808 MB (decodificador y embeddings en `q4f16`, codificador visual en `fp16`), por lo que la memoria de trabajo en GPU será del orden de 1 GB o algo superior según el tamaño de la imagen y la longitud de contexto.
- GPU recomendadas: no disponible; el modelo está diseñado para WebGPU, por lo que requiere un navegador con soporte WebGPU y una GPU compatible con esa API.
- Compatibilidad con GPU de consumo: el tamaño reducido (850M de parámetros, cuantizado a 4 bits) sugiere que puede ejecutarse en GPU integradas o de gama media con WebGPU, pero el autor no publica una lista de hardware validado.
- Opciones de despliegue: transformers.js (versión 4.3.2 o superior según el ejemplo de la model card) con `device: "webgpu"`; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: media de 1,2 s por imagen (lectura y descripción) en Chrome/WebGPU sobre un Mac, según la prueba del autor con 114 imágenes; 1,8 s de media para imágenes de 400 o más tokens de entrada. No hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| cynthiateeters/VisionPsy2-850M-ONNX-OPT | ~850M | No disponible | ONNX, transformers.js, WebGPU | Apache 2.0 | Grafo fusionado; ~9x más rápido que la conversión anterior según el autor |
| cynthiateeters/VisionPsy2-850M-ONNX | ~850M | No disponible | ONNX, transformers.js, WebGPU | Apache 2.0 | Conversión anterior con bucles en las 18 capas de atención lineal |
| qvac/VisionPsy2-850M | ~850M | No disponible | Pesos originales (formato no disponible) | Apache 2.0 (según el modelo derivado) | Modelo base de Tether AI Research y QVAC |
| onnx-community/Qwen3.5-0.8B-ONNX-OPT | ~0,8B | No disponible | ONNX, transformers.js | No disponible | Solo texto; su grafo fusionado sirvió de base para esta conversión |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estos modelos entre sí.

## Limitaciones y advertencias

- La conversión no ha sido revisada ni avalada por Tether AI Research, el equipo QVAC ni onnx-community; es una conversión independiente.
- Las capas fusionadas introducen diferencias de redondeo mínimas frente a la versión con bucles; cuando el modelo duda entre dos palabras, esas diferencias pueden cambiar la redacción de la respuesta. En la prueba del autor, 82 de 146 respuestas coincidieron palabra por palabra con la versión anterior y el resto varió en la formulación.
- Si se comparan respuestas contra textos guardados de la conversión anterior, deben esperarse diferencias; conviene revisar las salidas antes de usarlas en producción.
- Las mediciones de velocidad provienen de un único equipo, un único navegador y una única ejecución; no se han probado otras GPU ni otros navegadores.
- El modelo está pensado para ejecutarse en navegador con WebGPU; no se documentan rutas de despliegue en servidor.
- No se especifican idiomas soportados, por lo que el rendimiento multilingüe es desconocido.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de 850M de parámetros, es razonable esperar limitaciones de precisión en tareas complejas, pero no hay datos publicados que lo confirmen.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos originales deben verificarse por separado si se requiere cumplimiento estricto.
- El ejemplo de uso recomienda fijar una revisión concreta (`revision`) para garantizar que los archivos probados son los que se obtienen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cynthiateeters/VisionPsy2-850M-ONNX-OPT
- Conversión anterior: https://huggingface.co/cynthiateeters/VisionPsy2-850M-ONNX
- Modelo base: https://huggingface.co/qvac/VisionPsy2-850M
- Grafo fusionado de referencia: https://huggingface.co/onnx-community/Qwen3.5-0.8B-ONNX-OPT
- Librería transformers.js: https://github.com/huggingface/transformers.js
