# Abhishek82901/tabpfn_3_5

## Resumen

TabPFN-3.5 es un modelo fundacional basado en transformers para clasificacion y regresion sobre datos tabulares estructurados. Lo desarrolla Prior Labs y se distribuye como un checkpoint unico que cubre ambas tareas mediante aprendizaje en contexto (in-context learning): el modelo recibe las filas de entrenamiento como parte del contexto y produce predicciones en un unico paso forward, sin reentrenamiento de parametros. La inferencia se realiza a traves del paquete `tabpfn` en Python, con API compatible con scikit-learn (`fit`, `predict`, `predict_proba`).

El repositorio de pesos ocupa 2,1 GB e incluye tres checkpoints: el principal (`tabpfn-v3.5-20260909.safetensors`), una variante mas pequena y rapida (`tabpfn-v3.5-fast-20260909.safetensors`) y una variante experimental para clasificacion multiclase. Todos los checkpoints incorporan transformacion de columnas de texto y fechas y un limite de 20.000 caracteristicas. El acceso al repositorio esta sujeto a aprobacion manual mediante el formulario de la model card.

El modelo es relevante para la comunidad porque sustituye el ciclo clasico de seleccion de modelo, ajuste de hiperparametros y reentrenamiento por una prediccion en un paso con un solo checkpoint. La contrapartida es una licencia restrictiva: se permite evaluacion interna e investigacion, pero cualquier uso comercial o en produccion requiere una licencia enterprise separada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers con aprendizaje en contexto (in-context learning); un unico checkpoint para clasificacion y regresion |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | `tabpfn-3-5-license-v1.0` (uso de investigacion y evaluacion interna; sin uso comercial) |
| Formato de pesos | safetensors (`tabpfn-v3.5-20260909.safetensors`, entre otros) |

## Arquitectura y entrenamiento

TabPFN-3.5 es un transformer entrenado para aprendizaje en contexto sobre tareas tabulares sinteticas. En lugar de aprender una funcion fija, el modelo aprende un prior sobre tareas de prediccion tabular: en el momento de la inferencia, se le presenta el conjunto de entrenamiento completo como contexto junto con las filas a predecir, y el modelo calcula las predicciones en un solo paso forward. Los datos de entrenamiento son exclusivamente sinteticos, lo que evita fugas de datos de pretraining hacia los datasets del usuario.

El repositorio proporciona tres checkpoints con diferencias funcionales: el modelo principal (`ModelVersion.V3_5`), una variante `fast` con menor tamano y menor coste de inferencia (`ModelVersion.V3_5_FAST`), y una variante experimental con arquitectura ligeramente distinta que puede mejorar la clasificacion multiclase. Cada checkpoint habilita por defecto `TRANSFORM_TEXT` y `TRANSFORM_DATES` para procesar columnas de texto y fechas, con un limite de 20.000 caracteristicas. No se han publicado en la informacion disponible detalles sobre numero de tokens de entrenamiento, composicion del dataset ni tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion tabular supervisada, binaria y multiclase, con salida de probabilidades por clase (`predict_proba`).
- Regresion tabular sobre datos estructurados con el mismo checkpoint que la clasificacion.
- Procesamiento nativo de columnas de texto (`TRANSFORM_TEXT`) y de fechas y horas (`TRANSFORM_DATES`).
- Aprendizaje en contexto: no requiere reentrenamiento ni ajuste de hiperparametros para incorporar nuevas filas de entrenamiento.
- Soporte de conjuntos de hasta 20.000 caracteristicas por defecto.
- API compatible con scikit-learn (`fit`, `predict`, `predict_proba`), integrable en pipelines de Python existentes.
- Variante `fast` para escenarios con restricciones de latencia o memoria.
- No soporta datos no estructurados como imagenes.

## Casos de uso

- Prediccion de riesgo de credito y scoring financiero: el modelo recibe el historico etiquetado de clientes como contexto y produce probabilidades de impago en un paso, sin reentrenar. La ausencia de fuga de datos de pretraining simplifica la justificacion ante auditoria.
- Triaje de solicitudes legales: clasificacion de contratos o reclamaciones por categoria y riesgo utilizando columnas de texto con `TRANSFORM_TEXT`, aprovechando el tratamiento nativo de texto y fechas.
- Modelos de riesgo climatico: regresion de variables continuas (temperaturas, precipitaciones, niveles de emisiones) a partir de caracteristicas geoespaciales y temporales con `TRANSFORM_DATES`.
- Analisis de datos biologicos y ensayos: clasificacion y regresion sobre tablas de expresion, respuesta a farmacos o resultados de cribado donde el conjunto de entrenamiento es pequeno y cambiar de checkpoint es mas rapido que reentrenar.
- Prediccion de propiedades quimicas: regresion de solubilidad, toxicidad o constantes fisicoquimicas a partir de descriptores tabulares, con evaluacion rapida de multiples objetivos.
- Deteccion de fraude y anomalias en transacciones: clasificacion tabular con probabilidades calibradas, util como linea base de evaluacion interna antes de desarrollar un modelo propio en produccion.
- Prototipado rapido en entornos de investigacion: comparacion frente a XGBoost, LightGBM o CatBoost sin fase de ajuste de hiperparametros, gracias a la API tipo scikit-learn.
- Inferencia sobre datos medicos tabulares en fase de evaluacion: el modelo permite valorar rendimiento sobre datos clinicos anonimizados antes de decidir un desarrollo con licencia comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio de pesos: 2,1 GB, lo que da un minimo de memoria en GPU en el rango de dezenas de GB en funcion de la precision y del tamano del contexto tabular.
- El modelo usa aprendizaje en contexto, por lo que la memoria requerida escala con el numero de filas de entrenamiento y de caracteristicas presentadas (hasta 20.000 caracteristicas por defecto).
- No se dispone de datos publicados sobre VRAM exacta por checkpoint ni por cuantizacion en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada. La variante `tabpfn-v3.5-fast` esta indicada para entornos con menos recursos.
- Despliegue: la via oficial es el paquete Python `tabpfn` (`pip install tabpfn`) sobre GPU con soporte de PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TabPFN-3.5 | Transformer en contexto para tablas | no disponible | no disponible | `tabpfn-3-5-license-v1.0`, solo investigacion y evaluacion interna | Hugging Face con aprobacion manual |
| TabPFN-2.x | Predecesor, misma familia | no disponible | no disponible | licencia propia de Prior Labs | no disponible en la informacion proporcionada |
| XGBoost / LightGBM / CatBoost | Modelos de arboles con boosting | no aplica | no aplica | Apache 2.0 / MIT | paquetes abiertos en PyPI |

El modelo no compite tanto con otras redes neuronales tabulares como con librerias de boosting de arboles, que son el estandar de facto en tablas estructuradas y que cuentan con licencias permisivas. La ventaja de TabPFN-3.5 es eliminar el ciclo de ajuste de hiperparametros; su desventaja para adopcion empresarial es la restriccion comercial de la licencia.

## Limitaciones y advertencias

- Licencia muy restrictiva: `tabpfn-3-5-license-v1.0` prohibe cualquier uso comercial o de produccion, incluidas decisiones comerciales internas, benchmarking competitivo para compras y entregables a clientes. Solo se permite investigacion, evaluacion y benchmarking interno.
- Uso en produccion: requiere una licencia enterprise comercial de Prior Labs (contacto en `sales@priorlabs.ai`); la licencia no cubre el motor de inferencia rapida propietario, que se ofrece aparte.
- Acceso al repositorio sujeto a aprobacion manual con datos de organizacion, rol y caso de uso.
- Aunque los datos de entrenamiento son sinteticos y no hay fuga de pretraining, el modelo puede heredar sesgos presentes en los datos etiquetados que se le presentan; en casos de alto riesgo debe auditarse el conjunto de entrenamiento.
- Riesgo de alucinacion y de predicciones mal calibradas cuando el conjunto de contexto es muy pequeno o muy ruidoso; no se han publicado metricas en la informacion disponible para acotar este riesgo.
- No apto para datos no estructurados como imagenes.
- Limite practico de 20.000 caracteristicas por defecto.
- La variante multiclase es experimental y puede presentar comportamiento distinto al checkpoint principal.
- El autor del repositorio en Hugging Face no coincide con Prior Labs; el repo listado es una copia subida por un tercero (`Abhishek82901`) con 0 descargas, y la model card apunta a los checkpoints de `Prior-Labs/tabpfn_3_5`, por lo que conviene verificar el origen de los pesos antes de usarlos.

## Enlaces

- Repositorio consultado: https://huggingface.co/Abhishek82901/tabpfn_3_5
- Repositorio de referencia en la model card: https://huggingface.co/Prior-Labs/tabpfn_3_5
- Checkpoint principal: https://huggingface.co/Prior-Labs/tabpfn_3_5/blob/main/tabpfn-v3.5-20260909.safetensors
- Checkpoint fast: https://huggingface.co/Prior-Labs/tabpfn_3_5/blob/main/tabpfn-v3.5-fast-20260909.safetensors
- Checkpoint multiclase experimental: https://huggingface.co/Prior-Labs/tabpfn_3_5/blob/main/tabpfn-v3.5-20260909_multiclass.safetensors
- Codigo de inferencia: https://github.com/PriorLabs/TabPFN
- Contacto comercial: sales@priorlabs.ai
