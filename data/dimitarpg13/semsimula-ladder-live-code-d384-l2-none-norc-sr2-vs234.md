# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vs234

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-sr2-vs234` (denominado SR4a-CODE en la model card) es un modelo de lenguaje para generacion de codigo Python desarrollado por el autor dimitarpg13 dentro de la familia de investigacion semsimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y mecanica lagrangiana, con inferencia sin atencion y memoria constante. Tiene 76.572.110 parametros, dos capas y se entrena sobre el corpus CodeParrot clean (Python).

El modelo aborda una pregunta concreta de investigacion: si las capas de un modelo de flujo amortiguado de segundo orden pueden refinarse en todo el stack dividiendo el tiempo de integracion T = 8 en mas pasos mas pequenos. La variante SR4a entrena con el numero de pasos N muestreado en cada paso de optimizador de {2, 3, 4}, sin anadir parametros. El veredicto declarado por el autor es que el refinamiento funciona dentro de la banda entrenada (N = 3 y N = 4 mejoran respecto a N = 2) pero no fuera de ella: a N = 8 pierde 1,39 nats.

Es relevante ahora como pieza de un estudio escalonado (ladder study) pre-registrado sobre alternativas no-transformer a los LLM, con presupuesto de tokens emparejado (315.392.000 tokens) frente a su modelo de referencia SO-CODE. Su perplexity de validacion asentada es 6,1423 en bloques de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo no-transformer, sin atencion, basado en potencial escalar y mecanica lagrangiana (flujo amortiguado de segundo orden); 2 capas |
| Parametros totales | 76.572.110 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado en bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (libreria pytorch); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo (conservative language model) con potencial escalar, etiquetado como energy-based model y physics-informed. Cada capa avanza los estados de token un paso Δt de un flujo amortiguado de segundo orden; el modelo emplea un potencial gaussiano anisotropo, integracion BAOAB y geometria riemanniana (geodesicas de Riemann, metrica de Jacobi). No usa atencion y promete memoria constante en inferencia. El numero de pasos de la caminata N es una propiedad del recorrido, no de los pesos.

El entrenamiento se realizo sobre `codeparrot/codeparrot-clean-train` con exactamente 315.392.000 tokens (19.250 pasos x 32 x 512), usando el schedule WSD de la escalera durante 16.250 pasos y 3.000 adicionales en el suelo, desde el paso 0 con semilla 0 y los mismos batches que SO-CODE. El numero de pasos N se sortea en cada paso de optimizador de {2, 3, 4}; el paso j de una caminata usa la capa entrenada ⌊jL/N⌋. No se anaden parametros. La ejecucion duro 8,3 h (1,55 s por paso), con pico de memoria de 60,5 GB en entrenamiento y 46,2 GB en evaluacion. La perdida de entrenamiento en los pasos 16.000-19.250 fue 1,712 para N = 2, 1,677 para N = 3 y 1,688 para N = 4, de modo que el modelo se ajusta mejor a N = 3 que al N = 2 con el que se evalua.

## Capacidades

- Generacion de texto y codigo en ingles (Python), con pipeline `text-generation`.
- Modelado de lenguaje autorregresivo evaluado por perplexity en bloques de 512 tokens.
- Inferencia sin atencion con memoria constante, segun las etiquetas del modelo.
- Numero de pasos de integracion variable (N = 2, 3, 4 entrenados) que actua como control de profundidad efectiva sin cambiar los pesos.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Investigacion en alternativas no-transformer: el modelo sirve como punto de datos en un estudio escalonado pre-registrado para medir si el refinamiento del stack completo funciona dentro de la banda entrenada; se compara paso a paso contra SO-CODE con batches emparejados.
- Ablacion de mecanismos: permite aislar el efecto de entrenar con varios recuentos de pasos (N en {2, 3, 4}) frente a un entrenamiento a N fijo, con presupuesto de tokens identico (315,4 M).
- Experimentos de profundidad efectiva en inferencia: al variar N entre 2, 3, 4, 6 u 8 sobre el mismo modelo se obtiene una curva de penalizacion en nats que cuantifica cuanto se degrada la perplexity fuera de la banda entrenada.
- Prototipado de modelos fisico-informados para codigo: util como base para probar potenciales escalares, integradores BAOAB y metricas riemannianas sobre un corpus de codigo Python.
- Evaluacion de eficiencia de memoria: su memoria constante en inferencia lo hace candidato para estudios de despliegue en entornos con VRAM limitada, aunque no hay datos de latencia publicados.
- Reproducibilidad de investigacion: el modelo incluye datos de salud de ejecucion (norma de gradiente, auditorias SCAF, pasos de evaluacion) que permiten replicar el analisis de la escalera.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | CodeParrot clean (Python), validacion | Perplexity (bloque 512, asentada: media de las tres ultimas evaluaciones de 500 pasos) | 6,1423 |

Datos adicionales de la model card:

| Paso | SO-CODE | SR4a-CODE | Diferencia |
|---:|---:|---:|---:|
| 500 | 44,02 | 49,55 | +12,6% |
| 1.000 | 25,13 | 28,93 | +15,1% |
| 2.000 | 17,67 | 18,91 | +7,0% |
| 5.000 | 9,27 | 9,68 | +4,4% |
| 10.000 | 7,45 | 7,91 | +6,2% |
| 16.000 | 6,12 | 6,27 | +2,5% |
| 18.000 | 5,87 | 6,03 | +2,7% |
| 19.000 | 6,10 | 6,24 | +2,3% |

Refinamiento del stack completo (perdida sobre 12 batches fijos de 4 x 512 tokens; penalizacion ln(PPL_N / PPL_2) en nats):

| N | Δt | Entrenado en N | Perplexity SR4a-CODE | Penalizacion | Perplexity SO-CODE | Penalizacion |
|---:|---:|---|---:|---:|---:|---:|
| 2 | 4,00 | si | 5,21 | 0 | 5,06 | 0 |
| 3 | 2,67 | si | 5,01 | −0,039 | 9,59 | +0,639 |
| 4 | 2,00 | si | 5,07 | −0,027 | 20,91 | +1,418 |
| 6 | 1,33 | no | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- Parametros: 76.572.110; el tamano del repositorio es de 0,3 GB en PyTorch, lo que sugiere pesos en precision completa o media (no se especifica el dtype).
- VRAM estimada para inferencia: no disponible de forma oficial; con ~76,6 M de parametros, en fp32 serian ~0,3 GB de pesos y en fp16/bf16 ~0,15 GB, mas activaciones y estado del integrador; la model card reporta 46,2 GB de pico en evaluacion, aunque ese dato corresponde al entorno de entrenamiento/evaluacion del autor y no a un despliegue optimizado.
- GPU recomendadas: no disponible; por tamano de pesos cabe en cualquier GPU consumer moderna (por ejemplo RTX 3060, RTX 4090), pero no hay confirmacion oficial.
- Opciones de despliegue: el modelo es de libreria PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser no-transformer y sin atencion es improbable que funcione sin codigo propio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity (CodeParrot clean, val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SR4a-CODE (este modelo) | 76.572.110 | no disponible (evaluado a 512) | 6,1423 (asentada) | cc-by-4.0 | Hugging Face, PyTorch |
| SO-CODE (variante de referencia) | 76.572.110 | no disponible (evaluado a 512) | 6,00 (asentada) | no disponible | Hugging Face, PyTorch |
| Otros modelos de la coleccion depth-on-code (2, 4 y 8 capas) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Transformers de codigo de ~100 M de parametros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas con modelos transformer de codigo de tamano equivalente en la informacion proporcionada; la unica comparacion documentada es frente a SO-CODE, con un coste de +2,5% en perplexity asentada a N = 2.

## Limitaciones y advertencias

- Solo ingles; no hay soporte multilingue declarado.
- Entrenado exclusivamente sobre codigo Python de CodeParrot clean; su uso fuera de ese dominio no esta evaluado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad, generacion funcional de codigo ni tasas de error; solo perplexity.
- La perplexity de validacion asentada (6,1423) es peor que la de SO-CODE (6,00) en un +2,5%.
- El refinamiento del stack completo solo funciona dentro de la banda entrenada (N = 2, 3, 4); a N = 8 pierde 1,39 nats y la perdida crecio con el entrenamiento.
- La metrica del model-index esta marcada como `verified: false`; los resultados son declarados por el autor.
- La auditoria de SCAF en el paso 19.250 imprimio perplexities NaN, segun la model card.
- La evaluacion se limita a los primeros 2 M de tokens de los ficheros de validacion de CodeParrot (split a nivel de fichero) y a bloques de 512 tokens.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero no hay garantias de idoneidad para produccion.
- No hay soporte documentado para tool calling, agentes, cuantizacion ni frameworks de despliegue estandar; el modelo es de investigacion y requiere codigo propio para ejecutarse.
- El pico de memoria reportado en evaluacion (46,2 GB) es elevado para su numero de parametros, lo que sugiere que el despliegue eficiente no esta resuelto.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vs234
- Modelo de referencia SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Coleccion depth-on-code: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Notas sobre experimentos de refinamiento y entrenamiento con paso variable: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md#n-gates
- Celdas diagnosticas del cuaderno de la escalera de profundidad: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md#n-cell-6b-7
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validacion: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
