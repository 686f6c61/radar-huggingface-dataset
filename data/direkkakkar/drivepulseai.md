# direkKakkar/DrivePulseAI

## Resumen

DrivePulseAI es un artefacto de investigación publicado en Hugging Face por el usuario direkKakkar bajo el identificador `direkKakkar/DrivePulseAI`. No se trata de un modelo de lenguaje ni de una red neuronal profunda, sino de un conjunto de estimadores serializados con joblib que combinan XGBoost y modelos de persistencia para predecir la mediana de sensores en la ventana de 10 segundos inmediatamente posterior a partir de la ventana actual. El artefacto está entrenado sobre ventanas preparadas del KIT Automotive OBD-II Dataset de Marc Weber (2023).

El repositorio incluye además una configuración de estimador de vida útil remanente (RUL) basada en regresión de Theil-Sen, `oxford_rul_theilsen.joblib`, que no es un modelo entrenado sino una configuración algorítmica que ajusta una tendencia robusta en tiempo de inferencia sobre el historial de capacidad proporcionado por el llamante. El artefacto se orienta a experimentos de detección de novedad en series temporales automotrices y a investigación sobre degradación de baterías.

Su relevancia es limitada y acotada al ámbito de investigación: no hay descargas registradas, un único like, el tamaño del repositorio es de 0.0 GB y no se han publicado resultados de benchmarks. La licencia figura como "other" y el autor advierte explícitamente de que el artefacto solo debe cargarse con el código de servido de confianza de DrivePulseAI, dado el riesgo de deserialización de ficheros joblib.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de estimadores XGBoost por señal y modelos de persistencia, más un estimador de tendencia robusta Theil-Sen para RUL; no es una red neuronal |
| Parametros totales | no disponible (artefacto serializado con joblib; el tamaño del repo es 0.0 GB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 10 segundos con diez sensores (medianas, desviaciones estándar y fracciones de valores faltantes) y predicción de la ventana de 10 segundos siguiente |
| Tipos de cuantizacion | no aplica; los artefactos se serializan con joblib |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other |
| Formato de pesos | joblib (pickle serializado); requiere el código de servido de confianza de DrivePulseAI |

## Arquitectura y entrenamiento

El artefacto principal contiene, por cada señal objetivo, un predictor XGBoost ajustado o un modelo de persistencia, junto con las escalas de residuo, el orden de características y objetivos y un umbral de calibración correspondiente al percentil 99 del entrenamiento. La entrada son las medianas, desviaciones estándar y fracciones de valores faltantes de diez sensores en la ventana actual; la salida es la mediana pronosticada de los sensores seleccionados en la ventana de 10 segundos inmediatamente posterior.

El entrenamiento se realizó sobre ventanas preparadas del KIT Automotive OBD-II Dataset de Marc Weber (2023, Karlsruhe Institute of Technology, DOI 10.35097/1130), distribuido bajo CC BY 4.0. No se especifican en la model card el número de ventanas, la composición exacta del conjunto ni si hubo ajuste fino adicional. El componente RUL, `oxford_rul_theilsen.joblib`, contiene una configuración del estimador `TheilSenCapacityTrendRUL` con una ventana de retrospectiva de 1.000 ciclos y un mínimo de cuatro observaciones; en inferencia ajusta una tendencia robusta sobre el historial de capacidad de cada petición y extrapola hasta el umbral de capacidad indicado por el llamante. Se trata de una configuración algorítmica, no de un modelo aprendido sobre mediciones agrupadas del Oxford Battery Degradation Dataset 1 (DOI 10.5287/bodleian:KO2kdmYGg).

## Capacidades

- Pronóstico de series temporales: predice la mediana de sensores seleccionados en la ventana de 10 segundos siguiente a partir de estadísticos de la ventana actual.
- Detección de novedad: genera una puntuación de novedad basada en el residuo del pronóstico frente al umbral de calibración del percentil 99 del entrenamiento.
- Manejo de datos incompletos: incorpora la fracción de valores faltantes como característica de entrada.
- Modelos de persistencia como línea base: para determinadas señales emplea persistencia en lugar de XGBoost.
- Estimación experimental de RUL de baterías: ajuste de tendencia robusta Theil-Sen sobre historial de capacidad con umbral proporcionado por el llamante.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Reproducción de experimentos de novedad en datos OBD-II registrados: el artefacto permite replicar el experimento de novedad de próxima ventana sobre el KIT Automotive OBD-II Dataset, comparando residuos de pronóstico con el umbral calibrado.
- Demostraciones de replay sobre datos grabados: sirve para ilustrar en entornos de investigación cómo se comporta un detector de novedad basado en pronóstico sobre señales de vehículo ya capturadas.
- Investigación sobre degradación de baterías: el estimador Theil-Sen permite explorar la extrapolación de tendencias de capacidad hasta un umbral definido por el investigador, con fines exclusivamente experimentales.
- Estudio de líneas base de pronóstico: la combinación de XGBoost y persistencia por señal facilita comparar el valor añadido del aprendizaje frente a la persistencia simple en ventanas cortas.
- Análisis de sensibilidad al dato faltante: al incluir la fracción de valores ausentes como característica, permite estudiar cómo afecta la pérdida de datos a la calidad del pronóstico.
- Docencia y formación en series temporales automotrices: útil como ejemplo práctico de pipeline de pronóstico y calibración de umbrales sobre datos OBD-II con atribución CC BY 4.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al no ser una red neuronal y pesar 0.0 GB el repositorio, la inferencia es ligera y puede ejecutarse en CPU convencional.
- No requiere GPU; no se especifican modelos de GPU recomendados porque no aplica.
- Cabe en cualquier equipo de consumo, incluidos portátiles sin GPU dedicada.
- Despliegue mediante el código de servido propio de DrivePulseAI y el ecosistema de scikit-learn/joblib; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DrivePulseAI | Ensemble XGBoost + persistencia + Theil-Sen | no disponible | ventana de 10 s | sin benchmarks publicados | other | Hugging Face, 0 descargas |
| Prophet | Pronóstico de series temporales | no aplica | no aplica | sin comparación directa disponible | MIT | ampliamente disponible |
| statsmodels SARIMAX | Pronóstico de series temporales | no aplica | no aplica | sin comparación directa disponible | BSD-3 | ampliamente disponible |
| Isolation Forest (scikit-learn) | Detección de anomalías | no aplica | no aplica | sin comparación directa disponible | BSD-3 | ampliamente disponible |

No se dispone de datos de rendimiento que permitan una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- El propio autor advierte de que KIT no dispone de etiquetas verificadas de fallo mecánico: una puntuación de novedad alta indica un residuo de pronóstico inusual respecto a la calibración, no una probabilidad de fallo, un diagnóstico ni un resultado validado de detección de fallos.
- Uso previsto exclusivamente para investigación y demostraciones de replay sobre datos grabados.
- Riesgo de seguridad en la deserialización: el artefacto se serializó con joblib (pickle) y solo debe cargarse con el código de servido de confianza de DrivePulseAI; no deben cargarse ficheros pickle o joblib no confiables.
- El estimador RUL de Oxford es una configuración algorítmica, no un modelo entrenado sobre mediciones agrupadas; el objetivo de primer cruce del 75% no está confirmado, solo dos celdas lo cruzan y no se ha establecido un rendimiento RUL con separación por celdas.
- Las salidas RUL son estimaciones proxy experimentales, no pronósticos fiables de vida útil de la batería.
- Licencia "other": es necesario revisar los términos concretos antes de cualquier uso, incluido el comercial, y mantener la atribución del dataset KIT (CC BY 4.0) y del Oxford Battery Degradation Dataset 1 (ODbL/DbCL, citas documentadas en `data/DATASET_ATTRIBUTION.md`).
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Sin descargas registradas y con un único like, no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/direkKakkar/DrivePulseAI
- Repositorio GitHub de DrivePulseAI: https://github.com/direkkakkar319-ops/DrivePulseAI
- Atribución de datasets: https://github.com/direkkakkar319-ops/DrivePulseAI/blob/main/data/DATASET_ATTRIBUTION.md
- KIT Automotive OBD-II Dataset (Marc Weber, 2023): https://doi.org/10.35097/1130
- Licencia CC BY 4.0 del dataset KIT: https://creativecommons.org/licenses/by/4.0/
- Oxford Battery Degradation Dataset 1: https://doi.org/10.5287/bodleian:KO2kdmYGg
