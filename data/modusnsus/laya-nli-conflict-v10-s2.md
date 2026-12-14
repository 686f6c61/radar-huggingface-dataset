# Modusnsus/laya-nli-conflict-v10-s2

## Resumen

`laya-nli-conflict-v10-s2` es un checkpoint de clasificación de texto desarrollado por Modusnsus (modusensus) dentro de un programa de investigación sobre detección de conflictos de memoria en pares NLI. Se construye mediante fine-tuning del modelo base `convaiinnovations/laya-multilingual` y se archiva en Hugging Face con fines de procedencia y respaldo, no como modelo entregado. El autor lo etiqueta explícitamente como "research archive — NOT a delivered model": falló las puertas de aceptación de su ronda y fue superado por `slow-stack/laya-nli-conflict-v12`.

El interés técnico del checkpoint no reside en su rendimiento absoluto, sino en su papel dentro de un estudio de reproducibilidad. Junto con `laya-nli-conflict-v9` y `laya-nli-conflict-v10-l2`, forma una banda de ruido a configuración idéntica: la validación principal oscila 1,6 puntos porcentuales (0,9050 / 0,8890 / 0,894) y la métrica B2 varía entre 0,889, 0,3877 y 0,6951, un rango de 50 puntos que cruza la línea de decisión de 0,5. La conclusión metodológica es que las lecturas de B2 de una sola ejecución carecen de poder de decisión.

El modelo tiene 321.908.998 parámetros, un repositorio de 0,7 GB, licencia Apache 2.0 y pipeline `text-classification`. Está pensado para investigadores que trabajen en calibración, estabilidad de métricas y protocolos de evaluación multi-ejecución, no para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de `convaiinnovations/laya-multilingual`; encoder citado `jhu-clsp/mmBERT-base`) |
| Parametros totales | 321.908.998 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16 segun `rl_agent_config.json`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un cabezal de clasificación NLI sobre un encoder transformer multilingüe. Según los artefactos publicados, el encoder es `jhu-clsp/mmBERT-base` y la inferencia se realiza en bf16. El checkpoint forma parte de la ronda 10 del programa de cabezales NLI de conflicto de memoria de modusensus, con la etiqueta S2 correspondiente a la ejecución de línea base de ruido sobre el corpus y la configuración v9 (kernel-direct, conjunto completo de artefactos con pesos verificados por SHA256).

El entrenamiento se ejecutó en un kernel de GPU de Kaggle (`daphnelaurent/laya-nli-conflict-ce`, secuencia de tres versiones) sobre el dataset `daphnelaurent/nli-conflict-pairs` v15, con evaluación sobre `nyu-mll/multi_nli`. El fichero `metrics.json` indica `no_rl: true`, es decir, sin fase de RL en esta ejecución. El parámetro `τ(noul) = 1.1939` del `rl_agent_config.json` sitúa este checkpoint dentro de la banda 1,03–1,19 observada en las tres ejecuciones de la misma configuración. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Clasificación de pares NLI orientada a la detección de conflictos de memoria.
- Decisión tipada ("typed-decisions") con umbral calibrado mediante `τ(noul)`.
- Evaluación de calibración: el checkpoint incluye `val_probs.json`, un volcado de probabilidades sobre el conjunto de validación congelado, apto para análisis de ECE y curvas de fiabilidad.
- Diagnóstico de sesgo: la ronda reporta 13/14 PASS en el diagnóstico de sesgo.
- Reproducibilidad: pesos con hash SHA256 verificado y manifiesto de artefactos.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling, agentes ni multilingüismo más allá de lo que herede del encoder base.

## Casos de uso

- Investigación en estabilidad de métricas: usar este checkpoint junto con v9 y v10-l2 para cuantificar la varianza entre ejecuciones a configuración idéntica y justificar protocolos de mediana multi-ejecución.
- Auditoría de calibración: el volcado `val_probs.json` permite recalcular ECE (0,0411 reportado) y trazar curvas de fiabilidad sin reejecutar el modelo.
- Reproducción de resultados: el manifiesto SHA256 y el registro de la ronda (`HANDOFF_NLI_V10.md`) permiten verificar la integridad de los pesos y replicar la tabla de puertas de aceptación.
- Estudio de umbrales de decisión: el valor `τ(noul) = 1.1939` sirve como punto de comparación frente a los demás miembros de la banda de ruido para analizar la sensibilidad de la decisión al umbral.
- Docencia y formación en metodología: caso práctico de por qué una única ejecución no basta para validar una métrica cuando su rango cruza la línea de decisión.
- Línea base negativa en experimentos: usar este checkpoint como referencia de "no entregado" al comparar futuras rondas del programa (ronda 11, protocolo de veredicto multi-ejecución con instrumento isomorfo de 9 casos).
- Trazabilidad de linaje de modelos: archivo de procedencia para reconstruir la cadena v9 → v10-s2 → v12 en publicaciones o informes internos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validacion principal (val_accuracy) | 0,894 (no supera la puerta de aceptacion) |
| ECE de validacion (val_ece) | 0,0411 |
| Tamano del conjunto de validacion (n_val) | 1000 |
| Diagnostico de sesgo | 13/14 PASS |
| τ(noul) | 1,1939 |
| B2 | 0,3877 |
| RL aplicado | no (`no_rl: true`) |

Comparación dentro de la misma configuración (banda de ruido):

| Ejecucion | val_accuracy | B2 | τ(noul) |
|---|---|---|---|
| v9 | 0,9050 | 0,889 | 1,03–1,19 |
| v10-l2 | 0,8890 | 0,6951 | 1,03–1,19 |
| v10-s2 (este) | 0,894 | 0,3877 | 1,1939 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 0,65 GB solo para pesos (322 M de parámetros × 2 bytes), más overhead de activaciones y del tokenizador; en la práctica, menos de 2 GB en la mayoría de configuraciones.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y cualquier GPU con 4 GB o más de VRAM.
- GPU de datacenter (A100, H100) no necesarias; útiles solo para evaluación por lotes a gran escala.
- Despliegue: compatible con la librería `transformers` y con `endpoints_compatible` según los tags del Hub; también desplegable mediante TGI o vLLM para servir clasificación por lotes.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| `Modusnsus/laya-nli-conflict-v10-s2` | 321,9 M | no disponible | Apache 2.0 | Archivo de investigación, no entregado | B2 = 0,3877; val 0,894 |
| `slow-stack/laya-nli-conflict-v9` | no disponible | no disponible | no disponible | Ejecución hermana de la misma ronda | B2 = 0,889; val 0,9050 |
| `slow-stack/laya-nli-conflict-v10-l2` | no disponible | no disponible | no disponible | Ejecución hermana de la misma ronda | B2 = 0,6951; val 0,8890 |
| `slow-stack/laya-nli-conflict-v12` | no disponible | no disponible | no disponible | Cabezal de producción actual (entregado 2026-10-07) | Sustituye a v4 |

No se dispone de datos de modelos comparables externos al programa (mismo tamaño o misma tarea) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo entregado: falló las puertas de aceptación de su ronda y el autor lo desaconseja como modelo de producción; el cabezal vigente es `slow-stack/laya-nli-conflict-v12`.
- Inestabilidad de métricas demostrada: B2 varía 50 puntos porcentuales entre ejecuciones de la misma configuración, cruzando la línea de decisión de 0,5; cualquier lectura de una sola ejecución es engañosa.
- La validación principal (0,894) queda por debajo de la de v9 (0,9050) y por encima de v10-l2 (0,8890), dentro de una banda de 1,6 pp que no permite distinguir las ejecuciones.
- Sin datos publicados sobre sesgos demográficos o lingüísticos; el diagnóstico de sesgo 13/14 PASS no cubre ese aspecto.
- Riesgo de alucinación no evaluado: al ser un clasificador, el riesgo relevante es de falsos positivos/negativos en la detección de conflictos, no de generación.
- Idiomas soportados no documentados; no se debe asumir cobertura multilingüe aunque el encoder base sea multilingüe.
- Longitud de contexto no disponible; no se recomienda su uso con entradas largas sin verificación previa.
- Licencia Apache 2.0 permite uso comercial, pero el estado de archivo de investigación y la falta de validación de producción desaconsejan ese uso.
- El checkpoint se subió para procedencia y respaldo mientras la ronda 11 espera cuota de GPU en Kaggle; puede quedar obsoleto sin mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Modusnsus/laya-nli-conflict-v10-s2
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Encoder citado: https://huggingface.co/jhu-clsp/mmBERT-base
- Cabezal de producción actual: https://huggingface.co/slow-stack/laya-nli-conflict-v12
- Ejecución hermana v9: https://huggingface.co/slow-stack/laya-nli-conflict-v9
- Ejecución hermana v10-l2: https://huggingface.co/slow-stack/laya-nli-conflict-v10-l2
- Repositorio del autor: https://github.com/modusensus/laya
- Registro de la ronda y tabla de puertas: https://github.com/modusensus/laya/blob/main/kaggle_eval/HANDOFF_NLI_V10.md
- Manifiesto SHA256: https://github.com/modusensus/laya/blob/main/kaggle_eval/archive_sha256_manifest.txt
- Dataset de entrenamiento: https://huggingface.co/datasets/daphnelaurent/nli-conflict-pairs
- Dataset de evaluación: https://huggingface.co/datasets/nyu-mll/multi_nli
