# banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF es una colección de cuantizaciones GGUF de un ajuste fino (fine-tune) del modelo Qwen4-35B-A3B, desarrollado por el usuario banyohavlusu23 sobre el modelo base Qwen/Qwen4-35B-A3B. El ajuste se realizó mediante un LoRA en BF16 durante una época sobre el dataset DSFFGFG456/fable-5-coding-and-debugging-traces, que contiene trazas de codificación y depuración destiladas de un modelo denominado Fable 5. El objetivo es trasladar el estilo de trabajo de Fable 5 (leer el problema, razonar, corregir y explicar) a un modelo local de arquitectura MoE (Mixture of Experts) con 35.896.231.808 parámetros totales y solo 3B parámetros activos por token.

El modelo es relevante para desarrolladores que necesitan un asistente de código y depuración ejecutable localmente, con soporte nativo de tool calling en formato Qwen4 y compatibilidad con llama.cpp y clientes OpenAI-compatible como OpenCode, Cline o Roo. La colección incluye siete cuantizaciones GGUF (desde Q8_0 de 39,6 GB hasta IQ2_XXS de 13,7 GB) y el adaptador LoRA en BF16 (adapter_bf16.safetensors), lo que permite desplegarlo desde estaciones de trabajo con 48 GB de VRAM hasta portátiles con GPU de 8 GB combinando offload de expertos a RAM del sistema.

Un aspecto técnico crítico es que los GGUF publicados omiten la tabla de embeddings n-gram por capa (engram / PLE, per_layer_token_embd.weight), de 20,5B valores, porque el ajuste no la modifica. Es necesario descargar esa tabla por separado y pasarla con la opción `--ple` de llama.cpp; sin ella, el modelo no arranca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GatedDeltaNet y tabla de embeddings n-gram por capa (engram / PLE) |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | 3B (aproximado, segun el autor: 35B total, 3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M, IQ2_XS, IQ2_XXS; LoRA BF16 (rango 32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors (adaptador LoRA BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35,9B parámetros totales y aproximadamente 3B activos por token, combinada con capas GatedDeltaNet y una tabla de embeddings n-gram por capa (engram / PLE) de 20,5B valores (per_layer_token_embd.weight). Sobre esta base, el autor aplicó un fine-tune LoRA nativo en BF16 durante una época, con rango 32, que afecta a atención, GatedDeltaNet y el experto compartido, manteniendo congelados los routers. El adaptador resultante se fusionó en FP32 sobre los shards BF16 y se exportó a siete cuantizaciones GGUF.

El dataset de entrenamiento es DSFFGFG456/fable-5-coding-and-debugging-traces, compuesto por trayectorias de codificación y depuración generadas por el modelo profesor Fable 5. La model card no detalla el número de tokens ni la composición exacta del dataset, ni menciona técnicas de RLHF o DPO. Las cuantizaciones Q8_0, Q6_K, IQ2_XS e IQ2_XXS se construyeron fusionando directamente adapter_bf16.safetensors sobre los pesos base y aplicando imatrix, según la nota de construcción incluida en la model card.

## Capacidades

- Generación de texto y razonamiento orientado a tareas de programación y depuración.
- Estilo de trabajo destilado de Fable 5: leer el problema, razonar, corregir el código y explicar la solución.
- Tool calling nativo con el formato `<tool_call>` de Qwen4, utilizable con `llama-server --jinja`.
- Compatibilidad directa con clientes OpenAI-compatible como OpenCode, Cline y Roo.
- Soporte para flujos agénticos y razonamiento multi-paso, según las etiquetas del repositorio (agentic, reasoning, code).
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Asistente local de depuración de código: el modelo puede recibir un fragmento de código con un error, razonar sobre la causa raíz y proponer una corrección explicada, aprovechando las trazas de depuración de Fable 5 empleadas en el ajuste.
- Integración en clientes de programación agéntica: mediante `llama-server --jinja` y el formato `<tool_call>` de Qwen4, puede conectarse a OpenCode, Cline o Roo para editar archivos, ejecutar comandos y verificar resultados en un bucle multi-paso.
- Generación de parches en pipelines de CI/CD: el modelo puede analizar fallos de tests y proponer diffs concretos, con la ventaja de ejecutarse en infraestructura propia sin enviar código a servicios externos.
- Revisión de código en entornos con requisitos de privacidad: al ser un modelo local con licencia Apache 2.0, es adecuado para equipos que no pueden enviar código propietario a APIs en la nube.
- Despliegue en portátiles con GPU de 8 GB: con la cuantización Q4_K_M y `--n-cpu-moe 99`, la atención se ejecuta en GPU y los expertos en RAM del sistema (48 GB o más), permitiendo asistencia de código local en equipos modestos.
- Servicio de autocompletado y explicación de código en estaciones de trabajo de 24-48 GB de VRAM: con Q4_K_M o Q8_0 puede servir múltiples peticiones concurrentes mediante llama.cpp o un servidor OpenAI-compatible.
- Destilación y experimentación: el adaptador `adapter_bf16.safetensors` permite fusionar este ajuste en otras variantes de Qwen4-35B-A3B o reutilizarlo como punto de partida para nuevos fine-tunes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, sin contar la tabla engram, que reside en RAM del sistema):
  - Q8_0: 39,6 GB de pesos; recomendado para 48 GB o más de VRAM.
  - Q6_K: 30,5 GB; recomendado para 32 GB de VRAM.
  - Q4_K_M: 22,0 GB; recomendado para 24 GB de VRAM.
  - IQ4_XS: 19,7 GB; recomendado para 20 GB de VRAM.
  - Q3_K_M: 17,4 GB; recomendado para 16 GB de VRAM con `--n-cpu-moe 8`.
  - IQ2_XS: 14,7 GB e IQ2_XXS: 13,7 GB; para 12-16 GB de VRAM o CPU-only, emparejados con la tabla engram IQ4_NL.
- RAM del sistema adicional para la tabla engram: 21,8 GB con Q8_0 (recomendada) o 11,5 GB con IQ4_NL. La tabla se ubica en RAM con `-ot per_layer_token_embd=CPU`.
- GPU recomendadas: el autor no especifica modelos concretos; las recomendaciones se basan en el tamaño de VRAM (48 GB+, 32 GB, 24 GB, 20 GB, 16 GB, 12-16 GB y 8 GB).
- Cabe en GPU de consumo: sí, con Q4_K_M e inferiores; en un portátil con 8 GB de VRAM se indica Q4_K_M con `--n-cpu-moe 99` y 48 GB o más de RAM del sistema.
- Opciones de despliegue: llama.cpp (`llama-server --jinja`), clientes OpenAI-compatible (OpenCode, Cline, Roo). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | 35,9B totales / ~3B activos | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF en Hugging Face (7 cuantizaciones) + LoRA BF16 |
| Qwen/Qwen4-35B-A3B (base) | 35,9B totales / ~3B activos | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35,9B totales / ~3B activos | no disponible | no disponible en esta ficha | Apache 2.0 (según base) | GGUF en Hugging Face, incluye tabla engram IQ4_NL |

La comparativa se limita a las variantes de Qwen4-35B-A3B mencionadas en la model card; no se dispone de datos de benchmarks ni de contexto para establecer comparaciones cuantitativas con otros modelos.

## Limitaciones y advertencias

- La tabla engram (per_layer_token_embd.weight) no está incluida en los GGUF; es obligatorio descargarla por separado y pasarla con `--ple`. Sin ella, llama.cpp no arranca.
- El ajuste se realizó durante una sola época sobre un dataset de trazas de un modelo profesor denominado Fable 5; no se documentan evaluaciones que cuantifiquen la mejora frente al modelo base.
- No hay información sobre sesgos conocidos, riesgo de alucinación ni idiomas soportados.
- La longitud de contexto no está disponible en la información proporcionada.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificarse también frente a las condiciones del modelo base Qwen4-35B-A3B y del dataset de destilación.
- El repositorio ocupa 157,6 GB en total; es necesario seleccionar la cuantización adecuada y descargar solo los archivos necesarios.
- Las recomendaciones de VRAM se basan en el tamaño de los pesos; el consumo real depende del contexto, el batch y la configuración de offload de expertos (`--n-cpu-moe`).
- No se documentan resultados de benchmarks que permitan validar el rendimiento en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- Tabla engram Q8_0: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF
- GGUF de Unsloth con tabla engram IQ4_NL: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Colecciones del autor: https://huggingface.co/banyohavlusu23/collections
- Colección Qwen4 Frontier Distills: https://huggingface.co/collections/banyohavlusu23/qwen4-35b-a3b-frontier-distills-6b1f26816175265f257bf82c
- Colección Coder Models: https://huggingface.co/collections/banyohavlusu23/coder-models-6b1f26847b76066ab7e6f5fa
- Colección Agents & Tool Callers: https://huggingface.co/collections/banyohavlusu23/agents-and-tool-callers-6b1f2686d5c4f52b0256b6cc
