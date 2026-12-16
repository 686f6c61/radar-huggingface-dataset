# naiss-se/hemma-qwen4-35b-a3b-v0.5

## Resumen
`naiss-se/hemma-qwen4-35b-a3b-v0.5` es un modelo de lenguaje sueco post-entrenado por NAISS y Renaissance Labs, construido sobre `Qwen/Qwen4-35B-A3B`. Se trata de un Mixture-of-Experts (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, orientado a razonamiento, instrucciones y generacion de texto en sueco e ingles, con pesos bajo licencia Apache-2.0.

Su relevancia radica en que aplica RLVR (Reinforcement Learning with Verifiable Rewards) mediante GRPO directamente sobre el modelo base, sin una fase previa de SFT que, segun los autores, degradaba tareas suecas como ScaLA-sv. En la evaluacion local de 8 tareas generativas de EuroEval Swedish (clase 24B-40B open-weight) alcanza una media de 69,25, ligeramente por encima del modelo base (69,04), con mejoras en Swedish Facts (+2,50) y Winogrande (+1,14) y una tasa de alucinacion en RAGTruth-sv del 0,83%.

El modelo forma parte de la serie Hemma de post-entrenamiento soberano para el sueco, junto con otros modelos de NAISS como `hemma-gemma-4-12b-v0.7` y `hemma-prelude-9b-v0.4`, y esta pensado para despliegues europeos que requieran buen rendimiento en sueco con pesos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, basada en Qwen4 (`qwen4_moe`) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; repo de 113,7 GB) |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura MoE de `Qwen/Qwen4-35B-A3B`, con 35B parametros totales y 3B activos por token, lo que permite un coste de inferencia mucho menor que el de un modelo denso de 35B. La model card no detalla el numero de expertos, la dimension oculta ni la longitud de contexto nativa; solo se indica el pipeline `text-generation` y el tag `qwen4_moe`.

El post-entrenamiento se realizo con GRPO on-policy con recompensas verificables (RLVR) directamente desde el modelo base, evitando una fase inicial de SFT. Los autores reportan que en su ablacion previa (pipeline v0.4, SFT-first) ScaLA-sv caia de 69,3 a 23,2 y la alucinacion en RAGTruth-sv subia de 0,84% a 2,40%; con el enfoque directo de RL de v0.5 se conserva la calibracion del base (0,83% de alucinacion) y se evita el colapso. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico DPO adicional.

## Capacidades
- Generacion de texto y razonamiento en sueco e ingles, con foco en tareas de instrucciones y reasoning multi-paso.
- Clasificacion de alta precision y reconocimiento de entidades nombradas (NER) en sueco: segun la model card, `skolprov 86,24` y `scala-sv 71,39`.
- Resolucion de acertijos logicos tipo zebra (`zebra-puzzles-easy-sv`: 96,50 few-shot / 96,26 0-shot).
- Seguimiento estricto de instrucciones multilingues (`multi-ifeval-sv` 0-shot: 77,14).
- Traduccion EN-SV (`flores-en-sv` few-shot 63,95; `wmt24pp-en-sv` few-shot 58,39).
- Respuesta a preguntas con contexto tipo RAG con baja alucinacion (`ragtruth-sv`: 0,83%).
- Capacidad multimodal de entrada declarada por el tag `image-text-to-text`, aunque la model card no detalla el soporte de vision.
- No se documenta explicitamente soporte de tool calling ni de agentes multi-paso, aunque la model card lo propone para "multi-step agency workflows".

## Casos de uso
- Analisis legal y de politicas publicas en sueco: el modelo esta orientado a razonamiento complejo en sueco con 35B totales y 3B activos, lo que permite ejecutar analisis de documentos largos con coste de inferencia reducido y buena calibracion en tareas de generacion.
- Clasificacion y NER de alta precision en corpus suecos: los resultados en `skolprov` (86,24) y `scala-sv` (71,39) lo hacen adecuado para etiquetado de documentos oficiales, extraccion de entidades y auditoria de contenido.
- RAG en sueco con control de alucinacion: la tasa de 0,83% en `ragtruth-sv` lo hace util para asistentes documentales donde las respuestas deben anclarse al contexto recuperado.
- Traduccion EN-SV en pipelines editoriales: con puntuaciones de 63,95 en FLORES y 58,39 en WMT24PP few-shot, es viable para traduccion asistida de contenido no critico o como primera pasada con revision humana.
- Acertijos logicos y razonamiento estructurado: `zebra-puzzles-easy-sv` en 96,50 lo respalda para tareas de planificacion y resolucion de restricciones en sueco.
- Agentes y flujos de trabajo multi-paso en administracion publica sueca: la model card lo recomienda para "multi-step agency workflows"; su condicion de pesos abiertos Apache-2.0 facilita despliegues soberanos en infraestructura europea.
- Chat de instrucciones en sueco con seguimiento estricto: `multi-ifeval-sv` 77,14 lo hace adecuado para asistentes que deben respetar formatos y restricciones de salida.

## Benchmarks y rendimiento
Resultados locales de EuroEval Swedish (8 tareas generativas, clase 24B-40B open-weight), segun la model card. La evaluacion fue enviada a EuroEval para verificacion oficial (issue `EuroEval/EuroEval#2395`).

| Modelo | Params | SweReC | ScaLA-sv | SUC 3.0 | WikiQA | SweDN | Skolprov | SvFacts | Winogrande | Media 8 tareas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `naiss-se/hemma-qwen4-35b-a3b-v0.5` | 35B-A3B | 79,46 | 71,39 | 81,36 | 76,45 | 36,87 | 86,24 | 42,38 | 79,88 | 69,25 |
| `Qwen/Qwen4-35B-A3B` (base) | 35B-A3B | 79,67 | 72,47 | 81,47 | 76,44 | 36,90 | 86,77 | 39,88 | 78,74 | 69,04 |
| `Qwen/Qwen3.6-27B-FP8` | 28B | 76,56 | 63,98 | 83,47 | 74,55 | 37,29 | 81,78 | 35,07 | 80,47 | 66,65 |
| `Qwen/Qwen3.8-27B` | 28B | 76,46 | 67,03 | 85,91 | 73,82 | 38,07 | 78,59 | 23,72 | 75,33 | 64,87 |
| `Qwen/Qwen3.5-35B-A3B-FP8` | 34B-A3B | 78,29 | 66,01 | 72,68 | 68,96 | 38,42 | 82,15 | 22,47 | 77,90 | 63,36 |
| `google/gemma-4-31B-it` | 31B | 79,02 | 71,36 | 81,09 | 74,62 | 39,58 | 58,00 | 36,59 | 64,67 | 63,12 |
| `NbAiLab/borealis2-31b-preview` | 31B | 78,68 | 64,68 | 82,90 | 78,05 | 40,93 | 50,65 | 28,71 | 64,09 | 61,09 |
| `mistralai/Mistral-Small-3.1-24B-Instruct` | 24B | 79,45 | 63,94 | 72,06 | 80,08 | 37,97 | 61,50 | 35,46 | 49,61 | 60,01 |
| `google/gemma-4-26B-A4B-it` | 26B-A4B | 78,06 | 63,52 | 78,78 | 73,78 | 39,10 | 50,25 | 41,31 | 45,72 | 58,81 |

Notas de la model card: `swerec`, `scala-sv`, `suc3`, `multi-wiki-qa-sv` y `swedn` son few-shot; `skolprov`, `swedish-facts` y `winogrande-sv` son 0-shot para base y Hemma. Metricas adicionales: `ragtruth-sv` (alucinacion, 0-shot) 0,83% (base 0,84%); `zebra-puzzles-easy-sv` 96,50 few-shot / 96,26 0-shot; `multi-ifeval-sv` 0-shot 77,14; `flores-en-sv` 63,95 few-shot / 62,10 0-shot; `wmt24pp-en-sv` 58,39 few-shot / 51,69 0-shot. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repo ocupa 113,7 GB y los pesos estan en safetensors sin cuantizaciones publicadas.
- GPU recomendadas: no disponible de forma explicita; por tamano de 35B totales con 3B activos, cabria esperar despliegues en GPU de centro de datos (A100 80GB, H100) y, con cuantizacion, en GPUs consumer de gama alta, pero no hay datos confirmados.
- Si cabe en GPU consumer: no disponible.
- Opciones de despliegue: el modelo usa la libreria `transformers` y declara `endpoints_compatible`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Media EuroEval Swedish (8 tareas) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `naiss-se/hemma-qwen4-35b-a3b-v0.5` | 35B-A3B | no disponible | 69,25 | Apache-2.0 | Hugging Face (547 descargas) |
| `Qwen/Qwen4-35B-A3B` (base) | 35B-A3B | no disponible | 69,04 | no disponible en la informacion | Hugging Face |
| `google/gemma-4-31B-it` | 31B | no disponible | 63,12 | Gemma | Hugging Face |
| `mistralai/Mistral-Small-3.1-24B-Instruct` | 24B | no disponible | 60,01 | no disponible en la informacion | Hugging Face |

Frente al modelo base, la mejora es moderada en la media global (+0,21) pero se concentra en Swedish Facts (+2,50) y Winogrande (+1,14), con ligeras perdidas en SweReC (-0,21), ScaLA-sv (-1,08), SUC 3.0 (-0,11), WikiQA (+0,01) y Skolprov (-0,53). Frente a alternativas de 24B-31B, la ventaja principal es la combinacion de licencia Apache-2.0, pesos abiertos y enfoque soberano en sueco.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la model card; al estar entrenado sobre un base multilingue y afinado en sueco e ingles, puede heredar sesgos del corpus de sueco y del modelo base.
- Riesgo de alucinacion: la model card reporta 0,83% en `ragtruth-sv` 0-shot, similar al base (0,84%), pero no se han publicado tasas en otros dominios ni en generacion abierta.
- Limitaciones de contexto o idioma: solo se declaran sueco e ingles; no hay datos de longitud de contexto soportada. El rendimiento en otros idiomas no esta evaluado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base `Qwen/Qwen4-35B-A3B` puede tener condiciones adicionales no reflejadas en la ficha; conviene revisar la licencia del base antes de produccion.
- Caveats para produccion: la evaluacion es local y esta pendiente de verificacion oficial por EuroEval (issue abierto); no hay datos de cuantizaciones, latencia ni soporte de tool calling documentado; el tag `image-text-to-text` sugiere multimodalidad pero la model card no la describe, por lo que no debe asumirse en produccion sin validacion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/naiss-se/hemma-qwen4-35b-a3b-v0.5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper tecnico (PDF): https://huggingface.co/naiss-se/hemma-qwen4-35b-a3b-v0.5/blob/main/paper/hemma_swedish_post_training.pdf
- Fuente LaTeX del paper: https://huggingface.co/naiss-se/hemma-qwen4-35b-a3b-v0.5/blob/main/paper/hemma_swedish_post_training.tex
- Tracker de entrenamiento: https://learn.renaissancelabs.eu/runs/qwen4-35b-a3b-sv-hemma-v0.5-direct-rl/
- Issue de verificacion EuroEval: https://github.com/EuroEval/EuroEval/issues/2395
- Leaderboard sueco de EuroEval: https://euroeval.com/leaderboards/swedish
- Modelo hermano `hemma-gemma-4-12b-v0.7`: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.7
- Modelo hermano `hemma-prelude-9b-v0.4`: https://huggingface.co/naiss-se/hemma-prelude-9b-v0.4
- Modelo de embeddings `sv-embed-saga-v2`: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Cascada Ting: https://huggingface.co/naiss-se/ting-saga-0.4b-v1, https://huggingface.co/naiss-se/ting-qwen35-4b-v1, https://huggingface.co/naiss-se/ting-gemma4-31b-v1
