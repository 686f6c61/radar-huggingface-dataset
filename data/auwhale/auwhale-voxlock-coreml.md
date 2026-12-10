# AuWhale/auwhale-voxlock-coreml

## Resumen

AuWhale VoxLock es una conversión a Core ML del modelo VoxLock de aislamiento de voz dirigido (target-speaker extraction), empaquetada para inferencia nativa en Swift sobre macOS sin dependencias de Python ni de ONNX Runtime. El modelo original, desarrollado por arbazsiddiqui bajo licencia Apache-2.0, se ha convertido a formato Core ML para aprovechar la Neural Engine (ANE) y la GPU de los chips Apple Silicon. El repositorio lo publica el usuario AuWhale y está orientado a su integración dentro de la aplicación AuWhale para macOS.

La tarea que resuelve es la separación de una voz objetivo dentro de una señal de audio: a partir de una muestra de enrolamiento de 3 segundos del hablante que se quiere aislar, el modelo procesa el audio en fragmentos (chunks) de forma streaming y devuelve únicamente los frames correspondientes a esa voz. Esto es distinto de la cancelación de ruido genérica o de la separación ciega de fuentes: aquí se condiciona la salida a una referencia de hablante concreta.

El paquete incluye dos submodelos: un codificador de enrolamiento en FP32 de 12 MB y un aislador en streaming en FP16 de 43 MB con estados LSTM recurrentes. El tamaño total del repositorio es de 0,1 GB y la licencia es Apache-2.0. No se dispone de información sobre idiomas soportados ni sobre resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con codificador de enrolamiento y aislador en streaming con estados LSTM (conversion Core ML); arquitectura interna del modelo original no detallada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa audio por chunks de 13.184 muestras y enrolamiento de 48.000 muestras (3 s a 16 kHz) |
| Tipos de cuantizacion | FP32 (modelo de enrolamiento) y FP16 (modelo de aislador); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (procesamiento de voz independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`VoxLockEnroll.mlmodelc`, `VoxLockChunk.mlmodelc`) empaquetados en `voxlock_coreml.zip` |

## Arquitectura y entrenamiento

La información disponible describe únicamente la conversión a Core ML, no la arquitectura interna del modelo original. El paquete consta de dos componentes. El primero, `VoxLockEnroll.mlmodelc`, es un codificador de enrolamiento que recibe una señal de audio de forma `[1, 48000]` (3 segundos a 16 kHz) y produce una magnitud de enrolamiento `enroll_mag [1, 257, 376]` y un contexto `[1, 512, 298]`, con cómputo en FP32 y 12 MB de tamaño. El segundo, `VoxLockChunk.mlmodelc`, es el aislador en streaming: recibe un fragmento de onda `wav [1, 13184]`, la información de enrolamiento y los estados LSTM `h, c [6, 32, 256]`, y devuelve frames `[1, 100, 512]` junto con los nuevos estados `h_out` y `c_out`. Este segundo modelo usa cómputo FP16, ocupa 43 MB y presenta una similitud coseno de 0,9999 frente a la versión ONNX en FP32, con un factor de tiempo real (RTF) de 0,11.

El carácter recurrente (estados LSTM con dimensión `[6, 32, 256]`) permite el procesamiento continuo por chunks manteniendo coherencia temporal entre fragmentos, lo que habilita el uso en streaming de audio en tiempo real. No se proporcionan datos sobre el conjunto de entrenamiento, número de tokens o muestras, ni sobre el uso de RLHF/DPO (no aplicable en un modelo de audio de este tipo). Tampoco se detalla si la conversión aplica optimizaciones adicionales más allá del cambio de precisión FP32 a FP16 en el aislador.

## Capacidades

- Aislamiento de voz dirigido a un hablante concreto (target-speaker extraction) a partir de una muestra de enrolamiento de 3 segundos.
- Procesamiento de audio en streaming por chunks de 13.184 muestras con estados recurrentes persistentes entre fragmentos.
- Codificación de la referencia de hablante en un vector de enrolamiento reutilizable durante la sesión.
- Inferencia nativa en Apple Silicon usando la Neural Engine y la GPU mediante Core ML, sin Python ni ONNX Runtime.
- Salida en forma de frames de características `[1, 100, 512]` por chunk, pensada para reconstrucción de la señal de voz aislada.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; es un modelo exclusivamente de audio-a-audio.

## Casos de uso

- Videollamadas y reuniones en macOS: la aplicación puede aislar la voz del usuario enrolado en tiempo real sobre la ANE, reduciendo el ruido de fondo y las voces de otras personas presentes en la sala antes de enviar el audio al códec de la llamada.
- Transcripción y dictado: preprocesar el audio con VoxLock antes de pasarlo a un motor ASR reduce errores de reconocimiento cuando hay múltiples hablantes o ruido ambiente, ya que el ASR recibe solo la voz objetivo.
- Edición de pódcast y vídeo: separar la pista de un locutor concreto a partir de una muestra de referencia de 3 segundos, sin necesidad de disponer de pistas separadas ni de una grabación multipista.
- Asistentes de voz locales en macOS: integrar el aislador como etapa previa al wake-word o al reconocimiento de comandos, de modo que el asistente ignore voces distintas a la del usuario enrolado.
- Reuniones grabadas y actas automáticas: aislar la intervención de un participante concreto para generar resúmenes o subtítulos atribuidos a esa persona, usando el enrolamiento como identificador de hablante.
- Aplicaciones de accesibilidad: amplificar y limpiar la voz de un interlocutor concreto en entornos ruidosos, procesando el audio en streaming con latencia baja gracias al RTF de 0,11.
- Filtrado de audio en producción de contenido en directo: eliminar voces no deseadas de una señal de micrófono abierto antes de la emisión, con inferencia nativa en el dispositivo y sin enviar audio a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado por el autor es la similitud coseno de 0,9999 entre la salida Core ML FP16 del aislador y la versión ONNX FP32, junto con un RTF de 0,11 (el procesamiento de 1 segundo de audio requiere aproximadamente 0,11 segundos de cómputo).

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo se ejecuta en memoria unificada de Apple Silicon. Los pesos ocupan aproximadamente 12 MB (enrolamiento, FP32) y 43 MB (aislador, FP16), más los estados LSTM y buffers intermedios.
- GPU recomendadas: no disponible en detalle; el paquete está diseñado para la Neural Engine (ANE) y la GPU de chips Apple Silicon (series M1, M2, M3, M4 y posteriores).
- Cabe en cualquier Mac con Apple Silicon; no está pensado para GPUs NVIDIA ni para hardware x86.
- Opciones de despliegue: Core ML con inferencia nativa en Swift; el modelo original puede ejecutarse vía ONNX Runtime, pero esta conversión elimina esa dependencia.
- Latencia y throughput: RTF de 0,11 según el autor, lo que indica procesamiento más rápido que tiempo real en el hardware de referencia (no se especifica el chip exacto de la medición).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AuWhale VoxLock Core ML | Aislamiento de voz dirigido, Core ML | no disponible | Chunks de 13.184 muestras; enrolamiento de 3 s | Apache-2.0 | Hugging Face (Core ML) |
| VoxLock (arbazsiddiqui) | Aislamiento de voz dirigido, ONNX | no disponible | no disponible | Apache-2.0 | Hugging Face / ONNX |
| Modelos de separación de fuentes genéricos (p. ej. Demucs, SepFormer) | Separación ciega de fuentes | no disponible | no disponible | variable | múltiples |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los modelos de separación ciega no condicionan la salida a un hablante de referencia, por lo que la comparación directa solo es posible frente al VoxLock original en ONNX.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo; al tratarse de un modelo de voz, pueden existir sesgos de rendimiento según acento, género, edad o calidad del micrófono, pero no hay datos publicados al respecto.
- Riesgo de confusión entre hablantes con timbres vocales similares o en condiciones de solapamiento severo; no se han publicado métricas de error (SDR, SI-SNR, etc.) que permitan cuantificarlo.
- El enrolamiento requiere 3 segundos de audio limpio del hablante objetivo; una referencia ruidosa o con otras voces degradará el aislamiento.
- El modelo está empaquetado exclusivamente para Core ML y Apple Silicon; no es portable a otras plataformas sin reconvertir desde el modelo original.
- Es un modelo de audio: no soporta texto, visión ni tool calling, por lo que no debe evaluarse con benchmarks de lenguaje.
- La licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribución al modelo original `arbazsiddiqui/voxlock` según indica el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni validación externa.
- No se especifican los idiomas soportados; el aislamiento de voz es en principio independiente del idioma, pero no está verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AuWhale/auwhale-voxlock-coreml
- Modelo original: https://huggingface.co/arbazsiddiqui/voxlock
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
