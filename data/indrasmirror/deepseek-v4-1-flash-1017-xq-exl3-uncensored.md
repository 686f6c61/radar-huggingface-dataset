# IndrasMirror/DeepSeek-V4.1-Flash-1017-XQ-EXL3-Uncensored

## Resumen
DeepSeek-V4.1-Flash-1017-XQ-EXL3-Uncensored es una cuantizacion mixta del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017, publicada por el usuario IndrasMirror. Se trata de un modelo de arquitectura MoE (mixture of experts) en el que 13.347 de sus 15.360 expertos enrutados se han recodificado al formato EXL3 trellis de exllamav3, con profundidades de codebook mixtas por experto (K entre 1,5 y 3) y un codebook `mul1`, mientras que el resto se mantiene en precision nativa. La capa densa usa Q8_0 y los expertos nativos conservan precision FP4/ternaria/2-bit/3-bit segun el build XQ v4.

El resultado ocupa 136 GiB frente a los 163 GB del build v4, con una calidad declarada equivalente (NLL 0,7123 frente a 0,7182 en el conjunto de evaluacion 1017 API, 238 casos y 20.376 posiciones). El modelo incorpora una edicion "uncensored" del checkpoint 1017 y esta pensado para ejecutarse en GPUs de consumo mediante el motor Xolotl (antes Strata-DSV4.1), con decodificacion de aproximadamente 30 tok/s en una RTX 4090 junto a una RTX 3060.

Es relevante porque demuestra una via practica para servir un MoE de gran tamano en hardware de consumo combinando cuantizacion trellis por experto, offload a disco NVMe y un motor especializado. No obstante, no es un GGUF compatible con llama.cpp, Ollama ni LM Studio: requiere Xolotl y el directorio sidecar `.exl3`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con capa densa y expertos enrutados; cuantizacion trellis EXL3 en expertos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens (flag `--ctx 524288` en el ejemplo de ejecucion) |
| Tipos de cuantizacion | EXL3 trellis (tipo 254) con codebook mixto K 1,5-3 y `mul1`; Q8_0 en capa densa; expertos nativos en ternario/2-bit/3-bit/FP4; KV en FP4 (`--kv-fp4`) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF en 4 partes (37,4 GiB) mas blob sidecar `experts.exl3` en 10 partes (99 GiB); total 136 GiB |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE de DeepSeek (checkpoint DeepSeek-V4.1-Flash-1017). La variante XQ v4 emplea expertos en precision mixta (ternaria, 2-bit, 3-bit y FP4 nativa) con capa densa en Q8_0 y una edicion "uncensored" del checkpoint 1017. Sobre esa base, esta publicacion recodifica 13.347 de los 15.360 expertos enrutados al formato EXL3 trellis de exllamav3, con profundidad de codebook variable por experto (K entre 1,5 y 3) y codebook `mul1`; el resto de expertos permanece en precision nativa.

El repositorio incluye el GGUF en cuatro partes, diez partes del blob `experts.exl3`, el listado `exl3_experts.txt` con el orden de expertos en el blob, `SHA256SUMS`, `reassemble.sh`, el tokenizer, `rank-1017-v4.bin` y un sidecar MTP/vision. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades
- Generacion de texto y razonamiento en dominios como matematicas y codigo (el autor reporta velocidades de 41-55 tok/s en matematicas, 37-43 tok/s en codigo y 52-56 tok/s en edicion de texto).
- Capacidad multimodal: el sidecar de vision se carga con el flag `--vision` en el ejemplo de ejecucion.
- Soporte de contexto largo: ventana configurada de hasta 524.288 tokens con KV en FP4.
- Decodificacion especulativa mediante MTP (sidecar MTP incluido).
- Capacidad de servir peticiones concurrentes (`--serve`) con `--prompt-batch 32768`.
- Edicion "uncensored" del checkpoint 1017 (sin filtros de rechazo segun la model card).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Asistente de programacion en local: el modelo puede ejecutarse en una RTX 4090 junto a una GPU secundaria con 37-43 tok/s en tareas de codigo, lo que permite integrarlo en editores o pipelines de CI/CD sin depender de APIs externas.
- Analisis de documentos extensos: con una ventana de 524.288 tokens y KV en FP4, es adecuado para resumir o consultar repositorios completos, contratos largos o bases de conocimiento sin trocear el contexto.
- Generacion de matematicas y demostraciones tecnicas: el autor reporta 41-55 tok/s en cargas de matematicas, util para asistentes de investigacion que necesitan iterar sobre derivaciones.
- Edicion y reescritura de texto: con 52-56 tok/s en edicion y 22-29 tok/s en prosa, encaja en herramientas de correccion o reescritura por lotes.
- Servidor de inferencia autoalojado: el flag `--serve` y el prefill de hasta 1158 tok/s en prompts de 131K permiten montar un endpoint interno para un equipo pequeno con hardware de consumo.
- Investigacion sobre cuantizacion trellis y offload: el repositorio incluye scripts de reensamblado y metricas de calidad (NLL, top-1, KL), lo que lo hace util como referencia reproducible para estudiar cuantizacion EXL3 en MoE.
- Procesamiento multimodal de imagenes: el sidecar de vision habilitado con `--vision` permite tareas de descripcion o extraccion de informacion de imagenes en local.

## Benchmarks y rendimiento

El autor publica resultados sobre el conjunto 1017 API (238 casos, 20.376 posiciones) comparando este build con el XQ v4:

| Metrica | XQ-EXL3 | v4 |
|---|---:|---:|
| NLL | 0,7123 | 0,7182 |
| top-1 | 81,93 % | 82,17 % |
| dNLL emparejado (media +- se) | -0,0059 +- 0,0042 | - |
| KL frente a v4 | 0,085 | - |
| Acuerdo top-1 con v4 | 91,8 % | - |

Rendimiento de decodificacion (RTX 4090 + RTX 3060, 90 GB DDR4, Ryzen 7 5700X, prompts cortos, greedy):

| Configuracion | tok/s | ms/paso |
|---|---:|---:|
| Antes de optimizar | 13-16 | 100-150 |
| S4c (fallos EXL3 por PCIe) | 26,0-26,3 | 56-58 |
| + `STRATA_D3_DMA_STREAM` | 27,7-28,3 | 51-53 |
| + `STRATA_EXL3_COOP` | 29,7 | 48,6 |

Prefill en configuracion de serving (9K / 36K / 70K / 131K):

| Configuracion | 9K | 36K | 70K | 131K |
|---|---:|---:|---:|---:|
| Base | 372 | 517 | ~573 | - |
| Wide prompts | 435 | 788 | 836 | 866 |
| + `STRATA_KV_GATHER=1` | 463 | 807 | 931 | - |
| + `GGML_CUDA_FA512_NCOLS2=32` | 498 | 907 | 1014 | - |
| + `STRATA_INDEXER_NVIS=1` y `GGML_CUDA_MXFP4_WMMA=1` | 605 | 953 | 1134 | 1158 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada: no disponible de forma exacta; el modelo completo ocupa 136 GiB, de los cuales 37,4 GiB corresponden al GGUF y 99 GiB al blob de expertos EXL3 en disco. El ejemplo de ejecucion reparte expertos entre GPU (`--experts gpu`) y una segunda tarjeta (`--remote-device 1`).
- GPU recomendadas: el autor reporta funcionamiento en RTX 4090 + RTX 3060 con 90 GB de DDR4. No se especifican minimos oficiales.
- Cabe en GPU de consumo: si, segun el autor, en el par RTX 4090 + RTX 3060, con expertos enrutados residiendo parcialmente en disco NVMe.
- Opciones de despliegue: exclusivamente Xolotl (antes Strata-DSV4.1) desde el 14 de diciembre de 2026 sobre Strata. No es compatible con llama.cpp, Ollama ni LM Studio.
- Latencia y throughput: decodificacion de 29,7 tok/s con las optimizaciones activas; prefill de 605-1158 tok/s segun longitud de prompt y flags. El cuello de botella de decodificacion es la copia PCIe de aproximadamente 1,3 fallos de cache VRAM por llamada a capa; el de prefill, el barrido de expertos desde NVMe (aproximadamente 5 GB/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-XQ-EXL3 (este) | no disponible | 524.288 tokens | NLL 0,7123 en 1017 API; ~30 tok/s en 4090+3060 | MIT | Hugging Face, requiere Xolotl |
| DeepSeek-V4.1-Flash-1017 XQ v4 | no disponible | no disponible | NLL 0,7182; top-1 82,17 % | no disponible | Referenciado por el autor, 163 GB |
| DeepSeek-V4.1-Flash-1214 XQ-EXL3 | no disponible | no disponible | no disponible | MIT (segun el aviso del autor) | Anunciado para el 19-20 de diciembre de 2026 |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- No es compatible con llama.cpp, Ollama ni LM Studio: los expertos EXL3 son tensores tipo 254 que requieren el sidecar `.exl3` y el motor Xolotl.
- Requiere Xolotl desde el 14 de diciembre de 2026 o posterior; versiones anteriores carecen de las correcciones de `kv_gather`, `FA512` y de expulsion del drafter.
- El modelo es una edicion "uncensored": no aplica filtros de rechazo, lo que implica riesgo de generar contenido inapropiado o danoso en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- Idiomas soportados no disponibles, por lo que no se puede garantizar calidad multilingue.
- El rendimiento depende fuertemente del almacenamiento NVMe (aproximadamente 5 GB/s) y del ancho de banda PCIe; en configuraciones distintas las cifras del autor pueden no reproducirse.
- El repositorio ocupa 152,1 GB, lo que exige espacio en disco significativo y tiempo de descarga y reensamblado.
- Licencia MIT declarada, pero el modelo base y los creditos a exllamav3 y DeepSeek deben verificarse antes de uso comercial.
- El recuento de parametros no esta verificado y no se debe inferir el tamano a partir de los pesos.

## Enlaces
- Hugging Face: https://huggingface.co/IndrasMirror/DeepSeek-V4.1-Flash-1017-XQ-EXL3-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Siguiente version anunciada: https://huggingface.co/IndrasMirror/DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored
- Motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Documentacion tecnica del motor: https://github.com/Indras-Mirror/Xolotl/blob/main/docs/DEEPSEEK_V41.md
- Strata: https://github.com/Niko1221/Strata
- exllamav3: https://github.com/turboderp-org/exllamav3
