# mlboydaisuke/parakeet-tdt-0.6b-v3-8s-LiteRT

## Resumen

Parakeet-TDT-0.6B-v3-8s-LiteRT es una conversión a formato LiteRT-LM del modelo de reconocimiento automático del habla (ASR) parakeet-tdt-0.6b-v3 de NVIDIA, empaquetado como un único fichero `.litertlm` de 615.493.136 bytes (aproximadamente 0,6 GB) para su uso con el componente `AudioTranscriber` de MediaPipe. La conversión la firma el usuario mlboydaisuke y emplea cuantización int8 de los pesos, con una ventana de entrada de 8 segundos.

El objetivo de esta variante es desplegar transcripción de voz en dispositivos Android directamente sobre CPU, sin depender de la GPU ni de servicios en la nube. El autor ha medido el rendimiento en dos teléfonos Android (Galaxy S26 con Snapdragon y Pixel 8a) y en Linux x86-64, con tasas de error de palabras del 8,3 % y el 4,4 % en dos lecturas de 90 segundos y del 3,48 % sobre 73 clips de LibriSpeech.

El modelo base es un modelo de arquitectura TDT (Token-and-Duration Transducer) de 0,6 mil millones de parámetros, propiedad de NVIDIA, distribuido bajo licencia CC-BY-4.0. Esta ficha se centra en la variante LiteRT, orientada a inferencia local en móvil, y no en el modelo original de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) del modelo base nvidia/parakeet-tdt-0.6b-v3, convertida a LiteRT-LM |
| Parametros totales | 0,6 mil millones (según el nombre del modelo base) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica; ventana de audio de 8 segundos por segmento de entrada |
| Tipos de cuantizacion | int8 en pesos, con cuantización de rango dinámico de las activaciones dentro de las capas que contienen pesos int8 (activaciones en float32) |
| Idiomas soportados | Inglés (el modelo base es multilingüe, pero esta variante solo se ha medido en inglés) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.litertlm` (fichero `parakeet_tdt_0.6b_v3_8s_i8_stateful.litertlm`, 615.493.136 bytes) |
| Tarea | Reconocimiento automático del habla (speech-to-text) |
| Entrada | Audio PCM mono a 16 kHz, muestras float en [-1, 1] |
| Librería | litert-lm / MediaPipe AudioTranscriber |
| Delegado | CPU |

## Arquitectura y entrenamiento

El modelo subyacente es parakeet-tdt-0.6b-v3 de NVIDIA, un modelo de reconocimiento del habla basado en la arquitectura TDT (Token-and-Duration Transducer), que predice simultáneamente tokens y duraciones para alinear audio y texto de forma más eficiente que un CTC o un transducer clásico. El modelo original tiene 0,6 mil millones de parámetros y es multilingüe.

La variante aquí descrita no es un reentrenamiento, sino una conversión de formato. Según la model card, se parte de la revisión `541d1f99c6b0c3cd0b11a95167540bb8edefd82b` de nvidia/parakeet-tdt-0.6b-v3 y se aplica el conversor `hf-to-litertlm` (commit `68dc420b69551edbab0e6bb45a8dc41273461be3`) con un parche `converter.patch` incluido en el repositorio. La exportación usa `--input-sec 8 --stateful-after 4 --recipe int8 --threads 2`, lo que fija una ventana de 8 segundos, un estado persistente a partir de los 4 segundos y cuantización int8 de pesos con cuantización dinámica de activaciones. El empaquetado final se realiza con `pack_speech2text.py`. No se dispone de información sobre los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo ajuste por RLHF o DPO, ya que corresponden al modelo base de NVIDIA y no se detallan en esta model card.

## Capacidades

- Transcripción de voz a texto (speech-to-text) en inglés, con entrada de audio PCM mono a 16 kHz.
- Procesamiento de audio de duración arbitraria: MediaPipe trocea automáticamente las grabaciones largas en ventanas de 8 segundos, de modo que una grabación completa puede pasarse en una sola llamada a `transcribe`.
- Modo con estado (`stateful-after 4`): mantiene estado entre ventanas, lo que permite encadenar segmentos de audio.
- Ejecución local en CPU en dispositivos Android mediante MediaPipe `tasks-audio` 1.4.0, y en Linux x86-64 con `mediapipe` 1.2.0 para Python.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente: es exclusivamente un modelo ASR.
- Capacidad multilingüe: el modelo base es multilingüe, pero esta variante solo se ha evaluado en inglés.

## Casos de uso

- Transcripción local en aplicaciones Android: integración mediante `AudioTranscriber` de MediaPipe para convertir notas de voz o grabaciones en texto sin enviar audio a la nube, con un consumo de memoria de aproximadamente 1,3 GiB PSS tras la carga y 1,5 GiB de pico residente.
- Dictado y entrada de voz en movilidad: el modelo procesa audio en ventanas de 8 segundos con tiempos de transcripción de 10,2 a 11,1 segundos para 90 segundos de audio en un Galaxy S26, lo que permite dictado por bloques en aplicaciones de notas.
- Subtitulado y transcripción de reuniones en dispositivos con recursos limitados: al trocear el audio en segmentos de 8 segundos, se puede transcribir una grabación larga de forma secuencial en CPU.
- Procesamiento por lotes de clips cortos: en el test del autor, 346 clips de 1,56 a 4,9 segundos (1.393 segundos de audio) se transcribieron en 78,2 segundos en el Galaxy S26 y en 282,9 segundos en el Pixel 8a, lo que lo hace adecuado para pipelines de transcripción de clips cortos.
- Evaluación y prototipado de ASR en Linux: con `mediapipe` 1.2.0 para Python se obtuvieron 40 errores de palabra sobre 1.150 palabras de referencia (3,48 %) en 73 clips de LibriSpeech, útil para validar pipelines antes de portar a Android.
- Aplicaciones de accesibilidad: transcripción en tiempo casi real de voz a texto en el propio dispositivo, sin conexión, para usuarios con dificultades auditivas o de habla.
- Transcripción de audiolibros y contenido de dominio público: el autor validó el modelo con la lectura de *Alice's Adventures in Wonderland* de LibriVox, un caso representativo de transcripción de narración en un solo hablante.

## Benchmarks y rendimiento

Los datos disponibles provienen de las pruebas del autor en la model card. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo ASR.

| Prueba | Galaxy S26 | Pixel 8a | Linux x86-64 |
|---|---|---|---|
| Errores de palabra, primeros 90 s | 20 / 240 = 8,3 % | 20 / 240 = 8,3 % | No disponible |
| Errores de palabra, otros 90 s | 12 / 274 = 4,4 % | 12 / 274 = 4,4 % | No disponible |
| Tiempo de transcripción, primeros / otros 90 s | 10,2 s / 11,1 s | 35,0 s / 39,1 s | No disponible |
| 346 clips cortos (1.393 s de audio), tiempo total | 78,2 s | 282,9 s | No disponible |
| Tiempo de carga | 1.046 ms | 1.386 ms | No disponible |
| PSS tras la carga | 1.291 MiB | 1.287 MiB | No disponible |
| Memoria residente pico | 1.508 MiB | 1.511 MiB | No disponible |
| LibriSpeech dev-clean (73 clips) | No disponible | No disponible | 40 / 1.150 = 3,48 % |

Notas del autor: el audio de prueba es el capítulo 1 de *Alice's Adventures in Wonderland* leído por Peter Yearsley (LibriVox, dominio público); el scorer pasa a minúsculas, divide por guiones, guiones bajos y la mayoría de signos de puntuación, conserva apóstrofos dentro de palabras y deletrea los dígitos sueltos 1, 2 y 7. Los 346 clips cortos son los dos extractos cortados de seis formas en piezas de 1,56 a 4,9 segundos. Solo se midió un hablante y una grabación en los teléfonos.

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta en CPU. El fichero de pesos ocupa 615.493.136 bytes (aproximadamente 0,6 GB).
- Memoria en dispositivo: aproximadamente 1,3 GiB PSS tras la carga y 1,5 GiB de memoria residente pico según las mediciones del autor en Android.
- GPU recomendadas: no se requiere GPU; el delegado usado es CPU. No hay datos sobre ejecución en GPU.
- Cabe en GPU de consumo: no aplica, al estar orientado a CPU móvil; no se han publicado mediciones en GPU.
- Opciones de despliegue: MediaPipe `tasks-audio` 1.4.0 para Android (Kotlin/Java) y `mediapipe` 1.2.0 para Python en Linux x86-64. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato `.litertlm`.
- Latencia y throughput: en Galaxy S26, 10,2 a 11,1 segundos para 90 segundos de audio (aproximadamente 8 a 9 veces más rápido que tiempo real); en Pixel 8a, 35,0 a 39,1 segundos para 90 segundos (aproximadamente 2,3 a 2,6 veces más rápido que tiempo real). El autor indica que la velocidad aún se está ajustando y que se añadirán ficheros más rápidos.

## Comparativa con modelos similares

| Modelo | Parametros | Ventana de entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mlboydaisuke/parakeet-tdt-0.6b-v3-8s-LiteRT | 0,6 mil millones | 8 s | `.litertlm` int8 | CC-BY-4.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| litert-community/parakeet-tdt-0.6b-v3 | 0,6 mil millones | 5 s | `.litertlm` | No disponible en la información proporcionada | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 mil millones | No disponible | safetensors (modelo base) | No disponible en la información proporcionada | Hugging Face |

La diferencia principal frente a la variante de litert-community es la ventana de entrada: 8 segundos frente a 5 segundos, lo que reduce el número de cortes necesarios para audio largo. Frente al modelo base de NVIDIA, esta variante está cuantizada a int8 y empaquetada para MediaPipe, a cambio de una posible pérdida de precisión no cuantificada en la model card.

## Limitaciones y advertencias

- Solo se ha medido en inglés; aunque el modelo base es multilingüe, no hay datos de rendimiento en otros idiomas con este fichero.
- Solo se ha probado entrada de audio PCM mono a 16 kHz; no se ha validado con otras frecuencias de muestreo ni con audio estéreo.
- Las mediciones en teléfonos corresponden a un único hablante y una única grabación, por lo que la generalización a otros hablantes, acentos o condiciones acústicas no está verificada.
- La cuantización int8 con cuantización dinámica de activaciones puede degradar la precisión respecto al modelo base en float; no se ha publicado una comparación directa de error entre ambas versiones.
- La velocidad aún se está ajustando según el autor; el rendimiento puede variar entre versiones del fichero.
- El modelo es exclusivamente ASR: no genera texto libre, no razona, no soporta tool calling ni agentes, y no debe usarse para tareas fuera de la transcripción.
- Riesgo de alucinación en ASR: como todo modelo de transcripción, puede insertar, omitir o sustituir palabras, especialmente en audio ruidoso o con hablantes no representados en los datos de entrenamiento.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar al autor y al modelo base de NVIDIA.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y se creó el 17 de diciembre de 2026, por lo que se trata de una variante reciente y poco validada por la comunidad.
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento con acentos no nativos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/parakeet-tdt-0.6b-v3-8s-LiteRT
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Variante de litert-community: https://huggingface.co/litert-community/parakeet-tdt-0.6b-v3
- Conversor hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Audio de prueba (LibriVox): https://librivox.org/alices-adventures-in-wonderland-by-lewis-carroll-3/
