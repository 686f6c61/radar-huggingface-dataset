# BuilderHelm/Whisper-Large-V3-Short-Window-GGML

## Resumen

Whisper Large V3 Short Window GGML es una cuantización en formato whisper.cpp (GGML, Q5_0) del modelo ACFT Whisper Large V3 de Mahmoud Ashraf, afinado sobre el Whisper Large V3 original de OpenAI con el método ACFT (Automatic Context Frame Truncation) de FUTO. El fine-tune permite transcribir grabaciones cortas usando una ventana de audio reducida (por ejemplo, 10 segundos en lugar de los 30 habituales) sin que el modelo entre en bucles de repetición, algo que sí ocurre al reducir la ventana con el Whisper original. BuilderHelm realiza únicamente la conversión a GGML y la evaluación, sin entrenamiento propio.

El modelo tiene unos 1,55 mil millones de parámetros, arquitectura encoder-decoder de Whisper (32 capas de encoder y 32 de decoder) y se distribuye como un único archivo `.bin` de 1.081.140.203 bytes (aproximadamente 1,08 GB) con pesos Q5_0. La aceleración solo aparece si se configura explícitamente `audio_ctx` (o `-ac` en whisper-cli) en un valor acorde a la duración real del audio: con la ventana por defecto de 30 segundos el comportamiento es idéntico al modelo original.

Es relevante para desarrolladores que despliegan dictado y transcripción en Apple Silicon u otros entornos con whisper.cpp: con una ventana de 10 segundos y grabaciones de unos 9 segundos, el tiempo mediano de transcripción pasa de 765 ms a 375 ms (2,0× de mejora) en frases FLEURS y de 580 ms a 124 ms (4,7×) en frases sintéticas de 1 a 2 segundos, sobre un Apple M5 de 24 GB con Metal. La licencia Apache 2.0 y el tamaño reducido lo hacen viables para ejecución local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder (32 capas de encoder, 32 capas de decoder) |
| Parametros totales | aproximadamente 1,55 mil millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio configurable de 5 a 30 segundos vía `audio_ctx` (20 ms por unidad); 30 segundos por defecto |
| Tipos de cuantizacion | Q5_0 (GGML) |
| Idiomas soportados | inglés y hindi declarados en la model card; la model card también evalúa Hinglish (MUCS), otros idiomas no probados |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML `.bin` (whisper.cpp), archivo único de 1.081.140.203 bytes |
| Libreria | whisper.cpp |
| Modelo base | MahmoudAshraf/acft-whisper-large-v3 (quantized); original openai/whisper-large-v3 |
| Dataset de evaluación citado | google/fleurs |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper Large V3: transformer encoder-decoder para reconocimiento automático del habla (ASR), con 32 capas en encoder y 32 en decoder. La innovación es el ajuste fino ACFT (Automatic Context Frame Truncation) aplicado por Mahmoud Ashraf sobre el Whisper Large V3 de OpenAI usando el método de FUTO (repositorio `futo-org/whisper-acft`). Dicho ajuste enseña al modelo a funcionar correctamente cuando la ventana de audio de entrada se recorta por debajo de los 30 segundos que Whisper procesa por defecto, evitando las repeticiones de transcripción típicas del modelo original en esas condiciones.

BuilderHelm no realizó entrenamiento alguno: solo convirtió los pesos fuente `MahmoudAshraf/acft-whisper-large-v3` (revisión `9da29e74805a`) a formato GGML de whisper.cpp con un script (`conversion/convert.py`) y evaluó el resultado. No se proporciona en la model card información sobre volumen de tokens, composición del corpus de entrenamiento ni uso de RLHF/DPO en el ajuste. Las evaluaciones del fine-tune usan como referencia `google/fleurs` y MUCS (para Hinglish).

## Capacidades

- Transcripción de voz a texto (ASR) en ventanas cortas configurable a 5, 10, 15, 20 o 30 segundos mediante `whisper_full_params.audio_ctx` (valores 250, 500, 750, 1000 y 0 respectivamente).
- Reducción de latencia en grabaciones cortas: hasta 2,0× en frases inglesas de FLEURS y 4,7× en frases sintéticas de 1 a 2 segundos respecto al modelo original con ventana completa, sobre Apple M5 con Metal.
- Ejecución local en dispositivos (on-device) dentro del ecosistema whisper.cpp, con soporte de aceleración Metal en Apple Silicon.
- Multilingüe para inglés e hindi declarados, con Hinglish evaluado en MUCS; otros idiomas no confirmados por el autor.
- Robustez en ruido: en las pruebas del autor, con ruido añadido a 0 dB el error baja (22,2% a 15,7%) frente al original con ventana completa, mientras que a 5 dB empeora ligeramente (4,6% a 5,2%).
- No se documenta soporte de tool calling, function calling, agentes, traducción verificada ni marcas de tiempo verificadas (la model card indica que no hay pruebas de traducción ni de precisión de timestamps).

## Casos de uso

- Dictado continuo en macOS/Apple Silicon: integrado en aplicaciones como ZenVoice (del mismo autor de la conversión), el modelo transcribe pulsaciones de audio de 1 a 10 segundos con `audio_ctx` ajustado a la duración real y reduce la latencia a cientos de milisegundos (375 ms en frases FLEURS, 124 ms en frases sintéticas), lo adecuado para dictado interactivo donde el usuario espera la transcripción casi inmediata.
- Transcripción por lotes de comandos de voz cortos en asistentes: frases de hasta 9 segundos con ventana de 10 segundos (`-ac 500`), usando el archivo Q5_0 de 1,08 GB que cabe en un Mac de gama estándar sin GPU dedicada.
- Subtítulos o notas rápidas en herramientas internas sobre Apple Silicon: el modelo se ejecuta con whisper-cli y Metal, sin servidores externos, manteniendo los datos de voz en el dispositivo.
- Integración en pipelines whisper.cpp mediante `whisper_full_params.audio_ctx`: equipos con scripts propios pueden fijar ventanas de 5/10/15/20 segundos según la duración del clip y añadir un reintento con `audio_ctx = 0` cuando se detecten trascripciones repetidas (ocurrió en 1 de 110 grabaciones con transcripción de referencia).
- Transcripción en hindi e inglés para mercados bilingües: el modelo declara ambos idiomas y ha sido evaluado en Hinglish (MUCS), viable para aplicaciones de transcripción de voz orientadas a usuarios de India siempre que se acepte el WER más alto en esos idiomas.
- Procesamiento de grabaciones con ruido moderado: en pruebas a 0 dB de SNR añadido el WER fue de 15,7% frente al 22,2% del original con ventana completa, útil para audio de micrófono con ruido de fondo en aplicaciones de dictado o entrevistas.

## Benchmarks y rendimiento

Tasa de error por palabra (WER, menor es mejor) en las pruebas del autor; el original corresponde a `ggml-large-v3-q5_0.bin` con ventana completa de 30 s y el modelo evaluado con ventanas cortas:

| Test | Clips | Original, ventana completa | Este modelo, ventana corta |
|---|---:|---:|---:|
| Inglés (FLEURS) | 38 | 3,4% | 3,4% |
| Inglés, ruido añadido a 5 dB | 15 | 4,6% | 5,2% |
| Inglés, ruido añadido a 0 dB | 15 | 22,2% | 15,7% |
| Hindi (FLEURS) | 15 | 24,1% | 26,6% |
| Hinglish (MUCS) | 15 | 42,0% | 43,8% |
| Frases cortas de 1-2 s (voces sintéticas) | 12 | 0,0% | 0,0% |

Rendimiento (tiempo mediano por grabación, Apple M5 de 24 GB, macOS 27.4, whisper.cpp v1.9.1 con Metal, decoding greedy, modelo ya cargado; otras aplicaciones en ejecución, cifras aproximadas):

| Conjunto | Clips | Ventana completa 30 s | Ventana corta | Velocidad |
|---|---:|---:|---:|---:|
| Frases en inglés (FLEURS) | 38 | 765 ms | 375 ms | 2,0× |
| Frases cortas de 1-2 s (voces sintéticas) | 12 | 580 ms | 124 ms | 4,7× |

Datos adicionales del fine-tune reportados por el autor original (no reproducidos por BuilderHelm): WER de 15,381% en Earnings22 con ventanas cortas, frente a 15,283% del original con ventana completa y 17,515% del original con ventana corta. Las muestras son pequeñas y el autor advierte de que diferencias de uno o dos puntos no son fiables en ninguna dirección.

## Requisitos de hardware

- VRAM/RAM: un único archivo GGML Q5_0 de 1,08 GB; el modelo completo debe residir en memoria junto con los búferes de inferencia de whisper.cpp. No se indican cifras oficiales de VRAM adicionales.
- GPU recomendadas: probado en Apple M5 con 24 GB y Metal; para el resto de plataformas (otras GPU macOS, NVIDIA, CPU) no hay mediciones publicadas.
- GPU de consumo: cabe en Apple Silicon de gama estándar (el autor evaluó con 24 GB compartidos); no se reportan pruebas en RTX 4090 u otras GPU de consumo, por lo que no se puede confirmar soporte específico.
- Opciones de despliegue: `whisper-cli` de whisper.cpp con backend Metal; descarga vía `hf download BuilderHelm/Whisper-Large-V3-Short-Window-GGML ggml-acft-large-v3-q5_0.bin --local-dir .`. Compatible con cualquier runtime que cargue GGML de whisper.cpp (incluido Ollama/llama.cpp para ASR, sin datos propios del autor).
- Latencia: mediana de 375 ms en frases FLEURS de inglés con ventana de 10 s y 124 ms en frases sintéticas de 1-2 s en M5 (whisper.cpp v1.9.1, Metal). La ganancia decrece al alargar el audio y desaparece a partir de unos 19 segundos; no hay datos de throughput en otras plataformas.
- Ajuste obligatorio: sin configurar `audio_ctx` (o `-ac`) en un valor menor de 30 s, el modelo corre a la misma velocidad que el original.

## Comparativa con modelos similares

| Modelo | Parámetros | Ventana de audio | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| BuilderHelm/Whisper-Large-V3-Short-Window-GGML (este) | ~1,55B | configurable 5-30 s vía `audio_ctx` | Apache 2.0 | GGML (whisper.cpp) Q5_0, 1,08 GB | Afinado ACFT para ventanas cortas; evaluado solo en Apple M5 |
| openai/whisper-large-v3 | ~1,55B | 30 s fija | Apache 2.0 | safetensors, GGML (whisper.cpp), etc. | Original; con ventana corta en whisper.cpp tiende a repetirse |
| MahmoudAshraf/acft-whisper-large-v3 | ~1,55B | configurable (método ACFT) | Apache 2.0 (según MODELOS DE HUGGING FACE) | pesos fuente en safetensors | Versión sin cuantizar del base de este modelo; reporta 15,381% WER en Earnings22 |
| Whisper large-v3-turbo | ~809M | 30 s fija | Apache 2.0 | safetensors, GGML (whisper.cpp) | Alternativa más ligera y rápida; no recibe ajuste ACFT ni admite ventanas cortas configuradas de la misma forma |

Los tres primeros comparten arquitectura de ~1,55B parámetros y la licencia Apache 2.0. La diferencia clave de este modelo es la combinación de ajuste ACFT, conversión a GGML y la consiguiente aceleración con ventanas cortas, coste en hindi, Hinglish y ruido moderado.

## Limitaciones y advertencias

- El ajuste de ventana es obligatorio: si no se fija `audio_ctx` por debajo de 30 s, no hay aceleración. Si la ventana es menor que la grabación, se pueden perder palabras; para grabaciones de más de ~19 s debe usarse el valor por defecto (`audio_ctx = 0`).
- Riesgo de repeticiones: en 1 de 110 grabaciones con transcripción de referencia fue necesario reintentar con `audio_ctx = 0`. Se recomienda mantener esa lógica de fallback en producción.
- Sesgos: no se documentan sesgos lingüísticos o demográficos específicos; las pruebas se limitan a inglés, hindi, Hinglish y frases sintéticas.
- Alucinaciones: como todo Whisper, puede generar palabras no pronunciadas, en especial en silencio, música o conversación de fondo.
- WER ligeramente peor que el original en los conjuntos de prueba en hindi (24,1% a 26,6%) y Hinglish (42,0% a 43,8%), y en inglés con ruido moderado a 5 dB (4,6% a 5,2%). Las muestras son pequeñas y las diferencias no son significativas.
- Idiomas no verificados: solo inglés e hindi están declarados; el resto de idiomas no ha sido probado por el autor.
- No hay pruebas de traducción ni de precisión de timestamps en la información disponible.
- Licencia Apache 2.0, con atribución requerida y marca registrada de OpenAI no incluida; el uso comercial está permitido siempre que se cumplan los términos de la licencia sobre las derivaciones (conservar avisos y, en su caso, hacer constar cambios en los archivos de la fuente).
- Rendimiento medido solo en Apple M5 con Metal y con carga de otras aplicaciones, por lo que las cifras son aproximadas y no extrapolables a otras plataformas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuilderHelm/Whisper-Large-V3-Short-Window-GGML
- Perfil del autor: https://huggingface.co/BuilderHelm
- Modelo base ACFT: https://huggingface.co/MahmoudAshraf/acft-whisper-large-v3
- Whisper Large V3 original: https://huggingface.co/openai/whisper-large-v3
- Método ACFT (FUTO): https://github.com/futo-org/whisper-acft
- Dataset de evaluación FLEURS: https://huggingface.co/datasets/google/fleurs
- ZenVoice (aplicación de dictado para Mac): https://getzenvoice.com
- Descarga de ZenVoice: https://getzenvoice.com/download
- Licencia: https://huggingface.co/BuilderHelm/Whisper-Large-V3-Short-Window-GGML/blob/main/LICENSE
