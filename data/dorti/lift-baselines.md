# dorti/LIFT-baselines

## Resumen

`dorti/LIFT-baselines` es un repositorio de modelos base y profesores publicados por el autor dorti como parte del trabajo de investigacion "Pretraining Latent Information Feedback Transformers with Teacher Supervision" (arXiv:2609.38149). No es un modelo unico, sino una coleccion organizada en subcarpetas que contiene los modelos Transformer estandar, los modelos destilados y los modelos profesores con los que se comparan y desde los que se entrenan los modelos LIFT (135M, 350M y 1B). Su proposito es servir de referencia reproducible para medir la ganancia atribuible a la arquitectura LIFT frente a un Transformer convencional entrenado en las mismas condiciones.

Todos los modelos son OLMo 2 estandar (`Olmo2ForCausalLM`, sin codigo personalizado), entrenados con el mix de etapa 1 de OLMo 2 (`allenai/olmo-mix-1124`), con el mismo orden de datos, semilla y planificador (WSD con un 10% de annealing) que las ejecuciones LIFT correspondientes. El repositorio ocupa 83.6 GB e incluye variantes "token-matched" (ven los mismos tokens que LIFT) y "compute-matched" (ven tantos tokens como los FLOPs de entrenamiento de LIFT, incluidas las pasadas del profesor).

Su relevancia ahora es metodologica: permite reproducir la comparativa del paper sin depender de checkpoints externos y aislar el efecto de la fusion de estados latentes frente a alternativas de destilacion clasica (KL directa, top-1.024 tokens con cola agregada, temperaturas y pesos variados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OLMo 2 Transformer decoder-only (`Olmo2ForCausalLM`, sin codigo personalizado) |
| Parametros totales | 135M en los submodelos documentados en la model card; el repo agrupa tambien profesores de mayor tamano (350M, 1B, 7B referenciados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el paper evalua con secuencias de 1.024 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16 safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en subcarpetas por modelo (libreria transformers) |

## Arquitectura y entrenamiento

La familia esta formada por Transformers OLMo 2 puros que actuan como linea base. En concreto se publican tres grupos: (1) *Transformer*, equivalente a LIFT sin la capa de fusion, entrenado con prediccion del siguiente token; (2) *Distillation*, el mismo Transformer con una perdida de destilacion hacia el mismo profesor que usa LIFT (top-1.024 tokens con cola agregada, temperatura 1.5, peso 1.5, conservando la perdida de siguiente token salvo indicaciones concretas); y (3) *Teachers*, los Transformers cuyas distribuciones de siguiente token se usaron como estados LIFT durante el preentrenamiento.

El entrenamiento emplea el mix de etapa 1 de OLMo 2 (`allenai/olmo-mix-1124`), con el mismo orden de datos, semilla y planificador WSD (annealing del 10%) que las ejecuciones LIFT comparadas. Las variantes *token-matched* consumen los mismos tokens que LIFT y las *compute-matched* consumen tantos tokens como los FLOPs de entrenamiento de LIFT contando las pasadas del profesor. Los presupuestos de tokens documentados van de 13,4B a 60,4B, con semillas 6198, 6199 y 6200, lo que permite medir varianza entre semillas. No se indica uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en ingles (pipeline `text-generation`).
- Razonamiento y modelado de lenguaje de escala pequena (135M), orientado a investigacion, no a tareas complejas de agente.
- Modelo base: no se documenta ajuste por instrucciones ni modo conversacional.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles (`language: en`).
- Capacidad especial: los submodelos de destilacion incorporan una senal de profesor via KL top-1.024 con cola agregada, util para experimentos de destilacion a escala de 135M.
- Nota de eval: los resultados publicados son de perplejidad en C4, no de tareas downstream.

## Casos de uso

- Reproduccion de la linea base del paper LIFT: cargar las subcarpetas `135M/transformer-token-matched/*` y `135M/transformer-compute-matched-*` para verificar las cifras de perplejidad reportadas (por ejemplo, 28,27-28,35 en C4 para 60,4B tokens compute-matched frente a 28,99-29,05 para destilacion a 43B tokens) en un entorno controlado.
- Ablacion de tecnicas de destilacion: comparar directamente `distillation-variants/tau1` (C4 PPL 31,80), `full-vocab-fkl-tau1` (32,66) y `full-vocab-fkl-tau1-annealed` (32,29) sobre el mismo presupuesto de 13,4B tokens y semilla para elegir la perdida de destilacion mas adecuada en futuros entrenamientos.
- Investigacion sobre presupuesto de computo del profesor: usar los pares `past-teacher-budget/distillation-*` y `transformer-*-matched-*` para cuantificar cuanto profesor "extra" (29,6B vs 43,0B tokens) compensa un estudiante de 135M.
- Validacion de infraestructura de entrenamiento: los modelos son OLMo 2 puros y se cargan con `AutoModelForCausalLM`, por lo que sirven para probar pipelines de preentrenamiento/after-training reproducibles con semillas multiples (6198-6200) y planificador WSD.
- Evaluacion de destilacion top-k con cola agregada frente a KL completa: el conjunto de variantes permite medir el impacto de truncar el vocabulario a 1.024 tokens frente a usar el vocabulario completo.
- Benchmark interno de eficiencia en inferencia a 135M: modelos pequenos en bf16, utiles como caso de prueba para medir throughput y latencia en GPU consumer antes de escalar a modelos LIFT mayores.

## Benchmarks y rendimiento

Los unicos datos publicados son de perplejidad en C4 sobre el conjunto de evaluacion del paper (971 secuencias de 1.024 tokens del split de validacion C4 de OLMo 2). No se reportan MMLU, HumanEval, GSM8K ni otras tareas.

| Subcarpeta | Tamano | Tokens | Descripcion | C4 PPL |
|---|---|---|---|---|
| `135M/distillation-teacher-350M-38.4B` | 135M | 13.4B | Destilacion desde profesor 350M@38.4B | 31.31 |
| `135M/distillation-variants/full-vocab-fkl-tau1` | 135M | 13.4B | FKL sobre vocabulario completo, tau 1, sin perdida next-token | 32.66 |
| `135M/distillation-variants/full-vocab-fkl-tau1-annealed` | 135M | 13.4B | FKL vocabulario completo + annealing con next-token | 32.29 |
| `135M/distillation-variants/tau1` | 135M | 13.4B | Destilacion con tau 1 | 31.80 |
| `135M/distillation/seed6198` | 135M | 13.4B | Destilacion top-1.024 + cola, tau 1.5 | 31.77 |
| `135M/distillation/seed6199` | 135M | 13.4B | Destilacion, semilla 6199 | 31.83 |
| `135M/distillation/seed6200` | 135M | 13.4B | Destilacion, semilla 6200 | 31.84 |
| `135M/past-teacher-budget/distillation-29.6B-*` | 135M | 29.6B | Destilacion, 29.6B tokens (3 semillas) | 29,69 / 29,72 / 29,71 |
| `135M/past-teacher-budget/distillation-43.0B-*` | 135M | 43B | Destilacion, 43,0B tokens (3 semillas) | 29,00 / 29,05 / 28,99 |
| `135M/past-teacher-budget/transformer-compute-matched-41.5B-*` | 135M | 41.5B | Transformer compute-matched a LIFT@29.6B | 29,01 / 29,09 / 29,04 |
| `135M/past-teacher-budget/transformer-compute-matched-60.4B-*` | 135M | 60.4B | Transformer compute-matched a LIFT@43.0B | 28,27 / 28,35 / 28,30 |
| `135M/past-teacher-budget/transformer-token-matched-29.6B-6199/6200` | 135M | 29.6B | Transformer token-matched, semillas 6199/6200 | 29,89 / 29,80 |
| `135M/past-teacher-budget/transformer-token-matched-43.0B-*` | 135M | 43B | Transformer token-matched 43,0B (3 semillas) | 28,93 / 29,01 / no disponible en extracto |

## Requisitos de hardware

- VRAM para 135M en bf16: aproximadamente 0,3 GB de pesos, mas KV cache y estado de activaciones; cabe holgadamente en cualquier GPU consumer de 8 GB o incluso en CPU.
- Profesores referenciados de mayor tamano (350M, 1B): 350M en bf16 ronda 0,7 GB; 1B ronda 2 GB; 7B referenciado (allenai/OLMo-2-1124-7B) es externo y no forma parte de este repo.
- GPUs recomendadas: para evaluar 135M basta una RTX 3060/4070/4090; para entrenar o re-entrenar las variantes se necesitan GPUs de mayor memoria (A100, H100) segun el presupuesto de tokens.
- Opciones de despliegue: transformers (`AutoModelForCausalLM` con `subfolder`, como muestra la model card), y por ser safetensors compatibles con la libreria transformer, deberia ser convertible a otros runtimes; la model card no documenta conversion a GGUF ni uso con vLLM, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `dorti/LIFT-baselines` (Transformer/Distillation 135M) | 135M | no disponible | apache-2.0 | Hugging Face |
| `dorti/LIFT-135M` | 135M | no disponible | no disponible en la informacion | Hugging Face |
| `allenai/OLMo-2-0425-1B` (profesor de referencia) | 1B | no disponible | no disponible en la informacion | Hugging Face |
| `allenai/OLMo-2-1124-7B` (profesor de referencia) | 7B | no disponible | no disponible en la informacion | Hugging Face |

La comparativa detallada frente a LIFT-135M/350M/1B corresponde al paper arXiv:2609.38149 y a `dorti/LIFT-paper-models`; los datos de perplejidad de esas variantes no estan en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: genera texto autoregresivo pero no sigue instrucciones ni tiene modo conversacional.
- Solo ingles; no se documenta soporte multilingue.
- Tamano reducido (135M): capacidad de razonamiento y conocimiento del mundo muy limitada; los usos son de investigacion y evaluacion, no de produccion general.
- Riesgo de alucinacion alto en tareas abiertas, como corresponde a un modelo base pequeno.
- La evaluacion publicada es unicamente perplejidad C4; no hay garantia de rendimiento en tareas downstream.
- El repositorio ocupa 83,6 GB y contiene multiples subcarpetas; hay que cargar el `subfolder` correcto para evitar descargas innecesarias.
- Licencia Apache 2.0, pero conviene revisar los terminos del dataset de entrenamiento (`allenai/olmo-mix-1124`) y del modelo base OLMo 2 antes de uso comercial.
- No hay datos de cuantizacion ni de despliegue optimizado; el uso en produccion exigiria validacion adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dorti/LIFT-baselines
- Paper: https://arxiv.org/abs/2609.38149
- Codigo: https://github.com/dortirosh1/LIFT
- LIFT-135M: https://huggingface.co/dorti/LIFT-135M
- LIFT-350M: https://huggingface.co/dorti/LIFT-350M
- LIFT-1B: https://huggingface.co/dorti/LIFT-1B
- Modelos del paper: https://huggingface.co/dorti/LIFT-paper-models
- Profesor OLMo 2 1B: https://huggingface.co/allenai/OLMo-2-0425-1B
- Profesor OLMo 2 7B: https://huggingface.co/allenai/OLMo-2-1124-7B
- Dataset: https://huggingface.co/datasets/allenai/olmo-mix-1124
