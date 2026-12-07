# gizai/Inkling-2-Mini-Gizlang-Q4

## Resumen

Inkling-2-Mini-Gizlang-Q4 es un paquete cuantizado a 4 bits del modelo multimodal thinkingmachines/Inkling-2-Mini, publicado por gizai bajo licencia Apache-2.0. El modelo base es un transformer con arquitectura MoE "looped" (los mismos bloques se visitan repetidamente, 48 visitas de capa en total) con 26.270.601.600 parametros totales y 3.4B parametros activos por paso, ademas de un codificador de vision ViT nativo. Esta version empaqueta los pesos en el formato propietario gizlang.llm.2 (codebook de 4 bits) y anade el drafter especulativo incoai/Inkling-2-Mini-DFlash2, reduciendo el checkpoint original de ~20,2 GB a 15,54 GB.

El problema que resuelve es el de desplegar un modelo MoE multimodal de 26B en GPUs de consumo (16-24 GB) sin el sobrecoste de desquantizacion del checkpoint NVFP4/MXFP8/BF16 original en GPUs no Blackwell. Segun el autor, la conversion preserva la precision de razonamiento del modelo original y acelera la decodificacion un 60% en hardware AMD gracias a la decodificacion especulativa integrada.

La relevancia actual radica en su runtime `giz`: un binario unico de 66 MB, sin dependencias de Python, PyTorch ni CUDA toolkit, con APIs compatibles con OpenAI y Anthropic, soporte MCP y modo vision. Es una propuesta de inferencia local "zero-dependency" que compite con llama.cpp u Ollama, aunque con la salvedad de que el binario es de codigo cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE "looped" (visitas de capa repetidas, 48 layer visits) con codificador de vision ViT nativo |
| Parametros totales | 26.270.601.600 (26,4B) |
| Parametros activos | 3.4B por paso |
| Longitud de contexto | Hasta 65.536 tokens (flag `--context 65536` en RTX 4090/5090); 16.384 en GPUs de 16 GB; 32.768 en AMD ROCm |
| Tipos de cuantizacion | Q4 codebook (gizlang.llm.2), 4 bits; el modelo base usa NVFP4/MXFP8/BF16 mixto |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | gizlang.llm.2 (codebook 4-bit); tags indican safetensors y modelopt/8-bit en el repo |
| Tamano del paquete | 15,54 GB |
| Modalidad | Image-text-to-text (vision-language) |
| Runtime | Binario `giz` propietario (66 MB), Linux/macOS/Windows |
| APIs | OpenAI Chat Completions, OpenAI Responses, Anthropic Messages, MCP |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con una innovacion estructural denominada "looped": el mismo conjunto de bloques se reutiliza en multiples visitas de capa (48 en total), lo que incrementa la profundidad efectiva sin multiplicar el numero de parametros. Solo 3.4B parametros estan activos por token sobre un total de 26.4B, lo que reduce el coste computacional de la inferencia. Incluye un codificador de vision ViT nativo para entrada de imagenes, lo que lo convierte en un modelo vision-language.

Esta version concreta no aporta informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; esos datos corresponden al modelo base thinkingmachines/Inkling-2-Mini y no se detallan en la informacion disponible. La innovacion tecnica de este paquete es doble: (1) la conversion al codebook de 4 bits gizlang.llm.2, que reduce el tamano un 23% y evita la desquantizacion software en GPUs no Blackwell; y (2) la integracion del drafter especulativo DFlash2 de incoai, que permite decodificacion por bloques con hasta 6,11 tokens por paso en codigo Python y multiplicadores de 2,0-2,8x citados en H200 con SGLang BF16.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo "thinking" (etiquetas think) y parametro `reasoning_effort` en la API.
- Codigo: generacion y depuracion, con decodificacion especulativa optimizada para Python (hasta 6,11 tok/step).
- Matematicas: el autor reporta 6/6 en AIME y 62/67 en un examen interno multi-dominio.
- Vision: pipeline image-text-to-text con ViT nativo; la API OpenAI acepta imagenes.
- Tool calling / function calling en las APIs OpenAI y Anthropic.
- Soporte de agentes y razonamiento multi-paso; integracion MCP.
- Capacidades multilingues: ingles, chino, coreano, japones y otros.
- Compatibilidad drop-in con OpenAI Chat Completions, OpenAI Responses y Anthropic Messages (permite apuntar Claude Code al GPU local).
- Gestion de VRAM: "VMM Sleep" para liberar VRAM instantaneamente.

## Casos de uso

- Asistente de codigo local en estacion de trabajo: con 15,54 GB cabe en una RTX 4090 y ofrece ~200-237 tok/s en codigo, suficiente para autocompletado y generacion interactiva sin enviar codigo a la nube.
- Agente de desarrollo integrado en Claude Code: mediante `ANTHROPIC_BASE_URL` apuntando al servidor local, el modelo actua como backend de un agente de codigo con tool calling y MCP, manteniendo el codigo en local.
- Atencion al cliente multimodal: el modelo procesa imagenes (capturas, documentos) y texto en conversaciones multi-turno con contexto de hasta 65K tokens y TTFT cacheado de 196 ms en AMD.
- Analisis de documentos con imagenes: extraccion y razonamiento sobre capturas o diagramas gracias al codificador ViT y al contexto largo.
- Despliegue en hardware AMD (Strix Halo): con ROCm/HIP alcanza 47,7 tok/s, lo que habilita inferencia local en portatiles/workstations sin GPU NVIDIA.
- Procesamiento por lotes en GPUs de 16 GB: con `--slots 2 --context 16384 --kv 4` se puede servir en RTX 4070 Ti SUPER/4080/5070 Ti para tareas de clasificacion, resumen o extraccion.
- Razonamiento matematico verificado: util para pipelines que requieren respuestas con alta precision en AIME/GSM8K en local, con temperatura 0 y effort medio.

## Benchmarks y rendimiento

| Metrica | RTX 4090 (Q4 + DFlash2) | AMD Radeon 8060S (ROCm) | H200 (SGLang BF16, referencia externa) |
|---|---|---|---|
| Decodificacion codigo/mates | ~200-237 tok/s (hasta 6,11 tok/step en Python) | 47,7 tok/s (+60% vs 29,8 tok/s NVFP4) | 2,0-2,8x speedup (GSM8K 4,96 / HumanEval 4,80 tok/step) |
| Decodificacion mediana mixta | 174 tok/s (vs 150 tok/s sin drafter) | 40,7 tok/s (sin drafter) | no disponible |
| Prefill | 2.250-3.088 tok/s (8K-16K); 2.843 tok/s (32K) | 862-882 tok/s (1K) | no disponible |
| TTFT multi-turno cacheado | no disponible | 196 ms | no disponible |
| Precision AIME | 6/6 | no disponible | no disponible |
| Examen interno multi-dominio | 62/67 | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval o GSM8K absolutos en la informacion disponible; solo se citan tasas de aceptacion del drafter y el examen interno del autor.

## Requisitos de hardware

- VRAM estimada: 15,54 GB de pesos; con contexto 65.536 y `--slots 8` requiere 24 GB; con contexto 16.384 y `--slots 2` cabe en 16 GB.
- GPUs recomendadas: RTX 4090 / 5090 (24 GB) para maxima velocidad; RTX 4070 Ti SUPER / 4080 / 5070 Ti (16 GB) con contexto reducido; H200 para referencia BF16 con SGLang.
- AMD: Radeon 8060S (Strix Halo, gfx1151) con 32+ GiB UMA y ROCm/HIP.
- Cabe en GPU de consumo: si, en 16-24 GB NVIDIA y en APUs AMD con UMA suficiente.
- Despliegue: runtime `giz` (binario propietario) via `npm install -g @gizai/cli` o instalador directo; APIs OpenAI/Anthropic/MCP. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este formato gizlang.llm.2.
- Latencia y throughput: ver tabla de benchmarks; TTFT cacheado de 196 ms en AMD; prefill de 2.843 tok/s a 32K en RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Gizlang-Q4 | 26,4B | 3.4B | 65.536 | Apache-2.0 | gizlang.llm.2 (4-bit) | Runtime propietario `giz`, DFlash2 integrado, vision |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B | 3.4B | no disponible | Apache-2.0 | NVFP4/MXFP8/BF16 (~20,2 GB) | Requiere stack Python/PyTorch; mas lento en no-Blackwell |
| incoai/Inkling-2-Mini-DFlash2 | drafter | no disponible | no disponible | no disponible | no disponible | Drafter especulativo para el base; referencia H200 con SGLang |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El runtime `giz` es un binario propietario de codigo cerrado; aunque el autor declara cero telemetria y verificacion SHA-256, no es auditable como software libre.
- El formato gizlang.llm.2 no es estandar: no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y ata el despliegue al runtime del autor.
- Los benchmarks de rendimiento son mediciones del propio autor con metodologia declarada (temperatura 0, effort medio, suites de 8 y 4 prompts); no son comparaciones independientes.
- No hay datos publicados de MMLU, HumanEval o GSM8K absolutos; el rendimiento en tareas fuera de las suites citadas es desconocido.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo LLM, puede generar contenido incorrecto, especialmente en contextos largos.
- Idiomas soportados limitados a en, zh, ko, ja y multilingual; el castellano no figura explicitamente, por lo que la calidad en espanol no esta garantizada.
- El contexto maximo de 65.536 solo es alcanzable en GPUs de 24 GB con `--slots 8`; en 16 GB se reduce a 16.384.
- El modelo base puede tener sus propias limitaciones y sesgos no documentadas aqui; consultar la model card de thinkingmachines/Inkling-2-Mini.
- La licencia Apache-2.0 permite uso comercial, pero el binario `giz` tiene su propia licencia no especificada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Inkling-2-Mini-Gizlang-Q4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Instalador y releases del runtime: https://gizstack.com/ai/releases
- Instalador Linux/macOS: https://gizstack.com/ai/install
- Instalador Windows: https://gizstack.com/ai/install.ps1
