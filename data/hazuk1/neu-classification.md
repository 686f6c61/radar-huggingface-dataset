# Hazuk1/Neu-Classification

## Resumen
Neu-Classification es un checkpoint de clasificación tabular publicado por Hazuk1 (con Chi-SquareLab como entidad detrás del desarrollo) en Hugging Face. Se trata de un Transformer "looped" de 3,78 millones de parámetros que realiza clasificación tabular mediante in-context learning: el método `fit` prepara las filas etiquetadas y las usa como contexto, sin actualizar los pesos preentrenados. El modelo predice probabilidades para tablas con entre 2 y 10 clases y acepta valores ausentes en las características.

Su relevancia radica en que aplica el paradigma de in-context learning, habitual en modelos de lenguaje, al dominio tabular con un modelo muy pequeño (15,23 MB de pesos), entrenado durante 500.000 pasos y ejecutable en CPU. El modelo cuenta con un informe técnico y una implementación de referencia en PyTorch, además de un checkpoint hermano para regresión (Neu-Regression). El autor reporta posiciones en leaderboards tabulares (puesto 16 de 51 en BeyondArena core2k y 27 de 116 en TabArena v0.1), aunque las propias clasificaciones se presentan como estimaciones no oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (tres bloques Transformer compartidos, con EvokeAttention entre pasadas) |
| Parametros totales | 3,78 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el contexto lo forman las filas etiquetadas que se pasan en `fit`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo tabular); no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | `state_dict` de PyTorch (`.pt`, 15,23 MB) |

## Arquitectura y entrenamiento
NeuClassifier codifica la tabla una sola vez y, en cada pasada, las filas de consulta atienden a las filas etiquetadas a través de los mismos tres bloques Transformer. Entre pasadas, el mecanismo denominado EvokeAttention combina la representación inicial de cada fila con seis salidas procedentes de las capas de atención y feed-forward. La última pasada produce los logits de clase. El número de pasadas es configurable: `thinking="instant"` ejecuta una pasada y `thinking="max"` (valor por defecto) ejecuta ocho.

El modelo fue entrenado por Chi-SquareLab durante 500.000 pasos. No se detalla en la información disponible el número de tokens ni la composición del conjunto de entrenamiento, ni si se emplearon técnicas de ajuste como RLHF o DPO. El checkpoint se distribuye como `state_dict` de PyTorch y requiere clonar la implementación de referencia (repositorio `MiyagiHazuki/Neu`, commit `c9d409710d36eb718f89907c83410a9de496f413`) para su uso.

## Capacidades
- Clasificación tabular supervisada con entre 2 y 10 clases distintas.
- Predicción de probabilidades por clase mediante `predict_proba`, con columnas en el orden de `model.classes_`.
- Aprendizaje en contexto (in-context learning): los pesos permanecen fijos y las filas etiquetadas se incorporan como contexto en `fit`.
- Soporte de valores ausentes en las características de entrada.
- Gestión explícita de columnas categóricas mediante `categorical_features` (nombres de columna en DataFrame o índices en arrays).
- Modos de ensamblado (`n_estimators`, por defecto 8 vistas de la tabla) y de número de pasadas (`thinking`, por defecto `"max"` con 8 pasadas).
- Ejecución en CPU o CUDA mediante `device="auto"`.
- Uso de tablas NumPy o pandas DataFrame manteniendo el mismo orden de columnas entre ajuste y predicción.

## Casos de uso
- Predicción de retrasos en entregas: el ejemplo de la model card usa una tabla de pedidos pasados para estimar la probabilidad de que un nuevo pedido llegue tarde, aprovechando que el modelo acepta variables categóricas como región o transportista.
- Scoring de riesgo en tablas pequeñas: con 256 filas etiquetadas y 8 características (5 informativas, 3 clases), el ejemplo oficial obtiene una probabilidad del 99,6 % para la clase 1 en la primera consulta, lo que ilustra su uso en tareas con pocos datos etiquetados.
- Clasificación de clientes con datos incompletos: al soportar valores ausentes, resulta adecuado para tablas reales donde faltan campos en determinadas filas.
- Prototipado rápido en CPU: al pesar 15,23 MB y ejecutarse en CPU con Python 3.12, permite iterar sobre pipelines tabulares sin GPU.
- Integración en pipelines de scikit-learn: la API (`fit`, `predict`, `predict_proba`, `classes_`) encaja con flujos habituales de scikit-learn, lo que facilita sustituciones en validación cruzada o comparaciones con XGBoost o RandomForest.
- Evaluación de conjuntos tabulares con pocas clases: con 2 a 10 clases, cubre problemas binarios y multiclase de baja cardinalidad en dominios como logística, finanzas o CRM.
- Investigación sobre in-context learning tabular: el código de referencia y el informe técnico permiten reproducir experimentos con distintos números de pasadas (`thinking`) y de estimadores (`n_estimators`).

## Benchmarks y rendimiento
Los rankings publicados por el autor son estimaciones no oficiales, calculadas sobre una instantánea congelada del leaderboard de TabArena y con Elo ajustado por separado para cada benchmark. La métrica es 1 − ROC AUC en clasificación binaria y log loss en multiclase, con pesos iguales por dataset. La referencia de 1000 puntos corresponde a XGBoost en BeyondArena y a RandomForest en TabArena. Se usaron 8 miembros de ensamblado, 8 pasadas y semilla 0.

| Benchmark | Datasets | Splits oficiales | Posicion | Elo |
|---|---:|---:|---:|---:|
| BeyondArena core2k | 98 | 1.446 | 16 / 51 | 1208,4 |
| TabArena v0.1 | 38 | 594 | 27 / 116 | 1561,0 |

No se han publicado resultados de benchmarks individuales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 3,78 millones de parámetros y pesos de 15,23 MB, el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el autor solo documenta una ejecución verificada en CPU con Python 3.12.
- Cabe en GPU consumer: sí, por tamaño (15,23 MB de pesos); no se detallan modelos concretos como RTX 4090 o similares.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el uso previsto es mediante la implementación PyTorch de referencia (`src.NeuClassifier`) con `torch>=2.5`, `numpy`, `pandas`, `scikit-learn>=1.6` y `huggingface_hub`.
- Latencia y throughput estimados: no disponibles. La model card indica que el modo `thinking="instant"` ejecuta una pasada frente a las ocho del modo `"max"`, lo que reduce el coste de cómputo, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neu-Classification | 3,78 M | No disponible (filas etiquetadas como contexto) | Elo 1208,4 en BeyondArena core2k (16/51); Elo 1561,0 en TabArena v0.1 (27/116) | BSD-3-Clause | Hugging Face, pesos `.pt` |
| XGBoost | No disponible | No aplica | Referencia de 1000 puntos en BeyondArena | Licencia propia (Apache 2.0 en versiones recientes; no confirmado en la informacion) | Disponible ampliamente |
| RandomForest (scikit-learn) | No disponible | No aplica | Referencia de 1000 puntos en TabArena | BSD-3-Clause | Disponible ampliamente |
| Neu-Regression | No disponible en la informacion | No disponible | No disponible | No disponible en la informacion | Hugging Face |

Los dos checkpoints de Neu (clasificación y regresión) se comparan entre sí en el repositorio de GitHub del autor, pero los resultados combinados no se detallan en la información disponible.

## Limitaciones y advertencias
- Las posiciones en los leaderboards son estimaciones no oficiales y no permiten por sí solas establecer la calibración de las probabilidades; el autor recomienda verificarlas en filas reservadas de la aplicación, especialmente en grupos con pocos ejemplos etiquetados.
- El pipeline de evaluación usado en los benchmarks aplica un preprocesado y un ensamblado distintos de los estimadores nativos de Neu, por lo que los resultados no son directamente trasladables.
- El modelo solo admite entre 2 y 10 clases; no está pensado para regresión (para ello existe Neu-Regression) ni para cardinalidades superiores.
- Debe mantenerse el mismo orden de columnas entre el ajuste y la predicción; cualquier cambio de esquema invalida el contexto.
- La licencia BSD-3-Clause permite uso comercial, pero exige conservar el aviso de copyright y la cláusula de no respaldo.
- El repositorio tiene 0 descargas y 0 likes en la información disponible, y el tamaño del repo figura como 0.0 GB, lo que sugiere un despliegue muy reciente y sin validación comunitaria.
- No se detalla la composición del conjunto de entrenamiento, por lo que no puede evaluarse el posible sesgo de los datos.
- La model card está truncada en el apartado de limitaciones ("The fitted estimator retains tr..."), por lo que puede haber advertencias adicionales no visibles.
- No se especifican tipos de cuantización ni soporte de despliegue en motores de inferencia estándar.

## Enlaces
- Hugging Face: https://huggingface.co/Hazuk1/Neu-Classification
- Pesos (classificación): https://huggingface.co/Hazuk1/Neu-Classification/resolve/main/neu-classification-preview.pt
- Informe técnico (PDF): https://huggingface.co/Hazuk1/Neu-Classification/resolve/main/report/Neu-Technical-Report.pdf
- Checkpoint de regresión: https://huggingface.co/Hazuk1/Neu-Regression
- Código fuente: https://github.com/MiyagiHazuki/Neu
- Implementación de EvokeAttention: https://github.com/MiyagiHazuki/Neu/blob/ba2d89292aaaf10df032684737110ab996a532a6/src/model/attention.py#L259
- Resultados de benchmarks: https://github.com/MiyagiHazuki/Neu#benchmark-results
- Instantánea del leaderboard de TabArena: https://huggingface.co/spaces/TabArena/leaderboard/tree/7b402dbd9e32a23e3f1cf463e7aef5a350469bf1
- Chi-SquareLab: https://chi-squarelab.github.io/
