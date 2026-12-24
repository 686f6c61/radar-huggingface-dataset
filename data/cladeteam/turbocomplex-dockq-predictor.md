# CladeTeam/TurboComplex-DockQ-Predictor

## Resumen

TurboComplex-DockQ-Predictor es un paquete de 152 regresores de scikit-learn entrenados para estimar el DockQ score de un complejo proteico predicho a partir de características tabulares derivadas de las puntuaciones de confianza del predictor de estructura. Lo desarrolla el equipo CladeTeam (colección TurboComplex) y no es un modelo de lenguaje ni una red neuronal profunda end-to-end: es un conjunto de estimadores clásicos serializados en joblib que reciben una fila con 12 a 17 características y devuelven un valor continuo de `dockq_score`.

El paquete cubre dos tipos de interacción (proteína–proteína, con 77 regresores, y proteína–ADN, con 75) y siete backbones de predicción de estructura: AlphaFold 3, Boltz-1, Boltz-2, Chai-1, OpenFold3, Protenix 0.5 y Protenix 1.0. Para cada combinación de tipo de interacción, backbone y algoritmo hay estimadores de 11 familias distintas, entre ellas modelos lineales (`LinearRegression`, `Ridge`, `Lasso`, `ElasticNet`), ensembles de árboles (`RandomForestRegressor`, `ExtraTreesRegressor`, `GradientBoostingRegressor`, `HistGradientBoostingRegressor`) y otros (`KNeighborsRegressor`, `SVR`, `MLPRegressor`).

Su relevancia práctica es acotar el coste computacional de evaluar predicciones de complejos: en lugar de acudir a métricas estructurales sobre estructuras de referencia, el usuario puede obtener una aproximación rápida al DockQ con un coste de inferencia mínimo (microsegundos por fila) si dispone ya de las características de confianza del predictor. Conviene subrayar que el paquete no acepta secuencias crudas ni estructuras PDB: solo tablas de features con esquemas concretos que deben respetarse.

## Especificaciones tecnicas

| ParameTro | Valor |
|---|---|
| Arquitectura | Conjunto de estimadores clásicos de scikit-learn (regresión lineal, ensembles de árboles, KNN, SVR, MLP) serializados en joblib |
| Parametros totales | no disponible (152 estimadores distintos; no se publica recuento de parámetros agregado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (los estimadores se almacenan en joblib, no en safetensors/GGUF) |
| Idiomas soportados | no aplica (entrada numérica tabular, sin texto) |
| Licencia | no disponible (la model card indica que no hay licencia independiente y pide contactar con CladeTeam) |
| Formato de pesos | joblib (`.joblib`) con sidecar JSON `.joblib.meta.json` |

## Arquitectura y entrenamiento

No hay una única arquitectura: el repositorio empaqueta 152 estimadores independientes, cada uno correspondiente a una combinación de tipo de interacción (`protein-protein` o `protein-dna`), backbone predictor (`af3`, `boltz1`, `boltz2`, `chai1`, `openfold3`, `protenix05`, `protenix10`) y regresor scikit-learn. Las familias incluidas son: modelos lineales (`LinearRegression`, `Ridge`, `Lasso`, `ElasticNet`), ensembles de árboles (`RandomForestRegressor`, `ExtraTreesRegressor`, `GradientBoostingRegressor`, `HistGradientBoostingRegressor`) y otros estimadores (`KNeighborsRegressor`, `SVR`, `MLPRegressor`).

El número de características requeridas varía entre 12 y 17 según combinación; por ejemplo, el modelo `protein-protein/Ridge/af3` exige 14 features y su homólogo `protein-dna` exige 15. Cada `.joblib` se acompaña de un `.meta.json` que documenta nombres de columnas, orden de features, target (`dockq_score`) y versión de scikit-learn, que es 1.6.1. El pipeline de entrenamiento ajusta el estimador guardado sobre los casos completos disponibles tras validación cruzada; según la propia model card, las predicciones sobre esas filas de ajuste son in-sample, por lo que la generalización debe comprobarse con datos independientes. No se especifican en la información proporcionada el número de filas de entrenamiento, la composición del dataset, ni si se aplicó optimización de hiperparámetros o regularización adicional.

Hay una excepción de cobertura declarada: los bundles `ExtraTreesRegressor` de proteína–ADN para Boltz-1 y OpenFold3 usaban esquemas anteriores de 8 y 6 features y se omiten de esta versión; los otros diez regresores de esos backbones usan 16 y 12 features respectivamente.

## Capacidades

- Predicción continua de `dockq_score` a partir de una tabla numérica con una fila por complejo proteico predicho.
- Soporte de dos tipos de interacción: proteína–proteína (77 regresores) y proteína–ADN (75 regresores).
- Compatibilidad con siete backbones de predicción de estructura: AlphaFold 3, Boltz-1, Boltz-2, Chai-1, OpenFold3, Protenix 0.5 y Protenix 1.0.
- 11 algoritmos de regresión distintos por celda, lo que permite comparar sesgos inductivos (lineal, árboles, KNN, SVR, MLP) sobre la misma tarea.
- Integración directa con pandas y joblib; las columnas extra se ignoran y las columnas faltantes o valores no finitos lanzan error.
- Metadatos JSON por estimador para validar el esquema de features y la versión de scikit-learn antes de cargar el modelo.
- No aporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, capacidades multilingües, modo thinking ni procesamiento de audio.

## Casos de uso

- Triaje rápido de complejos predichos en pipelines de docking: dado un CSV con las características de confianza de AF3, Boltz o Chai-1 para cientos de candidatos, el regresor devuelve un DockQ estimado por fila en milisegundos y permite priorizar qué complejos merecen evaluación estructural completa.
- Filtrado previo en cribados masivos de pares proteína–proteína: seleccionar los top-k candidatos por `predicted_dockq` antes de lanzar cálculos más costosos sobre estructuras de referencia.
- Monitorización de predicciones en producción de un servicio de predicción de estructura: ejecutar el regresor sobre las features de confianza que el predictor ya emite para detectar degradaciones de calidad sin necesidad de estructuras de referencia.
- Análisis comparativo entre backbones (AF3, Boltz-1/2, Chai-1, OpenFold3, Protenix): usar el regresor del mismo algoritmo y comparar predicciones sobre las mismas muestras para estudiar sistemáticamente cómo cambia la relación entre features y calidad estructural por backbone.
- Selección de esquema de features en estudios de ablación: los sidecars JSON exponen los nombres y el orden exacto de cada conjunto (12 a 17 features), lo que facilita reproducir el experimento y medir la contribución de cada feature.
- Prototipado docente o de investigación en biología estructural computacional: el modelo sirve como ejemplo mínimo de regresión tabular entrenada sobre métricas de calidad de predicciones, sin requerir GPU ni frameworks de deep learning.
- Integración en notebooks de análisis de resultados de FoldBench u otros benchmarks: el modelo actúa como capa de post-procesado sobre tablas de resultados de predicción para añadir una columna de DockQ estimado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la comprobación realizada tras eliminar rutas específicas de máquina se limitó a verificar consistencia de serialización sobre cuatro filas sintéticas y que esa comprobación no establece precisión de predicción. No hay valores de correlación, RMSE ni MAE frente a DockQ real.

## Requisitos de hardware

- Inferencia exclusivamente en CPU: los estimadores de scikit-learn no requieren GPU.
- VRAM: 0 GB; el repositorio ocupa 0,1 GB en disco y los modelos individuales son ficheros `.joblib` pequeños.
- GPU recomendadas: no aplica; no hay kernels CUDA ni aceleración GPU.
- Cabe en cualquier máquina con Python 3.x y RAM suficiente para cargar pandas y el estimador seleccionado (el cuello de botella es el tamaño del CSV de entrada, no el modelo).
- Despliegue: Python con `scikit-learn==1.6.1`, `joblib`, `pandas`, `numpy` y `huggingface_hub`. No se mencionan soporte vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no se publican mediciones. Para la mayoría de estimadores el coste por fila es del orden de microsegundos a milisegundos; en `KNeighborsRegressor` y `SVR` el coste crece con el número de vectores de entrenamiento o de soporte retenidos, cuyo tamaño no se detalla.

## Comparativa con modelos similares

| Modelo | Tipo | Interacciones | Backbones | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TurboComplex-DockQ-Predictor | Paquete de regresores scikit-learn sobre features tabulares | Proteína–proteína y proteína–ADN | 7 (AF3, Boltz-1/2, Chai-1, OpenFold3, Protenix 0.5/1.0) | no aplica | no disponible | Hugging Face (CladeTeam/TurboComplex-DockQ-Predictor) |
| DockQ (herramienta de referencia) | Métrica basada en comparación estructural contra referencia | Complejos proteicos | Independiente del predictor | no aplica | Open source (script clásico) | Pública (repositorios científicos) |
| Estimadores DockQ por predictor (no disponibles) | no disponible | no disponible | no disponible | no aplica | no disponible | no disponible |

No se ofrecen en la información proporcionada modelos comparables del mismo tipo (regresores tabulares de DockQ para otras suites). Como referencia conceptual, la métrica DockQ original opera sobre estructuras emparejadas con su referencia, mientras que este paquete opera sobre features numéricas del predictor y no requiere estructura de referencia. No se dispone de valores de rendimiento para comparar.

## Limitaciones y advertencias

- La salida es una estimación continua de DockQ, no una probabilidad de unión ni una medición real frente a estructura de referencia; no debe usarse como equivalente de DockQ.
- No se aceptan secuencias crudas ni archivos PDB: solo tablas de features con el esquema del sidecar; columnas faltantes y valores no finitos provocan error.
- Las predicciones pueden caer fuera del rango habitual de DockQ (0 a 1); la model card muestra un ejemplo que escribe la predicción en bruto.
- Las predicciones sobre las filas de ajuste son in-sample; la generalización debe evaluarse con datos independientes, ya que la model card no reporta métricas de validación.
- Posible deriva entre versiones del predictor, ajustes de muestreo y distribuciones objetivo: las predicciones pueden desplazarse si cambian esas condiciones.
- Algunos estimadores incluyen preprocesado dentro del pipeline; hay que pasar las features numéricas originales en el orden del sidecar y no estandarizarlas una segunda vez.
- `KNeighborsRegressor` y `SVR` retienen vectores de entrenamiento o de soporte; el riesgo de exposición de datos y el coste de almacenamiento dependen de ese tamaño, que no se detalla.
- Los ficheros `.joblib` pueden ejecutar código al deserializarse; cargar solo ficheros considerados confiables y en un entorno aislado con scikit-learn 1.6.1.
- Los datos de ajuste, pesos de los backbones y estructuras de referencia no están incluidos en el repositorio; el campo de origen guarda solo una ruta relativa de procedencia.
- No hay licencia independiente declarada para los estimadores; es necesario contactar con CladeTeam para condiciones de reutilización, incluido uso comercial.
- No se documentan sesgos de composición del dataset de entrenamiento ni cobertura por tipo de complejo más allá de las dos interacciones indicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CladeTeam/TurboComplex-DockQ-Predictor
- Colección TurboComplex: https://huggingface.co/collections/CladeTeam/turbocomplex
- Código del proyecto: https://github.com/CladeTeam/TurboComplex
- Directorio proteína–proteína: https://huggingface.co/CladeTeam/TurboComplex-DockQ-Predictor/tree/main/protein-protein
- Directorio proteína–ADN: https://huggingface.co/CladeTeam/TurboComplex-DockQ-Predictor/tree/main/protein-dna
- Metadata de ejemplo (protein-protein/Ridge/af3): https://huggingface.co/CladeTeam/TurboComplex-DockQ-Predictor/blob/main/protein-protein/Ridge/af3.joblib.meta.json
