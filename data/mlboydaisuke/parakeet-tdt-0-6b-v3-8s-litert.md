# mlboydaisuke/parakeet-tdt-0.6b-v3-8s-LiteRT

## Resumen

`parakeet-tdt-0.6b-v3-8s-LiteRT` es una conversión a formato LiteRT-LM del modelo de reconocimiento automático de voz NVIDIA Parakeet-TDT-0.6B-v3, publicada por el usuario mlboydaisuke. Empaqueta los pesos cuantizados a int8 en un único archivo `.litertlm` de 615.493.136 bytes (unos 0,6 GB) pensado para ejecutarse con el `AudioTranscriber` de MediaPipe en dispositivos Android y en Linux x86-64, siempre sobre CPU.

La aportación diferencial frente a la conversión de la organización litert-community es la ventana de entrada de 8 segundos (en lugar de 5) y el modo con estado tras los primeros 4 fragmentos, lo que permite procesar grabaciones largas cortadas automáticamente por MediaPipe en una sola llamada de transcripción. El modelo base es un híbrido Conformer-TDT entrenado por NVIDIA para transcripción de voz en inglés.

Su relevancia práctica está en que permite ASR de alta calidad offline en móviles de gama alta sin GPU dedicada, con un consumo de memoria medido de en torno a 1,3 GiB PSS tras la carga y 1,5 GiB de pico residente en un Galaxy S26.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con decodificador TDT (Token-and-Duration Transducer), modelo base NVIDIA Parakeet-TDT-0.6B-v3 |
| Parametros totales | 0,6 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; ventana de audio de entrada de 8 segundos (800 tramas, una cada 10 ms) |
| Tipos de cuantizacion | Pesos en int8 (cuantizacion de rango dinamico: activaciones en float32 cuantizadas al vuelo en las capas con pesos int8) |
| Idiomas soportados | Ingles (el modelo base es multilingue, pero solo se ha medido ingles con este archivo) |
| Licencia | cc-by-4.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`, 615.493.136 bytes, sha256 `be062b8cfac20d6e13adde1cfa42f35e1144bcd1d4a333a8288428d2aad119ca`) |
| Libreria | litert-lm |
| Pipeline | automatic-speech-recognition |
| Entrada de audio | Solo 16 kHz mono PCM probado |
| Delegado de ejecucion | CPU |
| Revision base | nvidia/parakeet-tdt-0.6b-v3 en revision `541d1f99c6b0c3cd0b11a95167540bb8edefd82b` |

## Arquitectura y entrenamiento

El archivo deriva de NVIDIA Parakeet-TDT-0.6B-v3, un modelo de 0,6 mil millones de parametros con arquitectura Conformer y decodificador TDT (Token-and-Duration Transducer), que predice de forma conjunta tokens y duraciones para acelerar la decodificacion y aliviar la tendencia a repetir tokens en ASR. La ventana de entrada empaquetada en el archivo LiteRT-LM es de 8 segundos, configurada en los metadatos con `input_milliseconds` 8000 y `n_frames` 800.

La conversion no incluye entrenamiento adicional: se parte de los pesos del modelo base en la revision indicada y se aplica el conversor hf-to-litertlm en el commit `68dc420b69551edbab0e6bb45a8dc41273461be3` con el parche `converter.patch` incluido en el repositorio, ejecutando `export_parakeet_tdt.py` con `--input-sec 8 --stateful-after 4 --recipe int8 --threads 2` y empaquetando despues con `pack_speech2text.py`. La receta int8 almacena los pesos en int8 y mantiene las activaciones en float32, cuantizandolas dinamicamente dentro de las capas. No se dispone de informacion sobre dataset de entrenamiento, numero de tokens, composicion ni fases de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Transcripcion automatica de voz (ASR) en ingles para audio de 16 kHz mono.
- Procesamiento de grabaciones largas mediante corte automatico de MediaPipe en ventanas de 8 segundos, con una unica llamada `transcribe(samples, true)`.
- Modo con estado a partir del cuarto fragmento de audio.
- Ejecucion local en CPU en Android (MediaPipe `tasks-audio` 1.4.0) y en Linux x86-64 (MediaPipe 1.2.0 para Python).
- No soporta tool calling, agentes, modos de razonamiento explícitos ni capacidades de vision o audio-distinto-de-asr segun la informacion disponible.
- No se documenta soporte multilingue verificado: solo se ha medido ingles.

## Casos de uso

- Dictado y notas de voz offline en aplicaciones Android: el archivo `.litertlm` se carga en la app y el `AudioTranscriber` procesa PCM de 16 kHz directamente en CPU, sin enviar audio a la nube, lo que resulta adecuado para privacidad y uso sin conectividad.
- Transcripcion de reuniones o apuntes largos en el movil: MediaPipe trocea la grabacion en ventanas de 8 segundos y reutiliza un mismo `AudioTranscriber`, permitiendo transcribir audios largos en una sola llamada con un consumo medido de unos 1,3 GiB tras la carga.
- Subtitulado y accesibilidad en aplicaciones moviles: con 78,2 segundos para 346 clips de audio de 1,393 segundos en un Galaxy S26, el rendimiento es suficiente para generar subtitulos casi en tiempo real en hardware de consumo.
- Procesado por lotes en servidores Linux modestos: con MediaPipe 1.2.0 y CPU x86-64, el modelo logra 3,48 % de tasa de error de palabra sobre los 73 clips de LibriSpeech clean de desarrollo, util para pipelines de transcripcion donde no hay GPU disponible.
- Prototipado rapido de ASR embebido: el archivo LiteRT-LM unico y la API de `AudioTranscriber` simplifican la integracion en dispositivos con Android 12 o superior sin dependencias nativas complejas.
- Evaluacion y verificación reproducibilidad de conversiones: el repositorio documenta la cadena exacta de comandos y parches para reproducir la conversion, lo que sirve como plantilla para exportar otros modelos de ASR a LiteRT-LM.

## Benchmarks y rendimiento

| Prueba | Galaxy S26 | Pixel 8a |
|---|---|---|
| Primeros 90 s, errores de palabra | 20 / 240 = 8,3 % | 20 / 240 = 8,3 % |
| Otros 90 s, errores de palabra | 12 / 274 = 4,4 % | 12 / 274 = 4,4 % |
| Tiempo de transcripcion, primeros / otros 90 s | 10,2 s / 11,1 s | No disponible |
| 346 clips cortos (1.393 s de audio), tiempo total | 78,2 s | No disponible |
| Tiempo de carga | 1.046 ms | No disponible |
| PSS tras la carga | 1.291 MiB | No disponible |
| Memoria residente maxima | 1.508 MiB | No disponible |

Resultados en Linux x86-64 CPU con MediaPipe 1.2.0 sobre los 73 clips de `hf-internal-testing/librispeech_asr_dummy`:

| Metrica | Valor |
|---|---|
| Errores de palabra | 40 / 1.150 = 3,48 % |
| Tasa de error de palabra | 3,48 % |

No se publican resultados de benchmarks comparativos tipo MMLU, HumanEval o GSM8K porque el modelo es de ASR, no de lenguaje generativo general. No hay datos de WER por idioma distinto del ingles ni datos de throughput medidos de forma sistematica mas alla de los tiempos indicados.

## Requisitos de hardware

- VRAM: no requerida; el archivo esta disenado para ejecutarse en CPU. Tamano del archivo: 0,6 GB.
- Memoria RAM en Android: aproximadamente 1,3 GiB PSS tras la carga y 1,5 GiB de pico residente, medido en un Galaxy S26.
- Dispositivos probados: Samsung Galaxy S26 (Snapdragon) y Google Pixel 8a, ambos en CPU.
- Cabe en GPU de consumo, pero el archivo solo se ha probado en CPU; no hay resultados publicados para GPU.
- Opciones de despliegue: Android con `com.google.mediapipe:tasks-audio:1.4.0` y Linux x86-64 con `mediapipe` 1.2.0 para Python. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato LiteRT-LM no es el estandar de esos motores.
- Latencia: 10,2 s y 11,1 s para transcribir dos fragmentos de 90 segundos en un Galaxy S26; 78,2 s para 346 clips cortos en el mismo dispositivo.
- Carga del modelo: 1.046 ms en Galaxy S26.
- Solo se ha probado entrada de audio de 16 kHz mono PCM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mlboydaisuke/parakeet-tdt-0.6b-v3-8s-LiteRT (este) | 0,6 B | Ventana de 8 s | 3,48 % WER en LibriSpeech dummy; 8,3 % y 4,4 % en dos lecturas de 90 s en movil | cc-by-4.0 | Hugging Face, LiteRT-LM |
| litert-community/parakeet-tdt-0.6b-v3 | 0,6 B | Ventana de 5 s | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face, LiteRT-LM |
| nvidia/parakeet-tdt-0.6b-v3 (base) | 0,6 B | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |

La comparativa se limita a estas tres variantes porque la informacion proporcionada no incluye datos de otros modelos de ASR comparables.

## Limitaciones y advertencias

- Solo se ha medido ingles con este archivo, aunque el modelo base sea multilingue.
- Solo se ha probado una unica grabacion y un unico hablante en los resultados moviles, lo que limita la generalizacion de las tasas de error publicadas.
- Solo se ha probado audio de 16 kHz mono PCM; otras frecuencias o formatos estereo no estan verificados.
- El archivo esta pensado para CPU; no hay resultados de latencia o precision en GPU.
- Los resultados de transcripcion dependen de la segmentacion de MediaPipe y de la alineacion contra la referencia; los errores de palabra en las pruebas de 90 s pueden incluir palabras parte de la introduccion hablada de la grabacion.
- Al ser una conversion cuantizada a int8, es previsible una ligera degradacion de precision frente al modelo base original, aunque no se han publicado metricas comparativas directas.
- La tasa de error de 8,3 % en los primeros 90 s es relativamente alta en comparacion con la de 4,4 % en otro fragmento, lo que sugiere sensibilidad al contenido, la locucion o la calidad de la grabacion.
- No hay niveles de sesgo documentados, pero al ser un modelo ASR entrenado sobre corpus de habla inglesa puede presentar menor precision en acentos, dialectos del ingles o audio ruidoso.
- Vigilar el riesgo de transcripciones alucinadas o repetidas en silencios o ruido extremo; el decodificador TDT mitiga este problema pero no lo elimina.
- La revision de la licencia cc-by-4.0 permite uso comercial siempre que se acredite al autor original; verificar tambien las condiciones de la licencia del modelo base de NVIDIA antes de un despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/parakeet-tdt-0.6b-v3-8s-LiteRT
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Variante de litert-community: https://huggingface.co/litert-community/parakeet-tdt-0.6b-v3
- Conversor usado: https://github.com/john-rocky/hf-to-litertlm
- Audio fuente de las pruebas: https://librivox.org/alices-adventures-in-wonderland-by-lewis-carroll-3/
- Dataset de evaluacion: https://huggingface.co/datasets/hf-internal-testing/librispeech_asr_dummy
- Paquete de Android: `com.google.mediapipe:tasks-audio:1.4.0`
- Paquete de Python: `mediapipe` 1.2.0
