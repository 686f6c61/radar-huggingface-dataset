# kim2548TH/SubMoE-Inkling-GGUF

## Resumen

SubMoE-Inkling-GGUF es una colección de pesos cuantizados en formato GGUF derivados del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario kim2548TH. Se trata de una variante de tipo Mixture of Experts con arquitectura de transformer con bucles (looped transformer) y un mecanismo adicional de memoria condicional ("Engram") que se carga desde RAM y aplica una compuerta dispersa sobre el modelo. El modelo tiene 26.070.390.272 parámetros totales según los metadatos del Hub y se distribuye en ficheros de entre 7,16 GB y 7,98 GB, lo que permite ejecutarlo en GPUs de 8 GB con llama.cpp estándar.

La propuesta técnica gira alrededor de dos innovaciones: la poda de expertos con destilación de router (Router KD) para reducir el tamaño del checkpoint, y la memoria Engram, un fichero externo de 2,17 GB que se mantiene en RAM y aporta conocimiento adicional (especialmente en tailandés) con un coste de VRAM de 10-13 MiB. Los ficheros incluidos combinan diferente nivel de poda de expertos (-18,75 % en la variante Lite, -25 % en UltraLite) con el objetivo declarado de conservar capacidad de razonamiento, código, tool calling y multilingüismo inglés-tailandés.

La relevancia práctica es la combinación de un modelo MoE de más de 26 mil millones de parámetros en un fichero de menos de 8 GB, desplegable en GPUs de consumo y compatible con llama.cpp, Ollama y LM Studio sin parches en la mayoría de variantes. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformer con bucles (looped transformer), con memoria condicional Engram externa |
| Parámetros totales | 26.070.390.272 (26,07 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | Hasta 16 384 tokens documentados en 8 GB; 64K y 124K sugeridos con caché de MoE y offload; no se especifica el máximo nativo del modelo base |
| Tipos de cuantización | GGUF (variantes K104, K108, K96); cuantización de KV cache con q4_0 |
| Idiomas soportados | Inglés (en), tailandés (th), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + fichero `.engram` separado para la memoria condicional |

Variantes publicadas:

| Fichero | Tamaño | VRAM (4K) | llama.cpp estándar |
|---|---:|---:|:---:|
| SubMoE-Inkling-v1.gguf | 7,98 GB | 7 724 MiB | Sí |
| SubMoE-Inkling-v2-memory.engram | 2,17 GB (RAM) | +10-13 MiB | Necesita parche b13385 |
| SubMoE-Inkling-v2-Lite-K104.gguf | 7,65 GB | 7 413 MiB | Sí |
| SubMoE-Inkling-v2-K108.gguf | 7,90 GB | 7 649 MiB | Sí |
| SubMoE-Inkling-v2-UltraLite-K96.gguf | 7,16 GB | 6 941 MiB | Sí |
| SubMoE-Inkling-v1-memory.engram | 2,17 GB (RAM) | +13 MiB | Necesita parche b13385 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer en bucle (looped transformer) con capas de mezcla de expertos, según las etiquetas del modelo. Las variantes publicadas introducen dos modificaciones sobre el checkpoint de thinkingmachines/Inkling-2-Mini: poda de expertos con destilación de router (Router KD), que elimina entre el 18,75 % y el 25 % de los expertos según variante manteniendo el comportamiento del router original mediante destilación, y una memoria condicional "Engram" almacenada en un fichero separado de 2,17 GB que se evalúa mediante una compuerta con umbral configurable (`--engram-gate-threshold`, por defecto 0,25) y cuyo resultado se inyecta en el cómputo del modelo. El modelo v1 incorpora además un LoRA de atención fine-tuneado ya fundido en los pesos.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, el detalle de capas o el número de bucles del transformer. Tampoco se describe la metodología de RLHF o DPO empleada durante el preentrenamiento o el ajuste del modelo base. Sí se menciona una "Cross-Tokenizer Qwen4-FP8 RAM Engram", que sugiere que el fichero de memoria se construyó a partir de pesos o representaciones de un modelo Qwen4 en FP8 y se adapta mediante un mapeo entre tokenizadores distintos.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y matemáticas: el autor reporta 97,0 % en GSM8K y 97,50 % en la variante K108.
- Generación y finalización de código: etiqueta coding; resultados de HumanEval en la tabla de benchmarks del autor.
- Tool calling y function calling: etiqueta tool-calling; el autor reporta 89,00 % en BFCL de 300 ítems en la v1 y 89,33 % en Qwen4-35B-A3B.
- Uso como agente y razonamiento multi-paso: etiqueta agent; 98,0 % en el test Thai Agent con la memoria Engram activada.
- Multilingüismo inglés y tailandés: capacidades reforzadas en tailandés mediante la memoria Engram; se reporta una mejora de +6,0 pp en ThaiExam.
- Modo de razonamiento con presupuesto controlado: compatible con `--reasoning-format deepseek` y `--reasoning-budget` en llama-server (etiquetas think).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).

## Casos de uso

- Despliegue en portátil o GPU de consumo: con 7,16-7,98 GB de fichero y 6 941-7 724 MiB de VRAM a 4K, el modelo cabe en una RTX 3050 Ti de 4 GB mediante offload de capas a CPU y caché de MoE (`--moe-cache-mib`, `--moe-cache-cpu-share 0.90`), y en GPUs de 8 GB al 100 % en GPU. Adecuado para prototipado local sin infraestructura de servidor.
- Asistente de código en IDE o CLI: soporta tool calling y generación de código; puede alimentar flujos locales con llama.cpp y pedir confirmación antes de ejecutar acciones, usando el modo de razonamiento con presupuesto limitado para controlar latencia.
- Atención al cliente en tailandés e inglés: la combinación de modelo multilingüe con memoria Engram tailandesa (+6,0 pp en ThaiExam, 98,0 % en Thai Agent) permite atender consultas en tailandés con un coste de VRAM adicional de ~10 MiB.
- Pipelines de CI/CD con verificación de código: el modelo puede integrarse como servicio llama-server y actuar como generador de parches o revisor automatizado de pull requests, con tool calling para consultar documentación o ejecutar pruebas en un entorno aislado.
- Agente multi-paso con herramienta externas: las etiquetas y resultados de BFCL (300 ítems) y Thai Agent (50 ítems) indican capacidad para encadenar llamadas a funciones; útil para tareas de automatización interna donde no se requiere un modelo frontera.
- Servicio local de preguntas y respuestas sobre documentación: con contexto de 16K en 8 GB y hasta 64K con caché y offload, puede usarse como RAG ligero sobre corpus internos en inglés y tailandés sin salir de la máquina.
- Experimentación en investigación sobre MoE y memoria condicional: las variantes con poda de expertos y Engram permiten reproducir ablaciones de tamaño, contexto y memoria en hardware asequible, con código y resultados publicados por el autor.

## Benchmarks y rendimiento

Los resultados proceden de la tabla del autor sobre 1 505 ítems deterministas (Exp 72 = 1 255 ítems + SCB 10X ThaiExam = 250 ítems). No hay datos de MMLU, HumanEval completo ni otros benchmarks estándar fuera de los listados.

| Modelo | Tamaño | Thai250 | BFCL (300) | IFEval (541) | HE / + (164) | GSM8K (200) | ThAg (50) | Macro3 | Macro5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B Q4_K_S | 20,92 GB | 80,00 | 89,33 | 79,48 | 97,56 / 91,46 | 97,00 | 96,00 | 94,30 | 91,87 |
| Inkling-2-Mini UD-Q2_K_XL | 9,14 GB | — | 81,67 | 85,21 | 92,68 / 88,41 | 97,50 | 98,00 | 90,78 | 91,01 |
| SubMoE-Inkling-v1.gguf (sin Engram) | 7,98 GB | 73,20 | 89,00 | 81,52 | 96,34 / 87,80 | 96,50 | 96,00 | 93,78 | 91,87 |
| SubMoE-Inkling-v1 + v1-memory (legado) | 7,98 + 2,17 GB | 68,00 | 89,67 | 79,48 | 93,29 / 87,20 | 95,50 | 92,00 | 91,65 | 89,00 |

Resultados adicionales reportados en el texto de la model card:

| Variante | IFEval | GSM8K | ThaiExam | th_16k | Otros |
|---|---:|---:|---:|---:|---|
| v2 Lite K104 | 80,59 % | 97,0 % | no disponible | no disponible | Macro5 89,49 % sobre 1 255 ítems |
| v2 K108 | no disponible | 97,50 % | 73,6 % | 3,573 (con Engram) | no disponible |
| v2 Liga + Engram | no disponible | no disponible | +6,0 pp vs sin Engram | no disponible | Thai Agent 98,0 % |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada a 4K de contexto: 6 941 MiB (UltraLite K96), 7 413 MiB (Lite K104), 7 649 MiB (K108), 7 724 MiB (v1 Flagship). La memoria Engram añade solo 10-13 MiB de VRAM y 2,17 GB de RAM.
- Contexto extendido: 16K en 8 GB según los comandos del autor; 64K en 8 GB con caché de MoE y offload de capas exteriores (`--moe-cache-mib 1 500`); 124K sugerido con `-c 126976 --moe-cache-mib 800`. La variante UltraLite K96 cabe en 64K completo en 8 GB.
- GPUs recomendadas: RTX 3050 Ti 4 GB (offload de MoE a CPU, ~31 t/s a 16K según el autor), GPUs de 8 GB al 100 % en GPU, y GPUs de 16 GB o más para contexto largo sin offload. No se dan cifras específicas para A100, H100 ni RTX 4090.
- Despliegue: llama.cpp b13385 o superior; llama-server y llama-cli; Ollama, LM Studio y submoe-serve (wrapper del autor). La memoria Engram requiere un binario Vulkan precompilado del autor o aplicar un parche mínimo a b13385.
- Rendimiento declarado: ~31,4 t/s sin Engram y 30,5 t/s con Engram en RTX 3050 Ti a 16K; +35 % más rápido a 64K con la variante Lite; +54 % más rápido en decode (74,6 t/s) con UltraLite.
- Ajustes de caché: cuantización de KV con q4_0 (`-ctk q4_0 -ctv q4_0`), flash attention activada (`-fa on`), `-fit off`, `-ngl 99`.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Rendimiento (Macro5) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| SubMoE-Inkling-v1.gguf | 26,07 B / 7,98 GB | 16K-124K (según offload) | 91,87 | Apache 2.0 | Hugging Face, GGUF |
| Inkling-2-Mini UD-Q2_K_XL | base: Inkling-2-Mini / 9,14 GB | no disponible | 91,01 | Apache 2.0 (base) | Hugging Face, GGUF |
| Qwen4-35B-A3B Q4_K_S | 35 B activos A3B / 20,92 GB | no disponible | 91,87 | no disponible | Hugging Face |

La comparativa es limitada porque la información disponible solo aporta esos dos modelos de referencia. El dato relevante es que SubMoE-Inkling-v1 iguala el Macro5 de Qwen4-35B-A3B (91,87) con un fichero de 7,98 GB frente a 20,92 GB, aunque queda por detrás en Thai250 (73,20 frente a 80,00) y en HumanEval + (96,34 frente a 97,56). No hay datos de contexto ni de licencia de Qwen4-35B-A3B en la información disponible.

## Limitaciones y advertencias

- Los benchmarks son propios del autor, sobre conjuntos internos (Exp 72 de 1 255 ítems y SCB 10X ThaiExam de 250 ítems), no sobre suites estándar reconocidas como MMLU o HumanEval oficial completo. No hay validación independiente.
- El fichero de memoria Engram requiere un binario parcheado de llama.cpp (Vulkan precompilado del autor o parche a b13385); sin él, los GGUF siguen funcionando pero pierden la mejora de tailandés y agente.
- La variante v1-memory (legado) empeora los resultados de la v1 sin memoria en Thai250 (68,00 frente a 73,20), BFCL e IFEval; solo la v2-memory mejora respecto a la v1.
- El impacto de la poda de expertos (-18,75 % en Lite, -25 % en UltraLite) es una pérdida de capacidad frente al checkpoint sin podar; el autor reporta Macro5 89,49 % en Lite frente a 91,87 % en v1.
- No se especifican parámetros activos, número de expertos ni número de capas, lo que dificulta estimar el coste real de cada token en despliegue.
- Riesgo de alucinación no evaluado en la información disponible; no hay datos de calibración ni de tasas de error en tareas abiertas.
- Sesgos conocidos: no disponibles.
- Alcance idiomático limitado a inglés y tailandés; no hay evidencia de calidad en otros idiomas pese a la etiqueta multilingual.
- Compatibilidad con tool calling reportada por BFCL sobre 300 ítems; no hay evidencia de robustez en entornos de agente de largo horizonte.
- Aunque la licencia del fork es Apache 2.0, conviene verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini antes de uso comercial, ya que no se detalla en la información disponible.
- El orden de las capas en los comandos (`-ot "blk\.(0|1|2|3|4|5|18|19|20|21|22|23)\.ffn_.*_exps=CPU"`) y los parámetros de caché son específicos del modelo y de la versión b13385; cambios de versión pueden romper la configuración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kim2548TH/SubMoE-Inkling-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Explorador interactivo: https://kim2548th.github.io/submoe-explorer/?f=ink
- Paper v2 (PDF): https://github.com/KIM2548TH/submoe-splice/blob/main/models/inkling-2-mini/paper/submoe_loop_engram.pdf
- Resultados auditados y resultados negativos: https://github.com/KIM2548TH/submoe-splice/blob/main/models/inkling-2-mini/results/README.md
- Repositorio submoe-splice: https://github.com/KIM2548TH/submoe-splice
- Parche de llama.cpp para Engram: https://github.com/KIM2548TH/submoe-splice/tree/main/models/inkling-2-mini/llama_cpp_engram
- Releases con binario Vulkan precompilado: https://github.com/KIM2548TH/submoe-splice/releases
- llama.cpp: https://github.com/ggml-org/llama.cpp/releases
