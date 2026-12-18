# debdut/qwen3-asr-1.7b-q6

## Resumen

`debdut/qwen3-asr-1.7b-q6` es una cuantizacion en formato MLX, con precision media de 6,52 bits (`q6`), del modelo de reconocimiento automatico del habla `Qwen/Qwen3-ASR-1.7B` desarrollado por Qwen (Alibaba). Resuelve la transcripcion de audio a texto en 30 idiomas y 22 dialectos del chino, con identificacion automatica de idioma y soporte de prompts de contexto.

El modelo esta orientado a inferencia local en hardware Apple Silicon mediante MLX, no a servidores GPU convencionales. El repositorio ocupa 1914,4 MB en disco y los metadatos del Hub declaran 517.486.208 parametros de pesos completos, una cifra que no coincide con la denominacion "1.7B" del modelo base y que conviene verificar antes de usarlo en produccion. Su relevancia actual radica en que permite ejecutar ASR multilingue de calidad cercana al modelo original con un pico de memoria Metal de 2515,1 MB y un RTFx de 10,9x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3-ASR; arquitectura interna no detallada en la model card) |
| Parametros totales | 517.486.208 segun metadatos del Hub (el nombre del modelo indica 1.7B en el modelo base; discrepancia no resuelta) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX `q6` con `avg_bits=6.52` (cuantizacion de 6 bits, media de 6,52 bits por peso) |
| Idiomas soportados | 30 idiomas (zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, ro, hu, mk) y 22 dialectos del chino |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO). Lo unico documentado es que se trata de una variante cuantizada del checkpoint `Qwen/Qwen3-ASR-1.7B` mediante MLX, con cuantizacion `q6` y una media de 6,52 bits por peso, lo que reduce el tamano en disco a 1914,4 MB.

Las innovaciones tecnicas documentadas son de inferencia, no de entrenamiento: el modelo conserva la identificacion automatica de idioma o la forzada mediante `--lang`, el prompt de contexto (`--context`), el streaming de tokens (`--stream`) y el limite de tokens generados (`--max-tokens`). No se mencionan tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 30 idiomas, con cobertura destacada de chino, ingles, aleman, espanol, frances, portugues, italiano, ruso, japones, coreano, arabe, hindi, tailandes, vietnamita, turco, indonesio, malayo, neerlandes, sueco, danes, finlandes, polaco, checo, filipino, persa, griego, rumano, hungaro y macedonio.
- Transcripcion de 22 dialectos del chino, incluido el cantonés (yue).
- Identificacion automatica del idioma del audio o forzado explicito mediante `--lang`.
- Prompt de contexto (`--context`) para condicionar la transcripcion con vocabulario o dominio previo.
- Streaming de tokens (`--stream`) para transcripcion incremental.
- Control del numero maximo de tokens generados (`--max-tokens`).
- No se documentan capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso; es un modelo especializado exclusivamente en ASR.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo procesa audio en 30 idiomas con streaming de tokens y un pico de memoria Metal de 2515,1 MB, lo que permite transcribir grabaciones en un portatil Apple Silicon sin enviar el audio a la nube.
- Subtitulado de video multilingue: con identificacion automatica de idioma y soporte de 30 idiomas, se puede generar pistas de subtitulos para contenido en espanol, ingles, aleman o portugues con un WER de 3,4 %, 3,2 % y 7,6 % respectivamente segun la model card.
- Atencion al cliente con voz en produccion: el prompt de contexto (`--context`) permite inyectar terminologia del dominio (nombres de producto, codigos de pedido) para mejorar la precision en nombres propios y jerga.
- Archivado y busqueda de audio en empresas: transcripcion por lotes con un RTFx de 10,9x y un tiempo de carga de 0,16 s permite indexar horas de grabaciones para busqueda textual posterior.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en contenido hablado en chino, ingles, espanol o cualquier otro de los idiomas soportados, ejecutandose en el propio dispositivo.
- Investigacion en dialectos del chino: cobertura de 22 dialectos mas cantonés, util para corpus linguisticos y estudios de variacion dialectal.
- Asistentes de voz en dispositivos Apple: integracion en aplicaciones macOS/iOS mediante MLX para dictado y comandos de voz sin dependencia de servicios externos.

## Benchmarks y rendimiento

Resultados publicados en la model card (WER % / CER % por idioma):

| Metrica | Valor |
|---|---|
| Tamano en disco | 1914,4 MB |
| Pico de memoria Metal | 2515,1 MB |
| Tiempo de carga | 0,16 s |
| RTFx | 10,9x |
| WER global | 16,39 % |
| CER global | 5,72 % |

| Idioma | WER % / CER % | Idioma | WER % / CER % |
|---|---|---|---|
| ar | 20,7 / 5,0 | mk | 20,7 / 4,4 |
| cs | 13,4 / 8,9 | ms | 5,6 / 1,0 |
| da | 23,8 / 7,8 | nl | 8,1 / 1,6 |
| de | 3,2 / 0,7 | pl | 21,0 / 8,9 |
| el | 26,6 / 12,2 | pt | 7,6 / 3,3 |
| en | 3,2 / 1,5 | ro | 16,5 / 6,2 |
| es | 3,4 / 0,6 | ru | 0,0 / 0,0 |
| fa | 34,4 / 14,9 | sv | 26,4 / 9,6 |
| fi | 33,3 / 5,8 | th | 86,7 / 8,0 |
| fil | 21,1 / 7,8 | tr | 9,9 / 3,1 |
| fr | 8,2 / 1,8 | vi | 4,5 / 3,9 |
| hi | 13,9 / 7,6 | yue | 44,4 / 7,5 |
| hu | 27,7 / 11,4 | zh | 74,1 / 17,5 |
| id | 1,9 / 0,3 | | |
| it | 0,9 / 0,5 | | |
| ja | 53,3 / 5,2 | | |
| ko | 26,8 / 4,8 | | |

No se han publicado resultados de benchmarks comparativos con otros modelos de ASR en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico de memoria Metal de 2515,1 MB para inferencia con la cuantizacion `q6`; 1914,4 MB en disco.
- Hardware objetivo: Apple Silicon con soporte Metal y MLX (el formato de pesos es MLX, no GGUF ni safetensors estandar de PyTorch).
- GPU recomendadas: no hay datos para GPU NVIDIA/AMD; el modelo esta empaquetado para MLX y su script de inferencia es `scripts/qwen3_asr_mlx_infer.py`.
- Cabe en equipos consumer de Apple: el pico de 2,5 GB de memoria unificada es compatible con cualquier Mac con chip de la serie M.
- Opciones de despliegue: MLX (unica via documentada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 10,9x (velocidad de procesamiento de audio respecto al tiempo real) y tiempo de carga de 0,16 s.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card no incluye comparativas con Whisper, Parakeet, Canary ni otras variantes de Qwen3-ASR, y no hay resultados de benchmarks de terceros en el repositorio.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| debdut/qwen3-asr-1.7b-q6 | 517.486.208 (metadatos Hub) | no disponible | WER global 16,39 % | no disponible | Hugging Face (MLX) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Discrepancia de parametros: los metadatos del Hub indican 517.486.208 parametros mientras el nombre del modelo base es `Qwen3-ASR-1.7B`; conviene verificar el checkpoint real antes de planificar recursos.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base `Qwen/Qwen3-ASR-1.7B` antes de desplegar en produccion.
- Rendimiento muy desigual por idioma: el WER global de 16,39 % oculta casos extremos como tailandes (86,7 %), chino (74,1 %), japones (53,3 %) y cantonés (44,4 %), frente a italiano (0,9 %), indonesio (1,9 %), aleman e ingles (3,2 %) y espanol (3,4 %). El resultado de ruso (0,0 / 0,0) es sospechoso y probablemente refleje un conjunto de evaluacion muy pequeno o un error de medicion.
- Riesgo de alucinacion en ASR: como todo modelo de transcripcion, puede inventar texto en segmentos con ruido, silencios o audio de baja calidad; no hay datos sobre tasas de insercion.
- Dependencia de plataforma: el formato MLX limita el despliegue a hardware Apple; no es directamente portable a GPU NVIDIA sin reconversion.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento continuado.
- No se documentan sesgos demograficos ni linguisticos especificos, pero la cobertura desigual de idiomas sugiere sesgo hacia ingles, chino mandarin, espanol, aleman, italiano e indonesio.
- El script de inferencia referenciado (`scripts/qwen3_asr_mlx_infer.py`) y el flujo de descarga via `HF_ENDPOINT=http://127.0.0.1:8080` apuntan a un entorno local del autor; la reproducibilidad en un entorno estandar no esta garantizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/debdut/qwen3-asr-1.7b-q6
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
