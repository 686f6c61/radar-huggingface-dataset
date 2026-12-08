# AniketAgarwal-aa/impact-grid-effort-cocomo-nasa-v1

## Resumen

`impact-grid-effort-cocomo-nasa-v1` es un modelo de regresion supervisada publicado por el usuario AniketAgarwal-aa en Hugging Face, dentro del proyecto Impact Grid v6.0.0. No es un modelo de lenguaje: se trata de un artefacto de scikit-learn serializado con joblib que estima el esfuerzo de desarrollo de software, medido en personas-mes, a partir de metricas de proyecto como las lineas de codigo (KLOC) y quince factores de coste. La tarea concreta se denomina `project_level_effort_cocomo_nasa` y se apoya en los conjuntos de datos historicos COCOMO81 y NASA93.

El modelo emplea un `random_forest` (Random Forest Regressor de scikit-learn) y se distribuye como un fichero joblib de 174,21 KB con checksum SHA-256 publicado. Su relevancia es acotada pero clara para equipos de ingenieria del software que quieran incorporar estimacion de esfuerzo basada en datos historicos dentro de pipelines de gestion de proyectos, con una licencia MIT permisiva.

No dispone de parametros en el sentido de los modelos neuronales, ni de contexto, ni de capacidades generativas. Las metricas de evaluacion publicadas (R² de 0,4291, MAE de 374,659 personas-mes) indican un ajuste moderado, por lo que debe tratarse como una herramienta de apoyo y no como un estimador de produccion de alta precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (scikit-learn) |
| Parametros totales | no disponible (modelo de arboles, no neuronal) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 16 caracteristicas) |
| Tipos de cuantizacion | no disponible (serializacion joblib, sin cuantizacion) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | joblib (`.joblib`) |
| Tamano del artefacto | 174,21 KB |
| Checksum SHA-256 | `2161d15b7f60d18aecab15e14d51a56dd5eb9dc888dd6913626d12a8f1c408fa` |
| Version del dataset | 1.0.0 |
| Estado de promocion | approved |
| Entrada | KLOC + 15 factores de coste (16 caracteristicas) |
| Salida | esfuerzo en personas-mes |

## Arquitectura y entrenamiento

El artefacto es un `RandomForestRegressor` de scikit-learn entrenado sobre datos tabulares de esfuerzo de proyectos software. La model card indica que el entrenamiento combina COCOMO81 y NASA93 a nivel de proyecto, con entradas consistentes en KLOC (miles de lineas de codigo) mas quince factores de coste, y salida en personas-mes. Se trata de un problema de regresion clasico de estimacion de esfuerzo, con el dataset agrupado por proyecto.

La evaluacion se realizo con un esquema Held-Out / GroupKFold, lo que es apropiado para evitar fuga de informacion entre particiones del mismo proyecto. No se detalla el numero de arboles, la profundidad, el criterio de impureza ni el proceso de seleccion de hiperparametros. Tampoco se documenta el numero exacto de proyectos de entrenamiento ni la composicion final del dataset tras el filtrado. No hay RLHF, DPO ni tecnicas de alineacion, al no ser un modelo generativo.

## Capacidades

- Regresion tabular: estima esfuerzo de desarrollo en personas-mes a partir de KLOC y quince factores de coste.
- Integracion con scikit-learn: el bundle joblib expone `feature_names`, lo que facilita la validacion del orden de columnas en inferencia.
- Reproducibilidad: checksum SHA-256 publicado para verificar la integridad del artefacto.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni procesamiento de lenguaje natural.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Estimacion temprana de esfuerzo en planificacion de proyectos: dado un conjunto de proyectos historicos con KLOC y factores de coste, el modelo produce una estimacion en personas-mes que puede alimentar hojas de calculo o herramientas de gestion. Es adecuado por su bajo coste computacional y su integracion directa con Python.
- Calibracion de presupuestos en consultoria: permite contrastar estimaciones manuales con una referencia basada en COCOMO81 y NASA93, usando los factores de coste como variables de ajuste.
- Analisis de sensibilidad de factores de coste: al ser un Random Forest, puede utilizarse para explorar como varia la prediccion al modificar individualmente cada driver, aunque sin garantias de interpretabilidad causal.
- Docencia e investigacion en ingenieria del software: sirve como baseline reproducible para comparar metodos de estimacion de esfuerzo sobre los mismos datasets publicos.
- Integracion en pipelines de CI de gestion de proyectos: el artefacto de 174 KB puede cargarse en un servicio ligero que devuelva estimaciones bajo demanda, con latencia de milisegundos.
- Prototipado de sistemas de estimacion internos: equipo de datos puede envolver el bundle en una API REST o integrarlo en notebooks para validar el enfoque antes de invertir en modelos mas complejos.
- Auditoria de estimaciones historicas: permite recalcular el esfuerzo esperado de proyectos pasados y detectar desviaciones sistematicas.

## Benchmarks y rendimiento

Metricas publicadas en la model card sobre evaluacion Held-Out / GroupKFold:

| Metrica | Valor |
|---|---|
| MAE | 374,659 personas-mes |
| RMSE | 1089,834 personas-mes |
| MdAE | 66,86 personas-mes |
| MMRE | 0,7481 |
| PRED(25) | 0,2692 |
| PRED(30) | 0,3526 |
| R² | 0,4291 |
| IC 95 % del MAE | [233,125; 560,781] |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- GPU: no requiere GPU; cualquier CPU moderna es suficiente.
- Memoria RAM: inferior a 100 MB para cargar el bundle joblib.
- Cabe en cualquier equipo de consumo, incluidos portatiles de gama baja y contenedores pequenos.
- Despliegue: carga directa con `joblib.load`, servicio con FastAPI o Flask, o integracion en pipelines de scikit-learn.
- Latencia: del orden de milisegundos por prediccion en CPU; no se han publicado mediciones de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| impact-grid-effort-cocomo-nasa-v1 | Random Forest (scikit-learn) | KLOC + 15 factores de coste | MIT | Hugging Face |
| Regresion lineal COCOMO clasica | Regresion lineal | KLOC y exponentes | no disponible | Referencia academica |
| Modelos de estimacion de esfuerzo basados en redes neuronales | MLP / redes | Tabular | variable | Literatura academica |

No se dispone de datos publicados de benchmarks comparativos con alternativas concretas en la informacion proporcionada. Las comparaciones con COCOMO clasico y con redes neuronales de la literatura no son directamente equiparables por diferencias en datasets y protocolos de evaluacion.

## Limitaciones y advertencias

- Aplicable unicamente cuando existen entradas de KLOC y los quince factores de coste; no sustituye la estimacion de deltas de peticiones de cambio sin mapeo a KLOC y drivers.
- R² de 0,4291 y MMRE de 0,7481 indican un ajuste moderado; las predicciones individuales pueden desviarse de forma sustancial.
- El intervalo de confianza del 95 % del MAE es amplio ([233,125; 560,781] personas-mes), lo que refleja alta incertidumbre.
- Entrenado sobre datos historicos (COCOMO81 y NASA93), potencialmente sesgado hacia practicas de desarrollo antiguas y contextos organizativos concretos.
- Riesgo de extrapolacion: proyectos con KLOC o factores de coste fuera del rango observado en entrenamiento pueden producir predicciones poco fiables.
- No procesa texto ni lenguaje natural; no es un modelo de lenguaje y no debe presentarse como tal.
- No se documentan sesgos especificos ni analisis de subgrupos.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre idoneidad para produccion.
- No se especifican versiones de scikit-learn ni de joblib requeridas; posibles incompatibilidades al cargar el bundle en entornos con versiones distintas.

## Enlaces

- Hugging Face: https://huggingface.co/AniketAgarwal-aa/impact-grid-effort-cocomo-nasa-v1
