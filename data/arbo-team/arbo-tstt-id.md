# arbo-team/arbo-tstt-id

## Resumen

ARBO TSTT ID es un modelo de reconocimiento automatico del habla (ASR) orientado en primer lugar al indonesio, desarrollado por el equipo `arbo-team`. No se distribuye como un modelo de pesos convencionales para frameworks de inferencia generica, sino compilado al formato propietario `.tstt`, que ejecuta el motor `spelabs-ai/tstt` escrito en C99 puro y compilable a WebAssembly. La arquitectura subyacente es NeMo Conformer-CTC (para la variante Tiny) y FastConformer con cabezas hibridas TDT/CTC (para la variante Accurate), ambas de NVIDIA.

El modelo resuelve el problema de transcripcion de voz en entornos con recursos muy limitados: la variante Tiny ocupa unos 13,94 MB en cuantizacion int8 y alcanza un factor de tiempo real (RTF) de 0,0029 con 4 hilos, es decir, unas 343 veces mas rapido que tiempo real, con un pico de memoria de apenas 28,1 MiB. Esto lo hace apto para despliegue en navegador, dispositivos embebidos o entornos sin GPU.

La relevancia actual del proyecto reside en su enfoque de ingenieria: pesos inicializados desde checkpoints de NVIDIA NeMo, entrenamiento sobre FLEURS indonesio y un conjunto propio (GS2), y una cadena de conversion estricta que preserva parametros exactos de preprocesado y encoder para que el motor C99 no requiera modificaciones. El repositorio de Hugging Face figura con 0 descargas y 0 likes, sin model card publica mas alla del README del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer-CTC (Tiny) / FastConformer hibrido TDT/CTC (Accurate) |
| Parametros totales | ~13 M (Tiny); ~55,15 M en el checkpoint Cactus de referencia; Tier 2 ~117 MB int8 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, ventana de audio no especificada) |
| Tipos de cuantizacion | int8 (q8); fp32 en checkpoint de entrenamiento |
| Idiomas soportados | Indonesio (principal); ingles en el modelo base de referencia |
| Licencia | no disponible en el repo; pesos base NVIDIA NeMo CC-BY-4.0; motor `tstt` MIT |
| Formato de pesos | `.tstt` (motor C99/WASM); `.nemo` en artefactos de entrenamiento |

Parametros adicionales del encoder Tiny: `subsampling: striding`, `subsampling_factor: 4`, `d_model: 176`, `n_heads: 4`, `n_layers: 16`, `conv_kernel_size: 31`. Preprocesado: 16 kHz, 80 features mel, `n_fft: 512`, ventana 0,025 s, stride 0,01 s, normalizacion `per_feature`, `frame_splicing: 1`. Vocabulario SentencePiece BPE con `vocab_size: 1024` almacenado como piezas UTF-8 separadas por NUL. Atencion `rel_pos`, `att_context_size: [-1, -1]`, `conv_norm_type: batch_norm`, `causal_downsampling: false`.

## Arquitectura y entrenamiento

La variante Tiny emplea un encoder Conformer-CTC con subsampling por striding (factor 4), 16 capas, `d_model` 176 y 4 cabezas de atencion, inicializado desde `nvidia/stt_en_conformer_ctc_small`. La variante Accurate (Tier 2) usa FastConformer con `dw_striding` (factor 8) y cabezas hibridas TDT/CTC, inicializada desde `nvidia/parakeet-tdt_ctc-110m`. Ambas comparten preprocesado y tokenizador para garantizar la compatibilidad con `tools/convert.py` del motor `spelabs-ai/tstt`.

El entrenamiento documentado para la version v0.2 de la variante Tiny comprende 16 epocas sobre 110k clip de GS2 mas 3 pasadas sobre FLEURS indonesio. La version v0.1 uso 6 epocas y 55k clip de GS2. No se especifica en la informacion disponible el volumen total de horas de audio, la composicion detallada del dataset GS2 ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente a ASR CTC). La innovacion tecnica principal es la compilacion a un formato `.tstt` ejecutable en C99 puro y WebAssembly, con un delta de cuantizacion int8 de solo +0,38 % WER respecto al checkpoint fp32.

## Capacidades

- Transcripcion de voz a texto en indonesio (tarea principal).
- Transcripcion en ingles en el modelo base de referencia (WER 4,20 % en LibriSpeech con la variante Tiny).
- Reconocimiento continuo con atencion no causal de contexto completo (`att_context_size: [-1, -1]`).
- Salida CTC (y TDT/CTC en la variante Accurate) con vocabulario BPE de 1024 piezas.
- Ejecucion en CPU sin GPU, con paralelismo multihilo (1 y 4 hilos medidos).
- Despliegue en WebAssembly para navegador.
- No soporta tool calling, function calling, agentes, vision, audio de entrada mas alla del propio ASR ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de audio en navegador: el modelo compilado a WebAssembly permite dictado y subtitulado en cliente sin enviar audio a un servidor, gracias a su tamano de 13,94 MB y su pico de memoria de 28,1 MiB.
- Subtitulado en tiempo real en dispositivos de bajo consumo: con RTF de 0,0029 y 4 hilos, procesa 20 minutos de audio en 3,7 segundos, adecuado para Raspberry Pi o moviles de gama media.
- Procesamiento por lotes de archivos de audio indonesios: el bajo consumo de memoria permite ejecutar varias instancias en paralelo en un mismo servidor sin GPU.
- Integracion en aplicaciones de atencion al cliente en indonesio: transcripcion de llamadas grabadas para analitica y busqueda, con un WER de 21,46 % en FLEURS que puede ser suficiente para extraccion de palabras clave.
- Herramienta de accesibilidad offline: transcripcion local en aplicaciones de escritorio o moviles sin conexion, al no requerir backend ni GPU.
- Evaluacion comparativa de motores ASR embebidos: el proyecto incluye benchmarks frente a Cactus Whistle (`.cact`), util para decidir entre runtimes en funcion de RTF y memoria.
- Prototipado rapido de ASR para otras lenguas: la cadena de conversion y los notebooks de Colab permiten reentrenar el encoder Tiny sobre nuevos idiomas manteniendo el motor C99.

## Benchmarks y rendimiento

Resultados medidos en AMD Ryzen 5 7600, WSL2 Ubuntu, sobre 100 clip de FLEURS indonesio (1.197,84 s de audio):

| Runtime y modelo | Tamano | Carga | Computo | RTF / velocidad | RSS pico | WER ID | CER ID |
|---|---|---|---|---|---|---|---|
| Cactus `whistle-id-v7-soup50.cact` (55,15 M) | 29,35 MB | 316,4 ms | 15,586 s | 0,0130 (76,9x RT) | 110,6 MiB | 30,86 % | 11,84 % |
| `tstt` `arbo-tstt-id-tiny-v0.1.q8` (13 M, 6 ep, 55k GS2) | 13,94 MB | 0,3 ms | 3,492 s (4 hilos) | 0,0029 (343,0x RT) | 29,9 MiB | 61,07 % | 22,98 % |
| `tstt` `arbo-tstt-id-tiny-v0.2.q8` (13 M, 16 ep, 110k GS2 + 3x FLEURS, 1 hilo) | 13,94 MB | 0,4 ms | 10,107 s | 0,0084 (118,5x RT) | 25,3 MiB | 33,89 % | 12,56 % |
| `tstt` `arbo-tstt-id-tiny-v0.2.q8` (13 M, 16 ep, 110k GS2 + 3x FLEURS, 4 hilos) | 13,94 MB | 0,5 ms | 3,712 s | 0,0031 (322,7x RT) | 28,1 MiB | 33,89 % | 12,56 % |

Sobre el conjunto completo de validacion FLEURS indonesio de Hugging Face (291 clip, 3.088,92 s), `arbo-tstt-id-tiny-v0.2.q8.tstt` obtiene 21,46 % WER y 6,17 % CER; el mejor checkpoint fp32 (epoca 14) alcanza 21,08 % WER, con un delta de cuantizacion int8 de solo +0,38 %.

Linea base en ingles (100 clip de LibriSpeech, 690,67 s):

| Runtime y modelo | Tamano | Carga | Computo | RTF / velocidad | RSS pico | WER EN |
|---|---|---|---|---|---|---|
| Cactus `whistle-id-v6-soup50.cact` (55,15 M, ID+EN) | 29,35 MB | 299,2 ms | 9,108 s | 0,0132 (75,8x RT) | 118,1 MiB | 7,39 % |
| `tstt` `tiny.q8.tstt` 1 hilo (13 M, EN) | 13,8 MB | 0,5 ms | 5,864 s | 0,0085 (117,8x RT) | 25,7 MiB | 4,20 % |
| `tstt` `tiny.q8.tstt` 4 hilos (13 M, EN) | 13,8 MB | 0,4 ms | 1,997 s | 0,0029 (345,9x RT) | 28,7 MiB | 4,20 % |

## Requisitos de hardware

- Inferencia exclusivamente en CPU: no requiere GPU ni VRAM dedicada.
- Memoria RAM: aproximadamente 25-30 MiB de RSS pico segun numero de hilos.
- Espacio en disco: 13,94 MB para la variante Tiny int8; ~117 MB para la variante Accurate int8.
- CPU recomendada: AMD Ryzen 5 7600 o equivalente; se beneficia de 4 hilos (343x RT frente a 118x RT con 1 hilo).
- Cabe en cualquier GPU consumer y en practicamente cualquier dispositivo, aunque no se usa GPU en la ruta de inferencia documentada.
- Despliegue mediante el motor `spelabs-ai/tstt` (C99 nativo o WebAssembly); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia: carga de 0,3-0,5 ms; computo de 3,5-3,7 s para 20 minutos de audio con 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | WER ID (FLEURS) | RTF | Memoria pico | Licencia |
|---|---|---|---|---|---|---|
| ARBO TSTT ID Tiny v0.2 (q8) | 13 M | `.tstt` | 21,46 % (291 clip) / 33,89 % (100 clip) | 0,0031 (4 hilos) | 28,1 MiB | no disponible |
| Cactus Whistle ID v7 soup50 | 55,15 M | `.cact` | 30,86 % (100 clip) | 0,0130 | 110,6 MiB | no disponible |
| NVIDIA NeMo `stt_en_conformer_ctc_small` | ~13 M (base) | `.nemo` | no disponible en ID | no disponible | no disponible | CC-BY-4.0 |
| NVIDIA `parakeet-tdt_ctc-110m` | ~110 M (base) | `.nemo` | no disponible en ID | no disponible | no disponible | CC-BY-4.0 |

La comparativa directa solo es posible frente a Cactus Whistle, medido en el mismo hardware y conjunto de prueba. Frente a los checkpoints base de NVIDIA, la informacion disponible no incluye resultados en indonesio.

## Limitaciones y advertencias

- El repositorio de Hugging Face figura con 0 descargas, 0 likes y 0,0 GB de tamano; el artefacto `.tstt` puede no estar publicado en el repo y requerir compilacion propia.
- La licencia del modelo no esta declarada en el repositorio; los pesos base son CC-BY-4.0 y el motor es MIT, pero la licencia del checkpoint derivado queda sin especificar, lo que impide confirmar el uso comercial.
- WER de 21,46 % en FLEURS indonesio: adecuado para tareas de recuperacion de informacion, arriesgado para transcripcion literal en produccion.
- La version v0.1 presentaba un WER de 61,07 % en la prueba de 100 clip; solo la v0.2 (16 epocas) resulta competitiva, por lo que es critico fijar la version del artefacto.
- Dependencia estricta del motor `spelabs-ai/tstt` y de sus restricciones de compatibilidad; no es portable a otros frameworks de inferencia sin reconversion.
- Idioma limitado practicamente al indonesio; el rendimiento en otras lenguas no esta documentado.
- El modelo no genera texto libre ni razona: es un ASR CTC puro, sin soporte de tool calling, agentes ni modo de razonamiento.
- No se documentan sesgos especificos ni evaluacion de robustez ante ruido, acentos regionales o audio telefónico.
- Los benchmarks se midieron en un unico hardware (Ryzen 5 7600, WSL2); el rendimiento en otras plataformas puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/arbo-team/arbo-tstt-id
- Motor `tstt`: https://github.com/spelabs-ai/tstt
- Pesos base NVIDIA NeMo `stt_en_conformer_ctc_small`: https://huggingface.co/nvidia/stt_en_conformer_ctc_small
- Pesos base NVIDIA `parakeet-tdt_ctc-110m`: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Conjunto de evaluacion FLEURS (indonesio): https://huggingface.co/datasets/google/fleurs
- Paper de referencia Conformer: https://arxiv.org/abs/2005.08100
- Paper de referencia FastConformer: https://arxiv.org/abs/2305.05084
