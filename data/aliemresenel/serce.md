# aliemresenel/serce

## Resumen

Serçe es una suite de modelos de voz bilingüe turco-inglés desarrollada por Aliemre Senel, diseñada para ejecutarse en CPU con un motor de inferencia propio escrito en C11. Incluye un modelo de texto a voz (TTS) de 2,9 millones de parámetros totales con clonación de voz zero-shot a 24 kHz, un modelo de reconocimiento automático del habla (ASR) destilado con decodificación CTC y transducer, y un paquete de inscripción de voz para clonado personalizado. El repositorio se publica en Hugging Face bajo licencia CC BY 4.0.

El problema que resuelve es la síntesis y transcripción de voz bilingüe con cambio de idioma dentro de una misma frase (code-switching) en dispositivos de recursos limitados, como Raspberry Pi u ordenadores sin GPU. La propuesta es relevante porque combina pesos muy compactos (12,7 MB para TTS y 20,7 MB para ASR) con un motor nativo en C, lo que permite ejecución local sin dependencias de Python ni aceleradores dedicados.

La arquitectura del TTS combina generadores de flow matching para ritmo, tono y mel-espectrogramas con un vocodificador neuronal directo mel-a-audio denominado Wavehax, además de un router de idioma por carácter. El ASR emplea un encoder Conformer con decodificación CTC y transducer sobre un vocabulario BPE de 512 tokens a 16 kHz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS con generadores de flow matching y vocodificador Wavehax; ASR con encoder Conformer/looped-transformer y decodificación CTC + transducer |
| Parámetros totales | 2.899.702 en TTS (2.235.242 de síntesis + 664.460 del speaker encoder) y 389.025 en el vocodificador Wavehax; ASR con 181 tensores FP32 (tamaño total no disponible) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible; los pesos se distribuyen en FP32 |
| Idiomas soportados | Turco (tr) e inglés (en), con cambio de idioma intraoración |
| Licencia | CC BY 4.0 (el diccionario léxico derivado de CMUdict usa BSD-2-Clause) |
| Formato de pesos | `.weights` propietario (`SERCEW01`), `.bin` para voces, `.pt` para el paquete de clonado y `.tsv` para el léxico |

## Arquitectura y entrenamiento

El TTS de Serçe se entrenó en turco e inglés usando habla turca restaurada con Sidon (`sarulab-speech/sidon-v0.1`), objetivos de hablante de WeSpeaker, extracción de F0 por autocorrelación en dos pasadas y etiquetas de prominencia de palabras de LibriTTS. Los generadores de flow matching predicen el ritmo por carácter, el tono y los mel-espectrogramas logarítmicos de 80 bins condicionados a tokens de referencia del hablante; el vocodificador Wavehax convierte los mel directamente a audio a 24 kHz. El router de idioma está embebido en `serce.weights` (grupo `lang.*`) y predice el idioma por carácter, además de restaurar diacríticos turcos ausentes en contexto oracional (por ejemplo, `cok` → `çok`).

El ASR emplea un encoder Conformer/looped-transformer con decodificación CTC y transducer sobre vocabulario BPE de 512 tokens, destilado de Whisper sobre habla bilingüe. El paquete de clonado de voz (`voice_clone.pt`) combina `SpeakerEncoder`, `VoiceAdapter` y `ReferenceEncoder` y transforma unos segundos de audio en un archivo de voz `.bin` de 124 KB para el motor C. Los datos de entrenamiento provienen de fuentes como `KaanAydinli/tsc-tr-filtered-94h-clean` (MIT), `ysdede/commonvoice_17_tr_fixed` (CC0-1.0), `atasoglu/turkish-emotional-speech-100h` (Apache-2.0), LibriTTS (CC BY 4.0), People's Speech (CC BY) y AMI/MediaSpeech, entre otros. No se indica el número total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Síntesis de texto a voz a 24 kHz en turco, inglés y cambio de idioma a mitad de frase.
- Clonación de voz zero-shot a partir de 5-10 segundos de audio claro, generando archivos de voz de 124 KB.
- Cuatro voces integradas (tres femeninas y una masculina) listas para usar.
- Restauración automática de diacríticos turcos ausentes en el texto de entrada.
- Router de idioma por carácter embebido en los pesos del TTS.
- Reconocimiento automático del habla bilingüe turco-inglés a 16 kHz con vocabulario BPE de 512 tokens.
- Inferencia en CPU con un motor C11 nativo, orientado a dispositivos de recursos limitados como Raspberry Pi.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Asistentes de voz locales en Raspberry Pi: el TTS (12,7 MB) y el ASR (20,7 MB) caben en memoria y se ejecutan en CPU, lo que permite construir un asistente bilingüe sin GPU ni servicios en la nube.
- Lectura de textos mixtos turco-inglés: el router de idioma y el cambio intraoración permiten narrar documentos que mezclan ambos idiomas sin fragmentar la locución.
- Atención al cliente en turco con términos técnicos ingleses: la clonación zero-shot facilita generar una voz de marca a partir de unos segundos de grabación y mantener pronunciación consistente en frases con préstamos del inglés.
- Accesibilidad y lectores de pantalla en dispositivos embebidos: la inferencia a 4,1x-4,9x tiempo real en un núcleo de Ryzen 5 5600H permite leer en tiempo real sin aceleración por GPU.
- Transcripción de reuniones bilingües: el ASR Conformer/transducer transcribe audio de 16 kHz en turco e inglés, útil para actas o subtítulos en entornos con cambio de idioma.
- Generación de audiolibros y avisos con voces personalizadas: el paquete `voice_clone.pt` y los archivos `.bin` de 124 KB permiten distribuir voces ligeras y reproducirlas en el motor C sin infraestructura adicional.
- Evaluación de inteligibilidad de código cambiante: el ASR puede usarse como métrica automática de WER/CER sobre salidas TTS (el autor lo emplea así en el conjunto RUEG).

## Benchmarks y rendimiento

### TTS bilingüe (configuración por defecto v2: 8 pasos Euler, guidance 1,6, temperatura de sonido 0,25, ritmo 0,6, tono 0,75)

| Benchmark | Copy UTMOS (EN / TR) | TTS UTMOS (EN / TR) | Similitud de hablante (ECAPA) | WER / CER ASR |
|---|---:|---:|---:|---:|
| `speakers-test` (25 hablantes) | 3,723 (3,994 / 3,428) | 3,892 (4,281 / 3,471) | 0,744 | — |
| Antalia (12 clips limpios TR) | 2,420 | 3,122 | 0,609 | — |
| RUEG (22 clips reales con code-switching) | — | 3,318 | 0,255 | 42,78% / 13,18% |

La inteligibilidad de RUEG se midió con `serce-asr.weights`.

### ASR bilingüe (`serce-asr.weights`, splits de test de FLEURS con decodificación beam en el motor C)

| Split | WER |
|---|---:|
| FLEURS turco (`tr_tr`) | 23,81% |
| FLEURS inglés (`en_us`) | 37,79% |

### Velocidad en CPU (un solo núcleo, `taskset -c 0`, Ryzen 5 5600H)

- TTS bilingüe: 4,1x-4,9x tiempo real (4,8x en un párrafo de 4 frases de 27,24 s).
- Raspberry Pi: el factor de tiempo real no se ha medido todavía.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; los pesos del TTS ocupan 12,7 MB y los del ASR 20,7 MB, más el léxico de 1,96 MB.
- GPU recomendadas: no se especifican; el proyecto está orientado a CPU.
- Cabida en GPU de consumo: irrelevante por el tamaño reducido de los pesos, pero no se documenta soporte de ejecución en GPU.
- Opciones de despliegue: motor C11 propio (`AliEmreSenel/serce`) compilado con CMake; descarga automática desde `manifest.json` en Hugging Face; también se puede descargar manualmente con `hf download aliemresenel/serce --local-dir ~/.cache/serce/models`.
- Latencia y throughput: 4,1x-4,9x tiempo real en un núcleo de Ryzen 5 5600H; en Raspberry Pi no hay mediciones publicadas.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa del propio ecosistema, el autor compara la salida del TTS con el modo "copy" (reproducción de referencia) en los benchmarks UTMOS y de similitud de hablante, pero no frente a otros modelos.

## Limitaciones y advertencias

- El WER del ASR es alto (23,81% en turco y 37,79% en inglés en FLEURS), lo que limita su uso en transcripción de producción sin revisión.
- La similitud de hablante en clips reales con code-switching (RUEG) es baja (0,255) y el WER/CER de la salida TTS en ese conjunto es elevado (42,78% / 13,18%).
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; la madurez y el soporte del proyecto son limitados.
- El formato de pesos es propietario (`SERCEW01`), por lo que no es compatible con ecosistemas estándar como GGUF, safetensors o llama.cpp.
- No hay soporte documentado de tool calling, agentes ni contexto largo; el modelo no está pensado para tareas de razonamiento textual.
- La licencia CC BY 4.0 exige atribución; el léxico derivado de CMUdict mantiene su licencia BSD-2-Clause.
- El rendimiento en Raspberry Pi no está medido, por lo que las expectativas de tiempo real en ese hardware son inciertas.
- No se documentan sesgos específicos del modelo más allá de los propios de los conjuntos de entrenamiento (CV, LibriTTS, People's Speech, etc.).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aliemresenel/serce
- Motor C y documentación: https://github.com/AliEmreSenel/serce
- Instrucciones para Raspberry Pi: https://github.com/AliEmreSenel/serce#raspberry-pi
- Dataset de restauración Sidon: `sarulab-speech/sidon-v0.1`
- Anotaciones de prominencia de LibriTTS: Zenodo `10402793`
- Modelo maestro de hablante: `Wespeaker/wespeaker-voxceleb-resnet34-LM`
