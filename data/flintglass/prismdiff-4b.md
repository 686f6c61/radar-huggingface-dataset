# flintglass/PrismDiff-4B

## Resumen

PrismDiff-4B es un ajuste fino por LoRA SFT (r=64) del modelo Qwen/Qwen3.5-4B, desarrollado por Flintglass Labs, especializado en revision automatizada de pull requests y categorizacion de bugs en ocho clases. El modelo parte de una arquitectura transformer densa de 4.205.751.296 parametros y se entrena exclusivamente sobre el corpus sintetico flintglass/PrismDiff-Hard-Corpus, compuesto por diffs contrafactuales verificados por ejecucion en 14 dominios de ingenieria distintos.

El problema que aborda es el alto ratio de falsos positivos en herramientas de revision de codigo automatizada: el modelo base sin ajustar presenta un 68,20% de FPR sobre casos benignos dificiles, mientras que PrismDiff-4B lo reduce al 1,60% manteniendo una sensibilidad del 86,40%. Esto lo hace relevante para integrarse en pipelines de CI/CD donde la señal debe ser precisa y el ruido bajo.

La relevancia actual radica en su tamano contenido (4B parametros, 8,4 GB en BF16) combinado con una licencia Apache-2.0 plena, lo que permite despliegue en infraestructura propia sin restricciones de uso comercial. El modelo se distribuye con cuantizaciones GGUF y una demo interactiva publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-4B), ajuste fino LoRA SFT r=64 |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos principales); GGUF disponible en repo separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en flintglass/PrismDiff-4B-GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA de rango 64 sobre el transformer denso Qwen3.5-4B. El entrenamiento se realizo exclusivamente sobre flintglass/PrismDiff-Hard-Corpus, un conjunto 100% sintetico de diffs de pull request contrafactuales verificados por ejecucion, distribuidos en 14 dominios de ingenieria. El checkpoint seleccionado corresponde a la epoca 3, elegido estrictamente sobre validation.jsonl (300 pares en 2 dominios disjuntos, con mejor precision pairwise de validacion del 85,33%).

La innovacion principal es la naturaleza contrafactual del corpus: cada par de diffs contrasta una version correcta frente a una defectuosa, lo que fuerza al modelo a discriminar cambios funcionalmente relevantes frente a variaciones benignas. Los splits de train, validation y hard_test usan dominios de ingenieria estrictamente disjuntos y diffs unicos, aunque todos fueron sintetizados por el mismo pipeline dual verificado por ejecucion (openai/gpt-oss-120b + google/gemma-4-26b-a4b-it). No se documentan fases de RLHF ni DPO.

## Capacidades

- Revision automatizada de pull requests con deteccion de defectos y baja tasa de falsos positivos.
- Categorizacion de bugs en ocho clases distintas.
- Analisis de diffs de git como formato de entrada principal.
- Razonamiento contrafactual sobre cambios de codigo (comparar version correcta frente a defectuosa).
- Generacion de texto y modo conversacional (pipeline text-generation, conversational).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (thinking mode, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Revision de pull requests en CI/CD: el modelo analiza el diff de cada PR y emite un veredicto con categoria de bug, integrándose como paso de pre-merge con FPR del 1,60% sobre casos benignos dificiles, lo que reduce el ruido frente a revisores humanos.
- Triaje automatizado de issues y PRs: clasifica los cambios entrantes en las ocho categorias de bug, permitiendo enrutar cada PR al revisor o equipo adecuado segun el tipo de defecto detectado.
- Filtrado de falsos positivos en herramientas SAST: se usa como segunda opinion sobre alertas estaticas, descartando las que no corresponden a cambios funcionalmente relevantes gracias a su entrenamiento contrafactual.
- Generacion de comentarios de revision: produce descripciones breves (57,2 tokens de media, un 49,8% menos que el base) que pueden publicarse directamente como comentarios en la plataforma de control de versiones.
- Auditoria de cambios en dominios de ingenieria especificos: al haber sido entrenado en 14 dominios, puede aplicarse a revisiones de codigo en areas acotadas donde el corpus sintetico cubre patrones representativos.
- Despliegue en infraestructura propia: con 4B parametros y licencia Apache-2.0, cabe en GPUs de consumo y permite revision de codigo sin enviar el codigo a servicios externos, util para equipos con requisitos de confidencialidad.
- Evaluacion comparativa de modelos de revision: sirve como baseline ligero en investigacion sobre deteccion de bugs, dado su bajo coste de inferencia y su rendimiento medido frente a modelos de hasta 120B.

## Benchmarks y rendimiento

Evaluacion sobre PrismDiff-Hard (hard_test, n = 500 pares contrafactuales / 1.000 PR diffs, 4 dominios no vistos; temperature=0.0, max_tokens=384):

| Modelo | Pairwise Acc | Bug F1 | Hard-Benign FPR | Bug Recall | 8-Class Cat Acc | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| PrismDiff-4B (Epoch 3) | 85,80% | 91,91% | 1,60% | 86,40% | 82,80% | 57,2 |
| Qwen3.5-4B (base sin ajustar) | 26,20% | 70,91% | 68,20% | 92,40% | 68,80% | 113,9 |
| Gemma-4-31B-IT | 53,80% | 75,88% | 26,60% | 77,40% | 63,40% | 96,6 |
| Qwen3.8-27B | 51,80% | 76,49% | 35,00% | 83,60% | 66,00% | 113,1 |
| Qwen3.6-35B-A3B | 50,40% | 74,88% | 35,00% | 80,80% | 63,00% | 135,6 |
| GPT-OSS-120B | 47,00% | 74,62% | 41,80% | 84,40% | 63,80% | 145,8 |
| DeepSeek-V3.2 | 39,20% | 73,12% | 53,40% | 88,40% | 72,00% | 76,4 |

Los baselines de modelos frontera se evaluaron zero-shot sin ajuste sobre este corpus. El modelo supera al base en 59,60 puntos de precision pairwise y reduce el FPR en 66,60 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB solo para pesos, mas overhead de activaciones y KV cache (estimacion orientativa en torno a 10-12 GB en funcion de la longitud de contexto).
- VRAM estimada en cuantizacion GGUF: no disponible en la informacion proporcionada; dependeria del nivel de cuantizacion elegido.
- GPU recomendadas: A100, H100 para despliegue de alta concurrencia; RTX 4090 y GPUs consumer de gama alta para inferencia en BF16.
- Cabe en GPU consumer: si, en modelos con 16 GB o mas de VRAM para BF16; con cuantizaciones GGUF cabria en GPUs de menor capacidad (no se especifican niveles).
- Opciones de despliegue: llama.cpp y Ollama mediante los pesos GGUF publicados; vLLM y TGI para safetensors BF16 (compatibilidad no verificada en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada; el modelo genera una media de 57,2 tokens por respuesta, lo que reduce el coste de decodificacion frente al base (113,9 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pairwise Acc | Bug F1 | Hard-Benign FPR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| PrismDiff-4B | 4,2B | no disponible | 85,80% | 91,91% | 1,60% | Apache-2.0 | Hugging Face + GGUF + demo |
| Qwen3.5-4B (base) | ~4B | no disponible | 26,20% | 70,91% | 68,20% | no disponible | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 53,80% | 75,88% | 26,60% | no disponible | Hugging Face |
| GPT-OSS-120B | 120B | no disponible | 47,00% | 74,62% | 41,80% | no disponible | Hugging Face |

PrismDiff-4B obtiene la mejor precision pairwise y el menor FPR de la comparativa con un orden de magnitud menos de parametros que las alternativas de 27B a 120B, aunque su ventaja es especifica del dominio de revision de diffs y no se ha evaluado en tareas generales.

## Limitaciones y advertencias

- Sesgo de distribucion sintetica: todo el corpus de entrenamiento es sintetico y generado por el mismo pipeline dual (gpt-oss-120b + gemma-4-26b-a4b-it), lo que puede introducir sesgos sistematicos no representativos de codigo real.
- Riesgo de sobreajuste al dominio: el modelo esta especializado en revision de diffs y categorizacion de bugs; su rendimiento en tareas generales de generacion de texto no se ha evaluado y probablemente sea inferior al base.
- Solo ingles: el modelo declara unicamente el idioma ingles, por lo que no es fiable para revisiones de codigo con comentarios o documentacion en castellano u otros idiomas.
- Longitud de contexto no documentada: se desconoce la ventana efectiva, lo que limita la planificacion para diffs muy extensos.
- Riesgo de alucinacion: como todo modelo generativo, puede emitir categorias o justificaciones incorrectas; el FPR bajo en el benchmark no garantiza el mismo comportamiento en codigo fuera de los 14 dominios de entrenamiento.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Modelo muy reciente y con traccion nula: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de terceros.
- Baselines no ajustados: las comparaciones con modelos frontera se realizaron zero-shot, por lo que no reflejan el rendimiento de esos modelos si se ajustaran al mismo corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismDiff-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismDiff-4B-GGUF
- Demo interactiva: https://huggingface.co/spaces/flintglass/PrismDiff-Demo
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
