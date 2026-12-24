# Daemons-Q/qsh-finance-aml-gnn

## Resumen

qsh-finance-aml-gnn es un modelo de clasificacion tabular basado en una red neuronal de grafos (GNN) para deteccion de blanqueo de capitales (AML) en transacciones financieras. Lo publica el usuario Daemons-Q como parte del proyecto QSMPC-QKD-QHE-AI-Hybrid, una demo de orquestacion "quantum-safe". El modelo no es original: es una implementacion de IBM Multi-PNA+EU (repositorio IBM/Multi-GNN, commit 252b025, licencia Apache-2.0; Egressy et al., AAAI 2024, arXiv:2306.11586), reentrenada con el protocolo del autor y exportada a ONNX (opset 18) para su ejecucion en onnxruntime-web.

La arquitectura emplea PNA (Principal Neighbourhood Aggregation) con paso de mensajes inverso, numeracion de puertos multigrafo, ego IDs y actualizacion de aristas, con 2 capas de ancho 20. El problema que aborda es la clasificacion de transferencias en grafos dirigidos multigrafo, donde los metodos tabulares clasicos pierden la estructura relacional. Su relevancia es limitada: el repositorio tiene 0 descargas y 0 likes, el tamano de pesos es 0.0 GB y no se dispone de informacion de contexto, parametros totales ni idiomas. La licencia declarada es CDLA-Sharing-1.0, aunque el codigo base de IBM es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GNN tipo PNA con reverse message passing, multigraph port numbering, ego IDs y edge updates (IBM Multi-PNA+EU), 2 capas de ancho 20 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion tabular sobre grafos, no de secuencia) |
| Tipos de cuantizacion | no disponible; exportado en ONNX (opset 18), sin cuantizaciones declaradas |
| Idiomas soportados | no disponible |
| Licencia | cdla-sharing-1.0 (codigo base IBM/Multi-GNN bajo Apache-2.0) |
| Formato de pesos | ONNX (opset 18) para onnxruntime-web |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Multi-PNA+EU de IBM: PNA con reverse message passing, numeracion de puertos multigrafo, ego IDs y actualizacion de aristas, configurada con 2 capas de ancho 20. Se entrena sobre la pagina `finance_aml` con el protocolo de IBM, que muestrea los vecinos de cada transferencia del grafo completo de su ventana. El modelo exportado se evalua en modo eval con estadisticas de BatchNorm recalculadas sobre la ventana de ajuste (fit window), al contrario que el bucle original de IBM, que nunca llama a `model.eval()` y guarda estadisticas de BatchNorm del ultimo pase de test. El umbral de decision se ajusta sobre validacion (0.637421 para la semilla publicada).

Los datos de entrenamiento corresponden al conjunto `finance_aml` con 1.522.629 filas de test (2.321 positivas) y 710.969 filas de validacion (801 positivas). Se reportan cinco semillas: la semilla 4 (epoch 33) es la exportada, con F1 de validacion registrado 0.6208 y F1 de test registrado 0.6751. No se detalla numero de tokens ni composicion del dataset mas alla de estos conteos.

## Capacidades

- Clasificacion binaria de transferencias (blanqueo / no blanqueo) sobre grafos dirigidos multigrafo.
- Clasificacion tabular con contexto relacional (grafo de vecinos por ventana).
- Inferencia en navegador mediante onnxruntime-web en texto plano (sin cifrado).
- Exportacion a ONNX (opset 18) para despliegue portable.
- No se declara soporte de tool calling, agentes, vision, audio ni capacidades multilingues.

## Casos de uso

- Deteccion de blanqueo en transacciones financieras: el modelo clasifica transferencias usando el grafo de vecinos de la ventana, capturando relaciones que un clasificador tabular puro no ve; adecuado por su F1 de clase minoritaria de 0.682 en test.
- Screening previo en pipelines de compliance: puede servir como filtro inicial de alertas, con umbral ajustable (0.637421) para controlar falsos positivos y falsos negativos.
- Demo educativa en navegador: la exportacion ONNX a onnxruntime-web permite ejecutar inferencia en cliente sobre `eval_sample.json` (16 transferencias retenidas) sin backend.
- Investigacion academica en GNN para AML: referencia reproducible de Multi-PNA+EU con protocolo de muestreo documentado, util para comparar con baselines publicados (68.16 +/- 2.65 de F1 minoritario en HI-Small).
- Analisis de sensibilidad por semilla: el repositorio publica resultados de cinco semillas (F1 minoritario de 0.629 a 0.682), util para estimar varianza del entrenamiento.
- Prototipado de calibracion de probabilidades: incluye mapa de calibracion ajustado en validacion (mejora log-loss de 0.00595 a 0.00418), reutilizable en sistemas que requieran score de riesgo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| accuracy | 0.999139 |
| auprc | 0.631829 |
| auprc baseline | 0.00152434 |
| auroc | 0.985447 |
| decision threshold | 0.637421 |
| kept epoch | 33 |
| logged_test_f1 | 0.6751 |
| logged_validation_f1 | 0.6208 |
| minority_class_f1 (exported, test) | 0.682182 |
| n_test | 1.522.629 (2.321 positivas) |
| n_validation | 710.969 (801 positivas) |
| selected seed | 4 |

Resultados por semilla:

| Seed | Epoch | Val F1 (log) | Test F1 (log) | Test F1 (exported) | Test AUPRC |
|---|---|---|---|---|---|
| 1 | 36 | 0.6177 | 0.6616 | 0.673119 | 0.639675 |
| 2 | 38 | 0.6089 | 0.6506 | 0.664573 | 0.651 |
| 3 | 54 | 0.5928 | 0.6254 | 0.639289 | 0.596986 |
| 4 | 33 | 0.6208 | 0.6751 | 0.682182 | 0.631829 |
| 5 | 39 | 0.5732 | 0.6309 | 0.629219 | 0.579145 |
| Media | | 0.60268 (sd 0.019744) | 0.64872 (sd 0.020777) | 0.657676 (sd 0.022553) | 0.619727 (sd 0.030358) |

Baselines publicados de referencia (no equivalentes de protocolo): Multi-PNA+EU en AML Small HI: 68.16 +/- 2.65 de F1 minoritario (5 runs, split del paper); techo publicado ExSTraQt: 78.90 +/- 0.23 en HI-Small (split GFP) y 80.89 +/- 0.32 (split FraudGT); TCEE-PNA: 77.88 +/- 1.34 en su propio split (Chronos-2 congelado); Multi-FraudGT: 75.81 +/- 0.75 en Small HI (MEGA, TMLR 2026).

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo tiene 2 capas de ancho 20 y el tamano del repo es 0.0 GB, por lo que la huella es minima y cabe en cualquier GPU consumer.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer (incluso integrada) o CPU es suficiente.
- Cabe en consumer GPU: si; tambien en CPU y en navegador via onnxruntime-web.
- Opciones de despliegue: onnxruntime (y onnxruntime-web para navegador). No se declara soporte de vLLM, llama.cpp, Ollama ni TGI, al ser un modelo ONNX de clasificacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 minoritario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qsh-finance-aml-gnn | no disponible (2 capas, ancho 20) | no disponible | 0.682 (exported, test) | CDLA-Sharing-1.0 (base Apache-2.0) | HF: Daemons-Q/qsh-finance-aml-gnn |
| IBM Multi-PNA+EU (referencia) | no disponible | no aplica | 68.16 +/- 2.65 (Small HI) | Apache-2.0 | GitHub IBM/Multi-GNN |
| ExSTraQt | no disponible | no disponible | 78.90 +/- 0.23 (HI-Small) | no disponible | paper ACM SAC 2026 |
| Multi-FraudGT | no disponible | no disponible | 75.81 +/- 0.75 (Small HI) | no disponible | paper MEGA TMLR 2026 |

Advertencia: los protocolos de evaluacion difieren entre modelos, por lo que la comparacion directa no es valida.

## Limitaciones y advertencias

- El umbral de decision (0.637421) se ajusto en validacion con solo 801 positivos; la varianza por semilla es alta (F1 minoritario 0.629 a 0.682 en test) y el modelo puede no generalizar a otros datasets.
- La accuracy (0.9991) es enganosa por el fuerte desbalanceo: solo 2.321 positivos en 1.522.629 filas de test; el AUPRC (0.632) es la metrica que debe vigilarse.
- La probabilidad impresa como sigmoide del logit sin calibrar no es un riesgo; el mapa de calibracion solo aplica si se aplica explicitamente.
- IBM nunca llama a `model.eval()`, por lo que las estadisticas de BatchNorm de su bucle no son fiables; este modelo las recalcula, pero la exportacion puede divergir del comportamiento del paper.
- La inferencia en la demo corre en texto plano sobre 16 transferencias retenidas; no hay cifrado ni ejecucion bajo QSMPC.
- No se declaran idiomas soportados ni capacidad de procesamiento de secuencias largas.
- Licencia CDLA-Sharing-1.0 con dependencias Apache-2.0 de IBM; revisar obligaciones de comparticion y atribucion antes de uso comercial.
- El repo tiene 0 descargas y 0 likes; no hay evidencia externa de uso en produccion.
- Los baselines publicados usan protocolos distintos (splits por tiempo, GFP, FraudGT); no son comparables directamente con estas cifras.

## Enlaces

- Hugging Face: https://huggingface.co/Daemons-Q/qsh-finance-aml-gnn
- Repositorio del proyecto: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- Repositorio IBM Multi-GNN: IBM/Multi-GNN (commit 252b025)
- Paper de base: Egressy et al., "Provably Powerful Graph Neural Networks for Directed Multigraphs", AAAI 2024, arXiv:2306.11586
- arXiv:2604.02899 (ExSTraQt, ACM SAC 2026)
- arXiv:2610.29667 (TCEE-PNA, ACM ICAIF 2026)
- arXiv:2412.00241 (MEGA, TMLR 2026)
- arXiv:2507.08835
- arXiv:2611.18914
- arXiv:2610.18054
