# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-sr2` es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el usuario de Hugging Face `dimitarpg13` dentro del proyecto SemSimula. No es un transformer con atencion clasica: es un modelo fisicamente informado, basado en mecanica lagrangiana y en un potencial escalar, entrenado sobre OpenWebText en ingles. Forma parte de la generacion 3 (Gen 3) de la escalera experimental del autor, un estudio pre-registrado de ablaciones de mecanismo con gradientes activos ("live gradients").

El modelo tiene una arquitectura de dos capas (L=2) con ancho d=384, sin bloque de atencion ("no-attention-block"), y una unica modificacion respecto a su precursor F3.1: los modos rigidos de su potencial se integran como osciladores amortiguados forzados exactos (SR2) en lugar de con el paso dividido deriva-friccion-deriva. El resultado principal es que el modelo iguala al precursor con una perplejidad de validacion de 58,32 sobre OpenWebText, a costa de un 34 % mas de tiempo por paso.

Su relevancia es investigadora: permite estudiar si un modelo no-transformer con dinamica conservativa converge en profundidad a un flujo por capa, y proporciona un control experimental con presupuesto de tokens identico (532.480.000 tokens) frente a variantes con atencion de espacio de Fock y frente a un brazo con GPT-2 apareado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer; modelo de lenguaje conservativo con potencial escalar, mecanica lagrangiana y flujo amortiguado del modo rigido (SR2); 2 capas, ancho 384; sin bloque de atencion |
| Parametros totales | No disponible (repo de 0,6 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | 512 tokens (bloque de entrenamiento y evaluacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria `pytorch`; pesos y configuracion del repo) |

## Arquitectura y entrenamiento

El modelo sustituye la atencion y las capas transformer por una dinamica de tipo mecanico: cada capa integra en el tiempo (Δt = 4 por capa) una ecuacion de movimiento derivada de un potencial escalar aprendido (Vθ), con fuerzas calculadas por autograd incluso en inferencia. La variante SR2 integra los modos rigidos de ese potencial como osciladores forzados y amortiguados exactos, en lugar del paso dividido deriva-friccion-deriva de F3.1. En inferencia se puede subdividir cada capa en k subpasos (parámetro `substeps_per_layer`), lo que aproxima un flujo por capa convergente; k=1 equivale exactamente al modelo entrenado. El modelo es "conservative-only" y sin termino de no repulsion (`none-norc`).

El entrenamiento se realizo sobre OpenWebText con un presupuesto fijo de 532.480.000 tokens (32.500 pasos × 32 × 512), identico para todos los modelos de la tabla comparativa, con corpus, tokenizador y lotes de validacion compartidos. El estudio esta pre-registrado, con dos experimentos principales: E1 (penalizacion de Gate 3 a N=3 cae de 0,89 a 0,405 nats) y E2 (perplejidad establecida dentro del +3 % de F3.1). La salud del entrenamiento fue estable: 0 eventos de watchdog, 0 picos y la norma de gradiente global solo supero 1,0 en 1 de 650 pasos registrados (maximo 1,16). No se indica uso de RLHF, DPO ni fine-tuning de preferencias.

## Capacidades

- Generacion de texto en ingles a partir de contexto de 512 tokens.
- Modelo de lenguaje autoregresivo puro: genera logits y tokens; no hay capacidades de vision, audio ni multimodalidad.
- Inferencia configurable en profundidad efectiva: `substeps_per_layer` = k subdivide cada capa en k subpasos, aproximando un flujo por capa convergente (k > 1 solo en modo `eval`).
- Las fuerzas se calculan con autograd tambien en inferencia, por lo que el despliegue requiere `torch.enable_grad()`.
- No hay soporte documentado de tool calling, function calling, uso de agentes ni razonamiento multi-paso explicito.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- Pensada como plataforma de investigacion para ablaciones de mecanismo y estudios de profundidad ("depth ladder"), no como modelo de proposito general.

## Casos de uso

- Investigacion en arquitecturas no-transformer: usar el modelo como referencia reproducible para comparar dinamica conservativa frente a atencion (por ejemplo, contra el brazo con atencion de espacio de Fock o contra GPT-2 apareado con el mismo presupuesto de tokens).
- Estudio de convergencia de profundidad en inferencia: barrer `substeps_per_layer` (k = 1..8) sobre el mismo checkpoint para medir como evoluciona la perplejidad y validar experimentalmente el flujo por capa.
- Reproduccion de estudios pre-registrados: replicar los experimentos E1/E2 con los mismos lotes de validacion de OpenWebText y el mismo presupuesto de 532,48 millones de tokens.
- Ablaciones de integradores numericos: comparar el integrador exacto SR2 con el paso dividido de F3.1 midiendo el coste por paso (1,72 s frente a 1,28 s) y su efecto en la perplejidad.
- Docencia y divulgacion sobre modelos fisicamente informados: ilustrar como un potencial escalar y una mecanica lagrangiana pueden generar texto sin mecanismo de atencion.
- Analisis de estabilidad de entrenamiento: comparar la frecuencia de picos de gradiente (1/650 frente a 4/650 en F3.1) como metrica de robustez de recetas de entrenamiento.
- Evaluacion comparativa de perplejidad bajo distribucion fija: servir como punto de control en la tabla de la escalera experimental del autor (F3.1, Fock-PARFLM, GPT-2 apareado).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Metrica | Valor |
|---|---|
| Perplejidad de validacion (OpenWebText, bloque 512, valor establecido) | 58,32 (media de las tres ultimas evaluaciones a 500 pasos: 58,28; 58,36; 58,32) |
| Mejor perplejidad registrada | 56,49 en el paso 31.000 |

Comparativa con modelos del mismo estudio a presupuesto de tokens identico:

| Modelo | Perplejidad establecida | Diferencia frente a este modelo | Frente a GPT-2 apareado |
|---|---:|---:|---:|
| **Este modelo (SR2)** | **58,32** | — | 1,171× |
| F3.1 (mismo modelo con paso dividido) | 57,76 | +1,0 % | 1,160× |
| Fock-PARFLM, L=2, gradientes activos (no conservativo) | 53,12 | +9,8 % | 1,066× |
| Brazo GPT-2 apareado | 49,81 | +17,1 % | 1,000× |

Perplejidad de validacion frente al numero de subpasos por capa k:

| Subpasos por capa k | 1 | 2 | 3 | 4 | 6 | 8 |
|---|---:|---:|---:|---:|---:|---:|
| Flujo por capa, lotes nuevos (FLOW-R) | 55,04 | 67,64 | 59,83 | 61,00 | 61,08 | 61,09 |

(La informacion proporcionada se corta tras esta fila; no se dispone de la fila FLOW-C.)

## Requisitos de hardware

- No se publican requisitos de VRAM en la informacion disponible; el repositorio ocupa 0,6 GB y la arquitectura tiene 2 capas con d=384, por lo que es un modelo de escala pequena, pero el calculo de fuerzas por autograd durante toda la inferencia incrementa el coste frente a un modelo transformer de tamano similar.
- GPU recomendadas: no disponible. Por tamano del repo probablemente cabe en GPU de consumo (familias RTX), pero no hay datos confirmados en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible (no confirmado en la informacion).
- Opciones de despliegue: solo PyTorch (`library_name: pytorch`); no se documenta exportacion a GGUF ni compatibilidad con vLLM, llama.cpp, Ollama o TGI. La inferencia requiere modo `eval`, `torch.enable_grad()` y el parametro `substeps_per_layer`.
- Latencia y throughput: el autor reporta un coste de 34 % mas de tiempo por paso de entrenamiento frente a F3.1 (1,72 s frente a 1,28 s); no se publican cifras de latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SR2, Gen 3) | No disponible (repo 0,6 GB) | 512 | 58,32 | CC-BY-4.0 | Hugging Face, solo PyTorch |
| F3.1 (mismo modelo, paso dividido) | No disponible | 512 | 57,76 | No disponible en la informacion | Hugging Face |
| Fock-PARFLM L=2 live (no conservativo) | No disponible | 512 | 53,12 | No disponible en la informacion | Hugging Face |
| Brazo GPT-2 apareado | No disponible | No disponible | 49,81 | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Solo entrenado y declarado para ingles; sin cobertura multilingue.
- Ventana de contexto corta: 512 tokens. No apta para tareas que requieran contexto largo.
- Perplejidad notablemente peor que el brazo GPT-2 apareado con el mismo presupuesto (1,171×), por lo que su calidad de generacion es limitada frente a transformers de tamano comparable.
- Las metricas del model-index estan marcadas como no verificadas (`verified: false`); los benchmark proceden del autor.
- La arquitectura no es un transformer y no tiene bloque de atencion: las herramientas estandar de despliegue de LLM (vLLM, llama.cpp, Ollama, TGI) probablemente no la soportan, ya que la informacion solo documenta PyTorch.
- La inferencia requiere calculo de fuerzas con autograd (`torch.enable_grad()`), lo que implica mayor consumo de memoria y computo que una pasada forward habitual; debe considerarse en entornos de produccion.
- Las subidas de `substeps_per_layer` se rechazan en modo entrenamiento y solo son validas en `eval`.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero no es una licencia de modelo abierto tipo Apache 2.0; conviene revisar las obligaciones de atribucion en produccion.
- Es un artefacto de investigacion pre-registrada (eperimento de ablacion), no un modelo orientado a producto; se desaconseja su uso en aplicaciones de cara al usuario sin evaluacion adicional de calidad y sesgos.
- Riesgo de alucinacion: no se publican evaluaciones especificas de fidelidad o sesgo; con perplejidad ~58 en OpenWebText, la generacion libre sera propensa a incoherencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Precursor F3.1: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Variante SR2-mix: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-vfmix
- Variante SR2-NP (sin fuerza de pares): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Fock-PARFLM L=2 live gradients: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Brazo GPT-2 apareado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Gen 3 (escalera live-gradient): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Coleccion Gen 3 de par de fuerzas de campo medio: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
- Nota sobre el flujo por capa: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md#n-per-layer-flow
- Tests de invariancia al refinamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Refinement_Invariance_Tests.md
- Experimentos de refinamiento y entrenamiento con paso variable: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md#n-gates
- Flujo por capa sobre lotes nuevos: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test_on_Fresh_Batches.md
- Celdas de diagnostico del cuaderno de la escalera: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md#n-cell-6b-7
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
