# Daemons-Q/qsh-finance-aml-gnn

## Resumen

qsh-finance-aml-gnn es un modelo de clasificación tabular basado en una red neuronal de grafos (GNN) para la detección de blanqueo de capitales (AML, anti-money laundering) en transacciones financieras. Lo publica el usuario Daemons-Q como parte del proyecto QSMPC-QKD-QHE-AI-Hybrid, una demostración de orquestación quantum-safe. El modelo no es una arquitectura propia: es la implementación oficial Multi-PNA+EU de IBM (repositorio IBM/Multi-GNN, commit 252b025, licencia Apache-2.0), descrita en el artículo de Egressy et al. "Provably Powerful Graph Neural Networks for Directed Multigraphs" (AAAI 2024, arXiv:2306.11586), reentrenada aquí sobre las ventanas de datos del conjunto finance_aml y exportada a ONNX (opset 18).

La relevancia del modelo es doble. Por un lado, demuestra que una GNN de 2 capas y anchura 20 puede alcanzar un AUROC de 0,985 y un F1 de minoría de 0,682 sobre más de 1,5 millones de transacciones de test, frente a un AUPRC base de 0,0015. Por otro lado, sirve como pieza de una demo que ejecuta el modelo en texto plano dentro de onnxruntime-web, con la intención declarada de integrarlo en un pipeline quantum-safe y de preservación de privacidad (QKD, MPC, homomorphic encryption), aunque el propio autor aclara que nada del modelo corre bajo cifrado en la página de demostración.

El modelo se distribuye como un artefacto ONNX pequeño (repo de 0,0 GB) pensado para inferencia en navegador. No es un modelo de lenguaje: no genera texto ni razona; es un clasificador binario de transacciones (blanqueo / no blanqueo) que opera sobre un grafo dirigido multigrafo de transferencias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GNN Multi-PNA+EU (PNA con reverse message passing, multigraph port numbering, ego IDs y edge updates), 2 capas, anchura 20 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular/grafo; ventanas de grafo definidas por el protocolo de muestreo de vecinos) |
| Tipos de cuantización | no disponible (exportado a ONNX en precisión original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | CDLA-Sharing-1.0 (modelo); código base IBM/Multi-GNN bajo Apache-2.0 |
| Formato de pesos | ONNX (opset 18) |

## Arquitectura y entrenamiento

La arquitectura es Multi-PNA+EU, una red neuronal de grafos para multigrafos dirigidos. Combina PNA (Principal Neighbourhood Aggregation) con reverse message passing, numeración de puertos para multigrafos, identificadores de ego y actualizaciones de arista. La configuración es deliberadamente pequeña: 2 capas de anchura 20. El modelo se entrena con el código de IBM bajo su protocolo, que muestrea los vecinos de cada transferencia a partir del grafo completo de su ventana temporal. La exportación a ONNX se hace en opset 18.

Un detalle técnico relevante: el bucle de entrenamiento de IBM nunca llama a `model.eval()`, de modo que un checkpoint guardado arrastra estadísticas de BatchNorm fijadas por la pasada de test. En esta ficha, el autor recalcula esas estadísticas sobre la ventana de ajuste y reporta las métricas del modelo exportado en modo eval, con el umbral optimizado sobre validación. El modelo exportado corresponde a la semilla 4 (la de mejor F1 de validación registrado). Se entrena sobre las ventanas del conjunto finance_aml, con 710.969 filas de validación (801 positivas) y 1.522.629 filas de test (2.321 positivas). No se documentan en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF/DPO (no aplica a este tipo de modelo).

## Capacidades

- Clasificación binaria de transacciones financieras: distingue operaciones de blanqueo de capitales frente a operaciones legítimas.
- Modelado de estructura de grafo: aprovecha las relaciones entre transferencias (vecinos, dirección de las aristas, puertos en multigrafos) en lugar de tratar cada fila de forma aislada.
- Inferencia en navegador: el artefacto ONNX se ejecuta en onnxruntime-web en texto plano.
- Salida de logits y probabilidad: expone dos logits (z0, z1) y la probabilidad P(blanqueo) como softmax de su diferencia, con umbral de decisión ajustado (0,637421 en la semilla publicada).
- Mapa de calibración: incluye una transformación logística ajustada sobre validación para convertir la puntuación en una probabilidad calibrada interpretable como riesgo.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica.
- Capacidades especiales: no dispone de modo thinking, visión ni audio; su única salida es la clasificación de la transacción.

## Casos de uso

- Detección de blanqueo en tiempo real dentro de un navegador: la demo carga el ONNX en onnxruntime-web y clasifica transferencias con el vecindario muestreado por el protocolo, lo que permite desplegar la comprobación en el cliente sin enviar datos sensibles al servidor.
- Filtro previo en pipelines de compliance: el modelo puntúa cada transferencia y solo las que superan el umbral de 0,637421 pasan a revisión manual, reduciendo el volumen de alertas gracias a un AUROC de 0,985.
- Priorización de alertas en sistemas AML existentes: se usa la probabilidad calibrada como score de riesgo para ordenar la cola de revisión de analistas, con un F1 de minoría de 0,682 sobre el conjunto de test.
- Evaluación de arquitecturas GNN en investigación financiera: sirve como referencia reproducible de Multi-PNA+EU sobre el conjunto finance_aml, con cinco semillas documentadas y métricas en modo eval y en modo training para comparar protocolos.
- Demostración de orquestación quantum-safe: el modelo es la pieza de inferencia de un pipeline que aspira a combinar QKD, MPC y cifrado homomórfico; útil para prototipos de privacidad en finanzas reguladas.
- Análisis de grafos de transacciones en entornos con recursos limitados: al ser un modelo de 2 capas y anchura 20 exportado a ONNX, puede ejecutarse en dispositivos sin GPU dedicada dentro de una aplicación web.
- Integración en sistemas de scoring batch: el modelo procesa lotes de más de 1,5 millones de transacciones (tamaño del split de test) y puede incorporarse a jobs periódicos de reevaluación de carteras.

## Benchmarks y rendimiento

Resultados del modelo exportado (modo eval, umbral ajustado en validación, semilla 4):

| Métrica | Valor |
|---|---|
| Accuracy | 0,999139 |
| AUPRC | 0,631829 |
| AUPRC baseline | 0,00152434 |
| AUROC | 0,985447 |
| Umbral de decisión | 0,637421 |
| Época conservada | 33 |
| F1 de test registrado (training mode) | 0,6751 |
| F1 de validación registrado | 0,6208 |
| F1 de clase minoritaria | 0,682182 |
| Filas de test | 1.522.629 |
| Filas de validación | 710.969 |
| Semilla seleccionada | 4 |

Resultados sobre cinco semillas:

| Semilla | Época | F1 val. registrado | F1 test registrado | F1 test exportado | AUPRC test |
|---|---|---|---|---|---|
| 1 | 36 | 0,6177 | 0,6616 | 0,673119 | 0,639675 |
| 2 | 38 | 0,6089 | 0,6506 | 0,664573 | 0,651 |
| 3 | 54 | 0,5928 | 0,6254 | 0,639289 | 0,596986 |
| 4 | 33 | 0,6208 | 0,6751 | 0,682182 | 0,631829 |
| 5 | 39 | 0,5732 | 0,6309 | 0,629219 | 0,579145 |
| Media | | 0,60268 (sd 0,019744) | 0,64872 (sd 0,020777) | 0,657676 (sd 0,022553) | 0,619727 (sd 0,030358) |

Comparación con referencias publicadas (distintos protocolos en cada caso):

| Referencia | Métrica (F1 minoría) | Contexto |
|---|---|---|
| Baseline a batir: Multi-PNA+EU en AML Small HI | 0,6816 ± 0,0265 | 5 ejecuciones, split del paper (AAAI 2024, Tabla 2) |
| Techo publicado: ExSTraQt | 0,789 ± 0,0023 (split GFP) / 0,8089 ± 0,0032 (split FraudGT) | Preprint arXiv:2604.02899v1 |
| Techo anterior: TCEE-PNA | 0,7788 ± 0,0134 | Split propio 64/19/17, arXiv:2610.29667v1 |
| MEGA (Multi-FraudGT) | 0,7581 ± 0,0075 | Small HI, arXiv:2412.00241v3 |
| GFP+XGBoost | 0,6323 | Baseline del modelo de gradient boosting de la demo, no de esta arquitectura |

Métricas de calibración (ajustada en validación, evaluada en test):

| Cantidad | Valor |
|---|---|
| a | -0,8395144600770161 |
| b | 2,0208491042546495 |
| Filas de validación | 710.969 (801 positivas) |
| Filas de test | 1.522.629 (2.321 positivas) |
| Brier score (bruto a calibrado) | 0,00096098 a 0,00074877 |
| Log-loss (bruto a calibrado) | 0,00594711 a 0,00418167 |
| MCB (CORP miscalibration) | no disponible el valor numérico completo |

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es muy pequeño (2 capas, anchura 20) y el repositorio ocupa 0,0 GB, por lo que cabe en memoria de cualquier dispositivo.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Para lotes grandes, cualquier GPU consumer moderna (por ejemplo RTX 4090) es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en CPU y en navegador.
- Opciones de despliegue: onnxruntime-web (navegador), ONNX Runtime en servidor, y cualquier runtime compatible con ONNX (por ejemplo, integración en pipelines Python). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explícita; la demo evalúa 16 transferencias retenidas en el navegador, lo que sugiere latencias de milisegundos por transferencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 minoría | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qsh-finance-aml-gnn (este) | 2 capas, anchura 20 (total no disponible) | no aplica | 0,682 (semilla 4, exportado) | CDLA-Sharing-1.0 | ONNX en Hugging Face |
| Multi-PNA+EU (IBM, referencia) | misma arquitectura | no aplica | 0,6816 ± 0,0265 (paper) | Apache-2.0 | Repositorio IBM/Multi-GNN |
| ExSTraQt | no disponible | no aplica | 0,789 ± 0,0023 (split GFP) | no disponible | Preprint arXiv:2604.02899v1 |
| TCEE-PNA | no disponible | no aplica | 0,7788 ± 0,0134 | no disponible | arXiv:2610.29667v1 |
| MEGA (Multi-FraudGT) | no disponible | no aplica | 0,7581 ± 0,0075 | no disponible | arXiv:2412.00241v3 |

## Limitaciones y advertencias

- El modelo es un clasificador tabular/grafo, no un modelo de lenguaje: no genera texto, no razona de forma general y no admite tool calling ni agentes.
- El AUPRC de 0,6318 frente a un baseline de 0,0015 indica una mejora clara, pero el F1 de clase minoritaria (0,682) está en el entorno del baseline publicado de Multi-PNA+EU (0,6816), no lo supera de forma significativa.
- El protocolo de evaluación de esta ficha (ventanas propias, umbral ajustado en validación, modo eval) difiere del protocolo del paper y del de los modelos comparados, por lo que las cifras no son directamente comparables entre filas.
- La calibración es una transformación logística ajustada en validación; la demo no la aplica, y la probabilidad mostrada es el sigmoide sin calibrar del logit frente al umbral, no un riesgo calibrado.
- El bucle de entrenamiento original de IBM no llama a `model.eval()`, lo que puede producir checkpoints con estadísticas de BatchNorm contaminadas por la pasada de test; esta ficha usa estadísticas recalculadas, pero conviene verificar cualquier reutilización del checkpoint original.
- No se documentan sesgos conocidos ni evaluación de equidad; en un dominio financiero regulado, esto es un riesgo relevante para producción.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos; el umbral de 0,637421 debe reajustarse según el coste relativo de cada tipo de error en el contexto de despliegue.
- Licencia CDLA-Sharing-1.0: conviene revisar sus condiciones antes de un uso comercial, ya que impone obligaciones de compartición; el código base de IBM es Apache-2.0 y se incluye como LICENSE-IBM-Multi-GNN.txt.
- El modelo se distribuye sin garantías de rendimiento fuera del conjunto finance_aml; la generalización a otros conjuntos o jurisdicciones no está documentada.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación comunitaria del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Daemons-Q/qsh-finance-aml-gnn
- Repositorio del proyecto: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- Código base de IBM: IBM/Multi-GNN (commit 252b025, Apache-2.0)
- Paper de la arquitectura: Egressy et al., "Provably Powerful Graph Neural Networks for Directed Multigraphs", AAAI 2024, arXiv:2306.11586
- Techo publicado: arXiv:2604.02899v1 (ExSTraQt)
- Referencia TCEE-PNA: arXiv:2610.29667v1
- Referencia MEGA: arXiv:2412.00241v3
- Referencias adicionales citadas en los tags: arXiv:2507.08835, arXiv:2611.18914, arXiv:2610.18054
