# Mia-AiLab/Qwen4-35B-A3B-EXL3-2.0bpw

## Resumen

Qwen4-35B-A3B-EXL3-2.0bpw es una cuantizacion integral del modelo Qwen4-35B-A3B del equipo Qwen, publicada por Mia-AiLab. Se trata de una version comprimida a 2,00 bits por peso (bpw) en las proyecciones enrutadas de los expertos, disenada para desplegar un modelo MoE de gran tamano en GPUs de consumo con 12-16 GB de VRAM. El checkpoint completo ocupa 53,21 GB en disco, pero solo 11,23 GB (10,46 GiB) residen en la GPU; el resto se reparte entre la tabla Engram PLE en RAM de host y el tower de vision en BF16.

El modelo base es un MoE multimodal (image-text-to-text) con 26.607.289.875 parametros totales segun los safetensors del repo (la denominacion comercial "35B-A3B" hace referencia a 35.000 millones totales y 3.000 millones activos, aunque el recuento real de pesos difiere). La cuantizacion emplea el formato EXL3 con codebook `mcg` y `out_scales=always`, manteniendo en BF16 exacto el tower de vision, los routers, las normas y las convoluciones, y aplicando 6 bpw a las capas densas y al `lm_head`.

Su relevancia actual radica en que permite ejecutar un modelo MoE multimodal con capacidades de tool calling, vision y razonamiento multi-paso en hardware de gama alta de consumo, con una degradacion medida frente al BF16 exacto de solo +0,31% en perplejidad agregada y un 91,79% de acuerdo Top-1 sobre 128.266 tokens de evaluacion en 11 dominios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (qwen4_moe) con atencion lineal, self-attention, indexador QSA, hyper-connections y MTP |
| Parametros totales | 26.607.289.875 (segun safetensors); denominacion comercial 35B-A3B |
| Parametros activos | 3B (aproximado, segun denominacion A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 2,00 bpw en expertos enrutados; 6 bpw en densas, shared_expert, PLE, lm_head y MTP denso; 8 bpw en hyper-connections; BF16 exacto en vision tower, routers, norms y conv1d |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), 128.641 tensores en 12 shards |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 40 capas MoE principales y 30.720 proyecciones enrutadas. Incorpora componentes poco habituales: atencion lineal (`linear_attn`), self-attention, un indexador QSA, un `shared_expert`, proyecciones PLE (Per-Layer Embedding) y hyper-connections. Ademas incluye un tower de vision para entrada image-text-to-text y un modulo MTP (Multi-Token Prediction) en `mtp.layers.0`, lo que sugiere decodificacion especulativa o prediccion multi-token en el entrenamiento original.

Sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se proporciona informacion en la model card de esta cuantizacion; habria que consultar la ficha de Qwen/Qwen4-35B-A3B. La innovacion tecnica destacable de esta publicacion es el esquema de cuantizacion EXL3 con codebook `mcg` y `out_scales=always`, que aplica 2,00 bpw exclusivamente a los expertos enrutados mientras preserva en BF16 exacto las partes sensibles (vision, routers, normas). Adicionalmente, la tabla Engram PLE de n-gramas (40,96 GB en 128 shards) se mantiene en RAM de host via memmap, y el checkpoint se verifico con paridad GPU empaquetada de 0,000000e+00.

## Capacidades

- Generacion de texto conversacional multi-turno, con variantes evaluadas para chat corto, chat multi-turno y chat general.
- Razonamiento matematico (dominio `math` evaluado con Top-1 del 93,27% frente a BF16).
- Generacion y edicion de codigo (`code`, `code_edit`, `code_agentic`), con Top-1 entre 91,89% y 94,99%.
- Tool calling y function calling, incluyendo llamadas paralelas (`tools_parallel`, Top-1 97,90%) y tool calling multi-paso (`tools_multistep`, Top-1 91,03%).
- Deteccion de no-llamada de herramientas (`tools_nocall`, Top-1 89,46%), relevante para agentes que deben decidir cuando no invocar una funcion.
- Capacidades de vision: pipeline image-text-to-text con tower visual en BF16 exacto.
- Razonamiento agentico multi-paso (`code_agentic`, Top-1 93,40%).
- Soporte de prediccion multi-token (MTP) integrado en el checkpoint.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de codigo en produccion: el modelo mantiene un Top-1 del 93,40% en `code_agentic` y 94,99% en `code_edit`, por lo que puede integrarse en pipelines de CI/CD o asistentes de refactorizacion que editan ficheros y ejecutan herramientas, con solo 10,46 GiB de VRAM.
- Automatizacion de tool calling en backends: con Top-1 del 97,90% en llamadas paralelas y 97,04% en llamadas simples, es adecuado para orquestadores que traducen lenguaje natural a invocaciones de API, incluyendo la decision de no llamar (`tools_nocall`, 89,46%).
- Atencion al cliente multimodal: al aceptar image-text-to-text y mantener calidad en chat multi-turno (`chat_multi`, Top-1 89,67%), puede gestionar conversaciones con capturas o documentos adjuntos en GPUs de 12-16 GB.
- Asistente de matematicas y analisis cuantitativo: Top-1 del 93,27% en `math` con perplejidad de 1,7385 frente a 1,6826 en BF16, util para tutoria o resolucion de problemas paso a paso en entornos con VRAM limitada.
- Despliegue en estaciones de trabajo con una sola GPU de consumo: al residir solo 10,46 GiB en GPU y delegar la tabla Engram PLE (40,96 GB) a RAM de host, permite servir un MoE multimodal en una RTX 4090 o similar sin multi-GPU.
- Evaluacion e investigacion de cuantizacion extrema: el checkpoint incluye metricas por dominio (KL, Top-1, PPL) frente a BF16, lo que lo convierte en referencia para estudiar el impacto de 2 bpw en tareas agenticas y multimodales.
- Prototipado de agentes multi-paso con vision: combinando `tools_multistep` y el tower visual, sirve para construir agentes que inspeccionan imagenes y encadenan llamadas a herramientas en entornos de desarrollo con presupuesto de VRAM ajustado.

## Benchmarks y rendimiento

Evaluacion retenida frente a BF16 exacto sobre 128.266 tokens de asistente en 11 dominios (datos de la model card):

| Dominio | KL asistente | Top-1 | PPL BF16 → EXL3 | Delta PPL |
|---|---|---|---|---|
| tools_parallel | 0,02265 | 97,90% | 1,3341 → 1,3323 | -0,13% |
| tools | 0,02957 | 97,04% | 1,3926 → 1,3868 | -0,42% |
| math | 0,05501 | 93,27% | 1,6826 → 1,7385 | +3,32% |
| code | 0,06050 | 91,89% | 2,4327 → 2,5007 | +2,80% |
| tools_multistep | 0,07609 | 91,03% | 2,4300 → 2,4116 | -0,75% |
| code_edit | 0,07700 | 94,99% | 1,8587 → 1,8338 | -1,34% |
| chat | 0,08298 | 89,78% | 2,8810 → 2,8786 | -0,08% |
| tools_nocall | 0,09541 | 89,46% | 2,7948 → 2,7860 | -0,32% |
| chat_multi | 0,09558 | 89,67% | 2,7967 → 2,8109 | +0,51% |
| chat_short | 0,10355 | 88,71% | 2,9523 → 2,9748 | +0,76% |
| code_agentic | 0,10620 | 93,40% | 2,4278 → 2,2527 | -7,21% |
| Overall | 0,07526 | 91,79% | 2,2999 → 2,3070 | +0,31% |

Comparativa interna de la serie EXL3 del mismo autor (misma evaluacion):

| Modelo | BPW enrutado | VRAM GPU | KL asistente | Top-1 |
|---|---|---|---|---|
| EXL3-2.0bpw (este) | 2,00 | 10,46 GiB | 0,07526 | 91,79% |
| EXL3-2.5bpw | 2,50 | 12,37 GiB | 0,04569 | 93,66% |
| EXL3-16GB | 2,67 | 12,99 GiB | 0,04855 | 93,38% |
| EXL3-3.0bpw | 3,00 | 14,71 GiB | 0,02743 | 95,25% |
| EXL3-3.5bpw | 3,50 | 16,64 GiB | 0,01987 | 95,97% |
| EXL3-24GB | 4,00 | 18,51 GiB | 0,01561 | 96,53% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores son metricas de fidelidad frente al BF16 del propio modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: 10,46 GiB de pesos en GPU (11,23 GB), mas overhead de cache KV y activaciones no cuantificado en la informacion disponible.
- RAM de host: necesaria para `embed_tokens` (1,02 GB) y la tabla Engram PLE n-gram (40,96 GB en 128 shards via memmap); se recomienda al menos 48-64 GB de RAM de sistema.
- GPU recomendadas: el autor indica objetivo de 12-16 GB de VRAM; encaja en RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB) y GPUs profesionales como A4000/A5000. En A100/H100 cabe con holgura pero no es el objetivo de diseno.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM (con margen para cache KV segun contexto).
- Opciones de despliegue: el autor cita TensorFold como motor de serving; el formato EXL3 requiere exllamav3 (converter y runtime). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM GPU | Calidad vs BF16 | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-2.0bpw | 26,6B (3B activos aprox.) | no disponible | 10,46 GiB | KL 0,07526 / Top-1 91,79% | Apache 2.0 |
| Qwen4-35B-A3B-EXL3-2.5bpw | 26,6B (3B activos aprox.) | no disponible | 12,37 GiB | KL 0,04569 / Top-1 93,66% | Apache 2.0 |
| Qwen4-35B-A3B-EXL3-3.0bpw | 26,6B (3B activos aprox.) | no disponible | 14,71 GiB | KL 0,02743 / Top-1 95,25% | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (BF16) | 26,6B (3B activos aprox.) | no disponible | no disponible (referencia) | linea base | Apache 2.0 |

No se dispone de datos de modelos de otros autores (por ejemplo, alternativas MoE multimodales de tamano similar) en la informacion proporcionada para una comparativa cruzada.

## Limitaciones y advertencias

- Cuantizacion agresiva a 2,00 bpw: aunque el KL agregado es bajo (0,07526), dominios como `code_agentic` (KL 0,10620) y `chat_short` (0,10355) muestran mayor divergencia; en `code` la perplejidad sube un 2,80% y en `math` un 3,32%.
- El checkpoint requiere 40,96 GB adicionales de RAM de host para la tabla Engram PLE; sin suficiente RAM el modelo no puede cargarse correctamente.
- Dependencia del ecosistema exllamav3 y del motor TensorFold; no hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Idiomas soportados no documentados en esta ficha; se desconoce el comportamiento fuera de los idiomas cubiertos por el modelo base.
- Longitud de contexto no disponible; no se puede garantizar el rendimiento en ventanas largas sin consultar la ficha del modelo base.
- Riesgo de alucinacion inherente al modelo base y potencialmente amplificado por la cuantizacion en tareas de codigo y matematicas.
- Sesgos conocidos: no documentados en la informacion proporcionada; deben asumirse los del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento de la cuantizacion en produccion.
- El numero de parametros reales (26,6B) difiere de la denominacion comercial (35B), lo que puede afectar a estimaciones de capacidad y coste.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 2.5bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.5bpw
- Variante 16GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-16GB
- Variante 3.0bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-3.0bpw
- Variante 3.5bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-3.5bpw
- Variante 24GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-24GB
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
- Herramienta exl3-fast-quant: https://github.com/MiaAI-Lab/exl3-fast-quant
- Motor de serving TensorFold: https://github.com/ashhart/TensorFold
- Perfil del autor: https://huggingface.co/Mia-AiLab
