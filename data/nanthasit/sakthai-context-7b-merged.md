# Nanthasit/sakthai-context-7b-merged

## Resumen

SakThai Context 7B Merged es un checkpoint fusionado (merged) de la familia SakThai, desarrollada por el usuario Nanthasit sobre la base de Qwen/Qwen2.5-7B-Instruct. El modelo combina el comportamiento de uso de herramientas del adaptador `sakthai-context-7b-tools` con la capacidad de contexto largo del checkpoint `sakthai-context-7b-128k`, y esta pensado para generacion de texto, tool calling y tareas de agente con salidas estructuradas en ingles.

El modelo tiene 7.615.616.512 parametros y se distribuye en formato safetensors con licencia Apache 2.0, compatible con transformers, text-generation-inference y despliegue local en CPU via llama.cpp u Ollama. Su relevancia es limitada en la practica: el propio autor lo marca como DEPRECATED y superseded por la generacion posterior (diciembre de 2026), con resultados muy bajos en las evaluaciones verificadas en BF16 (5,7 % en `sakthai-bench-v2` estricto y 0,6 % en BFCL v3 AST). Aun asi, acumula 5.856 descargas en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformers, modelo denso tipo transformer decoder) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K (heredada del checkpoint `sakthai-context-7b-128k`, segun la model card) |
| Tipos de cuantizacion | No disponible de forma explicita; compatible con cuantizaciones de llama.cpp/GGUF para inferencia en CPU |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 23,3 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso basado en Qwen2.5-7B-Instruct, con 7.615.616.512 parametros. Se construye como un merge (fusion de pesos) de dos checkpoints previos de la misma familia: `Nanthasit/sakthai-context-7b-tools` (comportamiento de tool calling) y `Nanthasit/sakthai-context-7b-128k` (contexto largo), partiendo de Qwen/Qwen2.5-7B-Instruct.

Los datasets asociados al proyecto son `Nanthasit/sakthai-combined-v6`, `Nanthasit/sakthai-combined-v7` y `Nanthasit/sakthai-irrelevance-supplement`, orientados a tool calling, function calling y deteccion de irrelevancia (preguntas sin herramienta). No se proporcionan datos sobre volumen de tokens de entrenamiento, composicion exacta del dataset ni uso de RLHF o DPO. El modelo se distribuye para usar prompt de herramientas con formato XML de etiquetas `tools` (segun la seccion Intended Use de la model card).

## Capacidades

- Generacion de texto y chat conversacional en ingles.
- Tool calling y function calling con formato de prompt basado en etiquetas XML `tools`.
- Soporte de tareas de agente con contexto largo y salidas estructuradas.
- Deteccion de irrelevancia (decidir no invocar herramientas cuando no aplica), aunque solo parcialmente: 79,33 % en `irrelevance_tools` y 100 % en `irrelevance_no_tools`.
- Despliegue offline en CPU/edge mediante llama.cpp u Ollama.
- No se documentan capacidades de vision, audio, matemáticas avanzadas ni modo de razonamiento explicito.

## Casos de uso

- Prototipado de asistentes con tool calling en ingles: util para experimentar con el formato de prompt de etiquetas `tools` en sandbox locales antes de migrar a modelos mas recientes.
- Investigacion academica sobre fusion de checkpoints (merge) en modelos de tool calling de 7B: sirve como caso de estudio reproducible con evaluaciones publicadas en `sakthai-bench-v2`.
- Evaluacion comparativa de modelos en BFCL v3 AST y `sakthai-bench-v2`: el modelo dispone de artefactos de evaluacion publicos que permiten replicar medidas de seleccion de herramienta y argumentos.
- Experimentos de despliegue en CPU mediante llama.cpp/Ollama: al estar orientado a inferencia local, puede probarse en entornos sin GPU para medir latencias base de un modelo de 7B.
- Generacion de texto conversacional offline en ingles: para demos o entornos aislados con licencia permisiva (Apache 2.0).
- Deteccion basica de peticiones que no requieren herramienta: util como filtro previo en pipelines de agentes, dado su rendimiento del 100 % en `irrelevance_no_tools`.

## Benchmarks y rendimiento

Resultados en `sakthai-bench-v2` (500 muestras, ejecucion del 1 de agosto de 2026) para los pesos fusionados de este repositorio, en modo estricto:

| Categoria | Muestras | Selection | Arguments | Strict |
|---|---|---|---|---|
| irrelevance_no_tools | 50 | 100,00 | 100,00 | 100,00 |
| irrelevance_tools | 150 | 79,33 | 100,00 | 79,33 |
| parallel | 137 | 0,00 | 0,00 | 0,00 |
| simple | 122 | 7,38 | 7,38 | 7,38 |
| held_out | - | 10,71 | 10,71 | 10,71 |
| **Overall** | 500 | 38,78 | 45,53 | 38,78 |

Evaluaciones comparativas adicionales indicadas en la model card:

| Run | Selection | Arguments | Strict | Held-out | Fecha |
|---|---|---|---|---|---|
| Adaptador `sakthai-context-7b-tools` (PEFT sin merge, no es este modelo) | 56,4 | 12,3 | 12,3 | 53,7 | 2026-07-31 |
| Pesos fusionados, pasada re-evaluada anterior (solo selection) | 57,0 | - | - | - | 2026-07-30 |
| Benchmark BF16 verificado (diciembre de 2026) | - | - | 5,7 % `sakthai-bench-v2` strict / 0,6 % BFCL v3 AST | - | 2026-12 |

Los resultados son muy bajos en categorias clave de tool calling (parallel 0,00, simple 7,38). El autor recomienda usar los modelos posteriores de la familia (`sakthai-context-3b-merged-v8.1` con 86,5 % BFCL v3 AST y `sakthai-context-0.5b-merged-v8` con 47,6 %) para produccion.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 15,2 GB para pesos (7,615 B parametros x 2 bytes) mas overhead de activaciones y cache KV; unos 16-18 GB en funcion de la longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4): aproximadamente 4,5-5,5 GB.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB) para BF16 sin problemas; RTX 3090 (24 GB) tambien valida para BF16.
- Cabe en GPU consumer: si, en RTX 4090/3090 con BF16 y en GPUs de 8-12 GB (RTX 3080, RTX 4070) con cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers, text-generation-inference (la model card incluye el tag `text-generation-inference`), llama.cpp y Ollama (mencionados explicitamente para CPU/edge).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | BFCL v3 AST | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nanthasit/sakthai-context-7b-merged (este) | 7,6 B | Denso, pesos fusionados | 128K | 0,6 % (dic 2026) | Apache 2.0 | Hugging Face, 5.856 descargas |
| Nanthasit/sakthai-context-3b-merged-v8.1 | 3 B | Denso, pesos completos | No disponible | 86,5 % | Apache 2.0 | Hugging Face |
| Nanthasit/sakthai-context-0.5b-merged-v8 | 0,5 B | Denso, pesos completos | No disponible | 47,6 % | Apache 2.0 | Hugging Face |
| Nanthasit/sakthai-context-1.5b-tools-sft-v7 | 1,5 B | Adaptador LoRA | No disponible | 65,6 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct (modelo base) | 7,6 B | Denso | 128K | No disponible en la informacion | Apache 2.0 | Hugging Face |

En la comparativa interna de la familia, este modelo es el que peor rinde en BFCL v3 AST a pesar de ser el de mayor tamano (7B frente a 3B y 0,5B), por lo que el autor recomienda los modelos mas pequenos de generacion posterior.

## Limitaciones y advertencias

- Modelo DEPRECATED y superseded segun el propio autor desde diciembre de 2026; los benchmarks verificados en BF16 muestran 5,7 % en `sakthai-bench-v2` strict y 0,6 % en BFCL v3 AST, cifras muy bajas para tool calling en produccion.
- Cero rendimiento en la categoria `parallel` (llamadas paralelas a herramientas) y 7,38 % en `simple`, lo que invalida su uso para la mayoria de escenarios reales de agentes.
- Solo soporta ingles; no se documenta multilenguaje.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se aportan datos especificos; al ser un modelo base Qwen2.5 afinado, se espera el comportamiento tipico de la familia, pero no se reporta.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero conviene revisar la compatibilidad con la licencia del modelo base Qwen2.5-7B-Instruct.
- El `model-index` de la model card contiene evaluaciones correspondientes al adaptador `sakthai-context-7b-tools` sin merge, no al checkpoint fusionado; no deben confundirse ambas cifras.
- Repo de 23,3 GB, por encima del peso en BF16 de los 7,6 B parametros (unos 15,2 GB), lo que sugiere la coexistencia de multiples formatos o archivos adicionales en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-7b-merged
- Dataset de benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Resultado de evaluacion del modelo: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2/blob/main/results/sakthai-context-7b-merged.cross-model.yaml
- Resultado embebido en el repo: https://huggingface.co/Nanthasit/sakthai-context-7b-merged/blob/main/.eval_results/sakthai-bench-v2.yaml
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo recomendado flagship 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Modelo recomendado compacto 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Modelo recomendado 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Dataset de entrenamiento de generacion posterior: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Dataset combinado v6: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset combinado v7: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset de irrelevancia: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
