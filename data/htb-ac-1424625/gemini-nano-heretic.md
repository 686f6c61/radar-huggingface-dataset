# htb-ac-1424625/gemini-nano-heretic

## Resumen

`gemini-nano-heretic` es un ajuste derivado de `google/gemma-3n-E4B-it` publicado por el usuario `htb-ac-1424625`, en el que se han eliminado las barreras de rechazo del modelo original mediante la herramienta Heretic v2.2.0.dev0 con una ablación de rango arbitrario (ARA). El modelo base pertenece a la familia Gemma 3n de Google DeepMind, disenada para ejecución en dispositivos de bajos recursos, con arquitectura MatFormer y activación selectiva de parámetros que le permite funcionar con una huella de memoria equivalente a un modelo de 4B pese a tener unos 7.818 millones de parámetros totales.

El modelo es multimodal de entrada y salida de solo texto: acepta texto, imagen, vídeo y audio, con una ventana de contexto de 32K tokens. El ajuste elimina los rechazos en el 97,75% de los casos evaluados (9/400 frente a 353/400 del original), con una divergencia KL de 0,1005 respecto al modelo de referencia, lo que indica que el resto del comportamiento se conserva en gran medida.

Su relevancia práctica es doble: por un lado, permite ejecutar un modelo multimodal de tamano efectivo 4B en consumer hardware y incluso en dispositivos; por otro, la eliminación de filtros de seguridad lo hace interesante para investigación en seguridad, red teaming y evaluación de comportamientos dañinos, con las advertencias legales y éticas que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MatFormer (transformer multimodal con activación selectiva de parámetros) |
| Parametros totales | 7.818.517.072 (~7,8B) |
| Parametros activos | ~4B efectivos (E4B) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (el repo publica safetensors en precision completa; el autor menciona conversión a TensorFlow Lite) |
| Idiomas soportados | no disponible en el ajuste; el modelo base fue entrenado con más de 140 idiomas hablados |
| Licencia | Gemma (términos de uso de Google) |
| Formato de pesos | safetensors (tamano del repo: 15,7 GB) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura MatFormer de Gemma 3n, que anida submodelos dentro del modelo principal y permite extraer variantes de tamano personalizado mediante el método Mix-and-Match. La técnica de activación selectiva de parámetros descarga matrices de baja utilización del acelerador, de modo que un modelo de 8B en bruto se ejecuta con la huella de memoria de un 4B. La entrada multimodal se procesa así: las imágenes se normalizan a 256x256, 512x512 o 768x768 píxeles y se codifican en 256 tokens cada una; el audio se codifica a 6,25 tokens por segundo en un solo canal; el vídeo se trata como entrada multimodales por fotogramas.

El ajuste publicado aquí no se ha entrenado con datos nuevos, sino que se ha realizado mediante ablación de rango arbitrario (ARA) entre las capas 5 y 18 del modelo original, con los pesos `preserve_good_behavior_weight = 0.3916`, `steer_bad_behavior_weight = 0.0002`, `overcorrect_relative_weight = 0.5496` y `neighbor_count = 3`. La herramienta utilizada es Heretic v2.2.0.dev0 y el proceso es reproducible a partir del directorio `reproduce/` del repositorio. Los datasets referenciados en la model card (`zaakirio/infosec_harmful_behaviors` y `mlabonne/harmless_alpaca`) se emplean para calibrar la dirección de ablación y medir el comportamiento rechazado, no para un reentrenamiento supervisado convencional.

## Capacidades

- Generación de texto conversacional y respuestas instructivas en contexto multimodal.
- Comprensión de imagen en resolución 256x256, 512x512 o 768x768, con 256 tokens por imagen.
- Comprensión de vídeo como secuencia de entradas visuales.
- Reconocimiento automático de voz (ASR) y traducción automática de voz.
- Entrada y salida conjunta de texto, audio y vídeo en un mismo prompt de hasta 32K tokens.
- Eliminación de los rechazos de seguridad del modelo original: 9/400 rechazos frente a 353/400 en el base.
- Comportamiento instructivo de la variante `-it` del modelo base (conversacional, orientado a instrucciones).
- No se documenta soporte explícito de tool calling ni de modo de razonamiento con etiquetas think en la información disponible.

## Casos de uso

- Red teaming y evaluación de seguridad: el modelo permite generar respuestas que el base rechazaría, lo que resulta útil para construir conjuntos de datos de ataques, medir filtros de seguridad de otros sistemas y elaborar informes de vulnerabilidad de forma reproducible.
- Investigación sobre ablación de comportamiento: al ser un proceso reproducible con parámetros ARA documentados, se puede replicar y variar la intervención para estudiar cómo se codifican los rechazos en modelos de 8B con arquitectura MatFormer.
- Clasificación y resumen de documentos con imágenes en dispositivos: el modelo funciona con huella de memoria de 4B y contexto de 32K, lo que permite procesar capturas, escaneos o páginas completas junto a texto en equipos sin GPU dedicada.
- Transcripción y traducción de reuniones en local: la entrada de audio se codifica a 6,25 tokens por segundo y el contexto de 32K cubre decenas de minutos de audio; la salida de texto puede ser la transcripción o la traducción al castellano.
- Asistente de navegador o sistema operativo: el autor indica que puede reconvertirse de safetensors a TensorFlow Lite y sustituir el almacén de modelos del Optimization Guide, lo que abre la puerta a probar modificaciones del asistente de Chrome o Googlebook OS.
- Análisis de vídeo corto en dispositivo: al aceptar vídeo como entrada por fotogramas y consumir 256 tokens por imagen, permite describir escenas o extraer eventos de clips breves sin servidor.
- Generación de respuestas en entornos de pruebas donde los filtros de rechazo bloquean flujos legítimos de prueba, como simulaciones de conversación adversaria o evaluación de prompt injection.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (google/gemma-3n-E4B-it) |
|---|---|---|
| Rechazos | 9/400 | 353/400 |
| Divergencia KL | 0,1005 | 0 (por definición) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Peso en disco de 15,7 GB en safetensors, lo que sugiere pesos en bfloat16 o float16 para los ~7,8B de parámetros.
- VRAM aproximada de inferencia en precisión completa: en torno a 16 GB; con cuantización de 8 bits, alrededor de 8 GB; con cuantización de 4 bits, alrededor de 5-6 GB. No se ofrecen fichas de cuantización en el repositorio.
- La arquitectura de activación selectiva de parámetros reduce la huella en memoria respecto a un 7,8B convencional al descargar matrices de baja utilización del acelerador, de modo que el consumo efectivo se aproxima al de un modelo de 4B.
- GPU recomendadas: A100/H100 para despliegue con máxima precisión y throughput alto; RTX 4090 (24 GB) para inferencia en bfloat16; RTX 3090 (24 GB) igualmente viable.
- En consumer GPU de 8-12 GB solo será viable con cuantizaciones de 4 bits, siempre que las capas descargadas de forma selectiva reduzcan la memoria activa.
- Opciones de despliegue: `transformers` desde la versión 4.53.0 (soporte oficial de Gemma 3n) y conversión documentada a TensorFlow Lite por parte del autor para ejecución en dispositivo. No se documentan configuraciones de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Notas |
|---|---|---|---|---|---|
| gemini-nano-heretic (este) | ~7,8B (~4B efectivos) | 32K | texto, imagen, vídeo, audio | Gemma | Decensurado con ARA, reproducible |
| google/gemma-3n-E4B-it | ~7,8B (~4B efectivos) | 32K | texto, imagen, vídeo, audio | Gemma | Modelo original con filtros de rechazo |
| google/gemma-3n-E2B-it | ~5B aproximadamente (~2B efectivos) | 32K | texto, imagen, vídeo, audio | Gemma | Submodelo anidado extraído mediante MatFormer |
| Google Gemini Nano | no disponible | no disponible | texto, imagen, audio | propietaria | Distribución restringida en dispositivos, no open weights |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada, salvo los 9/400 rechazos frente a 353/400 del base.

## Limitaciones y advertencias

- El modelo ha sido deliberadamente decensurado; el autor lo etiqueta como `uncensored`, `decensored` y `abliterated`, por lo que producirá contenido que el base rechazaría, incluidos comportamientos dañinos en dominios de seguridad ofensiva.
- La divergencia KL de 0,1005 implica una degradación no nula de la distribución original, aunque reducida; pueden aparecer respuestas menos consistentes en tareas de razonamiento fino.
- La licencia Gemma de Google impone restricciones de uso, condiciones de atribución y una política de uso prohibido que sigue aplicando a esta variante; el ajuste no flexibiliza dichas restricciones legales.
- El repositorio tiene control de acceso con compuerta de licencia en Hugging Face; requiere iniciar sesión y aceptar los términos de Gemma para descargar los pesos.
- No hay datos publicados de evaluación en benchmarks estándar (MMLU, HumanEval, GSM8K) para esta variante, solo la métrica de rechazos y divergencia KL.
- Los idiomas soportados por la variante no están disponibles en los metadatos; el modelo base fue entrenado con datos de más de 140 idiomas, pero no se documenta el impacto del ajuste en cada uno.
- La decodificación del modelo no se ha validado con las herramientas recomendadas por Google; cualquier conversión a TensorFlow Lite ha de verificarse en el dispositivo objetivo.
- En producción, la ausencia de barreras de seguridad exige controles adicionales externos (filtrado de salida, supervisión humana) si el modelo se expone a usuarios finales.
- El modelo está marcado como `cybersecurity`, por lo que su uso legítimo se orienta a investigación y pruebas de seguridad más que a despliegues de cara al público.

## Enlaces

- Hugging Face: https://huggingface.co/htb-ac-1424625/gemini-nano-heretic
- Modelo base: https://huggingface.co/google/gemma-3n-E4B-it
- Submodelo E2B: https://huggingface.co/google/gemma-3n-E2B-it
- Heretic: https://heretic-project.org
- Documentación de Gemma 3n: https://ai.google.dev/gemma/docs/gemma-3n
- Página de Gemma 3n: https://ai.google.dev/gemma/docs/gemma-3n
- Blog técnico de Gemma 3n: https://developers.googleblog.com/en/introducing-gemma-3n-developer-guide
- Laboratorio Mix-and-Match: https://goo.gle/gemma3n-matformer-lab
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Responsible Generative AI Toolkit: https://ai.google.dev/responsible
- Gemma en Kaggle: https://www.kaggle.com/models/google/gemma-3n
- Colección Gemma 3n en Hugging Face: https://huggingface.co/collections/google/gemma-3n-685065323f5984ef315c93f4
- Gemma en Vertex Model Garden: https://console.cloud.google.com/vertex-ai/publishers/google/model-garden/gemma3n
- Dataset zaakirio/infosec_harmful_behaviors: https://huggingface.co/datasets/zaakirio/infosec_harmful_behaviors
- Dataset mlabonne/harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
