# AlperKTS/KTS-Bilge-9B-Reasoning-GGUF

## Resumen

KTS-Bilge-9B-Reasoning-GGUF es la distribucion cuantizada en formato GGUF del modelo KTS-Bilge-9B-Reasoning, un modelo de lenguaje de 9.031 millones de parametros desarrollado por el usuario independiente AlperKTS (KTS) a partir del modelo base BILGEM-AI/Bilge-9B-base. Se trata de un modelo de razonamiento bilingue turco-ingles disenado para generacion de texto, con soporte de modo de pensamiento configurable en cuatro niveles (`high`, `medium`, `low`, `off`).

El modelo esta orientado a tareas de razonamiento multi-paso, matematicas, generacion de codigo y prosa en turco, e incorpora un proceso de ajuste supervisado (SFT) y optimizacion por preferencias (DPO/GRPO) sobre un conjunto amplio de datasets turcos e ingleses, incluyendo datos de cadenas de pensamiento y problemas de matematicas. La version GGUF facilita su despliegue en entornos locales con llama.cpp, Ollama y LM Studio, con cuantizaciones que van desde Q4_K_M (5,15 GiB) hasta Q8_0 (8,94 GiB).

El modelo es experimental y se distribuye bajo la licencia comunitaria `bilge-community-1.0`. Es relevante ahora porque cubre un nicho poco atendido: modelos de razonamiento de tamano medio (9B) con buen rendimiento en turco, un idioma con menos recursos que el ingles, y con soporte nativo de cuantizacion para ejecucion en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, segun tags del repo) |
| Parametros totales | 9.031.693.312 (aproximadamente 9,03B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de uso emplean `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M (en formato GGUF); tambien versiones BF16, MLX 4-bit, MLX 8-bit, FP8 y NVFP4 en repos separados |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | `bilge-community-1.0` (etiqueta `other`) |
| Formato de pesos | GGUF (safetensors en el repo base BF16) |

## Arquitectura y entrenamiento

La arquitectura es de tipo transformer, derivada de la familia Qwen3 (segun los tags del repositorio), con aproximadamente 9.031 millones de parametros. El modelo base es `BILGEM-AI/Bilge-9B-base`, sobre el que AlperKTS realizo un proceso de ajuste para convertir un modelo base en un modelo de razonamiento instruccional. La model card no detalla el numero exacto de capas, dimensiones de atencion ni el numero de tokens de entrenamiento.

El entrenamiento combina multiples etapas de ajuste sobre una mezcla extensa de datasets, mayoritariamente en turco: conjuntos de SFT conversacional (`MarulAI/Marul-SFT-TR`, `cisimcik/turkish-chat-max-25k`, `serhatkagans/turkish-chat-sft-v3`, `AlicanKiraz0/Turkce-Atlas-Instruct`), datos de cadenas de pensamiento (`erythropygia/ThinkingData-200K-Turkish`, `AlicanKiraz0/Turkish-CoT-Instruct-Dataset`), datos de examenes universitarios turcos (`yeniguno/turkish-university-entrance-exam-questions`), QA (`husnu/tquad2`), y datasets de DPO y matematicas (`veripazari/Turkish-STEM-DPO-Dataset`, `malhajar/orca_dpo_pairs-tr`, `barandinho/turkish-math-rlvr`, `open-r1/OpenR1-Math-220k`). Tambien se incluyen datasets en ingles como `teknium/OpenHermes-2.5`, `HuggingFaceH4/ultrafeedback_binarized` y `interstellarninja/hermes_reasoning_tool_use`. La version `main` corresponde a un refinamiento `v4-GRPO` (etiquetada como `v2`), lo que indica el uso de GRPO (Group Relative Policy Optimization) en la fase de alineamiento.

La innovacion tecnica destacable es el control configurable del esfuerzo de razonamiento mediante el parametro `reasoning_effort` (o `--reasoning-effort` en llama.cpp), con cuatro niveles que ajustan el presupuesto de tokens de pensamiento (1536, 1024, 768 y 0 tokens para `high`, `medium`, `low` y `off` respectivamente) y recomendaciones de hiperparametros de muestreo especificas por modo.

## Capacidades

- Generacion de texto en turco e ingles con estilo controlable.
- Razonamiento multi-paso con modo de pensamiento configurable en cuatro niveles (`high`, `medium`, `low`, `off`).
- Matematicas y resolucion de problemas STEM, con enfasis en verificacion de condiciones y precision.
- Generacion de codigo, con modo `medium` recomendado para tareas de codigo y matematicas.
- Redaccion de prosa, poesia y textos literarios en turco (modo `low` recomendado).
- Traduccion y chat rapido sin latencia de pensamiento (modo `off`).
- Soporte de tool calling / function calling: el repo incluye el dataset `interstellarninja/hermes_reasoning_tool_use` en el entrenamiento, lo que sugiere capacidad de uso de herramientas, aunque la model card no detalla la interfaz.
- Capacidades multilingues limitadas a turco e ingles.
- Etiquetas think para separar el razonamiento interno de la respuesta final, con formato configurable (`--reasoning-format auto`).

## Casos de uso

- **Atencion al cliente en turco**: el modelo puede gestionar conversaciones multi-turno en turco con un prompt de sistema que fija tono y estilo, usando el modo `off` o `low` para respuestas rapidas y el modo `high` para consultas complejas que requieran razonamiento.
- **Resolucion de problemas matematicos y STEM**: con el modo `medium` y un presupuesto de pensamiento de 1024 tokens, el modelo esta entrenado con datasets de matematicas turcos y de examenes universitarios, lo que lo hace adecuado para tutoria educativa y resolucion paso a paso.
- **Generacion de codigo en entornos locales**: el modelo puede ejecutarse con llama.cpp u Ollama en una GPU de consumo (RTX 3090 a 93,8 tok/s con Q5_K_M) para asistencia de codigo en turco e ingles, integrable en editores o pipelines locales.
- **Redaccion y correccion de textos literarios en turco**: el modo `low` con temperatura 0,45 y top_p 0,90 esta optimizado para poesia y prosa, util para generacion de contenido editorial en turco.
- **Traduccion turco-ingles**: el modo `off` (sin pensamiento) permite traduccion rapida con baja latencia, adecuado para integracion en herramientas de traduccion o procesamiento de documentos.
- **Tutoria educativa para examenes de acceso a la universidad en Turquia**: el entrenamiento con `yeniguno/turkish-university-entrance-exam-questions` lo hace especialmente adecuado para preparacion de examenes tipo YKS, con explicaciones paso a paso.
- **Asistente de razonamiento con tool calling**: el entrenamiento con datos de `hermes_reasoning_tool_use` permite construir agentes que invoquen herramientas externas en flujos multi-paso, aunque requiere validacion en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Los unicos datos de rendimiento proporcionados son de throughput en una RTX 3090:

| Cuantizacion | Tamano | VRAM recomendada | RTX 3090 (tok/s) | VRAM usada |
|---|---|---|---|---|
| Q8_0 | 8,94 GiB | 12 GB+ | 72,3 | +10,0 GiB |
| Q5_K_M (recomendada) | 6,00 GiB | 8-12 GB | 93,8 | +7,3 GiB |
| Q4_K_M | 5,15 GiB | 8 GB | 108,0 | +6,5 GiB |

## Requisitos de hardware

- **VRAM estimada para inferencia**: 8 GB con Q4_K_M (5,15 GiB de pesos), 8-12 GB con Q5_K_M (6,00 GiB), 12 GB+ con Q8_0 (8,94 GiB). El modelo ocupa aproximadamente 6,5-10,0 GiB de VRAM en una RTX 3090 segun cuantizacion.
- **GPU recomendadas**: RTX 3090 (datos medidos: 72,3-108,0 tok/s), RTX 4090, A100, H100. Cualquier GPU con 8 GB o mas de VRAM puede ejecutar las cuantizaciones Q4_K_M y Q5_K_M.
- **Cabe en GPU de consumo**: si, en RTX 3060 12GB, RTX 3080, RTX 3090, RTX 4070, RTX 4090 y similares con 8 GB o mas de VRAM.
- **Opciones de despliegue**: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF:Q5_K_M`), LM Studio, y despliegue via endpoints compatibles. Existen tambien versiones MLX para Apple Silicon y FP8/NVFP4 para GPUs modernas.
- **Latencia y throughput**: 108,0 tok/s con Q4_K_M en RTX 3090; 93,8 tok/s con Q5_K_M; 72,3 tok/s con Q8_0. La latencia adicional depende del modo de pensamiento (presupuesto de 0 a 1536 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KTS-Bilge-9B-Reasoning-GGUF | 9,03B | No disponible | bilge-community-1.0 | GGUF, BF16, MLX, FP8, NVFP4 | Bilingue turco-ingles, modo de pensamiento configurable |
| Qwen3-8B (familia base) | ~8B | No disponible en esta ficha | Apache 2.0 (tipica de Qwen3) | Multiples formatos | Modelo del que deriva la arquitectura; mejor soporte multilingue general |
| Modelos de razonamiento 7-9B en ingles (p. ej. DeepSeek-R1-Distill-Qwen-7B) | ~7B | No disponible en esta ficha | MIT / Apache segun variante | GGUF, safetensors | Enfocados en ingles; sin entrenamiento especifico en turco |

La comparativa detallada con estos modelos no esta disponible en la informacion proporcionada; los datos de Qwen3 y DeepSeek-R1-Distill son de conocimiento general y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- **Modelo experimental**: la model card lo etiqueta explicitamente como experimental (`deneysel`), por lo que no se recomienda su uso en produccion sin validacion exhaustiva.
- **No es un lanzamiento oficial**: es una version comunitaria independiente de KTS sobre el modelo base de BILGEM-AI; no cuenta con aprobacion ni certificacion de TUBITAK / TUBITAK BILGEM.
- **Riesgo de alucinacion**: como todo modelo de lenguaje, puede generar informacion incorrecta, especialmente en tareas de razonamiento complejo o en dominios no cubiertos por los datos de entrenamiento.
- **Idiomas limitados**: solo turco e ingles; el rendimiento en otros idiomas no esta garantizado.
- **Licencia restrictiva**: la licencia `bilge-community-1.0` (etiqueta `other`) puede imponer restricciones al uso comercial; es necesario revisar el archivo `LICENSE` antes de desplegar en produccion.
- **Contexto no documentado**: la longitud maxima de contexto no se especifica en la informacion disponible; los ejemplos de uso emplean `-c 8192`, pero no se confirma como limite oficial.
- **Sesgos**: al estar entrenado mayoritariamente con datos turcos, puede presentar sesgos culturales especificos de Turquia y un rendimiento inferior en ingles comparado con modelos nativos en ingles.
- **Tool calling no verificado**: aunque el entrenamiento incluye datos de tool use, la model card no documenta la interfaz ni garantiza su funcionamiento en produccion.
- **Cuantizacion GGUF**: las versiones GGUF pueden perder precision respecto al modelo BF16 original; para maxima calidad usar el repo BF16.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
- Modelo BF16: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Version MLX 4-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit
- Version MLX 8-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-8bit
- Version FP8: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-FP8
- Version NVFP4: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-NVFP4
- Version Sohbet (chat): https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet
- Version Sohbet GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet-GGUF
- Notebook Colab: https://colab.research.google.com/gist/alperktt/73b535507abbc667cf8b9df4f0523bbf/KTS_Bilge_9B_Reasoning_Colab.ipynb
- Licencia Bilge: https://bilge.gov.tr/license
