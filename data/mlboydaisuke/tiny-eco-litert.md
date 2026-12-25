# mlboydaisuke/tiny-eco-LiteRT

## Resumen

tiny-eco-LiteRT es la conversión no oficial a LiteRT/TFLite del modelo de reconocimiento automático de voz tiny-eco, desarrollado originalmente por n4ze3m. Se trata de un modelo CTC de 9,95 millones de parámetros, especializado en transcribir grabaciones completas de audio en inglés a texto en minúsculas, sin puntuación, mayúsculas ni dígitos. La conversión la firma mlboydaisuke y está pensada para inferencia on-device, con un fichero de modelo de 39,7 MB en float32.

El modelo resuelve el problema de la transcripción de voz en dispositivos con recursos limitados: el repositorio completo ocupa unos 0,1 GB, el proceso pico consume alrededor de 240 MB de memoria y el tiempo de ejecución por grabación en un Intel Core Ultra 9 386H es de 0,8 a 2,2 segundos, incluyendo la carga del modelo. La conversión mantiene los pesos en float32 y reescribe en NumPy tanto el preprocesado como la búsqueda de texto, con lo que no depende de runtimes propietarios adicionales.

Su relevancia actual es acotada pero concreta: es una alternativa ligera para transcripción offline en aplicaciones móviles y de escritorio, aunque el autor advierte de que la velocidad aún se está ajustando, de que solo admite inglés y de que no se han medido las tasas de error de palabras sobre el archivo convertido. La licencia Apache 2.0 facilita su integración y redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC (modelo de caption; detalles de backbone no disponibles) |
| Parametros totales | 9,95 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio fija de 30 segundos; las grabaciones más largas se cortan en puntos de silencio) |
| Tipos de cuantizacion | float32 (única versión distribuida) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (LiteRT) |

## Arquitectura y entrenamiento

El modelo es un sistema de reconocimiento automático de voz basado en CTC con 9,95 millones de parámetros y salida a nivel de caracteres o palabras en minúsculas, sin puntuación, mayúsculas ni dígitos. La conversión a LiteRT mantiene los pesos en float32 y reimplementa en NumPy el preprocesado de las características de entrada (con la media y la escala tomadas de los pesos originales) y la búsqueda de texto. El proceso incluye un head de contexto de etiquetas, una lista de palabras, una tabla de contexto de palabras y ajustes —todos procedentes del modelo original sin modificar— que permiten reconstruir el texto a partir de las puntuaciones del modelo. El procesado agrupa las grabaciones de longitud superior a 30 segundos en segmentos cortados en puntos de silencio.

No se dispone de información sobre la composición del dataset de entrenamiento ni sobre el uso de técnicas como RLHF o DPO en la model card de la conversión. La model card del modelo original enlaza los datasets utilizados y sus créditos, y el repositorio de la conversión incluye un fichero `SOURCES.md` con las licencias del texto que subyace a la tabla de contexto de palabras. La conversión se ha realizado a partir de la revisión `51fef705` de `n4ze3m/tiny-eco`.

## Capacidades

- Transcripción de voz en inglés sobre grabaciones completas (no streaming).
- Salida de texto en minúsculas, sin puntuación, mayúsculas ni dígitos.
- Procesamiento de audio mono a 16 kHz, 16 bits PCM o float32.
- Segmentación automática de grabaciones de más de 30 segundos en puntos de silencio.
- Ejecución on-device en LiteRT, con soporte de CPU (XNNPACK opcional) y GPU parcial.
- Funcionamiento offline sin dependencia de servicios externos.
- Comportamiento definido ante silencio digital puro (línea vacía).

## Casos de uso

- Transcripción offline en aplicaciones móviles: en Android puede ejecutarse con LiteRT 1.4.2 sobre la CPU de dispositivos como Pixel 8a o Pixel 11 Pro, con la advertencia de que la app debe portar el preprocesado de `tiny_eco_litert.py` y la búsqueda de texto de `reader.py`.
- Dictado de notas cortas sin conexión: grabaciones de pocos segundos se transcriben en 0,8 a 2,2 segundos en CPU de escritorio, lo que resulta adecuado para notas de voz o mensajes breves.
- Búsqueda y etiquetado de archivos de audio locales: la salida en texto sin mayúsculas ni puntuación simplifica la indexación y el filtrado por palabras clave en archivos personales.
- Automatización de accesibilidad en dispositivos con poca memoria: el proceso pico de unos 240 MB permite integrar la transcripción en dispositivos con presupuestos de memoria reducidos.
- Procesado por lotes en equipos de escritorio Linux: el script de línea de comandos procesa grabaciones WAV en material propio, válido para transcribir colecciones cortas de audios en inglés.
- Prototipos de asistentes por voz: el modelo sirve como base para sistemas de voz a texto embebidos donde no se requiere streaming y la gramática de salida es simple.
- Investigación sobre conversión de modelos ASR a LiteRT: la comparación palabra por palabra con el original en siete grabaciones de 2,8 a 39,3 segundos proporciona una referencia reproducible para validar conversiones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica que las tasas de error de palabras del modelo original no se han medido sobre el archivo convertido. Sí documenta una verificación de equivalencia: el original (lector Node con el fichero ONNX float32) y esta conversión produjeron el mismo texto, palabra por palabra, en siete grabaciones de 2,8 a 39,3 segundos (dos grabaciones de test del original y cinco de LibriSpeech, la más larga compuesta por dos clips unidos), y el archivo produjo también el texto publicado para las nueve grabaciones de test de archivo completo del repositorio del original, incluidas dos con ruido.

## Requisitos de hardware

- Memoria: el proceso pico ronda los 240 MB, incluyendo la carga del modelo, sobre un fichero TFLite de 39,7 MB.
- GPU recomendadas: no aplica una GPU específica; en móvil se probó en Pixel 8a y Pixel 11 Pro, con una aceleración por GPU marginal (solo 102 de las 1.776 operaciones del modelo en GPU).
- Cabe en hardware consumer: sí, con margen amplio; los datos de tiempo provienen de un Intel Core Ultra 9 386H (0,8 a 2,2 segundos por grabación).
- Despliegue: LiteRT (`ai-edge-litert==2.5.0` en escritorio; LiteRT 1.4.2 en Android), con Python 3.12 en Linux x86-64, NumPy y `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,8 a 2,2 segundos por grabación en el hardware citado, con ventana fija de 30 segundos por ejecución independientemente de la duración real del audio.
- No probado: Mac, Windows, iPhone, NPU y teléfonos distintos de Pixel 8a y Pixel 11 Pro.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. La comparación se limita a características estructurales con el modelo original y con alternativas de ASR on-device de referencia:

| Modelo | Parametros | Formato | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| tiny-eco-LiteRT | 9,95 M | TFLite (LiteRT) | inglés | Apache 2.0 | Conversión no oficial; solo audio de archivo completo |
| n4ze3m/tiny-eco (original) | 9,95 M | ONNX float32 (lector Node) | inglés | Apache 2.0 | Incluye caption en tiempo real y Everyday Talk |
| Whisper (variantes tiny) | no disponible en la informacion | no disponible | multilingüe | no disponible | Alternativa ASR de referencia, no comparada en la model card |
| wav2vec2 base (variantes) | no disponible en la informacion | no disponible | inglés | no disponible | Alternativa ASR de referencia, no comparada en la model card |

## Limitaciones y advertencias

- En Android hay que usar LiteRT 1.4.2: con 1.4.0 y 1.4.1 el fichero falla en Pixel 8a con el error `Input tensor 3 lacks data`; las versiones más recientes no se han probado en teléfono.
- La GPU aporta poco: solo 102 de las 1.776 operaciones se ejecutan en GPU, y en Pixel 8a el tiempo es similar al de CPU.
- Solo procesa grabaciones completas: no incluye los subtítulos en tiempo real del original ni su modelo Everyday Talk.
- Solo inglés; sin puntuación, mayúsculas ni dígitos; los acentos fuertes, el ruido y los nombres propios nuevos degradan el resultado.
- No se han medido tasas de error de palabras (WER) sobre este archivo convertido, por lo que no hay cifras de precisión verificadas.
- No incluye código de aplicación Android: la app debe portar el preprocesado de `tiny_eco_litert.py` y la búsqueda de texto de `reader.py`.
- Cada ejecución consume una ventana completa de 30 segundos aunque la grabación sea más corta, lo que penaliza el throughput en audios breves.
- No probado en Mac, Windows, iPhone, NPU ni teléfonos distintos de Pixel 8a y Pixel 11 Pro.
- La conversión es no oficial respecto al modelo base; no hay garantía de mantenimiento más allá de que el autor indica que sigue ajustando la velocidad.
- Licencia Apache 2.0: uso comercial permitido, con la obligación de conservar los avisos de licencia y las atribuciones; las licencias del texto subyacente a la tabla de contexto de palabras se documentan en `SOURCES.md`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/tiny-eco-LiteRT
- Modelo base original (n4ze3m/tiny-eco): https://huggingface.co/n4ze3m/tiny-eco
- Revisión del modelo base usada en la conversión: https://huggingface.co/n4ze3m/tiny-eco/tree/51fef7058fb6cc909d982913dcd0e019d2594eab
- Repositorio de código del modelo original (vectores de test): https://github.com/n4ze3m/tiny-eco/tree/9d499f0dcae6baa8b4cc1daad56de899dbe7735f/spec/vectors
- Datos de entrenamiento del original: https://huggingface.co/n4ze3m/tiny-eco#training-data
- Créditos del original: https://huggingface.co/n4ze3m/tiny-eco#credits
- Licencia de la conversión: https://huggingface.co/mlboydaisuke/tiny-eco-LiteRT/blob/main/LICENSE
