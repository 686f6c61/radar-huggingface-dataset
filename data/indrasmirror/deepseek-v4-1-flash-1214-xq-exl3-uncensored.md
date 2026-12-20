# IndrasMirror/DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored es una cuantización mixta de precisión del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario IndrasMirror. El modelo base es un transformer MoE de DeepSeek con 40 capas y 384 expertos enrutados por capa, contexto de 1M de tokens y licencia MIT. Esta versión redistribuye el peso en un conjunto de ficheros GGUF más un sidecar de expertos EXL3 (formato trellis de exllamav3), con un total de 126 GiB de pesos, pensado para ejecutarse en una máquina con RTX 4090 + RTX 3060 mediante el motor Xolotl.

La cuantización asigna precisión por experto según la sensibilidad medida en el modelo padre: 12.861 expertos enrutados se almacenan como EXL3 (trellis con profundidad de codebook mixta y codebook `mul1`), 1.512 como XQ ternario/2-bit/3-bit ajustados con GPTQ sobre la calibración de 1214, y el resto permanece en MXFP4 nativo. Las capas densas se sirven en Q8_0 y se recuantizan a q6_K al cargar. El autor reporta una reducción aproximada del 23 % en el error modelado frente a un mapa solo EXL3 a 125 GiB.

La versión incorpora además un LoRA de abliteration (rank 2) cargado en tiempo de ejecución para eliminar rechazos, tablas Engram en IQ4_NL con un hot set de 2 GiB, un sidecar MTP/vision en Q2_K y un tokenizer propio. No es un GGUF compatible con llama.cpp, Ollama ni LM Studio: requiere Xolotl.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Engram (40 capas x 384 expertos enrutados por capa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (contexto del modelo base; el ejemplo de ejecución usa `--ctx 524288`) |
| Tipos de cuantizacion | Mixta: EXL3 trellis (tipo 254) para 12.861 expertos, XQ ternario/2-bit/3-bit para 1.512 expertos, MXFP4 nativo para el resto, Q8_0 denso recuantizado a q6_K al cargar, IQ4_NL para tablas Engram, Q2_K para sidecar MTP/vision |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (4 partes, 39,0 GiB) + sidecar `.exl3/experts.exl3` (10 partes, 96,4 GiB) + tablas Engram IQ4_NL (105,0 GiB) + `rank-1214.bin` + sidecar MTP/vision Q2_K (5,27 GiB) + LoRA de abliteration (6,3 MB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek con 40 capas y 384 expertos enrutados por capa, e incorpora mecanismo Engram (tablas de memoria asociativa) y una ventana de contexto de 1M de tokens. La versión 1214 mantiene la misma arquitectura que la 1017 pero actualiza los pesos: según el autor, todos los expertos enrutados comparados cambiaron, por lo que la calibración, el análisis de sensibilidad, la sonda y la asignación de precisión se rehicieron para 1214. El cambio de numeración en atención (`wo_a` redondeado a FP8) está incluido en el motor y activado por el GGUF.

La cuantización se realizó asignando precisión por experto según el daño medido (sensibilidad de gradiente sobre el padre 1214). Los expertos EXL3 usan el formato trellis de exllamav3 con codebook de profundidad mixta y codebook `mul1`; los expertos XQ se ajustaron con GPTQ sobre la calibración de 1214 (no round-to-nearest). Las capas densas se sirven en Q8_0 y se recuantizan a q6_K al cargar (`STRATA_DENSE_REQUANT=q6_K`). El autor reporta que la solución mixta tiene aproximadamente un 23 % menos de error modelado que un mapa solo EXL3 a 125 GiB. El LoRA de abliteration (rank 2, de mrfakename / Lucid, MIT) se carga en tiempo de ejecución con `--lora`, de modo que el des-censurado se puede activar o desactivar sin recuantizar. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en contexto largo (hasta 1M tokens en el modelo base).
- Capacidad de código y tareas de ingeniería de software: el autor cita SWE-sweep 13.1 y Terminal-Bench 4.1 61.1 para 1214.
- Razonamiento matemático: el autor cita THU-ResearchMath 65.7 para 1214.
- Uso de herramientas y llamadas a funciones en paralelo (parallel tool calls), según la model card del base.
- Capacidades de agente y razonamiento multi-paso: OSWorld V2.1 83.3 para 1214.
- Capacidades de visión mediante el sidecar `V41-MTP-Vision-1214.Q2_K.gguf`, que actúa como mmproj y como `STRATA_SERVE_DSPARK`.
- Modo de razonamiento con etiquetas think (mencionado en la model card al reportar rechazos del LoRA en chat y think).
- Multilingüe: no disponible (el campo de idiomas no está informado).
- Des-censurado en tiempo de ejecución mediante LoRA de abliteration: el autor reporta 0/100 rechazos en chat y 0/100 en think, frente a 99/100 y 3/100 del base.

## Casos de uso

- Agentes de ingeniería de software: el modelo puede ejecutar tareas multi-paso con llamadas a herramientas en paralelo y contexto de hasta 1M tokens, adecuado para pipelines de CI/CD y resolución de issues sobre repositorios grandes.
- Automatización de tareas de escritorio y navegador: con OSWorld V2.1 83.3 en el base, encaja en agentes que controlan aplicaciones y flujos de trabajo de oficina.
- Investigación matemática asistida: con THU-ResearchMath 65.7 en el base, sirve para demostraciones y razonamiento simbólico de varios pasos.
- Atención al cliente multi-turno con contexto largo: la ventana de 1M tokens permite mantener historiales extensos y documentación de producto en el mismo prompt.
- Análisis de documentos e imágenes: el sidecar de visión permite procesar capturas y diagramas junto con texto en un mismo flujo.
- Despliegue en hardware de consumo: con 126 GiB de pesos repartidos entre RTX 4090 y RTX 3060 mediante Xolotl, es una opción para entornos de investigación sin acceso a GPUs de datacenter.
- Evaluación de cuantizaciones: el modelo sirve como caso de estudio de asignación mixta de precisión por experto con métricas de NLL, KL y acuerdo top-1 frente a la API.
- Generación de código sin restricciones de contenido: el LoRA de abliteration permite desactivar rechazos en aplicaciones donde el filtrado del modelo base es un obstáculo.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a la API de 1214 (238 casos, 20.372 posiciones) y de velocidad en RTX 4090 + RTX 3060:

| Metrica | Valor |
|---|---|
| NLL (API set) | 0,7217 |
| Acuerdo top-1 con el token de la API | 80,99 % |
| Solapamiento con el top-20 de la API | 0,8042 |
| KL (API top-20 ‖ modelo) | 0,42805 |
| `--ppl` p9k, filas 8000:9000: NLL / top-1 | 2,4171 / 51,70 % |
| Denso EXL3 K5 vs q6_K: API NLL / KL(api) / KL(ppl) | 0,7188 / 0,00685 / 0,099666 |
| Denso EXL3 K6 vs q6_K: API NLL / KL(api) / KL(ppl) | 0,7227 / 0,00595 / 0,102513 |
| Gauntlet v3-small | 4,50 (4/6/6; API 1214 4,50) |
| LoRA de abliteration, rechazos chat / think (/100) | 0/100 / 0/100 (base 99/100 / 3/100) |
| Gauntlet v3-small con el LoRA | 4,50 |

Velocidad de decodificación (prompts cortos, greedy, RTX 4090 + RTX 3060, configuración de servicio 1214):

| Variante | tok/s |
|---|---:|
| Plain (denso q6_K) | 28,68 |
| + denso EXL3 K5 | 28,61 |
| + denso EXL3 K6 | 29,05 |
| + LoRA de abliteration | 29,32 |

Métricas del modelo base 1214 citadas por el autor (comparadas con 1017): Terminal-Bench 4.1 61,1 (1017: 39,2), SWE-sweep 13,1 (4,9), OSWorld V2.1 83,3 (74,9), THU-ResearchMath 65,7 (42,7).

## Requisitos de hardware

- VRAM estimada: 126 GiB de pesos según el autor (39,0 GiB GGUF + 96,4 GiB sidecar EXL3 + 105,0 GiB tablas Engram IQ4_NL + 5,27 GiB sidecar MTP/vision + 122.880 B de rank + 6,3 MB de LoRA). El hot set Engram de 2 GiB se carga aparte.
- GPU recomendadas: el autor valida con RTX 4090 + RTX 3060 en modo mixto cliente; no se especifican otras configuraciones.
- Cabe en GPU de consumo: sí, según el autor, en una máquina con RTX 4090 + RTX 3060 (reparto de pesos y expertos entre ambas).
- Opciones de despliegue: exclusivamente Xolotl (motor de Indras-Mirror) con `ds41_generate`. No es compatible con llama.cpp, Ollama ni LM Studio, porque la mayoría de expertos enrutados son tensores EXL3 trellis (tipo 254) en un sidecar.
- Latencia y throughput: 28,68 tok/s en decodificación con prompts cortos y greedy en RTX 4090 + RTX 3060; con LoRA de abliteration, 29,32 tok/s.
- Flags de ejecución relevantes: `STRATA_WIDE_PROMPT=1`, `STRATA_KV_GATHER=1`, `GGML_CUDA_FA512_NCOLS2=32`, `STRATA_INDEXER_NVIS=1`, `GGML_CUDA_MXFP4_WMMA=1`, `--ctx 524288`, `--kv-fp4`, `--prompt-batch 32768`, `--serve`, `--remote-device 1`, `--vision`. El motor activa automáticamente las rutas EXL3 (S4c, `STRATA_D3_DMA_STREAM`, `STRATA_EXL3_COOP`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | 1M | Terminal-Bench 4.1 61,1; SWE-sweep 13,1; OSWorld V2.1 83,3; THU-ResearchMath 65,7 | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017 (base anterior) | no disponible | 1M | Terminal-Bench 4.1 39,2; SWE-sweep 4,9; OSWorld V2.1 74,9; THU-ResearchMath 42,7 | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored (esta versión) | no disponible | 1M (config de ejemplo 524288) | NLL 0,7217; acuerdo top-1 80,99 %; Gauntlet v3-small 4,50; 28,68 tok/s en RTX 4090 + RTX 3060 | MIT | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Requiere el motor Xolotl: no funciona con llama.cpp, Ollama ni LM Studio, porque los expertos EXL3 residen en un sidecar en formato trellis (tipo 254) que esos motores no interpretan.
- El LoRA de abliteration elimina rechazos (0/100 en chat y think) y puede generar contenido inapropiado; el autor indica que se puede desactivar con `--lora` o no cargarlo, pero su uso conlleva responsabilidad sobre el filtrado.
- La cuantización introduce degradación medible: NLL 0,7217 y acuerdo top-1 del 80,99 % frente a la API, con KL de 0,42805 en el top-20; no es equivalente al modelo base en fidelidad.
- El tamaño total de pesos (126 GiB) exige un reparto entre varias GPUs; el autor solo valida RTX 4090 + RTX 3060 y no documenta otras configuraciones.
- Los idiomas soportados no están informados en la ficha; no se puede garantizar cobertura multilingüe.
- Los parámetros totales y activos no están disponibles; no se debe inferir tamaño de pesos ni VRAM a partir del recuento de parámetros sin verificar.
- El modelo base tiene ventana de 1M tokens, pero la configuración de ejemplo usa `--ctx 524288`; el rendimiento con contexto completo no está medido en la información disponible.
- Las métricas de benchmarks del base 1214 están citadas por el autor a partir de la model card de DeepSeek, no verificadas de forma independiente en esta ficha.
- El sidecar MTP/vision está en Q2_K, una cuantización agresiva que puede degradar la calidad de visión.
- El modelo se publica con licencia MIT, pero el LoRA de abliteration tiene su propia licencia MIT de mrfakename / Lucid; conviene revisar ambas antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/IndrasMirror/DeepSeek-V4.1-Flash-1214-XQ-EXL3-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Repositorio de exllamav3 (formato EXL3): no disponible en la información proporcionada
- Paper de DeepSeek-V4.1: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
