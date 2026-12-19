# LibaMaknojia/ccfd-paper-b

## Resumen

`LibaMaknojia/ccfd-paper-b` es una implementación reproducible en PyTorch de un ensamblado por apilamiento (stacking) para detección de fraude en tarjetas de crédito, basada en el artículo de Mienye y Sun publicado en *IEEE Access* (2023). El modelo combina dos aprendices base recurrentes (una LSTM y una GRU de una sola capa con 64 unidades ocultas cada una) cuyas probabilidades fuera de pliegue alimentan un meta-aprendiz MLP de una capa oculta de 16 neuronas implementado con scikit-learn.

El problema que aborda es la clasificación binaria extremadamente desbalanceada sobre el dataset europeo de fraude con tarjetas de ULB (284.807 transacciones, 492 fraudes, un 0,1727 % de positivos). Para mitigar el desbalance se aplica SMOTE-ENN estrictamente sobre el conjunto de entrenamiento, tras un escalado de `Time` y `Amount` ajustado solo con los datos de train. El resultado es un artefacto muy ligero (0,1286 MB en total) con inferencia de 0,0382 ms por muestra en CPU y 0,0040 ms en GPU.

Su relevancia actual es metodológica más que de rendimiento bruto: sirve como referencia reproducible y honesta frente a las métricas publicadas en el artículo original, y documenta explícitamente la brecha entre ambas, lo que resulta útil para investigadores que evalúan fugas de datos por remuestreo previo a la partición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado por apilamiento: LSTM(1→64) + GRU(1→64) como aprendices base, MLP(16) como meta-aprendiz |
| Parametros totales | No disponible de forma explícita; el tamaño total de los artefactos es 0,1286 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; la entrada es una fila de 30 características reencuadrada como secuencia de longitud 30 con `input_size=1` |
| Tipos de cuantizacion | No disponible (pesos en `state_dict` de PyTorch en precisión de entrenamiento; sin versiones cuantizadas publicadas) |
| Idiomas soportados | No disponible (modelo tabular, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `lstm.pt` y `gru.pt` (PyTorch `state_dict`), `meta_mlp.joblib` y `scaler.joblib` (joblib/scikit-learn) |

## Arquitectura y entrenamiento

Cada transacción se representa con 30 características (`Time`, `V1..V28`, `Amount`) y se reencuadra como una secuencia de forma `(seq_len=30, input_size=1)`. Los aprendices base son una `nn.LSTM(1, 64)` y una `nn.GRU(1, 64)` de una sola capa, seguidas de la salida del último paso temporal, una capa `nn.Linear(64, 1)` y una activación `nn.Sigmoid()`. El entrenamiento usa `Adam` con tasa de aprendizaje 1e-3, pérdida `BCELoss`, tamaño de lote 512 y 10 épocas sobre CUDA (NVIDIA GeForce RTX 4050 Laptop GPU).

El protocolo de apilamiento obtiene probabilidades fuera de pliegue mediante `StratifiedKFold` de 10 pliegues sobre las predicciones de LSTM y GRU, y con ellas entrena el meta-aprendiz `MLPClassifier(hidden_layer_sizes=(16,), max_iter=500)`. Posteriormente, los modelos LSTM y GRU finales se reentrenan una vez sobre el conjunto de entrenamiento completo tras SMOTE-ENN. El preprocesado aplica `StandardScaler` ajustado solo en el split de entrenamiento sobre `Time` (índice 0) y `Amount` (índice 29), y `SMOTEENN` con `SMOTE(random_state=42)` y `EditedNearestNeighbours(sampling_strategy="all", n_neighbors=3)`, eliminando 332 puntos ruidosos de la clase mayoritaria y dejando 198.688 legítimos y 199.020 fraudulentos. La partición es estratificada 70/15/15 con `random_state=42`.

## Capacidades

- Clasificación binaria tabular de fraude sobre transacciones con 30 características numéricas.
- Detección de patrones secuenciales artificiales mediante capas recurrentes LSTM y GRU sobre las características ordenadas.
- Combinación de predicciones de dos aprendices base mediante un meta-aprendiz MLP entrenado con probabilidades fuera de pliegue.
- Manejo de desbalance extremo de clases mediante remuestreo SMOTE-ENN aplicado únicamente al conjunto de entrenamiento.
- Inferencia de baja latencia: 0,0382 ms por muestra en CPU y 0,0040 ms por muestra en GPU.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Detección de fraude en tiempo real en pasarelas de pago: el modelo clasifica cada transacción en 0,0382 ms en CPU, lo que permite integrarlo en la ruta síncrona de autorización sin añadir latencia perceptible.
- Filtro previo en pipelines de scoring: al tener un tamaño de 0,1286 MB, puede desplegarse en el borde o en microservicios ligeros para descartar transacciones claramente legítimas antes de modelos más costosos.
- Reproducción académica de ensamblados de apilamiento: el repositorio incluye `models.py`, `scaler.joblib` y `model_info.json`, lo que permite replicar exactamente el protocolo de Mienye y Sun para comparar metodologías de remuestreo.
- Auditoría de fugas de datos por remuestreo: la brecha documentada entre las métricas del artículo (ROC-AUC 1,000) y las de esta reproducción limpia (ROC-AUC 0,9398) lo convierte en un caso de estudio útil para validar protocolos de evaluación en datasets desbalanceados.
- Investigación sobre reencuadre tabular como secuencia: sirve como línea base para evaluar si el tratamiento de componentes PCA como serie temporal aporta ventaja frente a modelos tabulares clásicos.
- Análisis de compromiso entre precisión y exhaustividad: con umbral 0,5 el modelo prioriza recall (0,8243) sobre precisión (0,4013), lo que encaja en escenarios donde el coste de un falso negativo supera al de una revisión manual.

## Benchmarks y rendimiento

Métricas sobre el 15 % de test no tocado (42.722 filas, 74 fraudes, umbral 0,5):

| Metrica | SMOTE-ENN Stack (desplegado) | Raw Stack (referencia) | Paper B reportado (SMOTE-ENN) |
|---|---:|---:|---:|
| Precision | 0,4013 | 0,9062 | No disponible |
| Recall (sensibilidad) | 0,8243 | 0,7838 | 1,0000 |
| F1 Score | 0,5398 | 0,8406 | No disponible |
| Specificity | 0,9979 | 0,9999 | 0,9970 |
| ROC-AUC | 0,9398 | 0,9436 | 1,0000 |
| PR-AUC | 0,7119 | 0,7575 | No disponible |
| Accuracy | 0,9976 | 0,9995 | No disponible |
| Inferencia (CPU) | 0,0382 ms/muestra | 0,0342 ms/muestra | No disponible |
| Inferencia (GPU) | 0,0040 ms/muestra | 0,0040 ms/muestra | No disponible |
| Tamano del modelo (total) | 0,1286 MB | 0,1284 MB | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el tamaño total de los artefactos es de 0,1286 MB, por lo que el modelo cabe holgadamente en cualquier GPU.
- GPU recomendadas: no requiere GPU. El autor entrenó en una NVIDIA GeForce RTX 4050 Laptop GPU; la inferencia en GPU rinde 0,0040 ms por muestra frente a 0,0382 ms en CPU.
- Cabe en cualquier GPU de consumo, incluida una RTX 4050 Laptop, y también en CPU sin aceleración.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` de los `state_dict` de `lstm.pt` y `gru.pt`) y scikit-learn/joblib para `meta_mlp.joblib` y `scaler.joblib`. No hay formatos GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: 0,0382 ms por muestra en CPU y 0,0040 ms por muestra en GPU, según las métricas publicadas en la model card.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos en la información disponible. La model card únicamente contrasta la reproducción con las cifras del artículo original de Mienye y Sun (IEEE Access, 2023), que reporta sensibilidad 1,000, especificidad 0,997 y ROC-AUC 1,000 con SMOTE-ENN, frente a los valores de esta reproducción limpia (sensibilidad 0,8243, especificidad 0,9979, ROC-AUC 0,9398).

| Modelo | Parametros | Contexto | ROC-AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibaMaknojia/ccfd-paper-b (SMOTE-ENN Stack) | 0,1286 MB en artefactos | No aplica | 0,9398 | MIT | Hugging Face |
| Paper B (Mienye & Sun, 2023) | No disponible | No aplica | 1,0000 | No disponible | Publicación IEEE Access |
| Stack sin remuestreo (Raw Stack, misma reproducción) | 0,1284 MB | No aplica | 0,9436 | MIT | Incluido en el mismo repo |

## Limitaciones y advertencias

- Brecha frente a las cifras publicadas: el artículo original reporta ROC-AUC 1,000 y sensibilidad 1,000 con SMOTE-ENN, mientras que esta reproducción con un split de test estrictamente no tocado obtiene ROC-AUC 0,9398 y sensibilidad 0,8243, lo que sugiere una posible fuga de datos por remuestreo previo a la partición en el trabajo original.
- Reencuadre tabular como secuencia: tratar las componentes PCA `V1..V28` en orden arbitrario como una serie temporal de 30 pasos impone una estructura secuencial artificial que no existe en los datos.
- Compromiso de falsos positivos: SMOTE-ENN mejora el recall (0,8243 frente a 0,7838 sin remuestreo) a costa de una precisión mucho menor (0,4013 frente a 0,9062) con umbral 0,5, lo que implica una tasa elevada de alertas falsas en producción.
- Deriva de población: el modelo se entrenó con transacciones europeas de dos días de septiembre de 2013, por lo que su rendimiento puede degradarse en otras poblaciones o periodos.
- Riesgo de sobreajuste al dataset: el conjunto de fraude de ULB es pequeño en positivos (492 fraudes en total, 74 en test), lo que produce intervalos de confianza amplios en las métricas de recall y precisión.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero el dataset subyacente (`mlg-ulb/creditcardfraud`) tiene sus propias condiciones de uso que deben revisarse antes de un despliegue productivo.
- No apto para producción sin recalibración: el umbral 0,5 no está optimizado para el coste real de negocio y conviene recalibrarlo o ajustar el umbral según la relación entre falsos positivos y falsos negativos.

## Enlaces

- Hugging Face: https://huggingface.co/LibaMaknojia/ccfd-paper-b
- Dataset de origen: https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud
- Artículo de referencia: Mienye y Sun, *IEEE Access*, 2023 (ensamblado de apilamiento con LSTM/GRU y remuestreo SMOTE-ENN)
