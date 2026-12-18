# alkove-ai/alkove-focus-1

## Resumen

alkove-focus-1 es un modelo de audio-a-audio desarrollado por alkove-ai especializado en aislamiento de voz, supresion de ruido y extraccion de hablante objetivo en tiempo real para voz de 16 kHz. El modelo resuelve el problema de mantener una unica voz en grabaciones donde otras personas hablan simultaneamente, a la misma distancia o mas alto, ademas de eliminar ruido y musica del fondo.

Su principal innovacion es el tamano extremadamente reducido (2,3 MB con pesos int8 y 4-bit) combinado con una latencia de 16 ms por frame de 256 muestras, lo que permite ejecutarlo en el navegador (WebAssembly) o en telefono sin enviar audio a ningun servidor. Acepta una huella de voz (voiceprint) de 192 dimensiones generada por alkove-timbre-1, o bien una muestra de unos segundos de la voz objetivo, para distinguir al hablante a preservar del resto. Forma parte del SDK Alkove, que incluye wake word, voiceprint, deteccion de actividad vocal y deteccion de fin de turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de aislamiento de voz con planes main/sample/split sobre los mismos pesos; el NOTICE menciona GTCRN) |
| Parametros totales | no disponible (pesos de 2,3 MB en int8 y 4-bit) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (procesamiento por frames de 256 muestras, 16 ms a 16 kHz) |
| Tipos de cuantizacion | int8 y 4-bit |
| Idiomas soportados | no disponible como lista cerrada (evaluado en 11 idiomas de Common Voice) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.alk` (formato propietario del motor Alkove) + manifiesto `.json` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna completa ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO no aplica al ser un modelo de audio). El modelo expone tres planes sobre los mismos pesos: `main`, que recibe audio float32 `[1, 256]` (16 kHz mono) y una huella `print` float32 `[1, 192]` (o ceros para eliminar solo ruido y musica manteniendo todas las voces); `sample`, que procesa un frame de la muestra del usuario y devuelve `key` y `value` float32 `[4, 33, 16]`; y `split`, que usa `keys` `[4, 33, 16, 47]` y `values` `[4, 33, 47, 16]` extraidos de la muestra para aislar la voz del usuario. Cada llamada procesa 256 muestras (16 ms) y el motor mantiene el estado entre llamadas, con una latencia de salida de 256 muestras.

El NOTICE incluye la licencia MIT de GTCRN, lo que sugiere que el modelo parte o reutiliza componentes de esa arquitectura de mejora de voz. El modelo sustituye a alkove-focus-1-preview a partir de Alkove 0.5. Los datos de entrenamiento no estan disponibles en la informacion proporcionada.

## Capacidades

- Aislamiento de voz objetivo a partir de una huella de voz de 192 dimensiones (embedding de alkove-timbre-1).
- Extraccion de hablante objetivo a partir de una muestra de unos 3 segundos de voz, mediante los planes `sample` y `split`.
- Supresion de ruido y musica cuando se pasa una huella nula (ceros), manteniendo todas las voces.
- Procesamiento en tiempo real con frames de 256 muestras (16 ms) y latencia de 256 muestras.
- Ejecucion en navegador (WebAssembly) y en telefono, sin envio de audio a servidor.
- Procesamiento de voz de 16 kHz mono en float32.
- No es un modelo de generacion de texto ni de vision; no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- **Transcripcion de reuniones con multiples hablantes**: integrado antes de un ASR como Whisper large-v3 turbo, reduce las palabras de otras voces de 17 por minuto en un microfono de auricular sin procesar a 2,26 por minuto, mejorando la precision del transcript.
- **Asistentes de voz en el navegador**: el modelo cabe en 2,3 MB y corre en WebAssembly, por lo que puede aislar la voz del usuario en una llamada web sin enviar audio a servidores, cumpliendo requisitos de privacidad.
- **Llamadas en entornos ruidosos**: con la huella del usuario aprendida por el SDK en sus primeros segundos de habla, el modelo elimina television, musica y companeros de mesa que hablan al mismo nivel o mas alto.
- **Grabacion de voz para notas o podcasting en movil**: la latencia de 16 ms y el tamano reducido permiten procesar en tiempo real en telefono, aislando al locutor de ruido ambiental y musica de fondo.
- **Preprocesado para sistemas de reconocimiento de hablante**: al aislar la voz objetivo antes de un sistema de verificacion o diarizacion, se reduce la confusion entre hablantes que comparten registro vocal.
- **Aplicaciones de accesibilidad auditiva**: el modelo puede aislar la voz de un interlocutor concreto en un entorno con varias personas hablando, mejorando la relacion senal-ruido percibida antes de amplificar el audio.
- **Pipelines de wake word y comandos de voz**: al combinarse con el resto del SDK Alkove (wake word, VAD, end of turn), permite construir un asistente de voz completamente en dispositivo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Aislamiento de voz | Common Voice, otra voz en la sala, 11 idiomas | SI-SDR de la voz objetivo (dB) | 10,64 |
| Aislamiento de voz | Common Voice, otra voz en la sala, 11 idiomas | Nivel de la otra voz hablando sola (dB) | -33,45 |
| Aislamiento de voz | AMI meetings, microfono de auricular, 134 ventanas (protocolo VoxLock) | WER con Whisper large-v3 turbo | 16,38 |
| Aislamiento de voz | AMI meetings, microfono de auricular, 134 ventanas (protocolo VoxLock) | Palabras de otras voces por minuto | 2,26 |
| Mejora de voz | VoiceBank+DEMAND, 824 clips | STOI | 0,893 |
| Mejora de voz | VoiceBank+DEMAND, 824 clips | SI-SDR (dB) | 13,45 |
| Mejora de voz | VoiceBank+DEMAND, 824 clips | DNSMOS P.835 overall | 3,07 |
| Mejora de voz | VoiceBank+DEMAND, 824 clips | DNSMOS P.808 | 3,43 |
| Mejora de voz | DNS Challenge 3 blind test set, 600 clips | DNSMOS P.808 | 3,34 |
| Mejora de voz | DNS Challenge 3 blind test set, 600 clips | DNSMOS P.835 overall | 2,71 |

El autor publica ademas una comparativa de calidad frente a tamano en 7 idiomas de Common Voice: alkove-focus-1 alcanza -33,8 dB de nivel de otra voz con 2,3 MB, frente a VoxLock (-28,6 dB, 51 MB), Hush (-11,4 dB, 9,2 MB), DeepFilterNet 3 (-1,0 dB, 8,7 MB) y GTCRN (-0,6 dB, 0,26 MB).

## Requisitos de hardware

- **VRAM**: no requiere GPU. Los pesos ocupan 2,3 MB en int8 y 4-bit, por lo que la inferencia puede ejecutarse en CPU.
- **GPU recomendadas**: no aplica; el modelo esta disenado para CPU, navegador (WebAssembly) y telefono.
- **Consumer GPU**: no es necesario; cabe en cualquier dispositivo con CPU moderna.
- **Opciones de despliegue**: motor Alkove (libreria `alkove`, con implementacion en Rust en `crates/core/src/focus.rs`), WebAssembly en navegador, SDK en telefono. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- **Latencia y throughput**: 16 ms de delay por frame de 256 muestras a 16 kHz, con salida retardada 256 muestras. El throughput no esta disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Nivel de otra voz (dB, Common Voice 7 idiomas) | Licencia | Disponibilidad |
|---|---|---|---|---|
| alkove-focus-1 | 2,3 MB | -33,8 | Apache-2.0 | Hugging Face |
| VoxLock | 51 MB | -28,6 | no disponible | no disponible |
| Hush | 9,2 MB | -11,4 | no disponible | no disponible |
| DeepFilterNet 3 | 8,7 MB | -1,0 | no disponible | no disponible |
| GTCRN | 0,26 MB | -0,6 | MIT (segun NOTICE) | no disponible |

Los datos de la comparativa proceden de la grafica publicada por el autor del modelo. No se dispone de informacion sobre contexto, parametros o rendimiento adicional de los modelos comparados.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como `verified: false`; no han sido verificados de forma independiente.
- El formato de pesos `.alk` es propietario del motor Alkove; no es directamente compatible con frameworks estandar como PyTorch, ONNX o GGUF.
- El modelo esta pensado para voz de 16 kHz mono; no se especifica comportamiento con otras frecuencias de muestreo.
- La extraccion de hablante objetivo depende de una huella de voz (alkove-timbre-1) o de una muestra de unos 3 segundos; la calidad puede degradarse si la huella o la muestra son pobres.
- La lista completa de idiomas soportados no esta disponible; la evaluacion cubre 11 idiomas de Common Voice.
- La licencia Apache-2.0 permite uso comercial, pero el NOTICE incluye la licencia MIT de GTCRN, cuyos terminos deben respetarse.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (no aplica a un modelo de audio-a-audio) ni limitaciones de contexto.
- La latencia de 256 muestras (16 ms) implica un retardo fijo en la salida que debe tenerse en cuenta en aplicaciones de tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alkove-ai/alkove-focus-1
- Modelo de huella de voz: https://huggingface.co/alkove-ai/alkove-timbre-1
- Version anterior: https://huggingface.co/alkove-ai/alkove-focus-1-preview
- Demo en navegador: https://huggingface.co/spaces/alkove-ai/voice-isolation-wake-word
- Sitio del proyecto: https://alkove.ai
- Repositorio del motor: https://github.com/alkove-ai/alkove
- Implementacion de referencia: https://github.com/alkove-ai/alkove/blob/main/crates/core/src/focus.rs
