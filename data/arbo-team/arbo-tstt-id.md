# arbo-team/arbo-tstt-id

## Resumen

ARBO TSTT ID es una familia de modelos de reconocimiento automatico del habla (ASR) en indonesio e ingles desarrollada por arbo-team, construida sobre NVIDIA NeMo (Conformer-CTC y FastConformer CTC) y exportada al formato `.tstt` para el motor de inferencia en C99 puro y WebAssembly [spelabs-ai/tstt](https://github.com/spelabs-ai/tstt). El objetivo es ofrecer transcripcion en dispositivo (edge) con huella minima: desde 13,94 MB en la variante Tiny hasta 111,49 MB en la variante bilingue precisa.

La familia se organiza en dos niveles: Tier 1 Tiny (13M parametros, solo indonesio, con salida en mayusculas, puntuacion y digitos en v0.3) y Tier 2 Accurate (114M parametros, indonesio + ingles, salida en minusculas). Ambos derivan de modelos base de NVIDIA (`stt_en_conformer_ctc_small` y `parakeet-tdt_ctc-110m`) y se distribuyen en cuantizacion int8 e int4, con variantes `q8rs` (int8 + rowsums) optimizadas para CPU x86 con AVX-VNNI/AVX-512.

Su relevancia actual radica en la combinacion de tamano muy reducido, velocidad superior a 350x tiempo real en 4 hilos de CPU y soporte nativo de WebAssembly (demo 100% en navegador) y Android, lo que permite ASR en indonesio sin GPU ni conexion a la nube, un caso poco cubierto por los modelos ASR mainstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-CTC (Tier 1 Tiny) y FastConformer CTC (Tier 2 Accurate) |
| Parametros totales | 13M (Tier 1 Tiny) / 114M (Tier 2 Accurate) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; ventana de audio no especificada en la model card) |
| Tipos de cuantizacion | int8 (`q8`), int8 + rowsums (`q8rs`), int4 (`q4`) |
| Idiomas soportados | Indonesio (Tier 1); indonesio + ingles (Tier 2) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.tstt` (formato propio del motor spelabs-ai/tstt) |

## Arquitectura y entrenamiento

Los modelos emplean arquitecturas Conformer-CTC (Tier 1, 13M parametros) y FastConformer CTC (Tier 2, 114M parametros) de NVIDIA NeMo, con cabecera CTC para transcripcion sin decodificador autoregresivo. Los modelos base son `nvidia/stt_en_conformer_ctc_small` y `nvidia/parakeet-tdt_ctc-110m`, sobre los que se ha realizado fine-tuning.

Los datos de entrenamiento combinan GigaSpeech2 (`speechcolab/gigaspeech2`), FLEURS (`google/fleurs`), Common Voice 11 filtrado en indonesio (`evanarlian/common_voice_11_0_id_filtered`), Common Voice 13 indonesio (`boringtaskai/common_voice_13_0_id`) y LibriSpeech (`openslr/librispeech_asr`). La model card detalla parcialmente el proceso: la version Tiny v0.3 injerto los 646 tensores `encoder.*` de Tiny v0.2 (epoch 14) sobre un encoder nuevo, e indica volumenes de 40k clips de GS2 + CV11 (v0.3) y 110k clips de GS2 (v0.2). No se especifica el numero total de tokens de audio, la composicion exacta de cada split ni el uso de RLHF/DPO (no aplica en ASR CTC).

La innovacion tecnica principal es la exportacion a `.tstt` para un motor C99 sin dependencias con rutas optimizadas para ARM64 NEON/dotprod/FP16, x86 AVX2/VNNI/AVX-512 y WASM SIMD128, lo que habilita inferencia en movil y navegador.

## Capacidades

- Transcripcion de voz a texto (ASR) en indonesio (Tier 1) y en indonesio + ingles (Tier 2).
- Salida con mayusculas, puntuacion y digitos preservados en Tiny v0.3; salida en minusculas en Tiny v0.2 y Tier 2.
- Inferencia en dispositivo (on-device/edge) en Android, CPUs x86 y navegadores via WebAssembly con SIMD128.
- Ejecucion en CPU sin GPU con rendimiento de 352,8x tiempo real (Tier 1, 4 hilos) y 135,3x (Tier 2 q8rs, 4 hilos).
- No soporta tool calling, agentes, vision ni audio bidireccional: es un modelo ASR puro CTC.
- No dispone de modo de razonamiento ni decodificacion especulativa documentada.

## Casos de uso

- Dictado y notas de voz en Android: el modelo Tiny v0.3 (13,94 MB, int8) cabe en cualquier dispositivo y transcribe en tiempo real en CPU, con puntuacion y mayusculas incluidas, lo que reduce el postprocesado.
- Subtitulado offline en navegador: via WebAssembly SIMD128 en la demo oficial, permite transcribir audio indonesio sin enviar datos a servidores, adecuado para aplicaciones de privacidad o entornos sin conectividad.
- Atencion al cliente en Indonesia: el Tier 2 bilingue (WER 19,48% en FLEURS ID, 4,69% en LibriSpeech EN) gestiona llamadas con mezcla de indonesio e ingles, frecuente en soporte tecnico.
- Transcripcion de reuniones en servidores modestos: con 352,8x tiempo real en 4 hilos de CPU, una hora de audio se procesa en unos 10 segundos sin GPU, viable para pipelines batch en VPS.
- Sistemas embebidos y kioscos interactivos: el tamano de 14 MB y la ausencia de dependencias externas del motor `tstt` permiten integrar ASR en microcontroladores con ARM64 o en dispositivos IoT con poca memoria.
- Busqueda por voz en aplicaciones locales: el Tiny v0.3 con digitos preservados es adecuado para comandos como numeros de pedido, importes o fechas, donde la puntuacion y los digitos importan para el parseo posterior.
- Evaluacion comparativa de motores ASR: los informes `eval_report_*.json` incluidos permiten reproducir benchmarks frente a Cactus `whistle-id` en el mismo conjunto limpio de 100 clips.

## Benchmarks y rendimiento

Resultados en FLEURS ID (291 clips, 3.088,92 s, 4 hilos CPU, referencias normalizadas):

| Modelo | Tamano | Velocidad | WER | CER | WER/CER sin digitos |
|---|---|---|---|---|---|
| `arbo-tstt-id-tiny-v0.3.q8rs.tstt` | 14,17 MB | 352,8x RT | 24,94% | 7,18% | 23,69% / 6,68% |
| `arbo-tstt-id-tiny.q8.tstt` (v0.2) | 13,94 MB | 353,6x RT | 24,44% | 8,22% | 21,46% / 5,92% |
| `arbo-tstt-id-en-accurate.q4.tstt` | 62,54 MB | 154,6x RT | 21,04% | 7,06% | 18,27% / 4,90% |
| `arbo-tstt-id-en-accurate.q8rs.tstt` | 111,49 MB | 135,3x RT | 19,48% | 6,56% | 16,59% / 4,33% |

Con mayusculas y puntuacion evaluadas textualmente, Tiny v0.3 q8rs obtiene 29,63% WER / 8,25% CER en el mismo conjunto.

Resultados en LibriSpeech EN (100 clips, 690,67 s, 4 hilos CPU):

| Modelo | Tamano | Velocidad | WER | CER |
|---|---|---|---|---|
| Cactus `whistle-id-v6-soup50.cact` | 29,35 MB | 75,8x RT | 7,39% | — |
| `tstt` NVIDIA `tiny.q8.tstt` (ref. EN) | 13,8 MB | 345,9x RT | 4,20% | — |
| `arbo-tstt-id-en-accurate.q8rs.tstt` | 111,49 MB | 121,5x RT | 4,69% | 1,54% |
| `arbo-tstt-id-en-accurate.q4.tstt` | 62,54 MB | 125,2x RT | 5,22% | 1,53% |

Referencia historica (no re-medida en el conjunto limpio): Cactus `whistle-id-v7-soup50.cact` (55,15M, 29,35 MB) obtuvo WER 30,86% / CER 11,84% en 100 clips FLEURS ID a 76,9x RT con pico RSS de 110,6 MiB.

## Requisitos de hardware

- VRAM: no requiere GPU; toda la inferencia publicada es en CPU. Pico de memoria RSS de 28,7 MiB (Tiny q8) a 139,0 MiB (Tier 2 q4).
- CPU x86: las variantes `q8rs` rinden mejor en CPU con AVX-VNNI o AVX-512; las `q8`/`q4` funcionan en AVX2.
- ARM64: soporte NEON, dotprod y FP16 para Android y dispositivos embebidos.
- Navegador: WASM SIMD128 (Chrome/Firefox/Safari modernos).
- GPU recomendadas: no aplica; el motor `tstt` es de CPU. Para lotes masivos en GPU no hay soporte documentado en la model card.
- Opciones de despliegue: motor `spelabs-ai/tstt` (C99), WebAssembly en navegador, integracion Android; no se documenta vLLM, llama.cpp ni Ollama (no aplica a CTC ASR en formato `.tstt`).
- Latencia/throughput: 0,0028 RTF (352,6x tiempo real) en Tiny v0.3 q8rs; 0,0078 RTF (128,6x) en Tier 2 q8rs, con 4 hilos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Idiomas | WER FLEURS ID | Velocidad (4t) | Licencia |
|---|---|---|---|---|---|---|
| `arbo-tstt-id-tiny-v0.3.q8rs` | 13M | 14,17 MB | ID | 24,94% | 352,8x RT | CC-BY-4.0 |
| `arbo-tstt-id-en-accurate.q8rs` | 114M | 111,49 MB | ID + EN | 19,48% | 135,3x RT | CC-BY-4.0 |
| Cactus `whistle-id-v7-soup50.cact` | 55,15M | 29,35 MB | ID | 30,86% (historico) | 76,9x RT | No disponible |
| Cactus `whistle-id-v6-soup50.cact` | 55,15M | 29,35 MB | ID + EN | WER EN 7,39% | 75,8x RT | No disponible |

No se dispone de comparativa con Whisper o wav2vec2 en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- El WER en indonesio es elevado (19,48%-24,94% en FLEURS) incluso en la variante mas precisa; puede no ser suficiente para transcripcion de uso profesional sin revision.
- Tiny v0.2 no incluye puntuacion ni mayusculas; el Tier 2 bilingue entrega salida en minusculas, lo que requiere postprocesado para aplicaciones de presentacion.
- La puntuacion de la model card advierte de filas corruptas en `id_rows.json` corregidas el 2026-12-26 y de diferencias entre metricas con y sin digitos; comparar cifras antiguas con nuevas puede inducir errores.
- Riesgo de alucinacion: al ser CTC, el riesgo se manifiesta como sustituciones/inserciones en audio con ruido o acentos no cubiertos, no documentadas.
- No hay ficha de sesgos ni evaluaciones por acento, genero o dominio; la cobertura geografica de Common Voice y GigaSpeech2 condiciona el rendimiento real.
- La licencia CC-BY-4.0 exige atribucion; no hay restriccion de uso comercial, pero debe verificarse el cumplimiento de las licencias de los datasets de entrenamiento (Common Voice, GigaSpeech2, LibriSpeech, FLEURS) al redistribuir derivados.
- El formato `.tstt` solo es consumido por el motor `spelabs-ai/tstt`; no hay pesos en safetensors ni GGUF para otros runtimes, lo que limita la portabilidad.
- No hay soporte documentado de GPU, lotes grandes ni streaming de audio; la ventana de contexto de audio no se especifica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arbo-team/arbo-tstt-id
- Demo en navegador (WebAssembly): https://arbo-team.github.io/arbo-tstt-id-demo/
- Repositorio de codigo y scripts de entrenamiento: https://github.com/ARBO-TEAM/arbo-tstt-id
- Motor de inferencia TSTT: https://github.com/spelabs-ai/tstt
