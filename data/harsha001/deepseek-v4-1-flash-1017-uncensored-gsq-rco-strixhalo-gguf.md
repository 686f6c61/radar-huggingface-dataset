# Harsha001/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-StrixHalo-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-StrixHalo-GGUF es una cuantización GGUF de muy bajo bit de un modelo base de DeepSeek (familia V4.1-Flash, checkpoint de octubre de 2026), publicada por el usuario Harsha001. El objetivo del proyecto no es ofrecer una versión fiel del modelo original, sino una variante "uncensored" (con los rechazos eliminados mediante ablación) y comprimida de forma agresiva para que un modelo de arquitectura MoE de gran tamaño pueda ejecutarse íntegramente en una única APU AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada, apuntando a una ventana de contexto de 64K.

La técnica central es la poda selectiva de expertos (expert pruning): en cada capa se conservan solo los expertos más útiles, cuantizados a 1-2 bits con tipos propietarios ROCmIQ/GSQ-RCO, de modo que aproximadamente 97 GiB residen en memoria de GPU mientras una tabla de lookup de 110 GB (Engram) permanece en SSD y se lee bajo demanda. El repositorio incluye además un drafter de decodificación especulativa (DStrix) opcional.

Es relevante porque demuestra una vía práctica para ejecutar modelos MoE fronterizos en hardware de consumo/edge (AMD Strix Halo) mediante cuantización extrema, decodificación especulativa y offload selectivo a disco. La model card advierte de que este checkpoint (1017) es antiguo y remite a una versión posterior (1214) que añade visión y un drafter actualizado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (con tabla Engram de lookup de 110,6 GB y drafter MTP opcional) |
| Parámetros totales | no disponible (el recuento del Hub no está verificado y no debe inferirse de los pesos) |
| Parámetros activos | no disponible |
| Longitud de contexto | 64K (objetivo declarado, `-c 65536`) |
| Tipos de cuantización | ROCmIQ1_S (gate/up) + ROCmIQ2_XXS (down), ~1,73 bit; GSQ-RCO IQ1_M, ~1,75 bit; IQ2_XXS_ROCMIQ, Q4_0_STRIX, Q8_0_ROCMFPX para el drafter |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (4 shards: 3 de modelo + 1 de tabla Engram de 110,6 GB) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1017, un transformer de mezcla de expertos (MoE). Sobre ese checkpoint, el autor aplica ablación para eliminar rechazos, poda de expertos (se conservan 312 de 384 en el build IQ1_S_ROCMIQ-E312 y 320 de 384 en IQ1_M-E320) y cuantización de muy bajo bit con tipos ROCmIQ y GSQ-RCO, orientados a Vulkan/ROCm en GPU AMD. La tabla Engram (110,6 GB) se mantiene fuera de la VRAM y se consulta bajo demanda desde NVMe mediante las opciones `-lm dio -lzm on` del fork ROCmFPX de llama.cpp.

No se dispone de datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información proporcionada. La innovación destacable es el binomio poda de expertos + cuantización de 1-2 bits + offload de la tabla Engram a SSD, junto con decodificación especulativa mediante el drafter DStrix (MTP), que acepta entre el 55,5 % y el 56,1 % de tokens redactados (unos 2,65 tokens por pasada del modelo principal).

## Capacidades

- Generación de texto con razonamiento extenso (modo thinking: el modelo puede planificar largamente antes de responder).
- Decodificación especulativa con drafter MTP opcional (DStrix) para acelerar la inferencia.
- Ejecución en una única APU Strix Halo con 128 GB de memoria unificada y ~97 GiB en GPU.
- Variante "uncensored" (abliteración) que reduce los rechazos del modelo original.
- Soporte de plantilla Jinja (`--jinja`) para chat.
- Visión: no incluida en este checkpoint 1017 (sí en la versión 1214).
- Tool calling / function calling y soporte de agentes: no documentado en la información disponible.
- Idiomas: no disponible.

## Casos de uso

- Inferencia local de un MoE grande en un equipo Strix Halo: el modelo permite ejecutar un DeepSeek V4.1-Flash cuantizado a ~1,7 bits con 64K de contexto en 128 GB de memoria unificada, útil para desarrolladores que quieren un modelo fronterizo sin GPU dedicada de datacenter.
- Investigación en cuantización extrema: la poda de 312/384 expertos y los tipos ROCmIQ/GSQ-RCO sirven como banco de pruebas para medir degradación (KL 0,524 frente al modelo completo) y comparar estrategias de compresión.
- Evaluación de decodificación especulativa: el drafter DStrix (4,8 GB en IQ2_XXS_ROCMIQ) permite estudiar la tasa de aceptación de tokens (~56 %) y el rendimiento efectivo en hardware integrado.
- Prototipado de asistentes sin filtros: la ablación reduce rechazos, adecuada para entornos de investigación controlados donde se quiere analizar el comportamiento del modelo sin capas de seguridad.
- Despliegue con llama-server: el fork ROCmFPX expone una API compatible con endpoints, integrable en pipelines internos de generación de texto.
- Análisis de arquitecturas con memoria externa: la tabla Engram en SSD ilustra patrones de offload selectivo aplicables a otros modelos MoE de gran tamaño.

## Benchmarks y rendimiento

Calidad frente al modelo completo (wikitext-2, 32 chunks de 2048 tokens, CPU; menor divergencia KL es mejor):

| Build | Divergencia KL | Mismo token top | Perplejidad |
|---|---|---|---|
| IQ1_S_ROCMIQ-E312 | 0,524 ± 0,006 | 78,4 % | 3,43 |
| IQ1_M-E320 | 0,550 ± 0,006 | 77,7 % | 3,54 |
| Modelo completo (Infatoshi, MXFP4 nativo) | - | - | 2,28 |

Drafter DStrix con IQ1_S_ROCMIQ-E312 como modelo principal (6 prompts fijos, greedy, CPU): los tres ficheros aceptan entre el 55,5 % y el 56,1 % de tokens redactados (frente al 56,0 % del drafter original), aproximadamente 2,65 tokens por pasada del modelo principal. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~97,3 GiB en GPU para el modelo (unos 102 GiB con el drafter), más la tabla Engram de 110,6 GB en SSD NVMe.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada; el autor indica que el build E312 no se ha confirmado aún en GPU Strix Halo.
- GPU de consumo: no cabe en GPUs consumer discretas tipo RTX 4090 (24 GB); está pensado para APUs con memoria unificada grande.
- Opciones de despliegue: fork ROCmFPX de llama.cpp (compilación con `-DGGML_VULKAN=ON`), usando `llama-server`, `llama-cli` o `llama-bench`; upstream llama.cpp no soporta DeepSeek-V4.1 todavía.
- Ajustes de memoria: `-lm dio -lzm on` para dejar la tabla Engram en SSD; evitar `-lm mmap` en builds anteriores al commit `1901e9d51` por riesgo de cuelgue del driver en GPU integrada.
- Latencia y throughput: no disponibles; el autor solo reporta la tasa de aceptación del drafter.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DeepSeek-V4.1-Flash-1017 Uncensored StrixHalo GGUF) | no disponible (MoE, 312/384 expertos) | 64K | KL 0,524 vs completo; ppl 3,43 | MIT | Hugging Face (GGUF) |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | ppl 2,28 (MXFP4 nativo) | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1214 Uncensored (versión posterior del mismo autor) | no disponible | 64K | KL 0,478 vs completo | MIT | Hugging Face (GGUF) |

## Limitaciones y advertencias

- Es un checkpoint obsoleto: el autor recomienda descargar la versión 1214, que añade visión y un drafter más pequeño (4,0 GB) y con menor KL (0,478 frente a 0,524).
- La cuantización a ~1,7 bits degrada notablemente la calidad: perplejidad 3,43 frente a 2,28 del modelo completo y solo un 78,4 % de coincidencia en el token top.
- La ablación para eliminar rechazos puede aumentar el riesgo de respuestas inapropiadas o alucinaciones; requiere supervisión en producción.
- El build E312 no está confirmado en GPU Strix Halo real; el autor pide a los usuarios que compartan resultados.
- Requiere el fork ROCmFPX de llama.cpp (builds concretos: `bb36a5fdb` o posterior para E312; `5442b0714` o posterior para el drafter); upstream no soporta aún DeepSeek-V4.1.
- La tabla Engram debe residir en un SSD NVMe rápido; el uso de `-lm mmap` en builds antiguos puede colgar el driver de GPU integrada.
- Con el modo thinking activado, el modelo puede planificar largamente antes de responder; conviene ampliar el presupuesto de tokens.
- Idiomas soportados y datos de entrenamiento no disponibles; la licencia MIT del repo de cuantización no aclara necesariamente los términos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-StrixHalo-GGUF
- Versión posterior (1214): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
- Foro de discusión de la 1214: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF/discussions
- Fork ROCmFPX de llama.cpp: https://github.com/HV3002/ROCmFPX
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Papers referenciados en tags: arxiv:2604.18556 y arxiv:2605.00649
