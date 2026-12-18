# mikwiseman/openramble-voice-v5-gguf

## Resumen

OpenRamble Voice v5 (variante GGUF `v5.1`, candidato `soup-v5-v51final-5050`) es un modelo de reconocimiento automático de voz (ASR) offline para 25 idiomas, desarrollado por mikwiseman y afinado a partir de `moondream/parakeet-ultra` y `nvidia/parakeet-tdt-0.6b-v3`. Su aportación principal es la condicionalidad por hablante dentro del codificador (`TS-FastConformer`): el motor `ore` de OpenRamble puede seguir la voz inscrita por el usuario en entornos con ruido, solapamiento de voces y hablantes de fondo, sin conexión y en ordenador o móvil.

El modelo se distribuye únicamente en pesos GGUF, con dos cuantizaciones (`Q8_0` y `Q4_plus_heads`) y checksums SHA-256 publicados. El repositorio ocupa 1,4 GB y los metadatos del Hub indican 833.746.951 parámetros de pesos completos. La arquitectura base es un codificador FastConformer con decodificación TDT (Token-and-Duration Transducer) heredada de Parakeet, ampliada con tensores de condicionamiento de hablante.

Es relevante ahora porque propone una alternativa abierta y local a funciones propietarias de aislamiento de voz (el autor cita Voice Isolation de Windows 11 Voice Access como precedente), y publica una evaluación sellada sobre 21.391 clips con intervalos de confianza bootstrap pareados frente a Cohere-2, TheStage, Whisper-v3-turbo, GigaAM-v4 y versiones anteriores del propio modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer) y condicionamiento de hablante en el codificador (`TS-FastConformer`) |
| Parametros totales | 833.746.951 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `Q8_0` (894 MB) y `Q4_plus_heads` (489 MB) |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Parakeet Ultra (`moondream/parakeet-ultra`) y de Parakeet TDT 0.6B v3 (`nvidia/parakeet-tdt-0.6b-v3`). Sobre esa base, OpenRamble Voice v5 incorpora condicionamiento de hablante objetivo dentro del codificador, de modo que la transcripción puede sesgarse hacia el perfil de voz del usuario inscrito localmente. Los ficheros GGUF incluyen tensores de condicionamiento que consume el motor `ore`; para herramientas externas como `transcribe.cpp` que no entienden esos tensores, el autor remite a `openramble-voice-v4-gguf`.

El autor indica que el repositorio solo distribuye pesos y que no se incluye ni redistribuye audio de entrenamiento (menciona explícitamente el audio de Golos). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. La evaluación se realizó en una pasada sellada sobre 16 kHz WAV con `jiwer==4.0.0` y 2.000 remuestreos bootstrap pareados agrupados por hablante o grabación, sin clips de evaluación presentes en entrenamiento ni en la selección de checkpoints.

## Capacidades

- Reconocimiento automático de voz offline en 25 idiomas europeos, con etiquetas de idioma que cubren desde búlgaro y croata hasta ucraniano y sueco.
- Condicionamiento por hablante objetivo (`Profile ON`) mediante perfil de voz local (`--owner-wav` más pesos de WeSpeaker `weight.bin`).
- Funcionamiento en modo sin perfil (`Profile OFF`), equivalente a un ASR Parakeet estándar con los tensores extra presentes en el fichero.
- Robustez declarada en solapamiento de voces, pausas largas y hablantes de fondo, medida en los conjuntos `CR-TalkOver`, `CR-Ramble-Pause`, `CR-Bystander`, `CR-Pause` y `RR-LibriCSS-Overlap`.
- Ejecución en macOS, Windows, Linux, iOS y Android según la cuantización elegida.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Dictado personal en entornos ruidosos: con `Profile ON` y un perfil de voz inscrito, el modelo reduce drásticamente el error en conversaciones cruzadas (WER del 79,60 % al 13,42 % en `CR-TalkOver-EN`), lo que lo hace apto para dictar en oficinas abiertas o cafeterías.
- Transcripción de reuniones con varias personas: en modo `Profile OFF` puede transcribir audio general; en modo `Profile ON` aísla la voz del propietario del dispositivo, útil para capturar solo las intervenciones propias.
- Asistentes de voz en movilidad: la cuantización `Q4_plus_heads` (489 MB) está pensada para iOS y Android en dispositivos con poca RAM, con un RTF estable de 0,0570 en CPU de 4 hilos.
- Subtitulado y actas offline en equipos de sobremesa: `Q8_0` (894 MB, RTF 0,0756 en CPU de 4 hilos) permite procesar audio localmente sin enviar datos a la nube, relevante por privacidad y cumplimiento.
- Procesado por lotes de grabaciones multilingües: los 25 idiomas cubiertos permiten un único pipeline para archivos en inglés, alemán, francés, español, polaco, ucraniano, etc., sin cambiar de modelo.
- Integración en aplicaciones de accesibilidad: el condicionamiento por hablante ayuda a usuarios con voz atípica o en entornos con ruido de fondo, y el motor `ore-cli` en C11 con Metal no requiere dependencias de terceros en tiempo de ejecución.
- Evaluación comparativa de ASR: los conjuntos sintéticos y el protocolo de evaluación publicados sirven como referencia reproducible para comparar modelos abiertos en condiciones de solapamiento.

## Benchmarks y rendimiento

Resultados de la evaluación sellada `v5.1` (21.391 clips). En todas las filas, salvo `CR-Short-Quiet`, un número menor es mejor. Los rivales externos se ejecutan con `Profile OFF`. `Q4+H` significa `Q4_plus_heads`.

| Suite (clips, metrica) | v5.1 Q8 Profile OFF | v5.1 Q8 Profile ON | v5.1 Q4+H Profile OFF | v5.1 Q4+H Profile ON | Cohere-2 | TheStage | Whisper-v3-turbo | GigaAM-v4 | v4 Q8 | v3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `CR-TalkOver-EN` (500, WER %) | 79,60 | 13,42 | 80,75 | 14,07 | 71,76 | 54,08 | 53,69 | N/A | 82,37 | 83,66 |
| `CR-TalkOver-RU` (500, WER %) | 89,94 | 29,82 | 89,66 | 31,14 | 117,15 | 71,75 | 72,98 | 73,32 | 83,52 | 86,15 |
| `CR-Ramble-Pause-EN` (500, WER %) | 36,32 | 5,91 | N/A | N/A | 17,84 | 24,16 | 17,71 | N/A | 25,42 | 22,79 |
| `CR-Ramble-Pause-RU` (500, WER %) | 48,13 | 20,12 | N/A | N/A | 114,33 | 30,67 | 37,54 | 21,52 | 39,09 | 37,35 |
| `CR-Bystander-EN` (500, wpm) | 154,39 | 22,58 | 154,27 | 27,48 | 154,11 | 153,95 | 154,41 | N/A | 153,62 | 152,91 |
| `CR-Bystander-RU` (500, wpm) | 86,71 | 12,16 | 87,82 | 12,31 | 97,25 | 87,09 | 97,63 | 85,61 | 85,02 | 84,94 |
| `CR-Pause-EN` (500, wpm) | 40,67 | 3,37 | 36,32 | 4,04 | 164,11 | 179,63 | 186,16 | N/A | 4,45 | 3,00 |

El autor marca en negrita solo las celdas donde `v5.1 Q8_0` con `Profile ON` supera a todos los modelos abiertos comparados fuera del intervalo de confianza del 95 % pareado. En `CR-TalkOver-EN` la ventaja citada es de -40,28 pp frente a Whisper-v3-turbo; en `CR-TalkOver-RU`, -40,92 pp frente a Parakeet-v3 y -43,50 pp frente a GigaAM-v4; en `CR-Ramble-Pause-EN`, -11,80 pp frente a Whisper-v3-turbo; en `CR-Bystander-EN`, -130,32 wpm frente a v3; y en `CR-Bystander-RU`, -72,78 wpm frente a v3 y -73,45 wpm frente a GigaAM-v4. En `CR-Ramble-Pause-RU` el resultado queda a nivel de GigaAM-v4 (-1,40 pp, IC [-3,52, +0,58]). La tabla de benchmarks disponible está truncada a partir de `CR-Pause-EN`, por lo que no se dispone del resto de filas.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 894 MB para `Q8_0` y 489 MB para `Q4_plus_heads` en disco; el consumo en memoria se acerca al tamaño del fichero más el estado del perfil de voz (pesos de WeSpeaker `weight.bin`).
- GPU recomendadas: no se especifican modelos concretos; el motor `ore` usa Metal en macOS y CPU en el resto de plataformas.
- Cabe en GPU de consumo: no se documenta soporte CUDA; la ejecución de referencia es CPU (RTF estable de 0,0756 con `Q8_0` y 0,0570 con `Q4_plus_heads` en CPU de 4 hilos) y Metal en macOS.
- Opciones de despliegue: `ore-cli` del repositorio `mikwiseman/openramble` (C11 y Metal, sin dependencias de terceros en tiempo de ejecución). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el autor remite a `openramble-voice-v4-gguf` para herramientas externas como `transcribe.cpp`.
- Latencia y throughput: RTF de 0,0756 (`Q8_0`) y 0,0570 (`Q4_plus_heads`) en CPU de 4 hilos; no se publican cifras de latencia por clip ni throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en solapamiento (`CR-TalkOver-EN`, WER %) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenRamble Voice v5.1 Q8 (`Profile ON`) | 833,7 M | No disponible | 13,42 | CC-BY-4.0 | GGUF en Hugging Face |
| Whisper-v3-turbo | No disponible | No disponible | 53,69 | No disponible en la informacion | No disponible en la informacion |
| TheStage | No disponible | No disponible | 54,08 | No disponible en la informacion | No disponible en la informacion |
| Cohere-2 | No disponible | No disponible | 71,76 | No disponible en la informacion | No disponible en la informacion |
| GigaAM-v4 (solo ruso) | No disponible | No disponible | N/A (en ruso: 73,32 en `CR-TalkOver-RU`) | No disponible en la informacion | No disponible en la informacion |

La comparativa se limita a los datos publicados en la model card; no se dispone de parámetros, contexto ni licencias de los modelos rivales en la información proporcionada.

## Limitaciones y advertencias

- El modo `Profile ON` requiere un perfil de voz inscrito (`--owner-wav`) y los pesos de WeSpeaker (`weight.bin`); sin ellos solo está disponible `Profile OFF`, con errores mucho mayores en solapamiento (79,60 % frente a 13,42 % en `CR-TalkOver-EN`).
- En clips con cambio de hablante (`H-Switch`) el perfil de voz debe permanecer desactivado en producción, según advierte el autor.
- Los tensores de condicionamiento de hablante no son compatibles con herramientas GGUF estándar como `transcribe.cpp`; para esos casos hay que usar `openramble-voice-v4-gguf`.
- El repositorio solo contiene pesos: no se redistribuye audio de entrenamiento, lo que limita la reproducibilidad del entrenamiento.
- Licencia CC-BY-4.0: permite uso comercial con atribución; no se documentan restricciones adicionales.
- No se dispone de datos sobre sesgos por idioma, tasas de alucinación, ni comportamiento fuera de los 25 idiomas listados.
- El número de descargas y likes del repositorio es 0 en el momento de la consulta, lo que indica un modelo recién publicado y sin validación comunitaria amplia.
- La tabla de benchmarks disponible está parcialmente truncada, por lo que faltan resultados de varias suites anunciadas en el texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mikwiseman/openramble-voice-v5-gguf
- Modelo base Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra
- Modelo base Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Motor OpenRamble (`ore`): https://github.com/mikwiseman/openramble/tree/main/engine
- Repositorio OpenRamble: https://github.com/mikwiseman/openramble
- Espejo de pesos en GitHub Releases: https://github.com/mikwiseman/openramble/releases/tag/models-2e016d73
- Versión sin tensores de condicionamiento de hablante: https://huggingface.co/mikwiseman/openramble-voice-v4-gguf
