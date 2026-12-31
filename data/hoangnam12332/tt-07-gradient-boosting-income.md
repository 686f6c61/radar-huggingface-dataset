# hoangnam12332/tt-07-gradient-boosting-income

## Resumen

`tt-07-gradient-boosting-income` es un clasificador tabular de scikit-learn entrenado con Gradient Boosting para predecir si un registro del dataset Adult Census Income corresponde a la clase de ingresos `>50K` o `<=50K`. Lo publica el usuario de Hugging Face `hoangnam12332` como ejercicio educativo (identificador TT-07 dentro de una serie de experimentos tabulares) y no como un modelo de lenguaje: es un artefacto `joblib` de clasificación binaria sobre 12 variables tabulares.

El interés es metodológico, no de producto: el autor documenta de forma reproducible el preprocesado (imputación por mediana y moda, one-hot encoding con `handle_unknown="ignore"`, eliminación de `fnlwgt` y de `education` redundante), una búsqueda en rejilla 3x3 de `learning_rate` y `n_estimators`, y una comparación frente a baselines (Dummy, Decision Tree, Random Forest, AdaBoost, HistGradientBoosting) sobre un split estratificado 80/20 con `random_state=42`. El modelo final alcanza PR-AUC 0.8267, ROC-AUC 0.9264 y accuracy 0.8739 en el conjunto de test retenido.

Su relevancia ahora es doble: por un lado, sirve como referencia didáctica de un pipeline de boosting bien documentado y con trazabilidad de métricas; por otro, el propio autor advierte explícitamente que el modelo no debe usarse para decisiones sobre personas reales, dado que predice renta a partir de atributos sociodemográficos del censo estadounidense (incluidos sexo, raza y país de origen), lo que lo convierte en un caso de estudio de fairness y de riesgo de uso indebido en scoring crediticio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient Boosting de arboles de decision poco profundos (conjunto secuencial por etapas, implementacion `sklearn.ensemble.GradientBoostingClassifier`) |
| Parametros totales | No aplicable (modelo tabular basado en arboles, no una red neuronal); 500 arboles con `max_depth=3` |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular de 12 caracteristicas, no texto) |
| Tipos de cuantizacion | No aplica; el artefacto se distribuye como modelo `joblib` en precision nativa de scikit-learn |
| Idiomas soportados | `en`, `vi` (etiquetas de la model card; el modelo no procesa texto libre, solo caracteristicas tabulares) |
| Licencia | MIT |
| Formato de pesos | `joblib` (serializacion de scikit-learn); el repositorio ocupa 0.0 GB segun los metadatos |

Hiperparametros del modelo final: `max_depth=3`, `learning_rate=0.05`, `n_estimators=500`, `subsample=0.8`, `random_state=42`.

## Arquitectura y entrenamiento

El modelo es un `GradientBoostingClassifier` de scikit-learn: un ensamblado por etapas en el que cada arbol nuevo se ajusta al gradiente de la funcion de perdida (en clasificacion binaria, relacionado con el error residual) dejado por el ensamblado actual, y su contribucion se escala por `learning_rate`. Se usan 500 arboles de profundidad maxima 3 con submuestreo del 80 % (`subsample=0.8`, boosting estocastico). El autor compara esta implementacion con `HistGradientBoostingClassifier`, que discretiza las variables continuas en histogramas y resulto aproximadamente 2,8 veces mas rapido en la misma ejecucion, con parametrizacion distinta (`max_iter`, `max_leaf_nodes`).

Datos y preparacion: el dataset se obtiene con `sklearn.datasets.fetch_openml("adult", version=2, as_frame=True)` (UCI Adult Census Income), con 48 842 registros, 14 atributos originales de entrada y 11 687 positivos `>50K` (23,93 %). Se eliminan `fnlwgt` (peso de muestreo) y `education` (manteniendo `education-num` para evitar duplicidad), quedando 12 caracteristicas de entrada. Se limpian espacios en cadenas, se convierte `"?"` en valor ausente y se recorta el sufijo del etiquetado del fichero de test de UCI (`>50K.`). Las variables numericas se imputan con la mediana y las categoricas con la moda; las categoricas se codifican con one-hot (`handle_unknown="ignore"`). Las numericas pasan sin escalado, ya que los modelos de arboles no lo requieren. El autor senala que el 91,74 % de los valores de `capital-gain` son cero y decide mantener la caracteristica sin transformar, reportando la concentracion en lugar de aplicar un tratamiento silencioso. El split es 80/20 estratificado (`random_state=42`) y el conjunto de desarrollo se subdivide de nuevo 75/25 para validacion y busqueda de hiperparametros. No se documenta uso de tecnicas de calibracion probabilistica adicional, regularizacion L1/L2, ni reentrenamiento con ponderacion por grupos demograficos.

## Capacidades

- Clasificacion binaria tabular: predice la clase de renta `>50K` frente a `<=50K` a partir de 12 caracteristicas del censo (edad, clase de trabajo, `education-num`, estado civil, ocupacion, relacion familiar, raza, sexo, ganancia y perdida de capital, horas por semana y pais de origen).
- Salida probabilistica: al ser un modelo de clasificacion de scikit-learn, expone probabilidades por clase utilizables para umbrales ajustables por coste (falso positivo frente a falso negativo).
- Tolerancia a valores ausentes y a categorias no vistas en entrenamiento (imputacion y `handle_unknown="ignore"`).
- No soporta generacion de texto, razonamiento en lenguaje natural, codigo, matematicas, vision, audio, tool calling, function calling ni comportamiento de agente.
- No dispone de ventana de contexto: la entrada es un vector tabular fijo.
- Capacidades multilingues: no aplicables; las etiquetas `en` y `vi` describen la documentacion, no el procesamiento linguistico.
- Capacidad especial: ninguna (no hay modo de razonamiento, ni etiquetas think, ni multimodalidad).

## Casos de uso

- Docencia y formacion en machine learning tabular: reproducir el pipeline completo (limpieza, one-hot, rejilla de hiperparametros, curva de log-loss por numero de arboles) para ilustrar el compromiso entre `learning_rate` y `n_estimators` y por que 100 arboles con tasa 0.30 empeoran respecto a 500 arboles con tasa 0.05.
- Comparacion de familias de ensamblados: usar las metricas registradas (Gradient Boosting frente a Random Forest, AdaBoost e HistGradientBoosting) como referencia para elegir implementacion segun coste de entrenamiento; el autor mide 13,695 s frente a 4,888 s de HistGradientBoosting en la misma ejecucion local.
- Estudio de fairness y auditoria de sesgos: analizar el comportamiento de un clasificador de renta sobre variables protegidas (sexo, raza, pais de origen) para documentar disparidades y ensenar por que estos modelos no deben llevarse a decisiones reales.
- Analisis de sensibilidad a la distribucion de caracteristicas: el caso de `capital-gain` (91,74 % de ceros) sirve para ensenar a detectar variables con concentracion extrema en lugar de "corregirlas" sin justificacion.
- Ejercicio de seleccion de umbral en un problema desbalanceado (23,93 % positivos): calibrar el compromiso entre PR-AUC y exactitud para simulacion de costes asimetricos, siempre en entornos sinteticos o de investigacion.
- Plantilla de serializacion y despliegue de modelos scikit-learn con `joblib`: util como ejemplo minimo de empaquetado de un pipeline con preprocesado para pruebas de integracion en un servicio interno de laboratorio.
- Integracion en notebooks de analisis de datos: uso como linea base entrenada frente a la cual comparar nuevas tecnicas (por ejemplo, `HistGradientBoostingClassifier` con ingenieria de caracteristicas).

## Benchmarks y rendimiento

Resultados medidos por el autor en una ejecucion local con Python 3.14.6 y scikit-learn 1.9.0, sobre el mismo split de test retenido. El autor advierte que los tiempos son de una sola ejecucion local y no constituyen un benchmark independiente del hardware.

| Modelo | PR-AUC (test) | ROC-AUC | Accuracy | Log-loss | Tiempo de entrenamiento (s) | Arboles / tamaño |
|---|---:|---:|---:|---:|---:|---|
| Baseline Dummy (priori) | 0,2393 | 0,5000 | 0,7607 | 0,5503 | 0,131 | Modelo de probabilidad priori |
| Arbol de decision | 0,7575 | 0,8996 | 0,8585 | 0,6109 | 0,331 | 1 arbol, profundidad 12 |
| Random Forest (TT-03) | 0,8102 | 0,9188 | 0,8674 | 0,2992 | 3,512 | 300 arboles |
| Gradient Boosting (TT-07) | 0,8267 | 0,9264 | 0,8739 | 0,2811 | 13,695 | 500 arboles, profundidad 3 |
| AdaBoost (TT-09) | 0,7919 | 0,9121 | 0,8589 | 0,5587 | 14,339 | 300 estimadores |
| HistGradientBoosting | 0,8305 | 0,9284 | 0,8744 | 0,2767 | 4,888 | Hasta 500 iteraciones, 8 hojas |

Rejilla 3x3 de PR-AUC en validacion (split de validacion de 9 769 filas) para Gradient Boosting:

| learning_rate \ n_estimators | 100 | 300 | 500 |
|---:|---:|---:|---:|
| 0,01 | 0,7330 | 0,7916 | 0,8060 |
| 0,05 | 0,8056 | 0,8237 | 0,8291 |
| 0,30 | 0,8288 | 0,8245 | 0,8215 |

Configuracion seleccionada: `learning_rate=0.05`, `n_estimators=500`, con log-loss de validacion de 0,2783. La curva de log-loss por numero de arboles alcanza su minimo medido en el arbol 500 y el autor indica que no se observo inicio de sobreajuste en el rango de 1 a 500 arboles, por lo que no se declara un punto de sobreajuste medido.

## Requisitos de hardware

- VRAM estimada: no aplica. El modelo es un ensamblado de 500 arboles de profundidad 3 sobre 12 caracteristicas; su huella en memoria es de kilobytes a pocos megabytes y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU. Cualquier CPU moderna es suficiente; no hay dependencia de CUDA.
- Cabe en hardware de consumo: si, en cualquier portatil o incluso en un entorno de contenedor con muy poca memoria. La libreria de referencia es scikit-learn 1.9.0 con Python 3.14.6 segun la ejecucion documentada.
- Opciones de despliegue: carga directa con `joblib.load` en Python (scikit-learn); exportacion a otros formatos (ONNX, treelite) no documentada por el autor. `vLLM`, `llama.cpp`, `Ollama` y `TGI` no son aplicables a este tipo de artefacto.
- Latencia y throughput: no documentados. El unico dato de tiempo es el entrenamiento en una ejecucion local: 13,695 s para Gradient Boosting y 4,888 s para HistGradientBoosting, con la advertencia explicita del autor de que no son medidas independientes del hardware.
- Almacenamiento: el repositorio ocupa 0.0 GB segun los metadatos de Hugging Face.

## Comparativa con modelos similares

Comparacion dentro de la misma familia de ensamblados tabulares de scikit-learn, con los datos medidos por el autor en el mismo split de test:

| Modelo | Algoritmo | Configuracion | PR-AUC | ROC-AUC | Accuracy | Tiempo de entrenamiento (s) | Licencia |
|---|---|---|---:|---:|---:|---:|---|
| TT-07 (este modelo) | Gradient Boosting | 500 arboles, profundidad 3, lr 0.05 | 0,8267 | 0,9264 | 0,8739 | 13,695 | MIT |
| HistGradientBoosting | Gradient boosting con histogramas | Hasta 500 iteraciones, 8 hojas | 0,8305 | 0,9284 | 0,8744 | 4,888 | MIT |
| Random Forest (TT-03) | Bagging de arboles | 300 arboles | 0,8102 | 0,9188 | 0,8674 | 3,512 | MIT |
| AdaBoost (TT-09) | Boosting adaptativo | 300 estimadores | 0,7919 | 0,9121 | 0,8589 | 14,339 | MIT |
| Arbol de decision | Arbol unico | Profundidad 12 | 0,7575 | 0,8996 | 0,8585 | 0,331 | MIT |

No se dispone de comparacion con modelos de otras librerias (XGBoost, LightGBM, CatBoost) ni con resultados publicados externos para este dataset concreta en la informacion disponible.

## Limitaciones y advertencias

- Uso indebido en decisiones reales: el autor indica explicitamente que el modelo es un experimento educativo y que no debe usarse para tomar decisiones sobre personas. Un falso positivo podria exponer a un cliente a deuda impagable y un falso negativo negar acceso de forma injusta.
- Riesgo de fairness: las entradas incluyen sexo, raza y pais de origen del censo estadounidense. El proyecto se etiqueta como `fairness`, pero no se documentan metricas de paridad demografica, igualdad de oportunidades ni auditorias por subgrupo en la informacion disponible.
- Sesgo de dominio y temporalidad: los datos de Adult Census (UCI) corresponden a un censo estadounidense historico; la relacion entre atributos y renta puede no transferirse a otras poblaciones, paises o anos. No hay validacion externa documentada.
- Desbalance de clases: solo el 23,93 % de los registros son `>50K`. La accuracy (0,8739) es enganosa como metrica principal; conviene usar PR-AUC (0,8267) o ROC-AUC (0,9264) y fijar umbrales con criterio de coste.
- Concentracion de caracteristicas: el 91,74 % de `capital-gain` son cero, lo que reduce la informacion efectiva de esa variable en la mayoria de registros.
- Alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de extrapolacion silenciosa: el modelo producira una probabilidad para cualquier combinacion de entrada, incluso fuera de la distribucion de entrenamiento.
- Categorias no vistas: el pipeline usa `handle_unknown="ignore"` en el one-hot, de modo que una categoria nueva se codifica como todo ceros y reduce la fiabilidad de la prediccion sin aviso explicito.
- Contexto e idioma: no aplica ventana de contexto; las etiquetas `en` y `vi` se refieren a la documentacion, no a capacidades linguisticas.
- Licencia: MIT, permisiva y sin restriccion documentada para uso comercial. No obstante, la limitacion etica del autor prevalece sobre el uso practico.
- Caveats para produccion: no se documentan versionado del artefacto, pruebas de deriva, calibracion de probabilidades ni rendimiento en inferencia; los tiempos reportados provienen de una unica ejecucion local.

## Enlaces

- Hugging Face: https://huggingface.co/hoangnam12332/tt-07-gradient-boosting-income
- Repositorio GitHub (fuente): https://github.com/NamNguyenHoangVn/tt-07-gradient-boosting-income
- Dataset Adult Census Income (UCI): https://archive.ics.uci.edu/dataset/2/adult
- Documentacion de Gradient Boosting en scikit-learn: https://scikit-learn.org/stable/modules/ensemble.html#gradient-boosting
- Python: https://www.python.org/
- Dataset en Hugging Face referenciado en la model card (OpenML Adult v2, obtenido con `fetch_openml`): https://archive.ics.uci.edu/dataset/2/adult
