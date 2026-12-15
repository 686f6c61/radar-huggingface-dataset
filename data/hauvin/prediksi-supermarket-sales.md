# hauvin/Prediksi-Supermarket-Sales

## Resumen

Prediksi-Supermarket-Sales es un modelo de clasificación binaria desarrollado por el usuario hauvin que intenta predecir si una transacción de supermercado se corresponde con un cliente satisfecho (rating igual o superior a 7 en una escala de 4 a 10). El modelo se construye como un pipeline de scikit-learn que combina preprocesamiento y un clasificador Random Forest, entrenado sobre el conjunto de datos público Supermarket Sales de Kaggle (1.000 transacciones de tres sucursales en Myanmar, enero a marzo de 2019).

El proyecto tiene un interés limitado desde el punto de vista de IA generativa: no es un modelo de lenguaje, sino un clasificador tabular empaquetado con joblib. Su relevancia radica en que constituye un caso de estudio honesto sobre rendimiento: el propio autor documenta que el modelo no supera el azar (accuracy 0,475 y ROC-AUC 0,49 en el conjunto de prueba), por lo que su valor es metodológico y educativo, no operativo.

El repositorio ocupa 0,0 GB y no declara licencia, idiomas ni pipeline de Hugging Face. El modelo se distribuye como artefacto `model.pkl` acompañado de scripts de entrenamiento y predicción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest de scikit-learn dentro de un pipeline con preprocesamiento |
| Parametros totales | no disponible (no se especifica numero de arboles ni profundidad) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion tabular, no secuencial) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | joblib (`model.pkl`) |

## Arquitectura y entrenamiento

El modelo es un clasificador tabular Random Forest de scikit-learn integrado en un pipeline que incluye las transformaciones de preprocesamiento. No emplea arquitecturas de tipo transformer, MoE ni SSM, ni técnicas de ajuste por refuerzo. La tarea es clasificación binaria sobre el objetivo `Satisfied`, definido como 1 cuando el rating es mayor o igual a 7 y 0 en caso contrario; la proporción de clase positiva es del 50,1%, prácticamente equilibrada.

El conjunto de datos de origen es `supermarket_sales.csv` de Kaggle, con 1.000 transacciones y 17 columnas originales de tres sucursales en Myanmar (Yangon, Mandalay y Naypyitaw) entre enero y marzo de 2019. Se emplean 10 características: cinco numéricas (`Unit price`, `Quantity`, `Hour`, `Month`, `Weekday`) y cinco categóricas (`Branch`, `Customer type`, `Gender`, `Product line`, `Payment`). Las columnas `Tax 5%`, `Total`, `cogs` y `gross margin percentage` se descartan por problemas de formato numérico y redundancia, y `Invoice ID` y `City` por ser identificadores o duplicados de `Branch`. La partición es de 800 filas de entrenamiento y 200 de prueba, estratificada con `random_state=42`. El CSV emplea punto y coma como separador (`sep=";"`).

## Capacidades

- Clasificación binaria tabular: predice si una transacción corresponde a un cliente satisfecho (rating mayor o igual a 7).
- Salida de probabilidad mediante `predict_proba`, aunque el autor advierte que es prácticamente no informativa.
- Entrada de 10 características mixtas (numéricas y categóricas) con preprocesamiento integrado en el pipeline.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling, function calling ni flujos de agentes.
- No tiene capacidades multilingües ni modo de razonamiento extendido.

## Casos de uso

- Estudio metodológico de evaluación de modelos: sirve como ejemplo documentado de un clasificador que no supera la línea base, útil para enseñar a detectar modelos sin señal predictiva.
- Docencia en ciencia de datos: el pipeline completo (carga, preprocesamiento, partición estratificada, validación cruzada de 5 pliegues y comparación con regresión logística y línea base) es un caso práctico reproducible.
- Exploración de factores de satisfacción en retail: el autor lo plantea como material de exploración para analistas o gerentes de retail, nunca para decisión automática.
- Prueba de infraestructura de despliegue de artefactos joblib: permite validar flujos de carga de `model.pkl` con la versión correcta de scikit-learn.
- Referencia de comparación de algoritmos: la tabla de métricas con línea base, regresión logística y Random Forest sirve para ilustrar la selección por ROC-AUC de validación cruzada.
- Análisis de correlación frente a causalidad: el caso ilustra que las relaciones entre atributos de transacción y rating son correlaciones y no causas, con implicaciones para el diseño de experimentos.

## Benchmarks y rendimiento

Resultados sobre el conjunto de prueba de 200 filas, tal como los publica el autor:

| Modelo | Accuracy | Precision | Recall | F1 | ROC-AUC (prueba) | CV ROC-AUC |
|---|---|---|---|---|---|---|
| Baseline (siempre clase mayoritaria) | 0,500 | 0,500 | 1,000 | 0,667 | 0,500 | 0,500 |
| Logistic Regression | 0,475 | 0,474 | 0,460 | 0,467 | 0,475 | 0,494 |
| Random Forest (modelo final) | 0,475 | 0,476 | 0,500 | 0,488 | 0,490 | 0,515 |

En la matriz de confusión del modelo final, 45 de 100 clientes insatisfechos y 50 de 100 clientes satisfechos se predicen correctamente. El Random Forest se elige como modelo final por tener el ROC-AUC de validación cruzada de 5 pliegues más alto en entrenamiento (0,515), aunque en prueba queda ligeramente por debajo de 0,5.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es un artefacto joblib de clasificación tabular que se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo convencional, incluido un portátil sin acelerador gráfico.
- Opciones de despliegue: carga directa con `joblib.load` en Python, integración en scripts propios (`train.py`, `predict_example.py`) y servicio dentro de cualquier aplicación que use scikit-learn.
- Latencia y throughput estimados: no disponibles; para un Random Forest sobre 10 características y predicción por fila, la inferencia es de milisegundos o menos en CPU.
- Requisito crítico de compatibilidad: debe usarse la misma versión de scikit-learn que figura en `requirements.txt` para poder cargar `model.pkl`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (prueba) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Prediksi-Supermarket-Sales (Random Forest) | Clasificador tabular | no disponible | no aplica | Accuracy 0,475; ROC-AUC 0,490 | no disponible | Hugging Face (joblib) |
| Logistic Regression (mismo proyecto) | Clasificador tabular | no disponible | no aplica | Accuracy 0,475; ROC-AUC 0,475 | no disponible | Incluido en el proyecto |
| Baseline (clase mayoritaria) | Regla trivial | 0 | no aplica | Accuracy 0,500; ROC-AUC 0,500 | no disponible | Incluido en el proyecto |

No se dispone de comparación con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo no debe usarse para ninguna decisión: su rendimiento es equivalente al azar (accuracy 47,5% y ROC-AUC 0,49 en prueba) y sus probabilidades son prácticamente no informativas.
- Recall imperfecto: solo captura alrededor del 50% de los clientes satisfechos, y 55 de 100 clientes insatisfechos se clasifican erróneamente como satisfechos.
- Validez restringida a la población y periodo de entrenamiento: tres sucursales de supermercado en Myanmar entre enero y marzo de 2019; sin garantía para otras tiendas, países o estaciones.
- Tamaño de datos pequeño (1.000 filas, 200 de prueba): la evaluación es muy incierta y diferencias de pocos puntos porcentuales pueden ser casualidad.
- Las relaciones entre características y rating son correlaciones, no relaciones causales.
- El rating es subjetivo y apenas correlaciona con los atributos de transacción disponibles; el patrón de los datos se parece a datos sintéticos y no refleja comportamiento real de clientes.
- Faltan factores que probablemente influyen en la satisfacción, como calidad del servicio, tiempo de espera en cola e historial del cliente.
- Licencia no declarada: no hay autorización explícita para uso comercial; debe consultarse al autor antes de cualquier uso en producción.
- No es apto para decisiones de alto riesgo ni para decisiones que afecten a individuos sin revisión humana.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de interpretar como señal predictiva una salida que es esencialmente ruido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hauvin/Prediksi-Supermarket-Sales
- Dataset de origen en Kaggle: https://www.kaggle.com/datasets/aungpyaeap/supermarket-sales
