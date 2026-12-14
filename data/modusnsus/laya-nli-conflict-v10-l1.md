# Modusnsus/laya-nli-conflict-v10-l1

## Resumen

`laya-nli-conflict-v10-l1` es un checkpoint de investigación publicado en Hugging Face por el usuario Modusnsus, derivado por ajuste fino del modelo base `convaiinnovations/laya-multilingual`. Se trata de un modelo de clasificación de texto (pipeline `text-classification`) entrenado para la tarea de inferencia de lenguaje natural (NLI), con un interés específico en la detección de contradicciones entre atributos de un mismo sujeto y en conflictos de memoria. El autor lo etiqueta explícitamente como archivo de investigación y no como un modelo entregado para producción.

El checkpoint corresponde a la ronda 10 de un protocolo experimental preregistrado de tres ejecuciones. La variante L1 se define como el corpus de la versión 9 con el bloque B eliminado, en lo que el autor describe como un experimento de una sola palanca. Con aproximadamente 322 millones de parámetros según los metadatos del Hub y un tamaño de repositorio de 0,7 GB, se distribuye en formato safetensors bajo licencia Apache 2.0.

Su relevancia es fundamentalmente metodológica: documenta un resultado negativo reproducible, en el que la eliminación del bloque B provoca un colapso de la métrica de contradicción de atributos (de 0,9078 a 0,2648), lo que lleva al autor a concluir que dicho bloque es estructural para esa capacidad. Además, el checkpoint es una reconstrucción local de pesos recuperados tras un fallo de extracción de artefactos, no un artefacto directo del kernel de entrenamiento, y el autor indica que el modelo de producción vigente es otro (`slow-stack/laya-nli-conflict-v12`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo base `convaiinnovations/laya-multilingual`; el encoder del pipeline RL se declara como `jhu-clsp/mmBERT-base`) |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16 según `rl_agent_config.json`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `convaiinnovations/laya-multilingual` y se ajusta como clasificador de texto para NLI. La configuración del pipeline de decisión tipada (`rl_agent_config.json`) declara precisión bf16 y un umbral de decisión τ(noul) = 1.0288, reajustado localmente. El autor describe el sistema como "system-one" con decisiones tipadas, dentro de una familia de experimentos denominada laya.

El entrenamiento se realizó en kernels de GPU de Kaggle (`daphnelaurent/laya-nli-conflict-ce`, secuencia de tres versiones) sobre el dataset `daphnelaurent/nli-conflict-pairs` v15, con evaluación sobre `nyu-mll/multi_nli`. La ronda 10 siguió un protocolo preregistrado de tres ejecuciones; L1 corresponde al corpus de la versión 9 con el bloque B eliminado. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO; el campo `no_rl: true` en `metrics.json` sugiere ausencia de ajuste por refuerzo en esta variante. Los pesos son una reconstrucción local verificada por CRC tras un fallo de extracción de salida, con recálculo de métricas en CPU.

## Capacidades

- Clasificación de pares de frases para NLI: implicación, contradicción y neutralidad, sobre la base declarada de MultiNLI.
- Detección de contradicciones de atributos sobre un mismo sujeto, capacidad que el autor identifica como dependiente del bloque B del corpus.
- Diagnóstico de conflictos de memoria (tag `memory-conflict`).
- Decisiones tipadas con umbral calibrado (τ(noul) = 1.0288).
- Evaluación de sesgo mediante un conjunto de diagnóstico de 14 casos (11 superados en esta ronda).
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling ni razonamiento multi-paso; el pipeline es exclusivamente de clasificación.

## Casos de uso

- Investigación en NLI y detección de contradicciones: sirve como punto de comparación reproducible para estudiar el efecto de ablaciones de corpus, dado que el autor documenta resultados negativos con métricas concretas.
- Auditoría de sistemas de memoria en agentes conversacionales: el modelo puede emplearse para señalar cuándo una afirmación nueva contradice un atributo previamente almacenado sobre el mismo sujeto, gracias a su entrenamiento específico en pares de conflicto.
- Verificación de consistencia en bases de conocimiento: clasificar pares de tripletas o frases para detectar inconsistencias antes de consolidar datos.
- Reproducción de experimentos: el repositorio incluye volcados de probabilidades (`val_probs.json`) y métricas congeladas que permiten replicar la evaluación en CPU.
- Estudio de calibración de umbrales: el valor τ(noul) y el volcado de validación permiten analizar el comportamiento del clasificador en función del umbral de decisión.
- Docencia y formación en metodología experimental: el modelo ilustra un protocolo preregistrado con puertas de aceptación (10 PASS / 2 FAIL) y divulgación de desviaciones.
- No se recomienda su uso en producción: el propio autor lo etiqueta como `not-delivered` y remite al modelo v12 como cabeza de producción.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Precisión de validación (val_accuracy) | 0.900 | n_val = 1000, recalculada en CPU |
| B1 (contradicción de atributos, mismo sujeto) | 0.2648 | Frente a 0.9078 en la variante de referencia; caída de 64 pp |
| B2 | 0.1216 | Primer aprobado registrado según el autor; mejora de 77 pp frente a la referencia |
| Conjunto antiguo de 20 casos (old-20) | 19/20 | Un fallo en el caso de contradicción de nombre |
| Diagnóstico de sesgo | 11/14 |  |
| Veredicto global | 10 PASS / 2 FAIL |  |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar de modelos generativos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 321,9 millones de parámetros, en bf16 el peso ocupa aproximadamente 0,64 GB; en fp32, unos 1,29 GB. La huella total con activaciones depende de la longitud de secuencia y del tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 no suponen ninguna restricción para este tamaño.
- Cabe holgadamente en GPU de consumo, e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: transformers (librería declarada), con compatibilidad de endpoints en el Hub; vLLM, llama.cpp u Ollama no están documentados para este checkpoint y no se garantiza su soporte al ser un clasificador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| laya-nli-conflict-v10-l1 | 321,9 M | no disponible | Clasificación NLI / conflicto | Apache 2.0 | Archivo de investigación, no entregado |
| laya-nli-conflict-v10-s2 | no disponible | no disponible | Línea base de ruido de la misma ronda | no disponible | Ejecución hermana |
| laya-nli-conflict-v10-l2 | no disponible | no disponible | Repetición de la configuración v9 | no disponible | Ejecución hermana |
| laya-nli-conflict-v12 | no disponible | no disponible | Cabeza de producción vigente | no disponible | Entregado el 2026-10-07 |

No se dispone de datos de benchmarks comparables con clasificadores NLI de terceros en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que no es un modelo entregado (`not-delivered`) y que es un archivo de investigación; no debe usarse en producción.
- Los pesos son una reconstrucción local tras un fallo de extracción, no un artefacto directo del kernel de entrenamiento; el autor publica la desviación en `HANDOFF_NLI_V10.md` §10.0.
- El experimento de ablación produce un colapso severo de la métrica B1 (de 0,9078 a 0,2648), por lo que esta variante es deficiente en la tarea de contradicción de atributos de un mismo sujeto.
- El conjunto de validación es de 1000 ejemplos y las métricas se recalcularon en CPU, lo que puede introducir diferencias respecto a la evaluación original.
- Un caso del conjunto antiguo de 20 (contradicción de nombre) falla, y el diagnóstico de sesgo deja 3 de 14 casos sin superar.
- No se documentan idiomas soportados, sesgos conocidos ni riesgos de alucinación específicos; al ser un clasificador, el riesgo principal es la clasificación errónea, no la generación de contenido.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero el estado de investigación y la falta de validación independiente desaconsejan ese uso.
- El modelo de producción vigente es `slow-stack/laya-nli-conflict-v12`; esta variante queda obsoleta por diseño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Modusnsus/laya-nli-conflict-v10-l1
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Modelo de producción vigente: https://huggingface.co/slow-stack/laya-nli-conflict-v12
- Ejecución hermana (línea base de ruido): https://huggingface.co/slow-stack/laya-nli-conflict-v10-s2
- Ejecución hermana (repetición v9): https://huggingface.co/slow-stack/laya-nli-conflict-v10-l2
- Registro de la ronda y tabla de puertas: https://github.com/modusensus/laya/blob/main/kaggle_eval/HANDOFF_NLI_V10.md
- Manifiesto de hashes: https://github.com/modusensus/laya/blob/main/kaggle_eval/archive_sha256_manifest.txt
- Dataset de entrenamiento: https://huggingface.co/datasets/daphnelaurent/nli-conflict-pairs
- Dataset de evaluación: https://huggingface.co/datasets/nyu-mll/multi_nli
- Encoder del pipeline RL: https://huggingface.co/jhu-clsp/mmBERT-base
