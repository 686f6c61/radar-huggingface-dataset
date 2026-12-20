# banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF es una destilación de un modelo Mixture-of-Experts (MoE) de 35.896.231.808 parámetros totales con 3B parámetros activos por token, obtenida mediante un fine-tune LoRA de una época en BF16 sobre el modelo base Qwen/Qwen4-35B-A3B. El autor, banyohavlusu23, lo entrena sobre el dataset DSFFGFG456/fable-5-coding-and-debugging-traces, que recoge trazas de codificación y depuración de un modelo "profesor" denominado Fable 5, con el objetivo de destilar ese estilo de trabajo (leer el problema, razonar, corregir y explicar) en un modelo local ejecutable.

La relevancia práctica del modelo reside en su formato: se distribuye como 7 cuantizaciones GGUF (desde Q8_0 de 39,6 GB hasta IQ2_XXS de 13,7 GB) más el adaptador LoRA BF16 original (`adapter_bf16.safetensors`), lo que permite ejecutarlo con llama.cpp en equipos de consumo. Una particularidad crítica es que los GGUF omiten la tabla de embeddings n-gram por capa (engram/PLE, `per_layer_token_embd.weight`, ~20,5B valores) porque el fine-tune no la modifica; debe descargarse aparte y pasarse con `--ple`, o llama.cpp no arranca.

Con 599.064 descargas y 550 likes en el Hub, el modelo está orientado a flujos agénticos de programación con tool calling nativo en formato Qwen4 (`<tool_call>`) y es compatible con clientes OpenAI-compatible como OpenCode, Cline o Roo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer; incluye tabla de embeddings n-gram por capa (engram/PLE) |
| Parametros totales | 35.896.231.808 |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M, IQ2_XS, IQ2_XXS (GGUF) + LoRA BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors (adaptador LoRA BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE de 35,9B parámetros totales con aproximadamente 3B activos por token. Sobre esa base se aplica un fine-tune LoRA nativo en BF16 durante 1 época, entrenado con el dataset DSFFGFG456/fable-5-coding-and-debugging-traces (trazas de codificación y depuración generadas por el modelo profesor Fable 5). El adaptador se fusiona en FP32 y se convierte a shards BF16 antes de exportarse a GGUF.

La innovación técnica más destacable es la tabla engram/PLE (`per_layer_token_embd.weight`), un embedding n-gram por capa de ~20,5B valores que el fine-tune deja intacto. Por eso los GGUF publicados la omiten (ahorrando ~22 GB por descarga) y el usuario debe aportarla con `--ple` desde `banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF` (21,8 GB) o desde `unsloth/Qwen4-35B-A3B-GGUF` en versión IQ4_NL (11,5 GB). La tabla puede mantenerse en RAM del sistema con `-ot per_layer_token_embd=CPU`, de modo que no consume VRAM. El modelo también incluye `imatrix` para las cuantizaciones, lo que mejora la calidad de los formatos de baja precisión.

## Capacidades

- Generación de texto y razonamiento orientado a código, con énfasis en el ciclo leer problema, razonar, corregir y explicar.
- Depuración y corrección de código (debugging) destilada de trazas del profesor Fable 5.
- Tool calling / function calling nativo en formato `<tool_call>` de Qwen4, utilizable vía `llama-server --jinja`.
- Uso en flujos agénticos y razonamiento multi-paso (etiquetas `agentic` y `reasoning` en el modelo).
- Compatibilidad con clientes OpenAI-compatible: OpenCode, Cline, Roo y similares.
- Conversación multi-turno (etiqueta `conversational`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de programación local en IDE: integrado como backend OpenAI-compatible en Cline o Roo, el modelo resuelve tareas de edición y depuración sin salir de la máquina, aprovechando el tool calling nativo y el estilo de "leer, razonar, corregir y explicar" destilado.
- Agente de corrección de errores en CI/CD: ante un fallo de build o de tests, el modelo recibe el log y el fragmento de código, razona la causa y propone un parche, con la ventaja de que los 3B parámetros activos reducen el coste de inferencia frente a un denso de 35B.
- Ejecución en portátil con GPU de 8 GB: con `Q4_K_M` y `--n-cpu-moe 99`, la atención reside en la GPU y los expertos en RAM del sistema (48 GB+), lo que permite disponer de un modelo de 35B en hardware de consumo.
- Despliegue en estaciones de trabajo de 24 GB: con `Q4_K_M` (22,0 GB) el modelo cabe íntegro en una RTX 4090 o similar y ofrece un asistente de código local sin dependencia de la nube.
- Servidor de código en equipo con 48 GB+ de VRAM: usando `Q8_0` (39,6 GB) se obtiene la máxima calidad para tareas de revisión y generación de código compartidas por varios desarrolladores.
- Extracción de conocimiento para otros modelos: el archivo `adapter_bf16.safetensors` permite fusionar este destilado en builds propios de Qwen4-35B-A3B, por ejemplo para especializarlo en un dominio concreto.
- Prototipado de agentes de razonamiento: la combinación de MoE de bajo coste activo, tool calling y trazas de depuración lo hace adecuado para experimentar con pipelines agénticos multi-paso en entornos sin GPU de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: de 13,7 GB (`IQ2_XXS`) a 39,6 GB (`Q8_0`); `Q4_K_M` ocupa 22,0 GB, `IQ4_XS` 19,7 GB, `Q3_K_M` 17,4 GB, `IQ2_XS` 14,7 GB y `Q6_K` 30,5 GB.
- RAM del sistema adicional para la tabla engram: 21,8 GB con la tabla `Q8_0` recomendada o 11,5 GB con la `IQ4_NL`; se ubica en CPU con `-ot per_layer_token_embd=CPU` y no consume VRAM.
- GPU recomendadas por cuantización: 48 GB+ VRAM para `Q8_0`, 32 GB para `Q6_K`, 24 GB para `Q4_K_M`, 20 GB para `IQ4_XS`, 16 GB para `Q3_K_M` (con `--n-cpu-moe 8`), y 12–16 GB o solo CPU para `IQ2_XS`/`IQ2_XXS`.
- Cabe en GPU de consumo: sí; en un portátil con 8 GB de VRAM se indica `Q4_K_M` con `--n-cpu-moe 99` y 48 GB+ de RAM del sistema.
- Opciones de despliegue: llama.cpp / `llama-server` con `--jinja` y `--ple`; clientes OpenAI-compatible (OpenCode, Cline, Roo). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | 35,9B totales / ~3B activos | no disponible | Apache 2.0 | GGUF + LoRA BF16 | Destilado en código y depuración; requiere tabla engram aparte |
| Qwen/Qwen4-35B-A3B | 35,9B totales / ~3B activos | no disponible | no disponible | no disponible | Modelo base sin destilar en código |
| unsloth/Qwen4-35B-A3B-GGUF | 35,9B totales / ~3B activos | no disponible | no disponible | GGUF | Cuantizaciones del base; incluye tabla engram IQ4_NL compatible con `--ple` |

Los datos de rendimiento comparado no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Los GGUF no incluyen la tabla engram/PLE (`per_layer_token_embd.weight`): sin descargarla aparte y pasarla con `--ple`, llama.cpp no arranca.
- El fine-tune se limita a 1 época sobre un dataset de trazas de un profesor denominado Fable 5; no se documenta evaluación de regresiones sobre capacidades generales del modelo base.
- La longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada, por lo que no se pueden garantizar requisitos de ventana larga o cobertura multilingüe.
- Riesgo de alucinación en código y explicaciones: no se han publicado benchmarks ni evaluaciones de fiabilidad.
- Sesgos conocidos: no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B y el dataset de trazas deben verificarse por separado antes de un despliegue en producción.
- El repo ocupa 157,6 GB en total; conviene descargar solo la cuantización y la tabla engram necesarias.
- El modelo está etiquetado como `distilled` a partir de trazas de un profesor no identificado públicamente; la procedencia y las condiciones del dataset deben revisarse antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de trazas: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- Tabla engram Q8_0: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF
- Cuantizaciones del base con tabla engram IQ4_NL: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Colección Qwen4 Frontier Distills: https://huggingface.co/collections/banyohavlusu23/qwen4-35b-a3b-frontier-distills-6b1f26816175265f257bf82c
- Colección Coder Models: https://huggingface.co/collections/banyohavlusu23/coder-models-6b1f26847b76066ab7e6f5fa
- Colección Agents & Tool Callers: https://huggingface.co/collections/banyohavlusu23/agents-and-tool-callers-6b1f2686d5c4f52b0256b6cc
- Todas las colecciones del autor: https://huggingface.co/banyohavlusu23/collections
