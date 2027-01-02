# nbKPS/Biweave-Lean-v0.2-GGUF

## Resumen
Biweave Lean v0.2 es un paquete de cuantizaciones GGUF Q8_0 de los troncos congelados de percepcion visual y auditiva, empaquetado por nbKPS para el runtime multimodal Annul de Kith Precision Services. No es un modelo de lenguaje completo: contiene dos codificadores (un Vision Transformer de 27 capas derivado de Qwen/Qwen4-35B-A3B y un Audio Transformer de 24 capas derivado de Qwen/Qwen3-ASR-1.7B), el etiquetador de eventos acusticos mispeech/ced-tiny y proyectores Tetractys v4 que los conectan a un LLM anfitrion.

El objetivo es ofrecer percepcion de vision, video y audio a 12,5 Hz en 776,90 MiB, apta para GPU de consumo. El repo pesa 1,1 GB con 317.477.504 parametros contabilizados en metadatos. La novedad principal es que las cuantizaciones Q8_0 son nativas y sin desempaquetado, con fidelidad alta frente a BF16 (coseno medio de 0,999918 en vision y 0,999964 en audio).

No incluye sintesis de voz (TTS); para eso la familia remite a Biweave-Full v0.2. No esta fabricado ni respaldado por Qwen, Alibaba ni Xiaomi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Troncos transformer congelados: ViT de 27 capas (vision) y Audio Transformer de 24 capas (audio), mas ced-tiny (etiquetado acustico) y proyectores Tetractys v4 |
| Parametros totales | 317.477.504 (metadatos Hub; incluyen troncos y ced-tiny) |
| Parametros activos | No aplica (no es MoE; el modelo base Qwen/Qwen4-35B-A3B si es MoE, pero aqui solo se usan sus troncos de percepcion) |
| Longitud de contexto | No disponible (troncos de codificacion; el sabor dependera del LLM anfitrion) |
| Tipos de cuantizacion | Q8_0 nativo (sin desempaquetado); F32 solo para el codec en la variante Full |
| Idiomas soportados | Multilingue (definido en metadatos; no se detallan idiomas concretos) |
| Licencia | OpenMDW-1.1 (etiqueta de Hub: other); ced-tiny bajo Apache-2.0 |
| Formato de pesos | GGUF (troncos), safetensors (proyectores y ced-tiny) |

## Arquitectura y entrenamiento
El paquete ensambla dos codificadores cuantizados a 8 bits: un ViT de 27 capas del modelo Qwen/Qwen4-35B-A3B (`K_pad = 4352`, Q/K/V separados, 32 px/token), de 429,55 MiB frente a 851,80 MiB en BF16 (1,98x menor), y un Audio Transformer de 24 capas de Qwen/Qwen3-ASR-1.7B a reloj unificado de 12,5 Hz, de 326,34 MiB frente a 605,59 MiB en BF16 (1,86x menor), con ventanas sin limite de 104 tokens por cada 8,0 s.

No hay entrenamiento ni fine-tuning sobre los troncos: solo cuantizacion Q8_0 de pesos congelados. Se añaden dos proyectores Tetractys v4 (H=3072): el de vision (45,04 MiB, Stage-B K=4, val_ce 2,1542, deriva de texto 0,0000) y el de audio (24,04 MiB, calentado desde el checkpoint de 100 h y entrenado una epoca sobre 600 h de habla limpia y ruidosa, con 2,80% WER limpio y 5,23% ruidoso). Se incluye ademas mispeech/ced-tiny (21,01 MiB, 5,5M parametros, 527 clases AudioSet, 48,1 mAP) para etiquetado de eventos acusticos.

La cuantizacion se selecciono tras barrer T3P5, 4,25 bpw, 4,75 bpw, T5P5, 6,00-6,75 bpw y Q8_0. La fidelidad frente a BF16 para los dos troncos es: coseno medio 0,999918 (vision) y 0,999964 (audio); percentil P01 de 0,999218 y 0,999802 respectivamente; deriva maxima de norma de 0,0350 y 0,0183.

## Capacidades
- Vision y video: codificacion de imagenes a 32 px/token con tileado alineado para GPU sin cola.
- Audicion a 12,5 Hz: codificacion continua de audio con ventanas ilimitadas en tramos de 8 s.
- Etiquetado de eventos acusticos: 527 clases AudioSet via `ced-tiny`, con mAP de 48,1.
- Percepcion combinada: hechos visuales y auditivos, auto-ROI por recorte y etiquetado activados automaticamente en `annul_dory2_serve` cuando se pasan los troncos.
- Integracion con LLM anfitrion: acoplamiento con proyectores de intercambio de distintos modelos (sin reentrenamiento, paridad coseno >= 0,9999 frente a BF16).
- Multiplataforma: ejecucion en NVIDIA CUDA, AMD ROCm/AQL, Intel Arc ZE y Apple Silicon Metal (INT8/WMMA/AMX/DPAS nativos).
- Multilingue: etiqueta "multilingual" en metadatos, sin lista de idiomas.
- No incluye sintesis de voz ni generacion de texto propia.

## Casos de uso
- Asistentes visuales en tiempo real: un LLM anfitrion con Biweave Lean describe escenas de camara en GPU de consumo con 0,76 GiB de huella de percepcion, sin reentrenar proyectores.
- Videollamadas y transcripcion: el tronco de audio a 12,5 Hz permite pasar audio continuo a un LLM de texto para resumen y actas, con WER bajo (2,80% limpio).
- Etiquetado de eventos ambientales: `ced-tiny` permite clasificar 527 eventos con 48,1 mAP en el mismo despliegue, util para monitorizacion de ruido o presencia.
- Clasificacion de imagenes de catalogo: color, forma y escenas simples funcionan bien segun el autor (4/4 formas); apto para control de calidad visual de bajo coste.
- Agentes robotica en el edge: al caber en GPU de consumo y en Metal, se puede emparejar vision + audio en un dispositivo de borde con LLM host cuantizado.
- Pipeline de analisis multimodal por lotes: recortes automaticos de ROI y etiquetado activados por defecto reducen heuristica manual en pipelines de video.
- Investigacion en adaptadores: los proyectores modulares con paridad frente a BF16 sirven de base para estudiar intercambio de LLM anfitrion sin reentrenamiento.
- Seleccion de eventos de audio en moderacion: el etiquetador AudioSet aporta señales filterables antes de pasar audio a un LLM, ahorrando tokens.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia |
|---|---|---|
| Coseno medio vision Q8_0 | 0,999918 | BF16 |
| Coseno P01 vision Q8_0 | 0,999218 | BF16 |
| Deriva maxima de norma vision | 0,0350 | BF16 |
| Coseno medio audio Q8_0 | 0,999964 | BF16 |
| Coseno P01 audio Q8_0 | 0,999802 | BF16 |
| Deriva maxima de norma audio | 0,0183 | BF16 |
| WER audio projector (limpio) | 2,80% | -- |
| WER audio projector (ruidoso) | 5,23% | -- |
| val_ce vision projector Tetractys v4 | 2,1542 | Stage-B K=4 |
| ced-tiny mAP (527 clases) | 48,1 | AudioSet |
| Reconocimiento de formas | 4/4 | Escenas simples |
| Etiquetado de eventos audio | 5/5 | Escenas simples |
| Imagenes selladas (lectura densa, conteo, graficos) | 11/25 vs 9/25 baseline texto | -- |

No se han publicado benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible porque el paquete no es un LLM general.

## Requisitos de hardware
- VRAM de inferencia: alrededor de 0,76 GiB para el tronco + `ced-tiny` en Q8_0 (429,55 MiB + 326,34 MiB + 21,01 MiB), mas proyectores (45,04 + 24,04 MiB). Hay que añadir la memoria del LLM anfitrion.
- GPU recomendadas: NVIDIA CUDA (RTX 3060+ con al menos 8 GiB para el LLM anfitrion), AMD ROCm/AQL, Intel Arc ZE y Apple Silicon Metal.
- Cabe en GPU de consumo con holgura si el LLM anfitrion es pequeno o cuantizado; la huella del tronco es inferior a 1 GiB.
- Opciones de despliegue: runtime `Annul` (`annul_dory2_serve`), con carga via `--biweave-vision-trunk` y `--biweave-audio-trunk`; los proyectores y el etiquetador se descubren automaticamente. Requiere el loader GGUF v3 propietario de Annul; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles (no se publican numeros medidos).
- El paper del autor indica ejecucion nativa INT8/WMMA/AMX/DPAS y carga de Q8_0 sin desempaquetado, lo que reduce overhead frente a cuantizaciones que requieren scratch de unpack.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Biweave Lean v0.2 GGUF | Troncos vision+audio + tagger + proyectores | 776,90 MiB (tronco + ced-tiny) | No disponible | OpenMDW-1.1 / Apache-2.0 | Troncos congelados Q8_0, depende de LLM anfitrion |
| Biweave Full v0.2 GGUF | Igual + TTS a 12,5 Hz + codec F32 | 3,40 GiB | No disponible | OpenMDW-1.1 / Apache-2.0 | Añade habla; mas grande |
| Qwen/Qwen4-35B-A3B (origen) | LLM multimodal completo | 35B totales, ~3B activos | No disponible | Para confirmar en su repo | Codificador ViT original en BF16 |
| Qwen/Qwen3-ASR-1.7B (origen) | Reconocimiento de voz | 1,7B | No disponible | Para confirmar en su repo | Codificador de audio original en BF16 |

## Limitaciones y advertencias
- No es un modelo autonomo: requiere LLM anfitrion compatible y pesos `vision_proj`/`audio_proj` de intercambio.
- Sin salida de voz (TTS): no puede generar habla; para eso existe Biweave-Full.
- Dependencia dura de `Annul` y su loader GGUF v3: fuera de ese runtime la carga de estos GGUF no esta garantizada.
- Vision limitada: lectura densa, conteo, graficos y reconocimiento de lugares van rezagados (11/25 en imagenes selladas frente a 9/25 de baseline texto).
- No se documentan sesgos, tasa de alucinacion concreta ni rendimiento multilingue por idioma; solo la etiqueta "multilingual".
- Licencia OpenMDW-1.1: condiciona usos y redistribucion; `ced-tiny` es Apache-2.0; comprobar terminos antes de uso comercial.
- Repo de reciente creacion (0 descargas, 0 likes): no hay validacion independiente publica.
- No esta avalado por Qwen, Alibaba ni Xiaomi pese a derivar de sus codificadores.

## Enlaces
- Hugging Face: https://huggingface.co/nbKPS/Biweave-Lean-v0.2-GGUF
- Repositorio Biweave Full: https://huggingface.co/nbKPS/Biweave-Full-v0.2-GGUF
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Runtime Annul: https://github.com/Kith-Precision-Services/annul
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Etiquetador mispeech/ced-tiny: https://huggingface.co/mispeech/ced-tiny
