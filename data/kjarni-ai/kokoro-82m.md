# kjarni-ai/Kokoro-82M

## Resumen

Kokoro-82M para Kjarni es una conversión a safetensors del modelo de síntesis de voz hexgrad/Kokoro-82M, publicada por kjarni-ai para ejecutarse localmente mediante la librería nativa Kjarni. El modelo realiza text-to-speech en inglés a 24 kHz con 81,76 millones de parámetros y un tamaño de descarga de aproximadamente 355 MB, sin necesidad de runtime de Python, PyTorch, espeak-ng ni ONNX Runtime.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue sin dependencias pesadas: las voces son las 54 originales de hexgrad (americanas e inglesas) y la conversión de texto a fonemas replica el comportamiento de misaki, el G2P propio de Kokoro, usando diccionarios gold y silver y recurriendo a byt5-g2p para palabras desconocidas. Se distribuye bajo licencia Apache 2.0 y está pensada para uso offline en CPU, con opción de acelerar el decodificador en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (text-to-speech, segun tags del modelo; detalles internos no disponibles) |
| Parametros totales | 81.763.410 (aproximadamente 82M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (sin limite practico de longitud de texto: se procesa por frases y se une) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar; tamano de repo 0,5 GB) |
| Idiomas soportados | ingles (en); las voces de otros idiomas aceptan fonemas directamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Frecuencia de muestreo de salida | 24 kHz |
| Modelo base | hexgrad/Kokoro-82M |
| Libreria | kjarni (requiere Kjarni 0.9.5 o superior) |
| Formatos de audio de salida | mp3, wav, flac, opus, pcm |

## Arquitectura y entrenamiento

La model card identifica el modelo como basado en StyleTTS2 y lo etiqueta como text-to-speech. Esta ficha es una conversión de pesos sin cambios respecto a hexgrad/Kokoro-82M: no se ha reentrenado ni modificado el modelo, solo se ha empaquetado en safetensors para su uso con la librería Kjarni. No se dispone de detalles sobre el número de tokens o la composición del dataset de entrenamiento original en la información proporcionada.

La innovación técnica de esta distribución es el pipeline de inferencia: la conversión texto-fonemas replica a misaki (diccionarios gold y silver, con lectura de números, precios, horas, fechas y unidades), y las palabras ausentes se resuelven con byt5-g2p (1,2 GB, descargado junto al modelo). El texto largo se sintetiza por frases y se concatena. Según las pruebas del autor, la implementación coincide con el código PyTorch de Kokoro (kokoro 0.9.4, float32 en CPU) en duración de fonemas, con F0 dentro de 0,0022 Hz y forma de onda del decodificador dentro de 0,000006; el audio final queda a 34-50 dB de la referencia PyTorch.

## Capacidades

- Síntesis de voz en inglés a 24 kHz con 54 voces de hexgrad: las que empiezan por `a` son inglés americano y las que empiezan por `b`, inglés británico.
- Mezcla de voces (por ejemplo, `af_bella,af_sky`); `af_heart` es la mejor valorada según las notas de hexgrad.
- Conversión texto-fonemas compatible con misaki, incluyendo números, precios, horas, fechas y unidades.
- Resolución de palabras desconocidas mediante byt5-g2p.
- Control de pronunciación mediante fichero de léxico (`--lexicon`, `load_lexicon`) o notación inline tipo `[Kjarni](/kjˈɑɹni/)`.
- Modo de fonemas directos (`--phonemes`, `speak_phonemes`), útil para voces de otros idiomas.
- Marcado temporal por palabra (`--words words.json`) y visualización de fonemas (`--show-phonemes`).
- Exportación a mp3, wav, flac, opus y pcm sin ffmpeg.
- Ejecución offline en CPU, con opción de ejecutar el decodificador en GPU (`--gpu`, `device="gpu"`).
- API compatible con OpenAI `/v1/audio/speech` mediante `kjarni serve`.
- Enlaces nativos desde Python, Rust, C#, C++23 y Go.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de visión o audio de entrada.

## Casos de uso

- Narración de artículos y boletines: el modelo sintetiza texto largo sin límite de longitud procesando por frases y concatenando el audio, adecuado para generar versiones en audio de contenidos escritos en inglés.
- Asistentes de voz en aplicaciones de escritorio: al ejecutarse offline en CPU con una librería nativa y sin Python, se puede integrar en aplicaciones Rust, C#, C++ o Go para leer notificaciones o respuestas sin depender de servicios en la nube.
- Accesibilidad y lectura de pantalla: la salida a 24 kHz con voces americanas e inglesas y marcado temporal por palabra permite resaltar el texto a medida que se pronuncia.
- Generación de audio para vídeo y pódcast: la exportación directa a mp3, flac u opus sin ffmpeg simplifica la producción por lotes de locuciones en inglés.
- Servicio TTS compatible con OpenAI: `kjarni serve` expone `/v1/audio/speech`, lo que permite sustituir proveedores externos en aplicaciones que ya usan esa API.
- Sistemas embebidos y entornos sin conectividad: con unos 355 MB de descarga y ejecución en CPU, es viable en equipos con recursos limitados donde no se puede instalar PyTorch ni espeak-ng.
- Corrección de pronunciación de nombres propios: el léxico externo y la notación inline permiten fijar la pronunciación de marcas o nombres en aplicaciones de atención al cliente o guías de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card sí incluye datos de rendimiento y fidelidad: en un Intel Core i7-13700, el modelo sintetiza 66 segundos de voz en 14 segundos, con una velocidad equivalente al código PyTorch de Kokoro en la misma máquina. Frente a PyTorch (kokoro 0.9.4, float32 en CPU) sobre 5 frases en voz americana y británica, las duraciones por fonema coinciden, la F0 queda dentro de 0,0022 Hz y la forma de onda del decodificador dentro de 0,000006; el audio final difiere entre 34 y 50 dB, un rango comparable a la variación de PyTorch entre ejecuciones con un hilo y con varios (35-59 dB).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo pesa unos 355 MB y por defecto se ejecuta en CPU. Con `--gpu` solo se ejecuta el decodificador en GPU, por lo que el consumo de VRAM es reducido.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU compatible con el backend de Kjarni debería servir para el decodificador.
- Cabe en GPU consumer: sí, dado el tamaño del modelo (82M de parámetros) y que la ejecución completa es viable en CPU.
- Opciones de despliegue: librería nativa Kjarni (CLI, Python, Rust, C#, C++23, Go) y servidor `kjarni serve` con API compatible con OpenAI `/v1/audio/speech`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 66 segundos de voz en 14 segundos en un Intel Core i7-13700 (CPU), equivalente a PyTorch en la misma máquina.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/Kokoro-82M | 81,76M | no disponible (sin limite practico de texto) | Equivalente a PyTorch Kokoro en CPU (66 s de voz en 14 s en i7-13700) | Apache 2.0 | Hugging Face, librería Kjarni |
| hexgrad/Kokoro-82M | 82M | no disponible | Referencia PyTorch del modelo | Apache 2.0 (segun la ficha de esta conversión) | Hugging Face |
| byt5-g2p (dependencia de G2P) | no disponible (1,2 GB) | no disponible | No aplica (conversor texto-fonemas) | no disponible | Hugging Face (kjarni-ai) |

No se dispone de datos de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo sintetiza inglés de forma directa; las voces de otros idiomas requieren pasar fonemas manualmente.
- No se han documentado sesgos específicos en la información disponible, aunque al ser un modelo de voz entrenado con datos de habla, puede reflejar sesgos de acento y estilo de las voces originales.
- La calidad de la pronunciación depende de los diccionarios de misaki y de byt5-g2p; palabras poco frecuentes o nombres propios pueden requerir léxico externo o notación inline.
- Requiere Kjarni 0.9.5 o superior; no es un modelo utilizable directamente con transformers, vLLM o llama.cpp.
- La primera ejecución descarga el modelo (unos 355 MB) y byt5-g2p (1,2 GB), lo que implica conectividad inicial o aprovisionamiento previo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de las voces y del modelo base hexgrad/Kokoro-82M antes de producción.
- Los datos de fidelidad frente a PyTorch se basan en 5 frases de prueba; no constituyen una evaluación exhaustiva de calidad subjetiva.
- No hay información sobre cuantización ni sobre requisitos mínimos de CPU o memoria RAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/Kokoro-82M
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Dependencia G2P: https://huggingface.co/kjarni-ai/g2p_multilingual_byT5_small_100
- Web de Kjarni: https://kjarni.ai
- Instalación de Kjarni: https://kjarni.ai/install.sh
- Blog sobre TTS por línea de comandos: https://kjarni.ai/blog/text-to-speech-command-line/
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Ejemplos: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo Rust TTS: https://github.com/kjarni-ai/kjarni-examples/tree/main/rust-text-to-speech
- Cliente Go: https://github.com/kjarni-ai/kjarni-go
- Paper StyleTTS2: https://arxiv.org/abs/2306.07691
- Paper adicional referenciado: https://arxiv.org/abs/2203.02395
