# EroSngr1907/QuantumWallop

## Resumen

QuantumWallop es un modelo hibrido cuantico-clasico para clasificacion binaria de fraude financiero y deteccion de anomalias en datos tabulares, desarrollado por el usuario EroSngr1907. Combina una capa de proyeccion lineal clasica con un circuito variacional de PennyLane ejecutado sobre el simulador `default.qubit`, lo que permite explorar tecnicas de quantum machine learning sin necesidad de hardware cuantico real.

El modelo procesa 29 caracteristicas de entrada, las proyecta a 8 qubits mediante `AngleEmbedding` y aplica cuatro capas `StronglyEntanglingLayers`, seguidas de una capa lineal que produce un logit para clasificacion binaria. Se entrena sobre un subconjunto estratificado del dataset de fraude de OpenML (id 1597), con ponderacion de clases para compensar el fuerte desequilibrio.

Es relevante como ejemplo reproducible de pipeline hibrido cuantico-clasico con licencia MIT, aunque su propio autor lo delimita a uso educativo e investigador, no como sistema de produccion. El repositorio es muy pequeno (0.0 GB reportados) y tiene un uso muy limitado (49 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal hibrida cuantico-clasica (proyeccion lineal + circuito variacional PennyLane + capa lineal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch (`model.pt`) con `state_dict`, `config` y `preprocessing` |

## Arquitectura y entrenamiento

La arquitectura sigue un flujo hibrido: las 29 caracteristicas de entrada pasan por una capa lineal y una funcion `tanh` escalada por pi/2, se codifican en 8 qubits mediante `AngleEmbedding`, se procesan con cuatro `StronglyEntanglingLayers` y se miden las esperanzas `<Z_i>`, que alimentan una capa lineal final que emite un logit. El circuito se ejecuta sobre el simulador `default.qubit` de PennyLane, por lo que no requiere acceso a hardware cuantico.

El entrenamiento utiliza datos de OpenML (id 1597) con division estratificada en train/val/test, escalado estandar y sin reduccion de dimensionalidad adicional. El desequilibrio de clases se maneja con `pos_weight=578.5465` en `BCEWithLogitsLoss`. El mejor checkpoint se obtuvo en la epoca 5. No se especifica el numero de tokens ni el volumen exacto de muestras empleadas; la model card indica un submuestreo estratificado de hasta 0 filas, dato que aparece incompleto en la informacion disponible.

## Capacidades

- Clasificacion binaria tabular orientada a deteccion de fraude financiero y anomalias.
- Inferencia sobre vectores de 29 caracteristicas numericas tras aplicar el preprocesamiento incluido en el checkpoint (escalado y PCA).
- Ejecucion en simulador cuantico (`default.qubit`), sin dependencia de hardware cuantico fisico.
- Integracion con PyTorch mediante `HybridQNN` y `ModelConfig`.
- No soporta generacion de texto, codigo, vision, audio ni tool calling.
- No dispone de modo de razonamiento ni capacidades de agente.
- No es multilingue ni procesa lenguaje natural.

## Casos de uso

- Prototipado de deteccion de fraude en tarjetas: el modelo puede evaluarse como linea base cuantica sobre datasets tabulares etiquetados, comparando su ROC-AUC frente a modelos clasicos en el mismo split.
- Investigacion en quantum machine learning: sirve como referencia reproducible para estudiar el efecto de `AngleEmbedding` y `StronglyEntanglingLayers` en tareas de clasificacion tabular.
- Docencia y formacion: el pipeline completo (preprocesamiento, circuito, entrenamiento y evaluacion) es util para ensenar integracion de PennyLane con PyTorch.
- Experimentos de comparacion hibrido vs clasico: permite contrastar directamente contra regresion logistica, MLP y XGBoost usando el mismo split y preprocesamiento.
- Analisis de desequilibrio de clases: el uso de `pos_weight` en `BCEWithLogitsLoss` lo convierte en un ejemplo practico de manejo de clases minoritarias en fraude.
- Evaluacion de metricas en problemas desbalanceados: su PR-AUC reportada (0.7714) sirve para discutir por que ROC-AUC sola no basta en deteccion de fraude.
- Benchmark educativo de simuladores cuanticos: permite medir coste computacional de simular 8 qubits con cuatro capas entrelazadas en CPU.

## Benchmarks y rendimiento

Resultados en el split de test reservado, segun la model card:

| Modelo | ROC-AUC test | PR-AUC test |
|---|---|---|
| HybridQNN (quantum) | 0.9646 | 0.7714 |
| logistic_regression (clasico) | 0.9628 | 0.6392 |
| mlp_tiny (clasico) | 0.9578 | 0.8058 |
| xgboost (clasico) | 0.9758 | 0.8399 |

Metricas adicionales del modelo cuantico: loss 0.0417, mejor epoca 5. El modelo hibrido supera a la regresion logistica en PR-AUC, pero queda por debajo de XGBoost en ambas metricas.

## Requisitos de hardware

- Inferencia en CPU: viable, al tratarse de un simulador de 8 qubits con cuatro capas; no requiere GPU.
- VRAM estimada: no disponible; el checkpoint es muy pequeno (repositorio de 0.0 GB reportados).
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo RTX 3060 o superior) es mas que suficiente si se desea acelerar PyTorch.
- Cabe en GPU consumer: si, sin restricciones practicas.
- Opciones de despliegue: carga directa con PyTorch y `huggingface_hub`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | ROC-AUC test | PR-AUC test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuantumWallop (HybridQNN) | Hibrido cuantico-clasico | 0.9646 | 0.7714 | MIT | Hugging Face |
| Regresion logistica (referencia del autor) | Clasico lineal | 0.9628 | 0.6392 | no disponible | Entrenado en el mismo split |
| MLP tiny (referencia del autor) | Clasico neuronal | 0.9578 | 0.8058 | no disponible | Entrenado en el mismo split |
| XGBoost (referencia del autor) | Clasico de arboles | 0.9758 | 0.8399 | no disponible | Entrenado en el mismo split |

## Limitaciones y advertencias

- Uso declarado exclusivamente educativo e investigador; el autor advierte explicitamente que no es un sistema de fraude en produccion.
- Modelo de simulacion cuantica: no aprovecha ventajas de hardware cuantico real y su interes es principalmente conceptual.
- No procesa lenguaje natural ni datos secuenciales; solo vectores tabulares de 29 caracteristicas.
- Depende del preprocesamiento exacto del checkpoint (escalado y PCA); usarlo sin ese pipeline invalida las predicciones.
- El submuestreo se documenta como "hasta 0 filas", dato incompleto que impide reproducir con exactitud el conjunto de entrenamiento.
- Riesgo de sobreajuste al split concreto: el mejor checkpoint aparece en la epoca 5, sin informacion sobre curvas de validacion.
- No se reportan sesgos demograficos ni analisis de subgrupos, relevantes en fraude financiero.
- El modelo no supera a XGBoost en ROC-AUC ni PR-AUC, por lo que no es la mejor opcion para produccion real.
- Sin garantia de mantenimiento: 49 descargas, 0 likes y un unico autor.

## Enlaces

- Hugging Face: https://huggingface.co/EroSngr1907/QuantumWallop
- Codigo en GitHub: https://github.com/eren1907sngr-blip/QuantumWallop
- Pagina del proyecto: https://quantumwallop.atmaca.company
- Dataset de referencia (OpenML id 1597): https://www.openml.org/d/1597
- PennyLane (framework cuantico): https://pennylane.ai
