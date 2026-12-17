# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vs234

## Resumen

semsimula-ladder-live-code-d384-l2-none-norc-sr2-vs234 (denominado SR4a-CODE en su model card) es un modelo de lenguaje de investigacion desarrollado por el usuario dimitarpg13 dentro de la familia semsimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y mecanica lagrangiana, con inferencia sin atencion y memoria constante. Tiene 76.572.110 parametros, dos capas y se ha entrenado exclusivamente sobre codigo Python del dataset CodeParrot clean.

El objetivo del experimento es estudiar si entrenar con distinto numero de pasos de integracion (N = 2, 3 o 4) permite que el modelo mantenga calidad cuando se le evalua con un numero de pasos distinto al de entrenamiento (refinamiento). La conclusion del autor es que el refinamiento funciona dentro de la banda entrenada (N = 3 y 4) pero no fuera de ella (N = 8 pierde 1,39 nats). La relevancia radica en que explora una alternativa no-transformer con inferencia de memoria constante, un area activa de investigacion frente a la complejidad cuadratica de la atencion.

El modelo se publica bajo licencia CC-BY-4.0, solo soporta ingles y esta orientado a investigacion, no a produccion. El repositorio ocupa 0,3 GB y acumula 618 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer; modelo de lenguaje conservativo (scalar potential, lagrangian mechanics, energy-based model), sin atencion, inferencia de memoria constante |
| Parametros totales | 76.572.110 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado a block 512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria pytorch); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo no-transformer, sin atencion, que avanza los estados de los tokens mediante un flujo amortiguado de segundo orden. Cada capa aplica un paso Δt de ese flujo; el modelo tiene dos capas (d384, l2) y emplea un potencial gaussiano anisotropico, integracion BAOAB y geometria riemanniana con metricas de Jacobi y geodesicas riemannianas. El numero de pasos N se sortea por cada paso de optimizador entre {2, 3, 4}, y el paso j de la caminata usa la capa entrenada ⌊jL/N⌋. No se anaden parametros por cambiar N.

El entrenamiento se realizo sobre exactamente 315.392.000 tokens de CodeParrot clean (19.250 pasos × 32 × 512), con el esquema WSD de la escalera durante 16.250 pasos y 3.000 pasos adicionales en el suelo de learning rate, desde el paso 0 con semilla 0. La ejecucion completa duro 8,3 horas en una sesion (1,55 s por paso), con pico de memoria de 60,5 GB en entrenamiento y 46,2 GB en evaluacion. No hubo normas de gradiente no finitas y el monitor de fuga SCAF estuvo limpio en los puntos de control 5.000, 10.000 y 15.000.

## Capacidades

- Generacion de texto en ingles, orientada especificamente a codigo Python.
- Modelado de lenguaje autoregresivo con perplexidad de validacion de 6,1423 a block 512 (media de las tres ultimas evaluaciones de 500 pasos).
- Inferencia con memoria constante gracias a la ausencia de atencion.
- Refinamiento variable: el mismo modelo puede evaluarse con distinto numero de pasos N, con mejor rendimiento en la banda entrenada (N = 3 y 4) que en N = 2.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no, solo ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre arquitecturas no-transformer: el modelo sirve como banco de pruebas reproducible para comparar flujos conservativos frente a transformers bajo presupuesto de tokens emparejado (315,4 M tokens), permitiendo estudiar el efecto del numero de pasos de integracion en la calidad.
- Estudio de refinamiento y discretizacion: con N = 2, 3 y 4 se puede medir la penalizacion ln(PPL_N / PPL_2) y analizar si un flujo discretizado converge al aumentar los pasos, util para validar tecnicas de integracion numerica en modelos generativos.
- Completado de codigo Python en entornos de investigacion: al estar entrenado sobre CodeParrot clean, puede generar fragmentos de Python, aunque su perplexidad (6,14) y tamano (76,6 M) lo limitan a prototipos y experimentos, no a produccion.
- Evaluacion de inferencia de memoria constante: adecuado para escenarios con restricciones de memoria donde no se quiere almacenar una cache KV creciente, como dispositivos embebidos o entornos de investigacion con recursos acotados.
- Ablacion de mecanismos: las etiquetas de la model card (mechanism-ablation, ladder-study, pre-registered) indican que el modelo esta disenado para experimentos controlados donde se comparan variantes (dos, cuatro y ocho capas; una o dos fosas) con el mismo presupuesto de entrenamiento.
- Reproduccion de resultados cientificos: al publicarse con semilla 0, batches emparejados con SO-CODE y notas de acompanamiento en GitHub, sirve para replicar y auditar los hallazgos sobre refinamiento dentro y fuera de la banda entrenada.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | CodeParrot clean (Python), validation | Perplexity | 6,1423 |

La metrica corresponde a la perplexidad de validacion a block 512, asentada (media de las tres ultimas evaluaciones de 500 pasos a block 512), sobre los primeros 2 M tokens de los ficheros de validacion de CodeParrot.

Resultados adicionales de la model card (penalizacion ln(PPL_N / PPL_2) en nats, leida sobre 12 batches fijos de 4 × 512 tokens):

| N | Δt | Entrenado en N | Perplexidad SR4a-CODE | Penalizacion SR4a-CODE | Perplexidad SO-CODE | Penalizacion SO-CODE |
|---:|---:|---|---:|---:|---:|---:|
| 2 | 4,00 | si | 5,21 | 0 | 5,06 | 0 |
| 3 | 2,67 | si | 5,01 | −0,039 | 9,59 | +0,639 |
| 4 | 2,00 | si | 5,07 | −0,027 | 20,91 | +1,418 |
| 6 | 1,33 | no | 8,17 | +0,450 | 50,95 | +2,311 |
| 8 | 1,00 | no | 20,98 | no disponible | no disponible | no disponible |

Diferencia emparejada frente a SO-CODE a lo largo del entrenamiento (media de la diferencia en log perplexidad y desviacion estandar):

| Pasos | SR4a-CODE − SO-CODE (nats) | SD | Evaluaciones |
|---|---:|---:|---:|
| 2.000–4.000 | +0,052 | 0,019 | 5 |
| 8.000–10.500 | +0,049 | 0,011 | 6 |
| 11.000–16.000 | +0,034 | 0,007 | 11 |
| 16.000–19.000 | +0,025 | 0,002 | 7 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El autor reporta 46,2 GB de pico en evaluacion, pero ese dato corresponde al proceso de evaluacion completo con batches de 4 × 512 tokens y no a una inferencia aislada.
- VRAM en entrenamiento: 60,5 GB de pico (un paso N = 4 retiene las activaciones de cuatro pasos de capa).
- GPU recomendadas: no disponible. Por el pico de memoria reportado (46–60 GB), el entrenamiento y la evaluacion tal como se describen requieren GPUs de clase A100/H100 de 80 GB o similares.
- Cabe en GPU de consumo: no disponible; con 76,6 M de parametros el peso en si es pequeno (repo de 0,3 GB), pero no se han publicado mediciones de inferencia en RTX 4090 u otras consumer.
- Opciones de despliegue: libreria pytorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer es improbable que funcionen sin adaptacion.
- Latencia y throughput: no disponible. Solo se conoce el tiempo de entrenamiento (1,55 s por paso, 8,3 h para 19.250 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexidad validacion | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| semsimula-ladder-live-code-d384-l2-none-norc-sr2-vs234 (SR4a-CODE) | 76.572.110 | No disponible (evaluado a 512) | 6,1423 (block 512) | CC-BY-4.0 | Hugging Face, pytorch |
| SO-CODE (semsimula-ladder-live-code-d384-l2-none-norc-sr2) | 76.572.110 | No disponible | 6,00 (block 512, segun la model card) | No disponible | Hugging Face |
| Otros modelos de la coleccion depth-on-code (2, 4 y 8 capas; variante de 8 capas con dos fosas) | No disponible | No disponible | No disponible | No disponible | Hugging Face (coleccion) |
| Transformers de ~70–80 M parametros (p. ej. GPT-2 small, 124 M) | ~124 M | 1024 | No disponible en esta informacion | No disponible | No disponible |

La comparativa mas directa es con SO-CODE, el modelo base de la misma arquitectura entrenado con N fijo = 2: SR4a-CODE paga +2,5% de perplexidad asentada (6,14 frente a 6,00) a cambio de mantener calidad en N = 3 y 4, donde SO-CODE se degrada a 9,59 y 20,91.

## Limitaciones y advertencias

- Modelo de investigacion: la propia model card lo etiqueta como research y pre-registered; no esta pensado para produccion.
- Solo ingles y solo codigo Python (CodeParrot clean); no hay evidencia de generalizacion a otros idiomas o dominios.
- Perplexidad de 6,14 a block 512, superior a la de su modelo base SO-CODE (6,00); el entrenamiento con pasos variables tiene un coste medible.
- El refinamiento no funciona fuera de la banda entrenada: a N = 8 la perdida crece hasta 1,39 nats y empeoro con el entrenamiento.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad, factibilidad ni tasas de alucinacion; al ser un modelo pequeno (76,6 M) entrenado solo con 315,4 M tokens, su calidad generativa es limitada.
- Longitud de contexto: no disponible; las evaluaciones se hacen a block 512, por lo que no hay garantia de comportamiento con contextos mayores.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero el caracter experimental y la ausencia de garantias desaconsejan su uso en produccion.
- No hay soporte documentado de tool calling, agentes, vision ni modo thinking.
- El autor reporta que la auditoria del paso 19.250 imprimio perplexidades nan, como en la mayoria de ejecuciones de ese notebook; conviene tenerlo en cuenta al reproducir.
- Los resultados del model-index estan marcados como no verificados (verified: false).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vs234
- Modelo base SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Coleccion depth-on-code: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Notas de experimentos de refinamiento y entrenamiento con paso variable: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md#n-gates
- Celdas de diagnostico del cuaderno de la escalera de profundidad: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md#n-cell-6b-7
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validacion: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
