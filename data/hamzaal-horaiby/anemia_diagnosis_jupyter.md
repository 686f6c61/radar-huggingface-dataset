# HamzaAl-horaiby/Anemia_Diagnosis_Jupyter

## Resumen

Anemia_Diagnosis_Jupyter es un clasificador tabular de diagnóstico de anemia publicado por HamzaAl-horaiby en Hugging Face. No es un modelo neuronal: se trata de un `Random ForestClassifier` de scikit-learn con 100 árboles de decisión y `random_state=42`, entrenado sobre un conjunto de datos de recuentos hematológicos con 1.421 registros. El modelo predice la probabilidad de anemia (clase 1) a partir de cinco variables numéricas: sexo, hemoglobina, MCH, MCHC y MCV.

El repositorio tiene 0 descargas y 1 like, fue creado el 22 de diciembre de 2026 y actualizado el 25 de diciembre de 2026. Todo el artefacto está orientado a demostraciones y material educativo: la model card se presenta en árabe, el autor declara que el uso es exclusivamente didáctico y de investigación, y no se publican métricas numéricas de precisión, sensibilidad ni F1 pese a que las etiquetas de la ficha las mencionan.

Su relevancia es limitada fuera del ámbito didáctico: sirve como ejemplo reproducible de un flujo completo de clasificación médica tabular con scikit-learn (carga de CSV, imputación de nulos por mediana, split 80/20, serialización con pickle), pero no como componente de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Classifier (scikit-learn), 100 árboles de decisión, `random_state=42` |
| Parametros totales | No disponible (modelo arbóreo, no tiene parámetros en el sentido de una red neuronal) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (entrada tabular de 5 características numéricas) |
| Tipos de cuantizacion | No disponible (no aplica a un modelo pickled de scikit-learn) |
| Idiomas soportados | `ar`, `en` (según la model card; el modelo en sí no procesa texto) |
| Licencia | Apache 2.0 en las etiquetas de Hugging Face; MIT en el frontmatter de la model card (discrepancia entre ambos campos) |
| Formato de pesos | Pickle de scikit-learn (`anemia_model.pkl`) |

## Arquitectura y entrenamiento

El modelo es un ensamblado de bosque aleatorio con 100 árboles, entrenado con la librería scikit-learn. La entrada son cinco características numéricas: `Gender` (0 = varón, 1 = mujer), `Hemoglobin` en g/dL, `MCH` en pg, `MCHC` en g/dL y `MCV` en fL. La salida es binaria: 0 (sin anemia) o 1 (anemia).

El conjunto de datos empleado es `anemia.csv`, con 1.421 registros de los cuales 620 corresponden a casos positivos (43,6 %, una distribución razonablemente equilibrada). El conjunto se dividió mediante `train_test_split` con `test_size=0.2` y `random_state=42`, resultando 1.136 muestras de entrenamiento y 285 de test. Los valores ausentes se imputaron con la mediana. No se documenta número de divisiones, profundidad máxima, búsqueda de hiperparámetros ni ninguna técnica de regularización. No hay datos sobre calibración de probabilidades ni validación cruzada.

## Capacidades

- Clasificación binaria tabular de anemia a partir de cinco variables hematológicas.
- Estimación de probabilidad de clase (`predict_proba`) mediante el bosque aleatorio, aunque no se reporta calibración.
- Tratamiento de entradas numéricas con valores faltantes ya imputados por mediana.
- No procesa texto libre ni imágenes: no hay tokenizador, no hay pipeline multimodal ni visión.
- No hay soporte de tool calling, function calling, agentes ni razonamiento multietapa.
- No hay modo de razonamiento ni etiquetas think.
- La salida está restringida a un vector de etiquetas (0/1) o probabilidades por clase.

## Casos de uso

- Ejemplo docente de pipeline de machine learning clásico: el repositorio permite reproducir de principio a fin un flujo de clasificación binaria (carga, imputación, split, ajuste y serialización en pickle) en un Jupyter Notebook.
- Prototipado de cribado exploratorio sobre datos de analíticas: dado un CSV con hemoglobina, MCV, MCH y MCHC, el modelo añade una columna binaria rápida para visualizar qué registros podrían indicar anemia.
- Validación de pipelines de ingeniería de datos sanitarios: sirve como referencia mínima para comprobar que la ingesta, el escalado previo y el parseo de variables hematológicas se están haciendo correctamente en un pipeline más grande.
- Comparación de algoritmos en asignaturas de ciencia de datos: al ser un Random Forest de 100 árboles, se puede contrastar fácilmente contra regresión logística, SVM o XGBoost sobre el mismo `anemia.csv`.
- Pruebas de integración con servidores de inferencia tabular: el archivo `.pkl` se puede cargar en FastAPI, Streamlit o BentoML para validar que un endpoint de riesgo clínico funciona antes de sustituirlo por un modelo mayor.
- Demostración de sesgos de datos médicos: el número reducido de registros (620 positivos) y la dependencia del sexo como variable permiten enseñar cómo el algoritmo captura disparidades entre varones y mujeres en valores de referencia de hemoglobina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor define en las etiquetas métricas de `accuracy`, `precision`, `recall` y `f1`, pero no desglosa ninguna cifra en la model card ni publica matriz de confusión sobre las 285 muestras de test. Sin esos números no es posible valorar el comportamiento real del clasificador ni compararlo con alternativas.

## Requisitos de hardware

- VRAM estimada: 0 GB. Es un modelo de scikit-learn: la inferencia ocurre en CPU y no requiere aceleración por GPU.
- GPU recomendadas: no aplica. El modelo no usa CUDA ni libraries de inferencia tensorial.
- Cabe en cualquier portátil o microentorno con Python: el coste computacional es el de recorrer 100 árboles de profundidad reducida, con cinco variables por muestra.
- Despliegue posible con Python estándar, `pickle`, `scikit-learn` y cualquier servidor HTTP (FastAPI, Flask, Streamlit). No hay soporte para vLLM, llama.cpp, Ollama ni TGI, porque esos motores asumen artefactos GGUF o formatos de transformers.
- Latencia estimada: del orden de milisegundos por predicción en CPU. No se publica un informe de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Anemia_Diagnosis_Jupyter | Random Forest (scikit-learn) | 100 árboles | No aplica (tabular de 5 features) | No disponible | Apache 2.0 en etiquetas y MIT en frontmatter | Hugging Face, 0 descargas |
| Random ForestClassifier base `anemia.csv` | Modelo sin notebook | No disponible | No aplica | No disponible | No disponible | Interno del notebook original |
| Clasificadores clínicos tabulares con XGBoost o LightGBM | GBDT | No disponible | No aplica | No disponible | No disponible | No disponible como artefacto concreto |

Los modelos comparables solo son publicaciones académicas o notebooks reutilizados, de los que no hay cifras públicas consistentes. No se identifican en la búsqueda alternativas verificables de la misma tarea con resultados publicados, por lo tanto la comparación de rendimiento queda como no disponible.

## Limitaciones y advertencias

- La model card incluye un aviso explícito de que el modelo es solo para fines educativos y de investigación, y que no sustituye el diagnóstico médico ni la consulta con especialistas.
- No se han publicado métricas de evaluación numéricas (`accuracy`, `precision`, `recall`, `f1`), por lo que no se puede afirmar su fiabilidad sobre nuevos datos.
- El conjunto de evaluación tiene solo 285 muestras, de las cuales aproximadamente 124 serían positivas según la proporción del original (43,6 %); una sola clasificación errónea altera el F1 en más de un punto porcentual.
- El autor declara licencia Apache 2.0 en las etiquetas de Hugging Face, pero la cabecera YAML de la model card dice MIT. Hay que resolver esa discrepancia antes de cualquier uso de código redistribuido.
- La imputación por mediana se aplica sobre datos de entrenamiento y no se documenta si ese imputador se serializa junto al modelo; puede dar lugar a fugas y a resultados no reproducibles si se reutiliza fuera del notebook.
- El modelo usa `Gender` como predictor, lo que introduce correlación espuria con las umbrales de referencia de hemoglobina por sexo y puede amplificar disparidades si se aplica en poblaciones distintas del dataset original.
- No hay control de deriva ni calibración de probabilidades. Las probabilidades de `predict_proba` no son fiables como puntuaciones clínicas de riesgo.
- No hay verificación externa ni validación sobre cohortes independientes; todo el informe se basa en el mismo `anemia.csv`.
- El formato `pickle` supone un riesgo de seguridad conocido: solo debe cargarse desde fuentes de confianza.

## Enlaces

- Hugging Face: https://huggingface.co/HamzaAl-horaiby/Anemia_Diagnosis_Jupyter
- Documentación de scikit-learn: https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html
