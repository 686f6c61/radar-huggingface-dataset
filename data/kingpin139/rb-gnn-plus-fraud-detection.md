# Kingpin139/rb-gnn-plus-fraud-detection

## Resumen

RB-GNN+ Fraud Detection es un modelo de grafos neuronales (GNN) híbrido diseñado para la detección de fraude en transacciones con tarjeta no presente (card-not-present), entrenado desde cero sobre el dataset público IEEE-CIS Fraud Detection de Kaggle. Lo desarrolla el usuario Kingpin139 y se publica bajo licencia MIT con pesos en formato PyTorch, ONNX y TorchScript.

El modelo combina tres ramas: una rama relacional RBGNN sobre un grafo heterogéneo (transacciones conectadas con tarjetas, dispositivos, correos y direcciones), una rama temporal RBGNNPlus sobre el historial de transacciones por tarjeta, y un codificador de características estáticas (283 características de transacción). Las tres se fusionan mediante atención y alimentan una cabeza de riesgo que produce una probabilidad de fraude. La relevancia actual es limitada: el propio autor reconoce que el modelo no supera a los baselines (LightGBM con características de grafo alcanza 0,92 ROC-AUC en test frente a 0,8575 de este modelo), por lo que su interés es principalmente académico y de portafolio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GNN híbrido (RelationalTemporalFusionModel): rama relacional RBGNN sobre grafo heterogéneo + rama temporal RBGNNPlus + codificador de características estáticas + fusión por atención |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`checkpoint.pt`), ONNX (opset 18), TorchScript (`model.torchscript.pt`) |

Otros detalles técnicos: tamaño oculto 32, 2 capas relacionales y 2 temporales, dropout 0,1. La clave de tarjeta para la rama temporal es `card1_addr1_d1`.

## Arquitectura y entrenamiento

El modelo es un `RelationalTemporalFusionModel` con tres ramas: RBGNN relacional sobre un grafo heterogéneo que conecta transacciones con tarjetas, dispositivos, correos, direcciones y productos; RBGNNPlus temporal sobre el historial de transacciones por tarjeta; y un codificador de características estáticas con 283 características de transacción. Una fusión por atención combina las tres ramas y una cabeza de riesgo genera la probabilidad de fraude. El diseño es GNN puro con tamaño oculto 32 y 2 capas por rama, sin transformer ni mecanismos de atención lineal estándar.

Se entrenó desde cero con los datos de Kaggle IEEE-CIS Fraud Detection (`train_transaction`, 590.540 filas; `train_identity`, 144.233 filas), con partición cronológica 70/15/15 por `TransactionDT`: 413.378 de entrenamiento, 88.581 de validación y 88.581 de test. Tasa de fraude del 3,499 %. Optimizador Adam, lr 0,005, hasta 40 épocas con paciencia de early stopping 8 (mejor época 34), semilla 42, entrenamiento en CPU en 424,6 segundos. No se documenta RLHF ni DPO (no aplica a un modelo tabular).

## Capacidades

- Clasificación binaria tabular orientada a detección de fraude (pipeline `tabular-classification`).
- Construcción implícita de grafo heterogéneo con entidades tarjeta, dispositivo, correo, dirección y producto.
- Modelado temporal por tarjeta mediante historial de transacciones.
- Fusión multimodal con pesos de atención expuestos por transacción (`alpha_graph`, `beta_temporal`, `gamma_static`).
- API de decisión con tres bandas: `approve` (< 0,30), `review` (< 0,65) y `decline` (>= 0,65).
- Servicio de inferencia por lotes (`POST /batch_score`) y puntuación individual (`POST /score`).
- Salida en PyTorch, ONNX (opset 18) y TorchScript; las salidas de ONNX y TorchScript coinciden con PyTorch con tolerancia de 1,5e-7.
- Verificación de integridad mediante `manifest.json` con hashes SHA-256.

## Casos de uso

- Puntuación de riesgo en tiempo real para pasarelas de pago: el modelo acepta columnas crudas del esquema IEEE-CIS (`TransactionID`, `TransactionDT`, `card1` obligatorias) y devuelve una probabilidad de fraude, adecuado para pruebas de concepto de scoring transaccional.
- Enrutamiento de decisiones con umbrales de tres bandas: transacciones con score por debajo de 0,30 se aprueban automáticamente, entre 0,30 y 0,65 pasan a revisión manual y por encima de 0,65 se rechazan; los umbrales están medidos sobre el conjunto de test.
- Investigación sobre GNN en grafos heterogéneos financieros: sirve como referencia reproducible de cómo modelar entidades de tarjeta, dispositivo y correo en un grafo con rasgos temporales.
- Integración de características de grafo en pipelines tabulares: los pesos de atención (`alpha_graph`, `beta_temporal`, `gamma_static`) permiten diagnosticar cuánto aporta cada rama por transacción.
- Despliegue en servicio FastAPI: el repositorio incluye endpoints `POST /score` y `POST /batch_score` con modo `"mode": "model"` configurable mediante la variable `HYBRID_FRAUD_ARTIFACT_DIR`.
- Inferencia en CPU sin GPU: el modelo se entrenó en CPU en 424,6 segundos y los artefactos ONNX y TorchScript permiten servir sin dependencias pesadas.
- Referencia educativa para evaluar el impacto de la fuga temporal: la comparativa del autor muestra que un LightGBM con características de grafo sin target encoding empeora drásticamente (0,5830 PR-AUC en validación frente a 0,7221 con target encoding), útil para ilustrar riesgos de diseño.

## Benchmarks y rendimiento

Resultados sobre la partición cronológica 70/15/15 por `TransactionDT`:

| Partición | ROC-AUC | PR-AUC |
|---|---|---|
| Validación | 0,8622 | 0,4056 |
| Test | 0,8575 | 0,3644 |

Valores exactos del `manifest.json`: validación 0,8621613162537815 / 0,4056069038922362; test 0,8574847266592105 / 0,3644466752735325.

Comparativa con baselines (misma partición cronológica, 590.540 filas, semilla 0 salvo indicación):

| Modelo | Semilla / entrenamiento | Val ROC-AUC | Val PR-AUC | Test ROC-AUC | Test PR-AUC |
|---|---|---|---|---|---|
| Regresión logística | determinista | 0,8621 | 0,4293 | 0,8623 | 0,4308 |
| RBGNN+ aislado | semilla 0, mejor época 114/140 | 0,8777 | 0,4631 | 0,8795 | 0,4472 |
| RB-GNN heterogéneo | semilla 0, mejor época 98/124 | 0,8730 | 0,4643 | 0,8734 | 0,4577 |
| LightGBM (sin columnas V) | semilla 0, iteración 514 | 0,9162 | 0,5763 | 0,8947 | 0,5107 |
| LightGBM (+ V1-V339 crudas) | semilla 0, iteración 596 | 0,9195 | 0,5929 | 0,8932 | 0,5328 |
| LightGBM + características de grafo (sin V) | semilla 0, iteración 345 | 0,9595 | 0,7221 | 0,9203 | 0,5843 |
| LightGBM + características de grafo (+ V crudas) | semilla 0, iteración 337 | 0,9556 | 0,7186 | 0,9169 | 0,5941 |
| LightGBM + características de grafo sin target encoding (sin V) | semilla 0, iteración 728 | 0,9182 | 0,5830 | 0,8941 | 0,5143 |
| Este modelo (v2) | semilla 42, mejor época 34/40 | 0,8622 | 0,4056 | 0,8575 | 0,3644 |

El autor indica explícitamente que este modelo no supera a los baselines: su ROC-AUC en test se acerca a la regresión logística y su PR-AUC en test es el más bajo de la tabla.

Umbrales de decisión medidos sobre las 88.581 predicciones de test del ONNX (3.083 fraudes, 3,48 %):

| Umbral | Marcadas | Tasa de marcado | Precisión | Recall | F1 | FPR |
|---|---|---|---|---|---|---|
| 0,30 | 27.031 | 30,52 % | 0,0938 | 0,8223 | 0,1684 | 28,65 % |
| 0,65 | 9.139 | 10,32 % | 0,2020 | 0,5988 | 0,3021 | 8,53 % |

Cuantiles de scores en test: mínimo 0,0002; mediana 0,2042; p75 0,3471; p90 0,6591; p95 0,8116; p99 0,9654; máximo 0,9910.

## Requisitos de hardware

- VRAM estimada: no disponible. El autor entrenó en CPU en 424,6 segundos, lo que indica un modelo pequeño (tamaño oculto 32, 2 capas por rama) que cabe holgadamente en memoria de cualquier GPU consumer.
- GPU recomendadas: no se indican. Cualquier GPU consumer es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, por tamaño y coste de entrenamiento, aunque no hay mediciones específicas publicadas.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime (opset 18), TorchScript y servicio FastAPI incluido en el repositorio `hybrid-fraud-intelligence`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo tabular).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La categoría es detección de fraude tabular en IEEE-CIS. Se compara frente a los baselines documentados por el propio autor:

| Modelo | Parámetros | Contexto | ROC-AUC test | PR-AUC test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RB-GNN+ (este modelo) | no disponible | no disponible (tabular) | 0,8575 | 0,3644 | MIT | Hugging Face + repo GitHub |
| RBGNN+ aislado | no disponible | no disponible | 0,8795 | 0,4472 | no disponible | no disponible como artefacto independiente |
| RB-GNN heterogéneo | no disponible | no disponible | 0,8734 | 0,4577 | no disponible | no disponible |
| LightGBM + características de grafo | no disponible | no disponible | 0,9203 | 0,5843 | no disponible | no disponible como artefacto |
| Regresión logística | no disponible | no disponible | 0,8623 | 0,4308 | no disponible | baseline del estudio |

## Limitaciones y advertencias

- Rendimiento inferior a los baselines: el propio autor reconoce que el modelo no supera a LightGBM con características de grafo, ni siquiera a la regresión logística en PR-AUC de test (0,3644 frente a 0,4308).
- Uso previsto: investigación y demostración de portafolio. No validado para decisiones de producción.
- Alucinación: no aplica en el sentido de un modelo generativo; sí existe riesgo de falsos positivos relevados por la alta tasa FPR (28,65 % con umbral 0,30; 8,53 % con umbral 0,65).
- Scores no calibrados: el autor indica explícitamente que las probabilidades no están calibradas y los umbrales están medidos pero no ajustados.
- Desequilibrio de clases severo (3,499 % de fraude): el PR-AUC es la métrica significativa; el ROC-AUC puede sobreestimar el rendimiento.
- Restricciones de datos: el dataset IEEE-CIS no se redistribuye; debe descargarse de Kaggle bajo sus reglas de competición.
- Licencia MIT: permite uso comercial y modificación, pero el autor advierte de que no se use como única base para bloquear clientes o transacciones.
- Idiomas: no disponible (modelo tabular con características anonimizadas; no procesa texto ni lenguaje natural).
- Sesgos: características anonimizadas de un único dataset público; no hay evidencia de generalización a otros entornos financieros ni a datos de producción.
- Entrenamiento en una sola semilla (42) para este modelo y semilla 0 para los baselines: las diferencias podrían no ser estadísticamente robustas.

## Enlaces

- Hugging Face: https://huggingface.co/Kingpin139/rb-gnn-plus-fraud-detection
- Repositorio GitHub: https://github.com/Kingpin139/hybrid-fraud-intelligence
- Dataset IEEE-CIS Fraud Detection (Kaggle): https://www.kaggle.com/c/ieee-fraud-detection
- Instalación del paquete de serving: `pip install "hybrid-fraud-intelligence[serving] @ git+https://github.com/Kingpin139/hybrid-fraud-intelligence"`
