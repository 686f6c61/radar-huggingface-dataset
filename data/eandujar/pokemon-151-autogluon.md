# eandujar/pokemon-151-autogluon

## Resumen

`eandujar/pokemon-151-autogluon` es un clasificador tabular binario entrenado con AutoGluon sobre un conjunto de datos derivado de Pokémon 151, publicado por el usuario eandujar en Hugging Face. No se trata de un modelo de lenguaje: es un artefacto de AutoGluon (un `TabularPredictor`) cuyo modelo final seleccionado es LightGBM, orientado a predecir la etiqueta `label` con clase positiva `1`. El problema que resuelve es, por tanto, una tarea de clasificación binaria sobre características tabulares, no generación de texto ni razonamiento.

El repositorio tiene un tamaño de 0,0 GB, cero descargas y cero likes en el momento de la consulta, y su propósito declarado es educativo (etiquetas `education`, `pokemon`). Se seleccionó el mejor modelo según balanced accuracy sobre el split de validación proporcionado, y solo se conservan el modelo ganador y los ficheros necesarios para su inferencia.

Por su naturaleza, esta ficha no puede cubrir aspectos propios de un LLM (contexto, tokenizador, cuantización, tool calling). Los campos que no aplican o no están documentados se indican como "no disponible". Es relevante ahora únicamente como ejemplo de pipeline AutoGluon reproducible para prácticas de clasificación tabular, no como modelo desplegable en producción de IA generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de modelos tabulares gestionado por AutoGluon; modelo final seleccionado: LightGBM (gradient boosting sobre árboles de decisión) |
| Parametros totales | no disponible (depende del número de árboles y hojas del modelo LightGBM; no documentado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible; no aplica en el sentido de LLM (los modelos de árboles no se cuantizan a GGUF/INT4 de forma estándar) |
| Idiomas soportados | no disponible; no aplica (no procesa texto libre, solo features tabulares) |
| Licencia | no disponible (la model card no especifica licencia) |
| Formato de pesos | artefactos de AutoGluon (`TabularPredictor`) descargables vía `snapshot_download`; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un `TabularPredictor` de AutoGluon para clasificación binaria. AutoGluon entrena y evalúa múltiples familias de modelos tabulares (entre ellas LightGBM, CatBoost, XGBoost, redes neuronales tabulares y modelos lineales) y selecciona el mejor según la métrica configurada. En este caso, la métrica de selección es balanced accuracy sobre el split de validación, y el modelo ganador resultó ser LightGBM. El target es `label` y la clase positiva es `1`.

No se documentan en la model card el número de filas, el número ni los nombres de las features, la composición del dataset, ni si hubo balanceo de clases, validación cruzada o ajuste de hiperparámetros más allá del que AutoGluon realiza por defecto. El dataset de origen es `pakiino/2026-24679-pokemon-151-tabular-hw1`, presumiblemente material de una asignatura (el sufijo `hw1` sugiere "homework 1"). No hay información sobre RLHF, DPO ni innovaciones técnicas destacables; son técnicas ajenas a este tipo de modelo.

## Capacidades

- Clasificación binaria sobre datos tabulares: predice la probabilidad de la clase positiva `1` para una fila de features.
- Integración con el ecosistema AutoGluon: carga mediante `TabularPredictor.load()` y predicción con la API estándar (`predict`, `predict_proba`).
- Selección automática de modelo: el artefacto ya incluye el modelo ganador según balanced accuracy, por lo que no requiere búsqueda adicional para inferencia.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (no procesa lenguaje natural).
- Sin modo thinking, audio ni multimodalidad.

## Casos de uso

- Práctica docente de clasificación tabular: sirve como entrega de referencia de un ejercicio (hw1) donde el alumnado compara su pipeline con un baseline AutoGluon seleccionado por balanced accuracy.
- Baseline reproducible para comparativas: al estar el modelo y su métrica de selección documentados, permite medir la mejora de un modelo propio frente a un LightGBM ajustado automáticamente.
- Prototipado rápido de clasificadores binarios: cargar el predictor y obtener predicciones sobre un CSV con las mismas features para validar el flujo completo antes de invertir en ingeniería de features.
- Evaluación de pipelines de AutoGluon: útil para estudiar cómo AutoGluon elige el modelo final y qué artefactos conserva, en un contexto controlado y de pequeño tamaño.
- Demostración de despliegue de artefactos tabulares en Hugging Face: ejemplo de publicación de un `TabularPredictor` con instrucciones de carga mediante `snapshot_download`.
- Material de aula para discutir métricas desbalanceadas: la elección de balanced accuracy como criterio sugiere clases posiblemente desbalanceadas, lo que lo convierte en un caso didáctico sobre métricas adecuadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo fue seleccionado por balanced accuracy sobre el split de validación, sin reportar el valor numérico obtenido ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; un modelo LightGBM de tamaño moderado suele ejecutarse en CPU con pocos cientos de MB de RAM, pero no se documenta el tamaño del artefacto (el repo figura con 0,0 GB).
- GPU recomendadas: no aplica; la inferencia de LightGBM es típicamente CPU-bound y no requiere GPU.
- Cabe en cualquier GPU consumer y, en la práctica, en cualquier portátil con CPU moderna; no se dispone de cifras de memoria concretas.
- Opciones de despliegue: AutoGluon (`TabularPredictor.load`), exportación del modelo LightGBM subyacente si se conserva, o servicio HTTP envolviendo el predictor en Python.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eandujar/pokemon-151-autogluon | Clasificador tabular AutoGluon (LightGBM) | no disponible | no aplica | no disponible | Hugging Face, 0 descargas |
| Modelos LightGBM tabulares genéricos | Gradient boosting | no disponible | no aplica | MIT (LightGBM) | Amplia |
| Otros artefactos AutoGluon en Hugging Face | Ensemble tabular | no disponible | no aplica | variable | Variable |

No se dispone de información suficiente para comparar rendimiento (balanced accuracy, F1 u otras métricas) con alternativas concretas, ya que no se publican resultados numéricos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como si lo fuera; carece de tokenizador, contexto y capacidades generativas.
- Sesgos conocidos: no documentados; al derivar de un dataset de Pokémon 151, cualquier sesgo del dataset de origen se hereda sin análisis publicado.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero el modelo puede producir predicciones erróneas con alta confianza si las features de entrada se distribuyen de forma distinta al entrenamiento.
- Limitaciones de contexto o idioma: no aplica; solo acepta features tabulares con el mismo esquema que el dataset de entrenamiento.
- Restricciones de licencia: la model card no especifica licencia, por lo que el uso comercial no está claramente autorizado; conviene contactar con el autor antes de cualquier uso fuera del ámbito educativo.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes, sin validación externa; el tamaño de 0,0 GB y la ausencia de documentación sobre features hacen arriesgado su uso fuera del contexto del ejercicio.
- No se documentan el esquema de features, el preprocesado aplicado ni el valor de balanced accuracy obtenido, lo que impide reproducir la evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eandujar/pokemon-151-autogluon
- Dataset de origen: https://huggingface.co/datasets/pakiino/2026-24679-pokemon-151-tabular-hw1
- Documentación de AutoGluon: https://auto.gluon.ai/
- Repositorio de AutoGluon: https://github.com/autogluon/autogluon
- Documentación de LightGBM: https://lightgbm.readthedocs.io/
