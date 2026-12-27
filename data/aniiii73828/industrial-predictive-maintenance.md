# Aniiii73828/industrial-predictive-maintenance

## Resumen
`Aniiii73828/industrial-predictive-maintenance` no es un modelo de lenguaje, sino un conjunto de artefactos de machine learning tabular para mantenimiento predictivo industrial, entrenados con scikit-learn y distribuidos en formato `joblib`. Lo publica el usuario Aniiii73828 y contiene una pipeline de preprocesado, un clasificador de fallos, un regresor de RUL (vida util restante) y un detector de anomalias basado en Isolation Forest. El entrenamiento se realizo sobre el dataset sintetico Industrial Machine Predictive Maintenance (syn) de Tatheer Abbas, disponible en Kaggle.

El repositorio tiene un tamano declarado de 0.0 GB y 1 like, con 0 descargas, y su uso previsto es exclusivamente demostrativo y educativo: el propio autor advierte de que los artefactos no deben emplearse para decisiones reales de mantenimiento, seguridad u operaciones. La relevancia actual es limitada: sirve como ejemplo de pipeline de mantenimiento predictivo y como caso de estudio de discrepancias entre etiquetas en datasets sinteticos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn con modelos tabulares: clasificador de fallos, regresor de RUL e Isolation Forest |
| Parametros totales | No disponible (artefactos `joblib`; el README no reporta numero de parametros ni tamano de los modelos) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (datos tabulares) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `joblib` (`preprocessor.joblib`, `failure_model.joblib`, `rul_model.joblib`, `anomaly_model.joblib`) |

## Arquitectura y entrenamiento
El paquete incluye cuatro artefactos principales: `preprocessor.joblib` (pipeline de preprocesado ajustado), `failure_model.joblib` (clasificador de fallos), `rul_model.joblib` (regresor de vida util restante) y `anomaly_model.joblib` (Isolation Forest). Se acompanan de `feature_schema.json` con los nombres de features de entrada y transformadas, `thresholds.json` con el umbral de clasificacion y bandas de puntuacion provisionales, `metrics.json` con metricas de validacion y test, y `requirements.txt` con las versiones de dependencias. La libreria declarada es `scikit-learn`.

El entrenamiento se realizo sobre el dataset sintetico Industrial Machine Predictive Maintenance (syn) de Tatheer Abbas publicado en Kaggle. El autor indica que los artefactos deben usarse junto con el codigo de ingenieria de features del proyecto y que no constituyen una pipeline autonoma de prediccion a partir de sensores en bruto. El README no detalla hiperparametros, tamano del conjunto de entrenamiento, particiones ni tecnicas de regularizacion.

## Capacidades
- Clasificacion binaria de fallo en ventana de 24 horas mediante `failure_model.joblib`, con un umbral de decision documentado en `thresholds.json`.
- Regresion de RUL (vida util restante) en horas mediante `rul_model.joblib`.
- Deteccion de anomalias no supervisada mediante Isolation Forest (`anomaly_model.joblib`), marcada como experimental.
- Preprocesado reproducible con `preprocessor.joblib` y esquema de features versionado en `feature_schema.json`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues: es un paquete de modelos tabulares, no un LLM.
- Requiere lecturas historicas ordenadas y el codigo de ingenieria de features del proyecto para reproducir la inferencia.

## Casos de uso
- Docencia y formacion en mantenimiento predictivo: el paquete permite ilustrar un flujo completo (preprocesado, clasificacion de fallos, regresion de RUL y deteccion de anomalias) con artefactos ya ajustados.
- Prototipado de interfaces de monitorizacion: usar `metrics.json` y `thresholds.json` para construir dashboards de demostracion con bandas de puntuacion provisionales.
- Pruebas de integracion de pipelines de serving: validar como se cargan artefactos `joblib` y se aplica un `preprocessor` ajustado en un entorno controlado.
- Estudio de calidad de etiquetas: el caso documentado de 8.800 registros con RUL de 24 horas o menos y etiqueta de fallo en 24 horas igual a 0 sirve como ejemplo de auditoria de etiquetas en datasets sinteticos.
- Comparacion de estrategias de deteccion de anomalias: contrastar las salidas del Isolation Forest con las etiquetas de fallo del clasificador para analizar su desacuerdo.
- Referencia de gestion de riesgos en artefactos serializados: el README advierte de que `joblib` puede ejecutar codigo arbitrario al cargarse, lo que permite ilustrar politicas de confianza en repositorios y revisiones.

## Benchmarks y rendimiento
Datos reportados en el README (sobre el conjunto de test del dataset sintetico):

| Metrica | Modelo | Referencia | Observacion |
|---|---|---|---|
| Average precision (clasificador de fallos) | ~0.987 | No disponible | Test; puntuaciones sin calibrar |
| Falsos positivos al umbral de validacion | 137 | No disponible | Sobre este test concreto |
| Falsos negativos al umbral de validacion | 0 | No disponible | Sobre este test concreto |
| MAE de RUL | ~27,21 horas | 24,94 horas (mediana de entrenamiento) | El modelo empeora respecto a la linea base |

## Requisitos de hardware
- VRAM: no aplica; los modelos tabulares de scikit-learn se ejecutan en CPU.
- GPU: no se requiere GPU; cualquier CPU moderna es suficiente para inferencia por lotes.
- GPU de consumo: irrelevante para este paquete.
- Despliegue: carga directa con `joblib` en Python usando las versiones de `requirements.txt`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que son entornos de LLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisito operativo: disponer del codigo de ingenieria de features del proyecto y de lecturas historicas ordenadas para reproducir la inferencia.

## Comparativa con modelos similares
No disponible. El autor no referencia modelos comparables y la informacion proporcionada no incluye alternativas de la misma categoria ni datos de terceros para contrastar.

## Limitaciones y advertencias
- Uso previsto exclusivamente demostrativo y educativo; el autor prohibe explicitamente su uso en decisiones reales de mantenimiento, seguridad u operaciones.
- Dataset sintetico: el rendimiento no es extrapolable a datos industriales reales.
- Discrepancia sin resolver en las etiquetas: 8.800 registros tienen RUL de 24 horas o menos mientras la etiqueta de fallo en 24 horas es 0.
- El regresor de RUL es peor que la mediana de entrenamiento en test (MAE ~27,21 h frente a 24,94 h); sus predicciones no son fiables.
- Las puntuaciones del clasificador no estan calibradas; el umbral se selecciono en validacion y los 137 falsos positivos y 0 falsos negativos corresponden a un test concreto.
- Las marcas de anomalia son experimentales y las etiquetas de fallo no se han verificado como verdad de referencia de anomalias.
- Riesgo de seguridad: los artefactos `joblib` pueden ejecutar codigo arbitrario al cargarse; solo deben descargarse de un repositorio y revision de confianza.
- Sin informacion sobre sesgos, cobertura idiomatica ni dominios de sensores mas alla de lo indicado.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el uso previsto declarado sigue siendo demostrativo.

## Enlaces
- Hugging Face: https://huggingface.co/Aniiii73828/industrial-predictive-maintenance
- Dataset de origen: Industrial Machine Predictive Maintenance (syn), Tatheer Abbas, Kaggle (enlace directo no disponible en la informacion proporcionada)
