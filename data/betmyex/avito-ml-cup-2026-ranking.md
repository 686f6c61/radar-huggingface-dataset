# betmyex/avito-ml-cup-2026-ranking

## Resumen

`betmyex/avito-ml-cup-2026-ranking` es un repositorio de artefactos y checkpoints asociados a una solucion de ranking para la competicion Avito ML Cup 2026, publicada por el usuario `betmyex`. No se trata de un modelo de lenguaje generativo, sino de un sistema de recomendacion y ranking entrenado en JAX que combina un modelo neuronal pre-entrenado y afinado con una etapa de ensamblado (blending) de nivel 1 sobre matrices de predicciones precalculadas.

El repositorio contiene dos bloques principales: `best_model/artifacts/`, con el checkpoint pre-fine-tuning `v3_sota384_pt256_pair_kd_s0_ckpt.pkl` de 21,70 millones de parametros y predicciones de validacion y test (0.40083 agedM OOF), y `blend/artifacts/`, con matrices L1 precalculadas que permiten reproducir exactamente dos envios de la competicion: Sub #88 con 0.40286233 en el Public LB y Sub #89 con 0.40285430.

Su relevancia es acotada: sirve como material de reproduccion para participantes o interesados en la competicion, no como modelo de proposito general. El tamano del repositorio es de 4,7 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de ranking neuronal en JAX con etapa de ensamblado L1 (detalles internos no disponibles) |
| Parametros totales | 21,70 M (checkpoint `v3_sota384_pt256_pair_kd_s0_ckpt.pkl`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoint pickle (`.pkl`) y matrices de predicciones precalculadas |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo se implementa en JAX y que el checkpoint principal se denomina `v3_sota384_pt256_pair_kd_s0_ckpt.pkl`, con 21,70 millones de parametros. El nombre sugiere un pre-entrenamiento y posterior fine-tuning con destilacion de conocimiento por pares (`pair_kd`), pero la model card no detalla la arquitectura interna, el numero de tokens ni la composicion del dataset de entrenamiento.

La solucion completa se estructura en dos niveles: un modelo base que produce predicciones y una etapa de blending L1 que combina multiples matrices de predicciones (`meta/`, `base_19_and_raw3/`, `x87_205/`, `jax_v3_v35/`, `jax_raw_gbdt/`, `teammate/`). El rendimiento reportado es de 0.40083 agedM OOF para el modelo individual y 0.40286233 / 0.40285430 en el Public LB para los envios Sub #88 y Sub #89 respectivamente.

## Capacidades

- Ranking y puntuacion de candidatos en el contexto de la competicion Avito ML Cup 2026.
- Generacion de predicciones de validacion y test a partir del checkpoint afinado.
- Reproduccion exacta de envios mediante matrices L1 precalculadas.
- Integracion con un pipeline de verificacion y reproduccion (`make verify-single`, `make reproduce-blend`).
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling ni agentes.

## Casos de uso

- Reproduccion de resultados de competicion: clonar el repositorio de GitHub, descargar los artefactos con `snapshot_download` y ejecutar `make reproduce-blend` para obtener las puntuaciones exactas de los envios Sub #88 y Sub #89.
- Analisis post-competicion: estudiar la contribucion de cada matriz L1 (`meta/`, `base_19_and_raw3/`, `x87_205/`, etc.) al rendimiento final del ensamblado.
- Punto de partida para participantes futuros de Avito ML Cup: reutilizar el checkpoint de 21,70 M de parametros como baseline afinado en tareas de ranking similares.
- Investigacion sobre blending de modelos heterogeneos: las matrices precalculadas permiten experimentar con estrategias de ensamblado sin reentrenar los modelos base.
- Verificacion de pipelines en JAX: el repositorio incluye comandos `make` para validar la integridad del checkpoint y de las predicciones.
- Benchmarking de tecnicas de destilacion por pares: el nombre del checkpoint (`pair_kd`) sugiere un caso de estudio reproducible para comparar metodos de knowledge distillation en ranking.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| agedM OOF (modelo individual) | 0.40083 |
| Public LB Sub #88 | 0.40286233 |
| Public LB Sub #89 | 0.40285430 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 4,7 GB, por lo que se recomienda al menos 10 GB de espacio libre en disco para la descarga y la ejecucion del pipeline.
- El checkpoint principal tiene 21,70 M de parametros, lo que permite cargarlo en CPU y en GPU consumer sin problemas de memoria.
- No se especifican GPU recomendadas ni requisitos de VRAM en la informacion disponible.
- El pipeline se ejecuta mediante `make verify-single` y `make reproduce-blend` sobre un clon del repositorio de GitHub; no se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (soluciones de ranking para competiciones Avito ML Cup u otras tareas de recomendacion).

## Limitaciones y advertencias

- El modelo esta disenado especificamente para la competicion Avito ML Cup 2026; su transferencia a otros dominios de ranking no esta documentada.
- No se dispone de informacion sobre sesgos, composicion del dataset ni riesgos de alucinacion (no es un modelo generativo).
- La arquitectura interna, los datos de entrenamiento y los hiperparametros no estan detallados en la model card.
- El checkpoint se distribuye en formato pickle (`.pkl`), lo que implica riesgos de seguridad al cargarlo desde fuentes no verificadas; conviene revisar el codigo del repositorio antes de ejecutarlo.
- Aunque la licencia es MIT, el uso comercial de los artefactos puede estar sujeto a las condiciones de la competicion Avito ML Cup 2026, que no se detallan en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/betmyex/avito-ml-cup-2026-ranking
- Repositorio GitHub: https://github.com/B3tMy3x/avito-ml-cup-2026-ranking
