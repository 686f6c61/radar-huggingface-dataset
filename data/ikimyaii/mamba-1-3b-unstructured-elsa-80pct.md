# ikimyaii/Mamba-1.3B-unstructured-ELSA-80pct

## Resumen

Mamba-1.3B-unstructured-ELSA-80pct es una variante podada del modelo base fla-hub/mamba-1.3B-100B, un modelo de lenguaje de arquitectura Mamba (space state model, SSM) con 1.334.740.992 parametros. Lo publica el usuario ikimyaii en Hugging Face y consiste en la aplicacion del metodo ELSA (paper arXiv:2510.01650) para inducir una esparsidad no estructurada del 80% en las capas lineales de cada bloque Mamba. Se utiliza como baseline dentro del proyecto EHWS para comparar estrategias de poda semi-estructurada frente a no estructurada.

El interes del modelo es metodologico: demuestra que es posible eliminar el 80% de los pesos de un SSM de 1.3B manteniendo el modelo funcional, aunque con una degradacion notable de perplejidad (de 10,03 a 30,13 en WikiText-2) y de precision zero-shot (de 0,4350 a 0,3841 de media en siete tareas). No es un modelo pensado para produccion, sino una referencia experimental para investigacion en compresion de modelos.

La esparsidad es no estructurada: cada capa usa un unico umbral de magnitud, de modo que las filas acaban con distinto numero de pesos no nulos. Los ceros se almacenan en los pesos, por lo que el ahorro de memoria en disco es nulo (repo de 5,3 GB) y el beneficio solo se materializa con kernels o hardware que exploten la esparsidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (space state model, SSM selectivo) |
| Parametros totales | 1.334.740.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16 segun la model card) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Esparsidad objetivo | 80% no estructurada |
| Esparsidad medida | 78,41% |
| Modelo base | fla-hub/mamba-1.3B-100B |
| Tamano del repo | 5,3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mamba del base: un SSM selectivo con bloques que contienen `in_proj`, `x_proj`, `out_proj`, `dt_proj`, `conv1d`, `A_log` y `D`. La poda ELSA se aplica sobre `in_proj`, `x_proj` y `out_proj` de cada bloque; `dt_proj` (aproximadamente el 2% de los pesos lineales del bloque), `conv1d`, `A_log` y `D` permanecen densos. El proceso de poda se ejecuta con el codigo oficial de ELSA usando `--admm_comparison_group=layer`, es decir, un unico umbral de magnitud por capa, lo que produce filas desequilibradas: la fila mas densa tiene de media 2,47 veces los no nulos de la fila media (peor capa: 4,64 veces), medido sobre las 192 capas lineales.

El entrenamiento de poda usa ADMM con los hiperparametros de ELSA para HGRN-1.3B al 80%: learning rate 2e-4, lambda 1e-2, Adam con beta2 0,95, 4.096 pasos ADMM con paso z cada 32 pasos, batch 8 (acumulacion 1 x 8), bf16, 32.768 secuencias C4 de 2.048 tokens y semilla 0. La ejecucion completo en 6,2 horas sobre una A100 de 40 GB. No se menciona RLHF ni DPO; es un proceso de compresion sobre un modelo ya entrenado.

## Capacidades

- Generacion de texto autoregresiva propia de un modelo de lenguaje Mamba de 1.3B.
- Razonamiento basico y respuesta a preguntas de opcion multiple (evaluado en arc, hellaswag, openbookqa, etc.).
- Capacidad multilingue: no documentada; el entrenamiento del base no se detalla en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- El modelo es funcional pero con calidad degradada respecto al denso, por lo que sus capacidades practicas son limitadas.

## Casos de uso

- Investigacion en compresion de modelos: sirve como baseline no estructurado para comparar con metodos semi-estructurados (EHWS, ELSA row-wise) en el mismo modelo base y mismo nivel de esparsidad.
- Estudio de kernels de esparsidad: al almacenar los ceros, permite probar kernels que exploten esparsidad no estructurada y medir el speedup real frente al denso.
- Analisis de desequilibrio de filas: el patron de no nulos por fila (hasta 4,64x en la peor capa) es util para investigar tecnicas de rebalanceo o poda estructurada posterior.
- Reproducibilidad de experimentos: el pipeline ELSA con semilla fija y configuracion documentada permite replicar la poda sobre otros modelos SSM.
- Docencia y divulgacion: ejemplo concreto de como la poda agresiva afecta a perplejidad y a tareas zero-shot en un SSM.
- Evaluacion de robustez de SSM: comparar la degradacion de Mamba frente a transformers bajo la misma tasa de poda.

## Benchmarks y rendimiento

Perplejidad (bf16, codigo de evaluacion de ELSA, semilla 0):

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso | 10,03 | 14,12 |
| EHWS row-wise | 22,46 | 23,72 |
| ELSA row-wise | 29,07 | 28,92 |
| Este modelo (ELSA unstructured) | 30,13 | 28,49 |

Precision zero-shot (lm-evaluation-harness, 0-shot):

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2329 | 0,1920 |
| arc_easy | 0,5644 | 0,4133 |
| boolq | 0,6040 | 0,5731 |
| hellaswag | 0,3898 | 0,3019 |
| openbookqa | 0,1980 | 0,1620 |
| rte | 0,5343 | 0,5271 |
| winogrande | 0,5217 | 0,5193 |
| media | 0,4350 | 0,3841 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2,7 GB solo para pesos (1,33B x 2 bytes), mas activaciones y cache de estado.
- Almacenar los ceros no reduce el uso de memoria: el repo ocupa 5,3 GB y los pesos se cargan completos salvo que se aplique una mascara de esparsidad en tiempo de ejecucion.
- GPU recomendadas: A100 40 GB (usada para el entrenamiento de poda); para inferencia basta una GPU consumer con 8 GB o mas en bf16.
- Cabe en GPU consumer: si, por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090.
- Despliegue: requiere `flash-linear-attention` instalado y `trust_remote_code=True` en `transformers`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Esparsidad | WikiText-2 | Media zero-shot | Licencia |
|---|---|---|---|---|---|
| Este modelo (ELSA unstructured 80%) | 1,33B | 78,41% no estructurada | 30,13 | 0,3841 | no disponible |
| Mamba-1.3B-semi-structured-EHWS-80pct | 1,33B | 80% semi-estructurada | 22,46 | no disponible | no disponible |
| Mamba-1.3B-semi-structured-ELSA-80pct | 1,33B | 80% semi-estructurada | 29,07 | no disponible | no disponible |
| fla-hub/mamba-1.3B-100B (denso) | 1,33B | 0% | 10,03 | 0,4350 | no disponible |

## Limitaciones y advertencias

- Degradacion severa de calidad: la perplejidad en WikiText-2 se triplica (10,03 a 30,13) y la media zero-shot cae casi 5 puntos.
- Esparsidad no estructurada sin ahorro de memoria: los ceros se almacenan, por lo que no reduce el tamano del modelo ni la VRAM sin kernels especificos.
- Filas desequilibradas: la fila mas densa tiene 2,47x los no nulos de la media (hasta 4,64x), lo que complica el despliegue eficiente.
- Esparsidad medida (78,41%) por debajo del objetivo (80%) porque `dt_proj` permanece denso.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base.
- Sesgos y alucinaciones: no documentados en la informacion disponible; al ser un modelo podado, la tasa de alucinacion probablemente aumenta respecto al denso.
- Idiomas soportados no documentados.
- Requiere `flash-linear-attention` y `trust_remote_code=True`, lo que anade dependencias y superficie de riesgo en produccion.
- No apto para produccion: es un baseline de investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/ikimyaii/Mamba-1.3B-unstructured-ELSA-80pct
- Modelo base: https://huggingface.co/fla-hub/mamba-1.3B-100B
- Modelo EHWS row-wise: https://huggingface.co/ikimyaii/Mamba-1.3B-semi-structured-EHWS-80pct
- Modelo ELSA row-wise: https://huggingface.co/ikimyaii/Mamba-1.3B-semi-structured-ELSA-80pct
- Paper ELSA: https://arxiv.org/abs/2510.01650
- Repositorio EHWS: https://github.com/KimiaGholami/EHWS/tree/main/semi-structured
