# mikwiseman/openramble-voice-v5-gguf

## Resumen

OpenRamble Voice v5 es una familia de modelos de reconocimiento automático del habla (ASR) offline que cubre 25 idiomas europeos y que incorpora condicionamiento de hablante objetivo dentro del propio codificador (`TS-FastConformer`). Lo desarrolla WaiWai, LLC mediante ajuste fino sobre Parakeet Ultra de Moondream, a su vez una versión post-entrenada de NVIDIA Parakeet TDT 0.6B v3. La versión publicada en este repositorio es la cuantización GGUF de las releases Voice v5.2 (encoder FastConformer de 42 capas) y Voice v5.1 (32 capas, mantenida por compatibilidad).

El problema que resuelve es el dictado en entornos con ruido de fondo y con varias personas hablando cerca: el codificador acepta opcionalmente un embedding de hablante de 256 floats y características de 80 ms calculadas localmente por WeSpeaker ResNet34-LM, de modo que la transcripción sigue la voz del usuario aunque haya conversaciones alrededor. Frente a enfoques que dependen de aislamiento de voz en el sistema operativo, esta condición se aplica dentro del modelo de reconocimiento.

Con 833.746.951 parámetros de pesos completos y un repositorio de 3,3 GB, es un modelo pequeño orientado a ejecución local en CPU, macOS, Windows, Linux, iOS y Android. Su relevancia actual está en que ofrece ASR multilingüe sin conexión con una licencia permisiva (CC BY 4.0) y con resultados publicados que superan a Whisper-v3-turbo, TheStage, Cohere-2 y GigaAM-v4 en conjuntos sellados de salas concurridas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con condicionamiento de hablante objetivo (`TS-FastConformer`); encoder de 42 capas en v5.2 y 32 capas en v5.1 |
| Parametros totales | 833.746.951 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `Q8_0` y `Q4_plus_top8` (top 8 capas y cabezas en `Q8_0`); en v5.1, `Q8_0` y `Q4_plus_heads` |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un reconocedor de voz basado en FastConformer, una variante de Conformer con atención eficiente, en la que el codificador procesa características de audio de 80 ms y, de forma opcional, un embedding de hablante de 256 floats. Ese embedding lo calcula localmente WeSpeaker ResNet34-LM (`weight.bin`, CC BY 4.0), lo que permite activar o desactivar el perfilado de hablante (`Profile ON` / `Profile OFF`) sin cambiar de modelo. La arquitectura incluye tensores específicos de condicionamiento de hablante, por lo que las herramientas que esperan pesos GGUF de Parakeet sin esos tensores deben seguir usando `mikwiseman/openramble-voice-v4-gguf`.

El ajuste fino lo realizó WaiWai, LLC sobre Moondream Parakeet Ultra, que a su vez parte de NVIDIA Parakeet TDT 0.6B v3. La release v5.2 corresponde al candidato `c7_soup_85_15_v51`, con encoder de 42 capas y soporte de inicialización a cero. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Sí se indica que los clips de los conjuntos de evaluación sellados no aparecieron ni en entrenamiento ni en la selección de checkpoints.

## Capacidades

- Reconocimiento automático del habla offline en 25 idiomas europeos, incluidos inglés, ruso, alemán, francés, español, italiano, portugués, polaco, neerlandés y los bálticos, entre otros.
- Condicionamiento de hablante objetivo (`TS-FastConformer`): el modelo puede seguir la voz del usuario cuando hay otras personas hablando cerca, mediante un embedding de 256 floats.
- Modo de perfilado activable (`Profile ON`) y desactivable (`Profile OFF`), con comportamiento distinto en solapamiento de voces y ruido.
- Reconocimiento en entornos con ruido de fondo (cafetería, pausas, sonidos ambientales) según los conjuntos de evaluación publicados.
- Ejecución en CPU x86_64 con motor propio en C y Metal (`ore`), sin dependencia de GPU.
- Decodificación con `beam width 4` y recompensa de token 0.0 en las mediciones publicadas.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Dictado personal en escritorio: el usuario transcribe notas por voz en macOS, Windows o Linux con el archivo `Q8_0` y el motor `ore`, aprovechando el condicionamiento de hablante para que la transcripción ignore conversaciones cercanas.
- Aplicaciones móviles de notas de voz: la cuantización `Q4_plus_top8` (735.786.948 bytes) está pensada para iOS y Android, con un tamaño reducido que permite empaquetarla en la app y ejecutar la inferencia sin conexión.
- Transcripción de reuniones y rambles con pausas: los conjuntos `CR-Ramble-Pause-EN` y `CR-Ramble-Pause-RU` muestran WER de 5,67 % y 15,16 % con `Profile ON`, lo que la hace adecuada para grabaciones largas con intervenciones pausadas.
- Subtitulado y transcripción multilingüe en producción: al cubrir 25 idiomas con un único modelo y licencia CC BY 4.0, se puede desplegar un pipeline de ASR común para contenido en inglés, ruso, alemán, francés o español sin modelos separados por idioma.
- Sistemas de accesibilidad y control por voz: la inferencia local en CPU con RTF de 0,0935 a 6 hilos permite integrar dictado en herramientas de accesibilidad que deben funcionar sin red y con requisitos de privacidad estrictos.
- Procesado por lotes en servidores sin GPU: con RTF inferior a 0,13 en 4 hilos x86_64, un servidor de CPU puede transcribir archivos WAV de 16 kHz en modo offline para archivado, cumplimiento normativo o análisis de llamadas.
- Evaluación de calidad en entornos ruidosos: los conjuntos `CR-Cafe`, `CR-Bystander` y `CR-TalkOver` permiten usar el modelo como referencia en pruebas de robustez acústica frente a Whisper o TheStage.

## Benchmarks y rendimiento

Resultados publicados por el autor en conjuntos sellados de 16 kHz WAV, evaluados con `jiwer==4.0.0` y 2.000 remuestreos bootstrap agrupados por hablante o grabación. La tabla recoge una selección del Board 1 (`crowded-rooms-2026-12`, 12.491 clips abiertos más 2.000 clips locales de ESC-50). Las celdas en negrita del original marcan los conjuntos donde `v5.2 Q8_0` con `Profile ON` es estrictamente primero fuera del intervalo de confianza del 95 %.

| Conjunto (clips, metrica) | v5.2 Q8 OFF | v5.2 Q8 ON | v5.2 Q4+Top8 ON | v5.1 Q8 ON | Cohere-2 OFF | TheStage OFF | Whisper-v3-turbo OFF | GigaAM-v4 OFF | v4 Q8 OFF |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `CR-TalkOver-EN` (500, WER %) | 72,38 | 11,50 | 12,86 | 13,42 | 71,76 | 54,08 | 53,69 | N/A | 82,37 |
| `CR-TalkOver-RU` (500, WER %) | 78,01 | 22,46 | 23,98 | 29,82 | 117,15 | 71,75 | 72,98 | 73,32 | 83,52 |
| `CR-Ramble-Pause-EN` (500, WER %) | 8,87 | 5,67 | N/A | 5,91 | 17,84 | 24,16 | 17,71 | N/A | 25,42 |
| `CR-Ramble-Pause-RU` (500, WER %) | 25,25 | 15,16 | N/A | 20,12 | 114,33 | 30,67 | 37,54 | 21,52 | 39,09 |
| `CR-Bystander-EN` (500, wpm) | 153,81 | 24,24 | 25,96 | 22,58 | 154,11 | 153,95 | 154,41 | N/A | 153,62 |
| `CR-Bystander-RU` (500, wpm) | 86,31 | 19,38 | 22,62 | 12,16 | 97,25 | 87,09 | 97,63 | 85,61 | 85,02 |
| `CR-Pause-EN` (500, wpm) | 77,24 | 28,47 | 27,62 | 3,37 | 164,11 | 179,63 | 186,16 | N/A | 4,45 |
| `CR-Pause-RU` (500, wpm) | 71,39 | 12,30 | 9,43 | 3,13 | 129,02 | 96,74 | 103,33 | 51,55 | 3,80 |
| `CR-Cafe-EN` (500, WER %) | 11,71 | 11,45 | 12,18 | 11,81 | 7,64 | 12,83 | 36,37 | N/A | 14,10 |
| `CR-Cafe-RU` (500, WER %) | 24,57 | 23,92 | 25,63 | 29,05 | 147,74 | 20,74 | 40,25 | 18,04 | 27,12 |
| `CR-Short-Quiet` (1500, kept %) | 100,00 | 99,50 | N/A | 99,80 | 100,00 | 100,00 | 100,00 | N/A | 99,90 |

Según el autor, `v5.2 Q8_0` con `Profile ON` obtiene la puntuación de error o fuga más baja estrictamente fuera del intervalo de confianza del 95 % en `CR-TalkOver-EN`, `CR-TalkOver-RU`, `CR-Ramble-Pause-EN`, `CR-Ramble-Pause-RU`, `CR-Bystander-EN` y `CR-Bystander-RU` frente a todos los modelos abiertos comparados, incluido el modelo solo para ruso GigaAM-v4.

Rendimiento en tiempo real (RTF) en CPU x86_64 con 4 hilos: `v5.2 Q8_0` marca 0,1249 y `v5.2 Q4_plus_top8` marca 0,1069. Con 6 hilos: 0,0935 y 0,0837 respectivamente. La decodificación usada es beam width 4 con recompensa de token 0,0 y soporte de FastConformer de 42 capas con inicialización a cero.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo CPU documentado; el modelo está diseñado para ejecutarse en CPU con el motor `ore`. No se publican requisitos de VRAM para ejecución en GPU.
- Tamaño en disco: `openramble-voice-v5.2-Q8_0.gguf` ocupa 1.165.703.108 bytes (aproximadamente 1,09 GiB); `openramble-voice-v5.2-Q4_plus_top8.gguf` ocupa 735.786.948 bytes (aproximadamente 0,69 GiB). La release v5.1 ocupa 894.238.180 bytes (`Q8_0`) y 489.487.844 bytes (`Q4_plus_heads`).
- GPU recomendadas: no se especifican. El motor publicado (`ore`) usa C y Metal, por lo que en macOS puede aprovechar Metal; no hay datos publicados sobre CUDA, ROCm u otras GPU.
- Cabe en hardware de consumo: sí. Con menos de 1,2 GB en disco y RTF por debajo de 0,13 en 4 hilos x86_64, es apto para portátiles, equipos de escritorio y dispositivos móviles (iOS y Android para la cuantización `Q4_plus_top8`).
- Opciones de despliegue: motor `ore` de `mikwiseman/openramble` (C y Metal); los archivos también están replicados en GitHub Releases bajo la etiqueta `models-36073af6`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,1249 (4 hilos) y 0,0935 (6 hilos) para `Q8_0`; 0,1069 (4 hilos) y 0,0837 (6 hilos) para `Q4_plus_top8`. No se publican valores de latencia absoluta ni throughput en clips por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento en conjuntos sellados |
|---|---|---|---|---|---|---|
| OpenRamble Voice v5.2 Q8_0 | ASR offline con condicionamiento de hablante | 833.746.951 | No disponible | CC BY 4.0 | GGUF en Hugging Face y GitHub Releases | Mejor en `CR-TalkOver-EN` (11,50 % WER), `CR-TalkOver-RU` (22,46 %), `CR-Ramble-Pause-EN` (5,67 %), `CR-Ramble-Pause-RU` (15,16 %), `CR-Bystander-EN` (24,24 wpm) y `CR-Bystander-RU` (19,38 wpm) |
| Whisper-v3-turbo | ASR multilingüe | No disponible | No disponible | No disponible en la informacion | No disponible en la informacion | `CR-TalkOver-EN` 53,69 % WER; `CR-TalkOver-RU` 72,98 %; `CR-Ramble-Pause-EN` 17,71 %; `CR-Cafe-EN` 36,37 % |
| TheStage | ASR | No disponible | No disponible | No disponible en la informacion | No disponible en la informacion | `CR-TalkOver-EN` 54,08 % WER; `CR-TalkOver-RU` 71,75 %; `CR-Cafe-RU` 20,74 % |
| Cohere-2 | ASR | No disponible | No disponible | No disponible en la informacion | No disponible en la informacion | `CR-TalkOver-EN` 71,76 % WER; `CR-TalkOver-RU` 117,15 %; `CR-Cafe-EN` 7,64 % |
| GigaAM-v4 | ASR solo para ruso | No disponible | No disponible | No disponible en la informacion | No disponible en la informacion | `CR-TalkOver-RU` 73,32 % WER; `CR-Cafe-RU` 18,04 %; `CR-Pause-RU` 51,55 wpm |

## Limitaciones y advertencias

- El condicionamiento de hablante requiere un embedding de 256 floats generado por WeSpeaker ResNet34-LM (`weight.bin`, CC BY 4.0); sin ese componente el modelo funciona en modo `Profile OFF`, con degradación muy marcada en solapamiento de voces (por ejemplo, `CR-TalkOver-EN` pasa de 11,50 % a 72,38 % de WER).
- Los resultados de `CR-Pause-EN` y `CR-Pause-RU` muestran que la release v5.1 y el modelo v4 obtienen valores de wpm mucho más bajos que v5.2 (3,37 frente a 28,47 en `CR-Pause-EN`); no se aclara en la información disponible si un valor más bajo es mejor en esa métrica, por lo que conviene interpretar esa fila con cautela.
- Los conjuntos de evaluación son sellados y propios del autor; no hay resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de ASR.
- No se documentan sesgos por idioma, acento o género, ni tasas de alucinación en transcripciones.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero exige citar al autor y conservar el aviso de licencia; el componente WeSpeaker ResNet34-LM tiene su propia licencia CC BY 4.0.
- Las herramientas que esperan pesos GGUF de Parakeet sin tensores de condicionamiento de hablante no son compatibles con v5 ni v5.2; para esos casos el autor remite a `mikwiseman/openramble-voice-v4-gguf`.
- La ejecución documentada se limita al motor `ore` en C y Metal; no hay soporte publicado para llama.cpp, vLLM, Ollama ni TGI, lo que restringe la integración en pilas de despliegue habituales.
- La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación o post-entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mikwiseman/openramble-voice-v5-gguf
- Motor y releases en GitHub: https://github.com/mikwiseman/openramble
- Motor de inferencia (`ore`): https://github.com/mikwiseman/openramble/tree/main/engine
- Release anterior sin condicionamiento de hablante: https://huggingface.co/mikwiseman/openramble-voice-v4-gguf
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Modelo base original: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
