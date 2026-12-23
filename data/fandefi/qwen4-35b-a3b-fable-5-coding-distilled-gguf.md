# fandefi/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF es una versión cuantizada en GGUF de un ajuste fino (LoRA de una época en BF16) del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario fandefi (la model card atribuye el trabajo a la cuenta banyohavlusu23). El ajuste se realizó sobre el dataset DSFFGFG456/fable-5-coding-and-debugging-traces, que contiene trazas de codificación y depuración generadas por un modelo profesor denominado "Fable 5", con el objetivo de destilar ese estilo de trabajo (leer el problema, razonar, corregir y explicar) en un modelo local.

El modelo conserva la arquitectura Mixture-of-Experts del base: 35.896.231.808 parámetros totales con solo 3B activos por token, lo que permite ejecutarlo en hardware de consumo si se descargan los expertos a RAM del sistema. Se distribuye en siete cuantizaciones GGUF (de Q8_0 a IQ2_XXS, entre 39,6 GB y 13,7 GB) más el adaptador LoRA original en BF16. Es relevante para desarrolladores que quieran un asistente de código y depuración local con tool calling nativo, sin depender de APIs externas.

Una particularidad importante: el modelo base Qwen4-35B-A3B emplea una tabla de embeddings n-gram por capa (engram/PLE) de unos 20.500 millones de valores que el ajuste no modifica; los GGUF publicados la omiten para ahorrar unos 22 GB por descarga y deben combinarse con una tabla externa pasada mediante `--ple` en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Qwen4-35B-A3B, con tabla de embeddings n-gram por capa (engram/PLE) |
| Parametros totales | 35.896.231.808 |
| Parametros activos | 3B (según la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M, IQ2_XS, IQ2_XXS; adaptador LoRA en BF16 (safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors (adaptador LoRA BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer Mixture-of-Experts de 35,9B parámetros totales con 3B activos por token. Sobre esa base se aplicó un ajuste fino con LoRA nativo en BF16 durante una época, entrenado con el dataset DSFFGFG456/fable-5-coding-and-debugging-traces, que contiene trazas de codificación y depuración de un profesor llamado Fable 5. El adaptador resultante se fusionó en FP32 sobre los pesos base en BF16 y después se exportó a siete cuantizaciones GGUF, algunas con calibración imatrix (según las etiquetas del repositorio).

La innovación técnica más destacable del base es la tabla de embeddings n-gram por capa (engram/PLE, `per_layer_token_embd.weight`), con unos 20.500 millones de valores. Como el ajuste LoRA no la modifica, los GGUF de este repositorio la omiten y el usuario debe descargarla por separado (Q8_0 de 21,8 GB o IQ4_NL de 11,5 GB) y pasarla con `--ple`; sin ella, llama.cpp no arranca. La tabla puede residir en RAM del sistema (`-ot per_layer_token_embd=CPU`), de modo que no consume VRAM. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento orientado a código: la model card describe un flujo "leer el problema, razonar, corregir, explicar".
- Codificación y depuración: destilado específicamente sobre trazas de coding y debugging.
- Tool calling nativo con el formato `<tool_call>` de Qwen4, listo para `llama-server --jinja` y clientes compatibles con OpenAI (OpenCode, Cline, Roo).
- Soporte agentic y razonamiento multi-paso (etiquetado como "agentic" y "reasoning" en el repositorio).
- Capacidades multilingües: no disponible.
- Modo de pensamiento explícito, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente de depuración local: el modelo está destilado sobre trazas de debugging, por lo que puede recibir un stack trace o un fallo de test y proponer la causa y el parche, ejecutándose íntegramente en local sin enviar código propietario a terceros.
- Integración en IDE con tool calling: mediante `llama-server --jinja` expone el formato `<tool_call>` de Qwen4, lo que permite conectarlo a clientes como Cline, Roo u OpenCode para editar ficheros y ejecutar comandos dentro del flujo del editor.
- Revisión de código en pipelines de CI: al ser un GGUF de 3B activos, puede desplegarse en un runner con GPU modesta o solo CPU y usarse para comentar diffs o detectar regresiones antes del merge.
- Agentes de múltiples pasos en máquinas de desarrollo: con los expertos en RAM (`--n-cpu-moe`) y la atención en GPU, cabe en portátiles con 8 GB de VRAM y 48 GB de RAM, útil para agentes que leen repositorios y aplican cambios iterativos.
- Generación de tests y explicaciones: el estilo destilado incluye explicar la corrección, lo que encaja en tareas de documentar cambios o justificar decisiones en pull requests.
- Prototipado en estaciones de trabajo sin conexión: con la cuantización Q8_0 (39,6 GB) en una GPU de 48 GB o más se obtiene la máxima calidad para experimentación con código sensible en entornos aislados.
- Educación y formación: el patrón "razonar y explicar" del destilado lo hace adecuado para generar explicaciones paso a paso de errores comunes en entornos de aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización (tamaños de fichero declarados en la model card): Q8_0 39,6 GB; Q6_K 30,5 GB; Q4_K_M 22,0 GB; IQ4_XS 19,7 GB; Q3_K_M 17,4 GB; IQ2_XS 14,7 GB; IQ2_XXS 13,7 GB.
- RAM adicional obligatoria para la tabla engram/PLE: 21,8 GB con la tabla Q8_0 o 11,5 GB con la IQ4_NL.
- GPU recomendadas por la model card: 48 GB o más de VRAM para Q8_0; 32 GB para Q6_K; 24 GB para Q4_K_M; 20 GB para IQ4_XS; 16 GB para Q3_K_M con `--n-cpu-moe 8`.
- GPU de consumo: cabe en tarjetas de 12-16 GB con IQ2_XS o IQ2_XXS (usando la tabla IQ4_NL) y en portátiles de 8 GB con Q4_K_M y `--n-cpu-moe 99`, siempre que se disponga de 48 GB o más de RAM del sistema.
- Despliegue: llama.cpp (`llama-server` con `--jinja` para tool calling, `--ple` para la tabla engram y `--n-cpu-moe` para descargar expertos a CPU). No se mencionan otras opciones como vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Coding-Distilled (este) | 35,9B totales / 3B activos | no disponible | Apache 2.0 | GGUF (7 cuantizaciones) + LoRA BF16 | Ajuste destilado en coding/debugging; requiere tabla engram externa |
| Qwen/Qwen4-35B-A3B (base) | 35,9B totales / 3B activos | no disponible | Apache 2.0 | safetensors (y GGUF de terceros) | Sin destilado de Fable 5; incluye la tabla engram en sus conversiones estándar |
| unsloth/Qwen4-35B-A3B-GGUF | 35,9B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Conversión del base con tabla engram en IQ4_NL; sin ajuste de coding |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; no hay evidencia pública de validación independiente.
- Los GGUF no incluyen la tabla engram/PLE: sin descargar una tabla externa y pasar `--ple`, llama.cpp no arranca. Hay que presupuestar entre 11,5 y 21,8 GB adicionales de RAM.
- Las cuantizaciones muy bajas (IQ2_XS, IQ2_XXS) degradan la calidad de forma apreciable; la model card las reserva para equipos con 12-16 GB de VRAM o solo CPU.
- Al ser un destilado de trazas de un profesor ("Fable 5") sobre un dataset de terceros, pueden heredarse sesgos y errores del profesor y del dataset; no se documenta su composición.
- Riesgo de alucinación en APIs, librerías o comportamiento de herramientas no cubiertos por las trazas de entrenamiento; conviene verificar el código generado.
- No se especifican idiomas soportados ni longitud de contexto; no asumir capacidades multilingües más allá del base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de destilación pueden tener condiciones propias que conviene revisar antes de producción.
- La model card incluye enlaces de donación y colecciones del autor; no constituyen aval técnico del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fandefi/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de destilación: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- Tabla engram Q8_0: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF
- GGUF de Unsloth con tabla engram IQ4_NL: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Colección de destilados Qwen4: https://huggingface.co/collections/banyohavlusu23/qwen4-35b-a3b-frontier-distills-6b1f26816175265f257bf82c
- Colección de modelos coder: https://huggingface.co/collections/banyohavlusu23/coder-models-6b1f26847b76066ab7e6f5fa
- Colección de agentes y tool callers: https://huggingface.co/collections/banyohavlusu23/agents-and-tool-callers-6b1f2686d5c4f52b0256b6cc
- Colecciones del autor: https://huggingface.co/banyohavlusu23/collections
