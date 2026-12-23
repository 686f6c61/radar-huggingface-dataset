# mlboydaisuke/parakeet-tdt-0.6b-v3-8s-LiteRT

## Resumen
`mlboydaisuke/parakeet-tdt-0.6b-v3-8s-LiteRT` es una conversión cuantizada a int8 del modelo de reconocimiento automático de voz (ASR) `nvidia/parakeet-tdt-0.6b-v3`, empaquetada en un único archivo `.litertlm` para el componente `AudioTranscriber` de MediaPipe. El modelo base es un sistema speech-to-text de NVIDIA de aproximadamente 0,6 mil millones de parámetros basado en arquitectura TDT (Token-and-Duration Transducer), y esta versión está optimizada para ejecutarse en CPU de dispositivos Android mediante LiteRT.

La particularidad de esta ficha es que no se distribuye como pesos safetensors ni GGUF, sino como un artefacto LiteRT-LM con ventana de entrada de 8 segundos (800 frames a 10 ms por frame) y cuantización dinámica int8. El autor reporta resultados medidos en dos teléfonos Android (Galaxy S26 con Snapdragon y Pixel 8a) y en Linux x86-64 sobre el split `dev-clean` de LibriSpeech, con tasas de error de palabras del 3,48 % en las 73 muestras de LibriSpeech y del 4,4 %-8,3 % en dos lecturas de 90 segundos de audiolibro.

Es relevante ahora porque demuestra la viabilidad de llevar un modelo ASR de calidad de producción a inferencia local en móvil sin GPU ni conexión a la nube, con un consumo de memoria de aproximadamente 1,3 GiB PSS tras la carga y 1,5 GiB de pico residente, y latencias de 10-11 segundos por cada 90 segundos de audio en un Snapdragon de gama alta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), modelo base NVIDIA Parakeet |
| Parámetros totales | ~0,6 mil millones (según nombre del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 8 s (800 frames, 10 ms/frame) |
| Tipos de cuantización | int8 con cuantización de rango dinámico (pesos int8, activaciones float32 cuantizadas al vuelo) |
| Idiomas soportados | inglés (medido); el modelo base es multilingüe pero solo se evaluó inglés con este archivo |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), archivo único de 615.493.136 bytes |

## Arquitectura y entrenamiento
El modelo subyacente es `nvidia/parakeet-tdt-0.6b-v3`, un sistema ASR basado en Transducer con mecanismo Token-and-Duration (TDT), que predice simultáneamente el token de salida y su duración, lo que reduce el número de pasos de decodificación frente a un transducer clásico. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens de audio, ni si se aplicaron técnicas de RLHF o DPO; estos datos no están publicados en la model card de esta conversión.

La innovación técnica de esta ficha concreta es el proceso de conversión: se parte de la revisión `541d1f99c6b0c3cd0b11a95167540bb8edefd82b` del modelo base y se aplica el convertidor `hf-to-litertlm` (commit `68dc420b69551edbab0e6bb45a8dc41273461be3`) con un parche `converter.patch` incluido en el repositorio. El pipeline de exportación (`export_parakeet_tdt.py` con `--input-sec 8 --stateful-after 4 --recipe int8`) genera un `.tflite` y lo empaqueta con el tokenizador en el `.litertlm` final. El estado interno (`stateful-after 4`) permite reutilizar el estado del modelo entre ventanas consecutivas de 8 segundos, de modo que MediaPipe puede trocear grabaciones largas sin perder coherencia entre segmentos.

## Capacidades
- Reconocimiento automático de voz (speech-to-text) en inglés, con entrada de audio PCM mono a 16 kHz.
- Procesamiento de audio largo mediante troceado automático en ventanas de 8 segundos por parte de MediaPipe.
- Inferencia en CPU de dispositivos Android mediante el delegado CPU de MediaPipe `tasks-audio`.
- Inferencia en Linux x86-64 mediante el paquete `mediapipe` 1.2.0 para Python.
- Modelo stateful que reutiliza estado entre ventanas consecutivas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de salida ni generación de texto libre: es exclusivamente un modelo ASR.

## Casos de uso
- Transcripción de notas de voz en aplicaciones Android: el modelo se integra con `AudioTranscriber` de MediaPipe y transcribe grabaciones completas en una sola llamada, ya que MediaPipe trocea internamente el audio en ventanas de 8 s. Es adecuado porque el archivo `.litertlm` de 0,6 GB cabe en el almacenamiento de un móvil y se ejecuta en CPU sin GPU.
- Dictado offline en dispositivos sin conectividad: al no requerir red, permite transcribir en modo avión o en entornos con conectividad intermitente, con un consumo de memoria de ~1,5 GiB de pico residente.
- Subtitulado de grabaciones de audio en aplicaciones de productividad: la ventana de 8 s y el estado persistente entre ventanas permiten generar transcripciones de audio largo con coherencia entre segmentos.
- Procesamiento por lotes en servidor Linux: el modelo se ejecuta con `mediapipe` 1.2.0 para Python en CPU x86-64, con una tasa de error de palabras del 3,48 % sobre 73 clips de LibriSpeech `dev-clean`, adecuado para pipelines de transcripción de bajo coste sin GPU.
- Asistentes de accesibilidad para personas con discapacidad auditiva: la transcripción en tiempo casi real (10-11 s de proceso por cada 90 s de audio en un Snapdragon de gama alta) permite mostrar texto de conversaciones presenciales en pantalla.
- Anotación de corpus de audio en investigación: al ser un modelo de 0,6 B con licencia CC-BY-4.0, puede usarse para preetiquetar transcripciones en inglés antes de revisión humana, sin depender de servicios en la nube.

## Benchmarks y rendimiento
Los resultados publicados en la model card son mediciones de tasa de error de palabras (WER) sobre audio de LibriVox (capítulo 1 de *Alice's Adventures in Wonderland*, dominio público) y sobre el split `dev-clean` de LibriSpeech.

| Prueba | Galaxy S26 (Snapdragon) | Pixel 8a | Linux x86-64 CPU |
|---|---|---|---|
| Primeros 90 s, errores de palabra | 20 / 240 = 8,3 % | 20 / 240 = 8,3 % | no disponible |
| Otros 90 s, errores de palabra | 12 / 274 = 4,4 % | 12 / 274 = 4,4 % | no disponible |
| Tiempo de transcripción, primeros / otros 90 s | 10,2 s / 11,1 s | 35,0 s / 39,1 s | no disponible |
| 346 clips cortos (1.393 s de audio), tiempo total | 78,2 s | 282,9 s | no disponible |
| Tiempo de carga | 1.046 ms | 1.386 ms | no disponible |
| PSS tras carga | 1.291 MiB | 1.287 MiB | no disponible |
| Pico de memoria residente | 1.508 MiB | 1.511 MiB | no disponible |
| LibriSpeech `dev-clean` (73 clips), WER | no disponible | no disponible | 40 / 1.150 = 3,48 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo es exclusivamente ASR. Las métricas anteriores son las únicas disponibles en la información proporcionada.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: no aplica VRAM (ejecución en CPU); se requiere aproximadamente 1,3 GiB de PSS tras la carga y 1,5 GiB de pico residente en Android.
- GPU recomendadas: no se requiere GPU; el delegado probado es `Delegate.CPU` de MediaPipe.
- Cabe en consumer GPU: no aplica; el modelo está pensado para CPU de móvil y de servidor.
- Opciones de despliegue: MediaPipe `tasks-audio` 1.4.0 en Android (Kotlin) y `mediapipe` 1.2.0 para Python en Linux x86-64. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son compatibles con el formato `.litertlm`.
- Latencia y throughput estimados: en Galaxy S26, 10,2-11,1 s por cada 90 s de audio (factor de tiempo real aproximado de 0,11-0,12); en Pixel 8a, 35,0-39,1 s por cada 90 s (factor aproximado de 0,39-0,43). Para 346 clips cortos que suman 1.393 s de audio, 78,2 s en Galaxy S26 y 282,9 s en Pixel 8a.
- Tamaño del artefacto: 615.493.136 bytes (aproximadamente 0,6 GB), con SHA-256 `be062b8cfac20d6e13adde1cfa42f35e1144bcd1d4a333a8288428d2aad119ca`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Rendimiento ASR | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| `mlboydaisuke/parakeet-tdt-0.6b-v3-8s-LiteRT` (este) | ~0,6 B | ventana de 8 s | 3,48 % WER en LibriSpeech `dev-clean` (73 clips); 4,4-8,3 % en audiolibro | CC-BY-4.0 | `.litertlm`, LiteRT-LM, Android y Linux CPU |
| `litert-community/parakeet-tdt-0.6b-v3` | ~0,6 B | ventana de 5 s | no disponible en la información proporcionada | no disponible | `.litertlm` |
| `nvidia/parakeet-tdt-0.6b-v3` (modelo base) | ~0,6 B | no disponible | no disponible en la información proporcionada | no disponible | safetensors (formato del modelo base) |

La diferencia principal frente a la variante de `litert-community` es la ventana de entrada: 8 s frente a 5 s, lo que reduce el número de troceados en grabaciones largas. Frente al modelo base de NVIDIA, esta versión sacrifica precisión potencial (por la cuantización int8 y la ventana fija) a cambio de un archivo único ejecutable en CPU de móvil.

## Limitaciones y advertencias
- Solo se ha medido inglés con este archivo, aunque el modelo base es multilingüe; no hay evidencia de calidad en otros idiomas para esta conversión concreta.
- Solo se probó entrada de audio PCM mono a 16 kHz; otros formatos o frecuencias de muestreo no están validados.
- Las mediciones en móvil se hicieron con un único hablante y una única grabación (capítulo 1 de *Alice's Adventures in Wonderland*), por lo que la generalización a otros hablantes, acentos o condiciones acústicas no está demostrada.
- La cuantización int8 con cuantización dinámica de activaciones puede degradar la precisión frente al modelo base en float; no se publica una comparación directa de WER entre ambas versiones.
- La ventana fija de 8 s impone un límite al contexto acústico por segmento; aunque MediaPipe trocea el audio, la coherencia entre ventanas depende del estado interno (`stateful-after 4`) y no se han publicado métricas específicas de degradación en bordes de ventana.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero conviene verificar las condiciones de la licencia del modelo base de NVIDIA, que no se detalla en la información proporcionada.
- El formato `.litertlm` limita el despliegue a LiteRT-LM y MediaPipe; no es directamente compatible con ecosistemas como Hugging Face Transformers, vLLM o llama.cpp.
- Riesgo de alucinación en ASR: como todo modelo de transcripción, puede insertar palabras no presentes en el audio, especialmente en silencios o ruido; los errores de inserción están incluidos en las métricas de WER reportadas.
- El repositorio tiene muy pocas descargas (27) y ningún "like", lo que sugiere que la conversión no ha sido ampliamente validada por la comunidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/parakeet-tdt-0.6b-v3-8s-LiteRT
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Variante de 5 s en litert-community: https://huggingface.co/litert-community/parakeet-tdt-0.6b-v3
- Convertidor hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Audio fuente de las pruebas (LibriVox): https://librivox.org/alices-adventures-in-wonderland-by-lewis-carroll-3/
- Paquete MediaPipe `tasks-audio` para Android: `com.google.mediapipe:tasks-audio:1.4.0` (Maven)
- Paquete `mediapipe` para Python en Linux: versión 1.2.0 (PyPI)
