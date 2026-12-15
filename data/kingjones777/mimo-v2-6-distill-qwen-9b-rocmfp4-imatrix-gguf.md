# kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-imatrix-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF en formato ROCmFP4 con matriz de importancia (imatrix) del modelo MiMo-V2.6-Distill-Qwen-9B, un modelo multimodal de tipo image-text-to-text de aproximadamente 8.950 millones de parametros. El modelo base es un distill de Qwen de 9B desarrollado por XiaomiMiMo, y esta variante ha sido producida por el usuario kingjones777 especificamente para GPUs AMD Strix Halo (gfx1151, Ryzen AI Max+ 395, Radeon 8060S).

La relevancia de este repositorio es acotada pero tecnica: ofrece builds ROCmFP4 (tipos ggml 100-106) para llama.cpp compilado con soporte ROCmFPX, con dos niveles de cuantizacion (STRIX_LEAN de ~5,25 GB y FAST de ~4,77 GB) y mediciones de velocidad en hardware Strix Halo. El propio autor advierte que la matriz de importancia **empeoro** la perplejidad en wikitext-2 frente a los builds sin imatrix, por lo que recomienda usar el repositorio hermano con los builds estandar para uso general.

El repositorio tiene 438 descargas, 0 likes y un tamano total de 10,0 GB. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: MiMo-V2.6-Distill-Qwen-9B, multimodal image-text-to-text) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configurado en las pruebas del autor) |
| Tipos de cuantizacion | ROCmFP4: ftype 106 (STRIX_LEAN) y ftype 103 (FAST); tipos ggml 100-106 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con mmproj F16 separado para vision en el repo hermano |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Los metadatos indican que se trata de un modelo multimodal de tipo image-text-to-text con ~8,95B de parametros, destilado a partir de Qwen (segun el nombre MiMo-V2.6-Distill-Qwen-9B) y orientado a uso agentico y tool-use. El pipeline declarado es image-text-to-text, lo que implica soporte de vision mediante un proyector multimodal (mmproj) que se distribuye en el repositorio hermano.

El proceso de cuantizacion empleado es ROCmFP4 con matriz de importancia (imatrix), usando los cuantizadores de ROCmFPX (rama `rocmfp4_quantize_row_q4_0_weighted` cuando hay imatrix). El autor documenta que la calibracion v2 (la publicada) mezcla codigo, chat y prosa, con corpus `calibration_datav3` mas el split de entrenamiento de wikitext-2 (11,2 MB, `--chunks 200`). No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional (pipeline `conversational`).
- Capacidades multimodales de vision: entrada de imagen y texto (image-text-to-text) mediante el mmproj F16 del repositorio hermano.
- Modo de razonamiento (thinking) activable por peticion con `chat_template_kwargs.enable_thinking`; por defecto el autor lo ejecuta desactivado (`--think off`).
- Soporte de tool calling / function calling: el autor reporta 5/8 llamadas correctas en modo required y 4/8 en modo auto.
- Uso agentico y multi-step reasoning (el modelo base es un distill orientado a agentes y tool-use, segun la model card).
- Contexto largo: hasta 131.072 tokens cargados en las pruebas.
- Cache de prompt: en la segunda vuelta se cachearon 6.962 de 6.986 tokens de prompt.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local en Ryzen AI Max+ 395 (Strix Halo): el modelo esta optimizado para gfx1151 con ROCmFP4, logrando 1.781,8 tok/s de prompt processing y 41,48 tok/s de generacion en un solo flujo, lo que permite ejecutar un modelo de ~9B con contexto de 131K en un equipo de escritorio con 128 GB de memoria unificada.
- Asistentes de codigo en local: el autor mide 42,8 tok/s en generacion de codigo (media de dos prompts), adecuado para autocompletado y generacion asistida en entornos sin GPU dedicada de gran formato.
- Agentes con tool calling: el modelo soporta function calling (5/8 en modo required), lo que permite integrarlo en flujos agenticos que consulten APIs o ejecuten herramientas, siempre que se valide la fiabilidad de las llamadas.
- Analisis de imagenes con descripcion textual: al ser image-text-to-text con mmproj F16, puede usarse para extraer texto, describir capturas o responder preguntas sobre imagenes en local.
- Razonamiento con contexto largo: con 131K tokens de contexto, es util para resumir documentos extensos, revisar repositorios o mantener conversaciones multi-turno largas con cache de prompt (6.962/6.986 tokens cacheados en la segunda vuelta).
- Evaluacion comparativa de cuantizaciones: este repositorio sirve como referencia reproducible para medir el efecto de imatrix en perplejidad y velocidad frente a los builds sin imatrix, util para equipos que calibran cuantizaciones propias.
- Despliegue via Lemonade: el autor documenta integracion con Lemonade (`lemonade pull` / `lemonade chat`) para usuarios de Strix Halo que quieran un flujo de chat local sin configurar llama.cpp manualmente.

## Benchmarks y rendimiento

Perplejidad en wikitext-2 (menor es mejor):

| Fichero | Bytes | ftype | PPL (wikitext-2) | vs plain |
|---|---:|---:|---:|---:|
| STRIX_LEAN-imatrix.gguf | 5.251.552.672 | 106 | 8,3485 ±0,081 | +0,111 peor |
| FAST-imatrix.gguf | 4.771.354.016 | 103 | 8,7748 ±0,086 | +0,115 peor |
| plain STRIX_LEAN (otro repo) | 5.251.552.384 | 106 | 8,2378 ±0,079 | referencia |
| plain FAST (otro repo) | 4.771.353.728 | 103 | 8,6603 ±0,084 | referencia |
| BF16 fuente | 17.920.693.376 | — | 8,4921 ±0,084 | referencia |

Efecto de la calibracion de la matriz de importancia:

| Calibracion | Corpus | PPL STRIX_LEAN | PPL FAST |
|---|---|---:|---:|
| ninguna | — | 8,2378 | 8,6603 |
| v1 | calibration_datav3.txt, 0,3 MB, 16 chunks | 8,3266 | 8,6764 |
| v2 (publicada) | calibration_datav3 + wikitext-2 train, 11,2 MB, 200 chunks | 8,3485 | 8,7748 |

Rendimiento medido en Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0, una peticion a la vez (2026-11-23):

| Metrica | Valor |
|---|---:|
| Tiempo de carga | 2 s |
| Prompt tok/s (p1k) | 1.781,8 |
| Prompt tok/s (p8k) | 1.786,0 |
| Generacion tok/s (p1k) | 41,48 |
| Generacion tok/s (p8k) | 39,22 |
| Generacion de codigo tok/s | 42,8 |
| Tool calls (required / auto) | 5/8 / 4/8 |
| Prompt cache turno 2 | 6.962 / 6.986 tokens |
| Contexto cargado | 131.072 tokens |
| Drafter | desactivado |

Velocidad de decodificacion frente a builds plain: 40,75 tok/s (LEAN-imatrix) y 43,45 tok/s (FAST-imatrix), frente a 40,97 y 43,46 tok/s en los builds plain; el autor indica que las diferencias estan dentro del ruido entre ejecuciones (control de deriva del 0,19 %).

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: ~5,25 GB para STRIX_LEAN (ftype 106) y ~4,77 GB para FAST (ftype 103), mas el mmproj F16 para vision (tamano no disponible).
- GPU objetivo: AMD Strix Halo (gfx1151), Ryzen AI Max+ 395, Radeon 8060S, con 128 GB de memoria unificada en las pruebas del autor.
- No cabe en GPUs consumer NVIDIA con soporte ROCmFP4: estos tipos ggml (100-106) requieren llama.cpp compilado con ROCmFPX; llama.cpp estandar los rechaza.
- Opciones de despliegue: llama.cpp con soporte ROCmFP4 (build ROCmFPX), Super Roc 0.20.0 (motor local para Strix Halo) y Lemonade.
- Latencia y throughput: 1.781,8 tok/s de prompt processing (p1k), 41,48 tok/s de generacion (p1k), 39,22 tok/s (p8k), 2 s de carga, una peticion simultanea.
- Contexto maximo probado: 131.072 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL wikitext-2 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| MiMo-V2.6-Distill-Qwen-9B STRIX_LEAN-imatrix (este repo) | ~8,95B | 131.072 | 8,3485 | MIT | Hugging Face, GGUF ROCmFP4 |
| MiMo-V2.6-Distill-Qwen-9B STRIX_LEAN plain (repo hermano) | ~8,95B | 131.072 | 8,2378 | MIT | Hugging Face, GGUF ROCmFP4 |
| MiMo-V2.6-Distill-Qwen-9B FAST-imatrix (este repo) | ~8,95B | 131.072 | 8,7748 | MIT | Hugging Face, GGUF ROCmFP4 |
| MiMo-V2.6-Distill-Qwen-9B FAST plain (repo hermano) | ~8,95B | 131.072 | 8,6603 | MIT | Hugging Face, GGUF ROCmFP4 |
| MiMo-V2.6-Distill-Qwen-9B BF16 | ~8,95B | no disponible | 8,4921 | MIT | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La matriz de importancia empeoro la perplejidad en wikitext-2 frente a los builds plain (+0,111 en STRIX_LEAN, +0,115 en FAST); el autor recomienda usar los builds plain del repositorio hermano para uso general.
- Solo se midio perplejidad en prosa (wikitext-2); no se midio rendimiento en codigo ni en tool-use, donde la imatrix podria ayudar o perjudicar. El autor sugiere evaluar en la carga de trabajo propia.
- Los ficheros requieren llama.cpp compilado con ROCmFPX (tipos ggml 100-106); llama.cpp estandar los rechaza.
- La cuantizacion ROCmFP4 esta orientada a AMD Strix Halo (gfx1151); no es portable a GPUs NVIDIA ni a otros backends sin recompilacion.
- El mmproj F16 para vision no esta en este repositorio, sino en el repo hermano.
- Fiabilidad de tool calling limitada: 5/8 en modo required y 4/8 en modo auto, insuficiente para produccion sin validacion y reintentos.
- No hay informacion sobre sesgos, idiomas soportados ni datos de entrenamiento del modelo base.
- El modo thinking esta desactivado por defecto en el comando de ejemplo; hay que activarlo por peticion.
- El repositorio tiene 438 descargas y 0 likes, sin validacion de la comunidad; el soporte del autor es limitado.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y de las dependencias (ROCmFPX, llama.cpp/ggml).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-imatrix-GGUF
- Repositorio hermano con builds plain y mmproj: https://huggingface.co/kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-GGUF
- Modelo base: XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Build de referencia ROCmFPX: https://github.com/charlie12345/ROCmFPX @ 85d8f7e83499e434c24993e6e1f3800568b5adfd
