# computational-metabolomics/msbuddy

## Resumen

MSBuddy es un conjunto de bases de datos de referencia y un modelo de aprendizaje automatico basado en LightGBM para la anotacion e identificacion de metabolitos a partir de datos de espectrometria de masas en tandem (MS/MS). Lo mantiene el grupo computational-metabolomics y este repositorio de Hugging Face actua como espejo de los ficheros publicados en el proyecto original de GitHub (Philipbear/msbuddy), empaquetados para su uso con la herramienta Galaxy y su gestor de datos asociado.

No es un modelo de lenguaje ni una red neuronal profunda: se trata de un clasificador de gradient boosting (LightGBM) que trabaja sobre descriptores quimicos y espectros de fragmentacion, acompanado de dos bases de datos serializadas en formato joblib (una de formulas moleculares y otra de compuestos comunes). El problema que resuelve es la asignacion de formula molecular y estructura quimica a iones detectados en experimentos de metabolomica no dirigida, una tarea central en el analisis de muestras biologicas por espectrometria de masas.

La relevancia actual del repositorio es operativa: proporciona versiones fijadas y verificables (con hash SHA-256) de los artefactos que necesita la version 0.3.16 o superior de la libreria msbuddy, lo que facilita la reproducibilidad en flujos de trabajo de Galaxy y en entornos de investigacion. La version actual es db0.2.4-ml0.3.0, publicada en noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de arboles (LightGBM) sobre descriptores quimicos y espectros MS/MS; no es una red neuronal |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica (artefactos joblib, no pesos de red neuronal) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 (modelo, datos y software) |
| Formato de pesos | joblib (modelo LightGBM y bases de datos serializadas) |

## Arquitectura y entrenamiento

MSBuddy combina dos componentes. Por un lado, un modelo LightGBM (fichero `ml_v0.3.0.joblib`) entrenado para predecir la formula molecular de iones a partir de la informacion del espectro de masas de alta resolucion y de la fragmentacion en tandem. Por otro, dos bases de datos de referencia serializadas: `formula_db_v0.2.4.joblib`, que contiene formulas moleculares candidatas con sus propiedades, y `common_db_v0.2.4.joblib`, que recoge compuestos comunes empleados en la anotacion. El modelo aplica un enfoque de puntuacion sobre candidatos generados desde estas bases de datos en lugar de generar estructuras de novo.

El entrenamiento del modelo LightGBM se describe en Xing et al. (2023), publicado en Nature Methods. La model card no detalla el numero de tokens ni la composicion exacta del conjunto de entrenamiento, por lo que esos datos deben consultarse en la publicacion original. La innovacion principal del sistema es la combinacion de un clasificador ligero con bases de datos quimicas curadas para producir anotaciones de metabolitos con puntuaciones de confianza, un planteamiento mas rapido y determinista que los enfoques de generacion de estructuras basados en transformers.

## Capacidades

- Prediccion de formula molecular para iones detectados en espectrometria de masas de alta resolucion.
- Anotacion de metabolitos mediante busqueda en bases de datos de formulas y compuestos comunes.
- Puntuacion de candidatos quimicos y ordenacion por plausibilidad.
- Integracion con la herramienta Galaxy mediante el gestor de datos `data_manager_msbuddy_data`.
- Compatibilidad declarada con la libreria msbuddy en el rango `>=0.3.16,<0.4.0`.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- No soporta capacidades multilingues: no procesa lenguaje natural.

## Casos de uso

- Metabolomica no dirigida en entornos Galaxy: el gestor de datos descarga y registra automaticamente las bases de datos y el modelo LightGBM, de modo que los usuarios pueden ejecutar la anotacion de metabolitos sin configurar manualmente las rutas a los ficheros joblib.
- Analisis de espectros MS/MS de alta resolucion: el modelo predice la formula molecular de cada ion y la cruza con `formula_db_v0.2.4.joblib` para proponer candidatos ordenados por puntuacion.
- Reproducibilidad de pipelines cientificos: al publicarse los ficheros con hash SHA-256 y versiones fijadas, un laboratorio puede verificar que los artefactos usados en un analisis coinciden exactamente con los de la version de referencia.
- Anotacion de compuestos conocidos en estudios de biomarcadores: `common_db_v0.2.4.joblib` permite identificar rapidamente metabolitos ya catalogados antes de recurrir a la busqueda abierta de formulas.
- Docencia y formacion en metabolomica computacional: al ser artefactos ligeros y de licencia permisiva, se pueden distribuir en cursos y practicas sin restricciones de uso comercial.
- Integracion en flujos de trabajo de descubrimiento de farmacos y quimica analitica: la prediccion de formula molecular sirve como paso previo a la elucidacion estructural manual o a la validacion con estandares analiticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a Xing et al. (2023) para la evaluacion del metodo, pero no incluye cifras en este repositorio.

## Requisitos de hardware

- VRAM: no aplica; el modelo LightGBM y las bases de datos joblib se ejecutan en CPU.
- GPU recomendadas: no se requiere GPU.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0.9 GB y la inferencia con LightGBM es ligera.
- Opciones de despliegue: libreria msbuddy (Python) y herramienta Galaxy con el gestor de datos `data_manager_msbuddy_data`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MSBuddy | LightGBM + bases de datos quimicas | no disponible | no aplica | Apache-2.0 | Hugging Face y GitHub |
| SIRIUS | Reglas de fragmentacion y redes | no disponible | no aplica | Propietaria o academica segun version | Distribucion propia |
| CFM-ID | Modelo probabilistico de fragmentacion | no disponible | no aplica | no disponible | GitHub y web |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparacion se limita al enfoque metodologico y la licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: cualquier uso fuera de metabolomica por espectrometria de masas carece de sentido.
- La calidad de la anotacion depende de la cobertura de las bases de datos incluidas (`formula_db_v0.2.4` y `common_db_v0.2.4`); metabolitos ausentes no podran identificarse.
- Riesgo de falsos positivos en la asignacion de formula cuando el espectro tiene baja resolucion o relaciones senal-ruido pobres.
- La model card indica que la licencia Apache-2.0 se deduce de la del proyecto original y que no se declaran terminos separados para modelo y datos; conviene revisar el LICENSE del repositorio antes de un uso comercial.
- Los ficheros son espejos sin modificar del proyecto original; la responsabilidad de actualizaciones y correcciones recae en el repositorio upstream.
- La compatibilidad esta acotada a `msbuddy >=0.3.16,<0.4.0`; versiones fuera de ese rango pueden no cargar los artefactos correctamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/computational-metabolomics/msbuddy
- Version actual (db0.2.4-ml0.3.0): https://huggingface.co/computational-metabolomics/msbuddy/tree/models-db0.2.4-ml0.3.0-r1
- GitHub y documentacion: https://github.com/Philipbear/msbuddy
- Publicacion original: https://www.nature.com/articles/s41592-023-01850-x
- Herramientas Galaxy: https://github.com/computational-metabolomics/galaxy-tools
- Integracion de Hugging Face en Galaxy: https://galaxyproject.org/news/2026-01-07-hf-integration/
