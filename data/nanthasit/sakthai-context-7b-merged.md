# Nanthasit/sakthai-context-7b-merged

## Resumen
SakThai Context 7B Merged es un checkpoint fusionado (merge) de la familia SakThai, desarrollado por Nanthasit y construido sobre Qwen/Qwen2.5-7B-Instruct. Combina el comportamiento de uso de herramientas del adaptador sakthai-context-7b-tools con la capacidad de contexto largo del checkpoint sakthai-context-7b-128k. Con 7.615.616.512 parámetros y licencia MIT, esta pensado para generacion de texto abierta, tool calling, function calling y tareas de agente con salidas estructuradas.

El modelo se distribuye en safetensors y GGUF, lo que permite despliegues tanto en GPU con transformers o text-generation-inference como en CPU y entornos edge mediante llama.cpp u Ollama. Su model card advierte de que la version esta marcada como DEPRECATED y superseded por la generacion Zero-Leak SakThai de diciembre de 2026, cuyos modelos alternativos declara con mejores resultados verificados.

La relevancia de esta ficha es principalmente evaluativa: los datos publicados por el autor muestran un rendimiento muy debil en tool calling estricto para los pesos fusionados, por lo que conviene revisar las cifras y considerar las alternativas recomendadas antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (heredada de Qwen/Qwen2.5-7B-Instruct); detalles de capas no disponibles |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el tag long-context y el nombre del checkpoint 128k asociado se mencionan, pero la model card no declara una ventana concreta para este merge) |
| Tipos de cuantizacion | GGUF (tipo de cuantizacion concreta no disponible); safetensors en precision original no especificada |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento
El modelo parte de la arquitectura transformer densa de Qwen2.5-7B-Instruct, con 7.615.616.512 parametros totales. Segun la model card, SakThai Context 7B Merged es un checkpoint fusionado y continuado que integra el comportamiento de tool-use del adaptador Nanthasit/sakthai-context-7b-tools con la capacidad de contexto largo de Nanthasit/sakthai-context-7b-128k. No se detalla el metodo exacto de fusion, los hiperparametros de entrenamiento ni el proceso de continuacion.

Los datos asociados al proyecto incluyen los datasets Nanthasit/sakthai-combined-v6, Nanthasit/sakthai-combined-v7 y Nanthasit/sakthai-irrelevance-supplement, orientados a tool calling y a casos de irrelevancia sin herramientas. La model card no indica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas concretas de inferencia.

## Capacidades
- Generacion de texto conversacional en ingles.
- Tool calling y function calling, con prompts orientados a seleccion de herramientas y argumentos.
- Capacidad de contexto largo declarada a traves del merge con el checkpoint 128k, aunque sin cifra verificada.
- Tareas de agente y salidas estructuradas, segun el uso previsto de la model card.
- Inferencia local en CPU y edge mediante llama.cpp u Ollama, y despliegue GPU con transformers o text-generation-inference.
- Rendimiento solido declarado en entradas de irrelevancia: 100% en irrelevance_no_tools y 79,33% en irrelevance_tools sobre sakthai-bench-v2.
- No se declaran capacidades de vision, audio, razonamiento matematico avanzado ni modo thinking especializado.

## Casos de uso
- Seleccion de herramientas en agentes locales: el modelo puede recibir una lista de funciones y decidir si ninguna es relevante o seleccionar una. Es adecuado para filtros de irrelevancia, donde el autor reporta 100% y 79,33%, aunque el rendimiento en llamadas simples y paralelas es muy bajo y limita su uso real.
- Prototipos offline en CPU o edge: la distribucion en GGUF y los tags de Ollama y CPU inference permiten ejecutar el modelo en equipos sin GPU; ofrece generacion conversacional basica, pero no conviene confiar en el para tool calling estricto.
- Evaluacion comparativa de merges: por su licencia MIT y su peso de 7,6B, sirve como referencia en estudios de fusion de adaptadores de tool-use y contexto largo sobre Qwen2.5-7B-Instruct.
- Generacion de texto abierta en ingles: tareas de redaccion o conversacion fuera de herramientas, con la advertencia de que la model card no documenta calidad general ni sesgos.
- Clasificacion de consultas que no requieren herramientas: el comportamiento de irrelevancia declarado lo hace utilizable como primera capa de filtrado en un pipeline de agentes, siempre que el resto de llamadas se delegue a otro modelo.
- Pruebas de robustez y evaluacion interna: el checklist de resultados por categoria permite detectar rapidamente fallos en llamadas paralelas o simples antes de desplegar, dada la marcada caida reportada en esas categorias.

## Benchmarks y rendimiento
Datos declarados por el autor en el model-index de la model card. No estan verificados de forma externa.

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (500 filas, scorer multiset-selection-v2) | Selection Accuracy | 56,4 |
| SakThai Bench v2 | Arguments Accuracy | 12,3 |
| SakThai Bench v2 | Strict Accuracy | 12,3 |
| SakThai Bench v2 | Held-Out Tool Accuracy | 53,7 |
| SakThai Bench v2 | Degenerate Outputs | 0 |

La model card aclara que estos valores del model-index corresponden al adaptador bare sakthai-context-7b-tools, no al merge. Para los pesos fusionados de este repositorio (evaluacion del 2026-08-01), el autor reporta Overall strict 38,78, Selection 38,78 y Arguments 45,53 sobre sakthai-bench-v2, con este desglose:

| Categoria | Muestras | Selection | Arguments | Strict |
|---|---:|---:|---:|---:|
| irrelevance_no_tools | 50 | 100,00 | 100,00 | 100,00 |
| irrelevance_tools | 150 | 79,33 | 100,00 | 79,33 |
| parallel | 137 | 0,00 | 0,00 | 0,00 |
| simple | 122 | 7,38 | 7,38 | 7,38 |
| held_out | - | 10,71 | 10,71 | 10,71 |

Ademas, la model card indica que en benchmarks verificados de diciembre de 2026 esta version heredada obtuvo 5,7% strict en sakthai-bench-v2 y 0,6% AST en BFCL v3. No se publican resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada en BF16: aproximadamente 15 GB solo para pesos; con overhead de inferencia, alrededor de 16-18 GB. No disponible como dato oficial del autor.
- VRAM estimada con cuantizacion GGUF: entorno a 4-6 GB en Q4 y 8-10 GB en Q8, segun estimacion estandar por tamano; la model card no publica cifras concretas.
- GPU recomendadas: no disponibles en la documentacion. De forma orientativa por tamano, A100 40/80 GB y H100 son aptas en BF16; una RTX 4090 de 24 GB cabe en BF16 con margen ajustado o con cuantizacion.
- Consumer GPU: cabe en RTX 3090, RTX 4090 y GPUs de 24 GB en BF16 o cuantizado; en tarjetas de 12-16 GB solo con cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference, endpoints compatibles, llama.cpp y Ollama. La model card no menciona vLLM de forma explicita.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 23,3 GB.

## Comparativa con modelos similares
Datos tomados de la propia model card para modelos de la misma familia SakThai. Los valores de BFCL v3 AST y bench-v2 no son directamente comparables con este merge cuando aparecen como "not run".

| Modelo | Tamano y tipo | BFCL v3 AST | bench-v2 selection | Licencia |
|---|---|---|---|---|
| SakThai Context 7B Merged (este modelo) | 7,6B, pesos completos | 0,6% segun el aviso de diciembre de 2026 | 38,78% strict en el run de agosto de 2026 | MIT |
| sakthai-context-3b-merged-v8.1 | 3B, pesos completos | 86,5% | not run | No disponible en la informacion proporcionada |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B, adaptador LoRA | 65,6% | 90,6% | No disponible en la informacion proporcionada |
| sakthai-context-0.5b-merged-v8 | 0,5B, pesos completos | 47,6% | 84,4% | No disponible en la informacion proporcionada |
| sakthai-context-3b-merged-v6 | no disponible | 77,3% | 89,4% | No disponible en la informacion proporcionada |

## Limitaciones y advertencias
- Modelo marcado como DEPRECATED y superseded por la generacion Zero-Leak SakThai de diciembre de 2026. La model card recomienda usar los modelos nuevos para tool calling en produccion.
- Rendimiento practico muy bajo en tool calling estricto: 0% en llamadas paralelas y 7,38% en llamadas simples en el run de agosto de 2026; 5,7% strict en sakthai-bench-v2 y 0,6% en BFCL v3 AST en la evaluacion verificada de diciembre de 2026.
- Los valores del model-index corresponden al adaptador bare, no al merge, lo que puede llevar a confusion al comparar.
- Solo se declara soporte de ingles; el español y otros idiomas no estan documentados.
- No se publica la longitud de contexto efectiva del merge, por lo que la capacidad long-context no puede verificarse.
- No hay datos sobre sesgos, riesgo de alucinacion, seguridad ni comportamiento fuera de los benchmarks de herramientas.
- Licencia MIT permite uso comercial, pero al derivar de Qwen2.5-7B-Instruct conviene revisar tambien las condiciones de la licencia del modelo base.
- El repositorio ocupa 23,3 GB, con multiples formatos y artefactos; conviene seleccionar solo el formato necesario para evitar descargas innecesarias.
- No se documentan requisitos de hardware, latencia ni throughput para produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-7b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Adaptador de origen: https://huggingface.co/Nanthasit/sakthai-context-7b-tools
- Dataset de benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Resultado cross-model del merge: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2/blob/main/results/sakthai-context-7b-merged.cross-model.yaml
- Resultado del adaptador bare: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2/blob/main/results/20260731T095235Z.json
- Resultado rescored previo: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2/blob/main/results/20260730T000503Z-rescored.json
- Evaluacion en el repositorio: https://huggingface.co/Nanthasit/sakthai-context-7b-merged/blob/main/.eval_results/sakthai-bench-v2.yaml
- Dataset de entrenamiento v6: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset de entrenamiento v7: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset de irrelevancia: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Suite Zero-Leak: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Alternativa recomendada 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Alternativa recomendada 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Alternativa 3B v8.1: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Alternativa 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
