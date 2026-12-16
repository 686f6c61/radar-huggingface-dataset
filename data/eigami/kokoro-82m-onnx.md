# eigami/Kokoro-82M-ONNX

## Resumen

Kokoro-82M-ONNX es una redistribución del modelo de síntesis de voz (text-to-speech) Kokoro-82M v1.0, desarrollado originalmente por hexgrad, en la exportación ONNX de 8 bits con marcas de tiempo que publica la organización onnx-community. El repositorio, mantenido por el usuario eigami, no modifica los pesos: reempaqueta el fichero `model_quantized.onnx` (renombrado a `model_timestamped.onnx`) junto con el conjunto de voces `.bin` del export estándar, con el objetivo de que la aplicación Eigami video editor pueda descargar sus dependencias sin depender de otra cuenta. La aplicación verifica el SHA-256 de cada fichero antes de usarlo.

El modelo resuelve la conversión de texto a audio en local con un coste computacional muy bajo: 82 millones de parámetros en un único fichero ONNX cuantizado a 8 bits, con un tamaño de repositorio de 0,1 GB. La variante «timestamped» añade a la salida la duración de cada sonido, lo que permite alinear el audio con subtítulos o editar pistas de vídeo con precisión de fonema. Es relevante ahora porque permite integrar TTS de calidad en aplicaciones de escritorio y web sin GPU dedicada y sin servicios en la nube.

La información disponible no incluye datos sobre arquitectura interna, idiomas soportados ni benchmarks; esta ficha se limita a lo que consta en el repositorio y en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS de hexgrad; detalles no publicados en la información disponible) |
| Parametros totales | 82 millones (según el nombre del modelo, Kokoro-82M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (export ONNX cuantizado de onnx-community) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_timestamped.onnx`) más ficheros de voz `.bin` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo. Se sabe que Kokoro-82M v1.0 fue entrenado por hexgrad incluyendo audio con licencia Creative Commons Attribution en sus datos, con atribución explícita a Koniwa (CC BY 3.0) y al corpus SIWIS (CC BY 4.0). No constan detalles sobre número de tokens, composición del dataset ni uso de RLHF o DPO.

La innovación relevante de esta exportación es la variante «timestamped»: el fichero ONNX devuelve, además del audio, la longitud de cada sonido, lo que facilita la sincronización con subtítulos y la edición de vídeo. El repositorio incluye trece voces en ficheros `.bin` independientes (af_bella, af_heart, am_fenrir, am_michael, bf_emma, bm_george, ef_dora, em_alex, ff_siwis, if_sara, im_nicola, pf_dora y pm_alex), que se cargan por separado del modelo.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto.
- Salida con marcas de tiempo por sonido en la variante timestamped, útil para alineación con subtítulos.
- Selección de voz mediante ficheros `.bin` intercambiables (trece voces incluidas).
- Inferencia en local mediante ONNX Runtime, sin dependencia de servicios externos.
- Ejecución en CPU con modelo cuantizado a 8 bits y huella de 0,1 GB.
- No consta soporte de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es un modelo exclusivamente de texto a voz.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Edición de vídeo con subtítulos sincronizados: la variante timestamped devuelve la duración de cada sonido, lo que permite alinear la pista de voz con los subtítulos y recortar o desplazar segmentos con precisión de fonema, que es el caso de uso para el que se empaquetó este repositorio.
- Narración de vídeos en aplicaciones de escritorio: al ser un ONNX de 8 bits de 0,1 GB, la aplicación puede incluirlo como recurso y generar voz en local sin conexión ni coste por petición.
- Generación de audiolibros o podcasts: el modelo sintetiza texto largo por fragmentos y permite cambiar de voz entre secciones cargando distintos ficheros `.bin`.
- Accesibilidad en interfaces: lectura en voz alta de notificaciones, mensajes o contenido de una aplicación en tiempo real sobre CPU, sin GPU.
- Prototipado de asistentes conversacionales: integración como capa TTS en un pipeline con un LLM que genera el texto, ejecutándose en el mismo equipo del desarrollador.
- Pruebas de regresión de audio en CI: al ser un fichero ONNX determinista y verificable por SHA-256, se puede usar para generar audios de referencia y comprobar que los cambios en la aplicación no alteran la salida.
- Distribución reproducible de dependencias: el repositorio existe para que las descargas de la aplicación no dependan de otra cuenta; sirve como espejo fijado por hash para builds reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en inferencia sobre CPU; el fichero ONNX de 8 bits ocupa del orden de decenas de MB y el repositorio completo 0,1 GB, por lo que cabe en memoria RAM de cualquier equipo actual.
- GPU recomendadas: no disponible; el modelo está pensado para ejecutarse en CPU con ONNX Runtime y no requiere GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU con soporte ONNX Runtime (incluidas RTX 4090 y gamas inferiores), aunque no es necesario.
- Opciones de despliegue: ONNX Runtime (Python, JavaScript/Web, C++), integración en aplicaciones de escritorio y web; no consta soporte nativo de vLLM, llama.cpp, Ollama o TGI, que son herramientas para modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kokoro-82M-ONNX (este repo) | 82 M | no disponible | no disponible | Apache-2.0 | Hugging Face, ONNX 8 bits con timestamps |
| onnx-community/Kokoro-82M-v1.0-ONNX-timestamped | 82 M | no disponible | no disponible | Apache-2.0 | Hugging Face, origen del fichero ONNX |
| hexgrad/Kokoro-82M | 82 M | no disponible | no disponible | Apache-2.0 | Hugging Face, pesos originales |
| Otros modelos TTS open source | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del mismo modelo Kokoro-82M, ya que la información disponible no incluye datos de otros sistemas TTS.

## Limitaciones y advertencias

- Este repositorio es una copia de terceros: los pesos y las voces provienen de onnx-community y hexgrad, y todos los derechos quedan en manos de sus autores.
- La model card no documenta sesgos, tasas de alucinación ni calidad subjetiva de la síntesis; no hay evaluación publicada en la información disponible.
- No consta la lista de idiomas soportados; los nombres de las voces sugieren varios acentos, pero no se confirma en la documentación.
- La licencia Apache-2.0 permite uso comercial, pero el entrenamiento incluyó audio CC BY 3.0 (Koniwa) y CC BY 4.0 (SIWIS), cuya atribución debe mantenerse según indica la model card original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.
- La integración depende de verificar el SHA-256 de cada fichero, tal como hace la aplicación Eigami; no se publican hashes en la información disponible.
- No es un modelo de lenguaje: no genera texto, no razona y no admite tool calling; cualquier uso fuera de TTS requiere otro componente.

## Enlaces

- Repositorio: https://huggingface.co/eigami/Kokoro-82M-ONNX
- Origen del ONNX con timestamps: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX-timestamped
- Origen del ONNX y las voces: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- Modelo original: https://huggingface.co/hexgrad/Kokoro-82M
- Koniwa (CC BY 3.0): https://github.com/koniwa/koniwa
- Corpus SIWIS (CC BY 4.0): https://datashare.ed.ac.uk/handle/10283/2353
