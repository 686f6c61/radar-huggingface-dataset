# As3308/TabPFN-v2-clf

## Resumen

TabPFN v2 es un modelo fundacional basado en transformer diseñado especificamente para datos tabulares, desarrollado por Prior Labs (con participacion de investigadores de la Universidad de Friburgo, incluyendo a Frank Hutter). A diferencia de los modelos de machine learning tabular clasicos, TabPFN no requiere entrenamiento especifico por tarea: utiliza aprendizaje basado en priors (prior-data based learning) para realizar predicciones directamente sobre conjuntos de datos tabulares pequenos, funcionando como un clasificador o regresor "listo para usar" tras un unico pase de inferencia.

El modelo se publico en la revista Nature en enero de 2025 y representa un cambio de paradigma en el aprendizaje automatico tabular, donde historicamente dominaban metodos como XGBoost, LightGBM o CatBoost. TabPFN v2 aborda el problema de la baja disponibilidad de datos en dominios tabulares, ofreciendo rendimiento competitivo en datasets de hasta aproximadamente 10.000 filas sin necesidad de ajuste de hiperparametros ni entrenamiento adicional.

Este repositorio concreto (As3308/TabPFN-v2-clf) es una copia o espejo de los checkpoints de clasificacion de TabPFN v2 publicados por Prior Labs, con cero descargas y cero likes en el momento de la consulta, lo que sugiere que se trata de una réplica no oficial o un fork del repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo fundacional para datos tabulares) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre filas/columnas de datasets tabulares, no sobre tokens de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo tabular, no linguistico) |
| Licencia | Prior Labs License 1.1 (Apache 2.0 con requisito adicional de atribucion) |
| Formato de pesos | checkpoints `.ckpt` (PyTorch) |

## Arquitectura y entrenamiento

TabPFN v2 es un transformer de tipo foundation model entrenado mediante un esquema de prior-data based learning. Durante el preentrenamiento, el modelo se expone a millones de datasets tabulares sinteticos generados a partir de priors estructurales (grafos causales, funciones de distribucion, relaciones entre variables), de modo que aprende a realizar inferencia bayesiana aproximada sobre cualquier dataset tabular nuevo en un unico forward pass. Esto elimina la necesidad de entrenamiento supervisado especifico por tarea.

La innovacion principal es el enfoque de "in-context learning" aplicado a tablas: el dataset de entrenamiento (X_train, y_train) y el de test (X_test) se pasan conjuntamente al transformer, que predice las etiquetas de test condicionadas por el conjunto de entrenamiento. El modelo fue publicado en Nature (enero de 2025) con el titulo "Accurate predictions on small data with a tabular foundation model". No se dispone en la informacion proporcionada del numero exacto de tokens/ejemplos de entrenamiento, la composicion detallada del dataset sintetico ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Clasificacion tabular supervisada sobre datasets pequenos (tipicamente hasta ~10.000 filas y ~500 caracteristicas).
- Inferencia en un unico pase sin entrenamiento especifico por tarea (zero-shot tabular classification).
- Manejo de variables numericas y categoricas.
- Aprendizaje en contexto (in-context learning) sobre el conjunto de entrenamiento pasado al modelo.
- No soporta generacion de texto, codigo, vision, audio ni tool calling: es un modelo estrictamente tabular.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- Capacidades multilingues: no aplica.

## Casos de uso

- Clasificacion de riesgo crediticio en carteras pequenas: el modelo puede puntuar solicitudes de credito con datasets de pocos miles de registros sin entrenar un modelo nuevo, usando el conjunto historico como contexto en cada inferencia.
- Prediccion de abandono (churn) en pymes: para empresas con bases de clientes limitadas, TabPFN ofrece una alternativa sin ajuste de hiperparametros frente a XGBoost o regresion logistica.
- Deteccion de fraude en transacciones con datos etiquetados escasos: al no requerir entrenamiento, permite incorporar rapidamente nuevas etiquetas al conjunto de contexto.
- Clasificacion medica en estudios con cohortes pequenas: datasets clinicos de cientos o miles de pacientes donde el sobreajuste de modelos clasicos es un riesgo, TabPFN actua como baseline fuerte.
- Prototipado rapido en ciencia de datos: evaluar la viabilidad de un problema tabular en minutos, sin pipelines de feature engineering ni validacion cruzada extensa.
- Clasificacion de calidad industrial o sensores: datasets de mantenimiento predictivo con pocas muestras por clase, donde el modelo aprovecha el contexto de entrenamiento para inferir en un solo paso.
- Benchmark interno de modelos tabulares: usar TabPFN como referencia para comparar el rendimiento de modelos entrenados especificamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia el articulo de Nature (Hollmann et al., 2025) donde se reportan comparativas frente a XGBoost, CatBoost y otros metodos tabulares, pero los numeros concretos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- RAM: 16 GB o superior segun la documentacion oficial del modelo.
- CPU: soportada como opcion principal; GPU opcional.
- GPU recomendadas: no disponible en la informacion proporcionada; al ser un transformer de tamano moderado, cabria esperar ejecucion en GPUs consumer (RTX 3090/4090) y profesionales (A100, H100), pero no se especifica.
- Cabe en GPU consumer: previsiblemente si, aunque no se detalla en la documentacion disponible.
- Opciones de despliegue: libreria `tabpfn` (pip install tabpfn), con dependencias PyTorch >= 2.1, scikit-learn >= 1.0 y Python >= 3.9. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo tabular).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrenamiento por tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| TabPFN v2 | Transformer fundacional tabular | No (in-context) | Prior Labs License 1.1 | Hugging Face + GitHub |
| XGBoost | Gradient boosting | Si | Apache 2.0 | Amplia |
| LightGBM | Gradient boosting | Si | MIT | Amplia |
| CatBoost | Gradient boosting | Si | Apache 2.0 | Amplia |

La ventaja diferencial de TabPFN v2 frente a los metodos de boosting es la ausencia de entrenamiento especifico por tarea y el rendimiento en datasets pequenos; la desventaja es que no escala bien a datasets muy grandes (millones de filas), donde XGBoost o LightGBM siguen siendo preferibles.

## Limitaciones y advertencias

- El modelo esta disenado para datasets pequenos; su rendimiento se degrada en conjuntos muy grandes (mas alla de decenas de miles de filas), donde metodos como XGBoost o CatBoost suelen superarlo.
- La licencia Prior Labs 1.1 (Apache 2.0 con requisito adicional de atribucion) impone obligaciones de atribucion que deben revisarse antes de uso comercial.
- Este repositorio concreto (As3308/TabPFN-v2-clf) parece ser una réplica no oficial con cero descargas; se recomienda usar el repositorio oficial de Prior Labs para produccion.
- La model card advierte que los checkpoints con sufijo `finetuned-*` son alias identicos de los checkpoints base, no modelos realmente ajustados.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero el modelo puede producir predicciones sobreconfiadas en distribuciones fuera del prior de entrenamiento.
- Sesgos: dependen del dataset de contexto proporcionado por el usuario; el modelo no corrige sesgos presentes en los datos de entrenamiento pasados en inferencia.
- No soporta datos no tabulares (texto, imagen, audio) ni tareas generativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/As3308/TabPFN-v2-clf
- Repositorio oficial de Prior Labs: https://huggingface.co/Prior-Labs/TabPFN-v2-clf
- Licencia: https://huggingface.co/Prior-Labs/TabPFN-v2-clf/blob/main/LICENSE.txt
- GitHub: https://github.com/priorlabs/tabpfn
- Documentacion: https://priorlabs.ai/docs
- Paper (Nature): https://www.nature.com/articles/s41586-024-08328-6
- DOI: https://doi.org/10.1038/s41586-024-08328-6
- Tutorial Colab: https://tinyurl.com/tabpfn-colab-local
