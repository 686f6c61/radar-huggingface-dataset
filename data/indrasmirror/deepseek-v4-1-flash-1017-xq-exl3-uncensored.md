# IndrasMirror/DeepSeek-V4.1-Flash-1017-XQ-EXL3-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1017-XQ-EXL3-Uncensored es una cuantizacion experimental del checkpoint DeepSeek-V4.1-Flash-1017, publicada por el usuario IndrasMirror. Se trata de un modelo de arquitectura MoE (mixture of experts) en el que 13.347 de los 15.360 expertos enrutados se han recodificado al formato EXL3 trellis de exllamav3, con profundidad de codebook mixta por experto (K 1,5-3) y un codebook `mul1`. El resto de expertos se mantiene en su formato nativo, y la parte densa usa cuantizacion Q8_0.

El objetivo de esta variante es reducir el peso del modelo de 163 GB (build v4) a 136 GiB manteniendo una calidad equivalente: segun la model card, el NLL pasa de 0,7182 a 0,7123 en un conjunto de 238 casos, con un top-1 del 81,93 % frente al 82,17 % del build v4. La variante incorpora ademas una edicion "uncensored" sobre el checkpoint 1017.

Su relevancia practica radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo (RTX 4090 + RTX 3060) mediante el motor Xolotl, con velocidades de decodificacion cercanas a 30 tok/s y ventanas de contexto de hasta 524.288 tokens. No obstante, no es un GGUF compatible con llama.cpp, Ollama ni LM Studio: requiere un motor especifico y un sidecar de expertos EXL3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con expertos enrutados; parte densa en Q8_0 |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens (segun el flag `--ctx 524288` del ejemplo de ejecucion) |
| Tipos de cuantizacion | Q8_0 (densa), expertos nativos mixtos (ternario / 2-bit / 3-bit / FP4 nativo), EXL3 trellis (tipo 254) con codebook K 1,5-3 y `mul1` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (4 partes, 37,4 GiB) + sidecar `.exl3/experts.exl3` (10 partes, 99 GiB) + tokenizer, `rank-1017-v4.bin` y sidecar MTP/vision |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1017, un MoE de DeepSeek. La variante XQ-EXL3 reencoda 13.347 de los 15.360 expertos enrutados al formato EXL3 trellis de exllamav3, un esquema de cuantizacion con codebook por experto y profundidad K variable entre 1,5 y 3 bits, ademas de un codebook `mul1`. Los expertos restantes permanecen en su representacion nativa (ternaria, 2-bit, 3-bit o FP4 nativo), y la parte densa se cuantiza a Q8_0. El resultado son 136 GiB frente a los 163 GB del build v4.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Si se menciona que el checkpoint 1017 incluye una edicion "uncensored" y que existe un sidecar MTP (multi-token prediction) y de vision. El motor Xolotl activa automaticamente rutas especificas para expertos EXL3: S4c (los fallos de arena cruzan PCIe en la ruta multi-token), `STRATA_D3_DMA_STREAM` (copias en stream dedicado) y `STRATA_EXL3_COOP` (kernels MoE fusionados de exllamav3).

## Capacidades

- Generacion de texto y razonamiento en dominios como matematicas y codigo, con velocidades medidas de 41-55 tok/s en matematicas, 37-43 tok/s en codigo y 52-56 tok/s en edicion.
- Ventana de contexto de hasta 524.288 tokens, con prefill medido de 605 a 1.158 tok/s segun la longitud del prompt (9K a 131K).
- Soporte de vision mediante el sidecar `--vision`.
- Soporte de MTP (multi-token prediction) mediante sidecar dedicado.
- Edicion "uncensored" del checkpoint 1017.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE grande en hardware de consumo: con una RTX 4090 y una RTX 3060, el modelo alcanza unos 29,7 tok/s en decodificacion y hasta 1.158 tok/s en prefill con prompts de 131K, lo que permite ejecutar un modelo de clase servidor en un equipo domestico.
- Procesamiento de documentos largos: la ventana de 524.288 tokens permite analizar libros completos, bases de codigo o expedientes extensos en una sola pasada, con un prefill de 605-1.158 tok/s que hace viable el coste inicial.
- Asistente de programacion local: los 37-43 tok/s en tareas de codigo y los 52-56 tok/s en edicion lo hacen adecuado para autocompletado, refactorizacion y generacion de parches en un entorno de desarrollo sin dependencia de la nube.
- Razonamiento matematico asistido: los 41-55 tok/s en matematicas permiten resolver problemas paso a paso de forma interactiva, con la ventaja de privacidad al ejecutarse en local.
- Generacion de prosa y redaccion: con 22-29 tok/s en prosa, es util para borradores, resumenes y reescritura de textos largos en un flujo de trabajo personal.
- Investigacion sobre cuantizacion trellis: el modelo sirve como banco de pruebas para evaluar el impacto de EXL3 en calidad (NLL 0,7123 frente a 0,7182 del build v4) y en rendimiento, con metricas publicadas de dNLL emparejado (-0,0059 +- 0,0042) y acuerdo top-1 del 91,8 % con v4.
- Despliegue con servidor integrado: el flag `--serve` de Xolotl permite exponer el modelo como servicio, con `--remote-device 1` para repartir expertos entre dos GPU.

## Benchmarks y rendimiento

La model card publica resultados sobre el conjunto "1017 API set" (238 casos, 20.376 posiciones, una tarjeta):

| Metrica | XQ-EXL3 | v4 |
|---|---:|---:|
| NLL | 0,7123 | 0,7182 |
| top-1 | 81,93 % | 82,17 % |
| dNLL emparejado (media +- se) | -0,0059 +- 0,0042 | - |
| KL frente a v4 | 0,085 | - |
| Acuerdo top-1 con v4 | 91,8 % | - |

Rendimiento de decodificacion (13 dic 2026, RTX 4090 + RTX 3060, 90 GB DDR4, Ryzen 7 5700X, prompts cortos, greedy):

| Configuracion | tok/s | ms / pasada |
|---|---:|---:|
| Antes | 13-16 | 100-150 |
| S4c (fallos EXL3 por PCIe) | 26,0-26,3 | 56-58 |
| + `STRATA_D3_DMA_STREAM` | 27,7-28,3 | 51-53 |
| + `STRATA_EXL3_COOP` | 29,7 | 48,6 |

Prefill en configuracion de servicio (9K / 36K / 70K / 131K): base 372 / 517 / ~573; wide prompts 435 / 788 / 836 (131K: 866); `STRATA_KV_GATHER=1` 463 / 807 / 931; `+ GGML_CUDA_FA512_NCOLS2=32` 498 / 907 / 1.014; `+ STRATA_INDEXER_NVIS=1 GGML_CUDA_MXFP4_WMMA=1` y correccion de eviccion del drafter del 14 dic: 605 / 953 / 1.134 (131K: 1.158) tok/s. `--ppl` sobre 9.001 tokens: NLL 2,1875 frente a 2,1904 y top-1 0,541 frente a 0,543.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Tamano en disco: 152,1 GB de repositorio; 37,4 GiB de GGUF (4 partes) + 99 GiB de sidecar `.exl3/experts.exl3` (10 partes).
- VRAM estimada para inferencia: no disponible de forma exacta; la model card indica que el modelo se ejecuta en una RTX 4090 + RTX 3060 con 90 GB de DDR4, con los expertos de desbordamiento en la segunda tarjeta (`--remote-device 1`).
- GPU recomendadas: RTX 4090 + RTX 3060 como configuracion de referencia medida; no se documentan otras.
- Cabe en GPU de consumo: si, en el par RTX 4090 + RTX 3060 documentado, con el cuello de botella en las copias PCIe (~1,3 fallos de cache de VRAM por llamada de capa) y en el barrido de expertos desde NVMe (~5 GB/s).
- Opciones de despliegue: exclusivamente Xolotl (motor derivado de Strata, version del 14 dic 2026 o posterior). No es compatible con llama.cpp, Ollama ni LM Studio.
- Latencia y throughput: decodificacion de 29,7 tok/s en prompts cortos; 41-55 tok/s en matematicas, 37-43 en codigo, 52-56 en ediciones y 22-29 en prosa; prefill de 605-1.158 tok/s segun longitud de prompt.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-XQ-EXL3 (este) | 136 GiB | 524.288 tokens | MIT | Hugging Face (IndrasMirror) | Requiere Xolotl; NLL 0,7123, top-1 81,93 % |
| DeepSeek-V4.1-Flash-1017-XQ v4 | 163 GB | no disponible | MIT (base) | Hugging Face | Mismo motor; NLL 0,7182, top-1 82,17 % |
| DeepSeek-V4.1-Flash-1214-XQ-EXL3 | no disponible | no disponible | MIT (base) | Hugging Face (anunciado) | Misma receta sobre el checkpoint de diciembre; previsto para el 19-20 dic 2026 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un GGUF estandar: 13.347 expertos son tensores EXL3 trellis (tipo 254) en un directorio sidecar; llama.cpp, Ollama y LM Studio no pueden cargarlo.
- Dependencia estricta del motor Xolotl (version del 14 dic 2026 o posterior) y del directorio `.exl3/` junto al GGUF con el nombre `<stem>.exl3`.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamano de pesos ni VRAM a partir de el.
- La cuantizacion introduce una perdida leve de calidad: top-1 del 81,93 % frente al 82,17 % del build v4 y acuerdo top-1 del 91,8 %.
- El cuello de botella de decodificacion son las copias PCIe (~1,3 fallos de cache de VRAM por llamada de capa) y el de prefill el barrido de expertos desde NVMe (~5 GB/s), lo que limita el rendimiento en configuraciones con almacenamiento lento.
- La edicion "uncensored" puede aumentar el riesgo de generar contenido inapropiado; no se documentan sesgos conocidos ni evaluaciones de seguridad.
- Idiomas soportados, tool calling y capacidades de agente no estan documentados.
- Licencia MIT: permite uso comercial, pero el modelo base es de DeepSeek y no se detallan condiciones adicionales del checkpoint original.
- La model card no detalla datos de entrenamiento, composicion del dataset ni proceso de alineacion (RLHF/DPO).

## Enlaces

- Hugging Face: https://huggingface.co/IndrasMirror/DeepSeek-V4.1-Flash-1017-XQ-EXL3-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Siguiente version anunciada: https://huggingface.co/IndrasMirror/DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored
- Motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Strata: https://github.com/Niko1221/Strata
- Documentacion tecnica: https://github.com/Indras-Mirror/Xolotl/blob/main/docs/DEEPSEEK_V41.md
- exllamav3: https://github.com/turboderp-org/exllamav3
