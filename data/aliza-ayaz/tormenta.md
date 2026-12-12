# aliza-ayaz/tormenta

## Resumen

Tormenta es un modelo de regresión tabular basado en scikit-learn que predice el índice planetario Kp (escala 0-9, la medida estándar de perturbación geomagnética cada tres horas) a partir del viento solar medido aguas arriba de la Tierra. Lo desarrollan Syeda Aliza Ayaz y Husn ur Rehman en el marco del proyecto CT-378 de la NED University (otoño de 2026). No es un modelo de lenguaje ni una red neuronal profunda: es un conjunto de `HistGradientBoostingRegressor` acompañado de modelos cuantílicos q10/q90 con un margen conformal (CQR) que produce un intervalo de predicción del 80%.

Su relevancia radica en que no utiliza ningún índice geomagnético como entrada (ni Kp, ni Dst, ni AE), de modo que el nowcast no espera a los datos de magnetómetros y puede emitirse con el viento solar en tiempo casi real. El modelo se complementa con un pronosticador a 7 días de Ap diario y Kp máximo diario, emitido cada mañana mediante un job de GitHub Actions y evaluado contra datos de GFZ a medida que llegan.

El repositorio es de tamaño despreciable (0,0 GB), se distribuye como objeto serializado con `joblib` (scikit-learn 1.9.1) y también como arrays de numpy portables (`current_portable.npz`) cargables sin scikit-learn. La licencia no está declarada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de árboles (scikit-learn `HistGradientBoostingRegressor`), con modelos cuantílicos q10/q90 y margen conformal (CQR) |
| Parametros totales | No disponible (modelo de árboles; no aplica recuento de parámetros neuronales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular de 66 características por hora) |
| Tipos de cuantizacion | No disponible (no aplica; el modelo es un objeto `joblib` o arrays `.npz`) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | `joblib` (`models/current.joblib`) y arrays de numpy portables (`models/current_portable.npz`) |

## Arquitectura y entrenamiento

El modelo principal es un `HistGradientBoostingRegressor` de scikit-learn que opera sobre 66 características derivadas: magnitud del campo magnético interplanetario (IMF |B|), componentes Bx, By y Bz en coordenadas GSM, velocidad, densidad y temperatura del protón, flujo solar F10.7, además de características de física derivada, retardos (lags), medias móviles, posición dentro del bloque Kp de 3 horas y hora del día y del año. La predicción puntual se acompaña de dos modelos cuantílicos (q10 y q90) con un margen conformal CQR que garantiza la cobertura del intervalo del 80%.

Los datos de entrenamiento proceden de NASA OMNI2 horario desde 1998 hasta seis meses antes del Kp definitivo más reciente, con etiquetas del Kp definitivo de GFZ Potsdam. La selección de hiperparámetros se hizo con validación cruzada ordenada temporalmente en 1998-2016, validación en 2017-2019 y un único test final de 2020 a enero de 2026. El modelo se reentrena solo cuando una comprobación semanal de salud detecta degradación de la habilidad. Las entradas en vivo provienen del viento solar propagado de NOAA SWPC (1 minuto, desplazado temporalmente a la Tierra) y se promedian a horas como en OMNI.

El pronosticador a 7 días emplea 14 `HistGradientBoostingRegressor` (7 días de antelación × Ap y Kp máximo), un SARIMAX con la recurrencia de 27 días y F10.7 como entradas, y 7 `HistGradientBoostingClassifier` que dan P(día de tormenta, Kp máximo ≥ 5−) con umbrales ajustados para eventos raros. Las entradas son Ap y Kp máximo diarios pasados (últimos 7 días, medias), los valores 27/54/81 días antes de cada día objetivo (rotación solar), F10.7 y su media de 81 días (sin picos de fulguraciones) y la estación del año. Se entrenó con Kp/Ap diarios de GFZ Potsdam desde 1947-06-01 hasta 2026-06-30. ARIMA, SARIMA y Chronos (un transformer preentrenado) se probaron y no superaron la referencia de la media de 27 días.

## Capacidades

- Nowcast horario del índice Kp con intervalo de predicción del 80% a partir del viento solar en tiempo casi real.
- Predicción puntual del Kp sin depender de índices geomagnéticos como entrada, lo que permite emitir el nowcast antes de que lleguen los datos de magnetómetros.
- Pronóstico a 7 días de Ap diario y Kp máximo diario, con rangos del 80% y probabilidad de día de tormenta (Kp máximo ≥ 5−).
- Modo de entrada manual (`predict_steady`) que asume condiciones estables durante los 3 días previos, útil para escenarios hipotéticos.
- Carga portable sin scikit-learn mediante `src.portable.load_portable` sobre `current_portable.npz`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de regresión tabular específico de dominio.

## Casos de uso

- Monitorización de clima espacial en tiempo casi real: el modelo consume el viento solar propagado de NOAA SWPC cada minuto, lo promedia a horas y emite el Kp previsto con su intervalo, adecuado para paneles de situación en observatorios o centros de divulgación.
- Evaluación educativa de física solar-terrestre: al no usar índices geomagnéticos como entrada, sirve para estudiar la relación causal entre el viento solar y la perturbación geomagnética sin circularidad en las variables.
- Planificación de operaciones sensibles a la ionosfera: con el pronóstico a 7 días de Ap y Kp máximo, equipos de comunicaciones HF o de posicionamiento GNSS pueden anticipar ventanas de mayor degradación con días de antelación.
- Alertas tempranas de tormentas geomagnéticas: el clasificador de P(día de tormenta) con umbrales ajustados para eventos raros permite activar protocolos cuando la probabilidad supera un umbral operativo, asumiendo la tasa de falsos positivos documentada.
- Análisis retrospectivo de eventos: la API `predict_steady` permite simular condiciones de viento solar sostenidas y comparar la respuesta del modelo con observaciones históricas de Kp para validar la física subyacente.
- Integración en pipelines de investigación: el joblib y el `.npz` portable se cargan en scripts de Python 3.12 con versiones fijas de paquetes, lo que facilita reproducir el nowcast en cuadernos de análisis o en un servicio interno.
- Docencia y proyectos académicos: la estructura modular (punto, cuantiles, conformal, forecaster) sirve como ejemplo completo de regresión tabular con intervalos calibrados y validación temporal estricta.

## Benchmarks y rendimiento

Resultados del test de 2020 a enero de 2026 (52.848 horas, incluye la tormenta G5 de mayo de 2024):

| Métrica | Tormenta | Baseline de persistencia |
|---|---|---|
| RMSE | 0,573 | 0,862 |
| MAE | 0,437 | 0,643 |
| R² | 0,808 | 0,566 |
| RMSE en horas de tormenta (Kp ≥ 5−) | 0,846 | 1,368 |
| Cobertura del intervalo del 80% | 80,8% | — |

Resultados del pronosticador a 7 días (2020-01-01 a 2026-06-30, 2.379 días de emisión, puntuado una sola vez):

| RMSE de Ap | Día 1 | Día 3 | Día 7 |
|---|---|---|---|
| HistGB | 10,78 | 11,91 | 12,01 |
| Pronóstico oficial de NOAA SWPC | 10,89 | 11,90 | — |
| Media de 27 días (referencia) | 12,27 | 12,45 | 12,48 |

Habilidad frente a la media de 27 días: +0,10 de media en los días 1-7; a la par con NOAA en los días 1-3. Los rangos del 80% contienen el Ap observado en el 80-81% de los días en todos los plazos. La alerta de tormenta alcanza una habilidad de Heidke de 0,19-0,34 en todos los plazos, captura el 24-47% de los días de tormenta y emite entre 6 y 7 de cada 10 avisos falsos.

## Requisitos de hardware

- El modelo es un objeto `joblib` de scikit-learn de tamaño despreciable (repo de 0,0 GB); la inferencia corre en CPU sin GPU.
- No requiere VRAM dedicada; basta con memoria RAM para cargar el bundle y los arrays de numpy portables.
- Cabe en cualquier equipo de consumo, incluidos portátiles modestos y entornos de CI.
- Despliegue mediante Python 3.12 con las versiones exactas de `requirements.txt`, o bien con `current_portable.npz` y `src.portable.load_portable` sin scikit-learn.
- Latencia y throughput no publicados; al ser gradient boosting sobre 66 características, la inferencia por hora es de orden de milisegundos en CPU.
- El pronosticador a 7 días se ejecuta como job de GitHub Actions diario, sin necesidad de infraestructura dedicada.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tormenta | Gradient boosting tabular + SARIMAX + clasificador | Viento solar (sin índices geomagnéticos) | RMSE Kp 0,573; RMSE Ap día 1 10,78 | No disponible | Hugging Face y GitHub |
| NOAA SWPC (pronóstico oficial) | Servicio operativo | Múltiples fuentes | RMSE Ap día 1 10,89; día 3 11,90 | No aplica | Servicio público |
| Media de 27 días | Referencia estadística | Ap/Kp pasados | RMSE Ap día 1 12,27; día 7 12,48 | No aplica | Referencia |
| Chronos | Transformer preentrenado de series temporales | Series históricas | No superó la media de 27 días en la validación del autor | No disponible | Hugging Face |

No se dispone de comparación con otros modelos de nowcast de Kp basados en viento solar en la información proporcionada.

## Limitaciones y advertencias

- No es un servicio operativo de alerta: el propio autor lo destina a educación y conciencia situacional, y recomienda NOAA SWPC o GFZ para uso operativo.
- Las tormentas grandes se subestiman: alrededor de −0,6 Kp de media en horas G3+, porque son raras en los datos de entrenamiento.
- Los comienzos súbitos aparecen con 1-2 horas de retraso dentro del bloque Kp de 3 horas.
- El plazo de antelación del nowcast es como máximo de aproximadamente 1 hora, el tiempo de viaje del viento solar desde L1 hasta la Tierra.
- Las entradas manuales de `predict_steady` asumen condiciones estables durante los 3 días previos, ya que el modelo usa retardos y medias de 24 horas.
- En el pronosticador a 7 días, las tormentas causadas por erupciones solares súbitas (como la supertormenta de mayo de 2024) no pueden preverse solo con valores pasados: su inicio se pierde y el riesgo solo sube cuando la tormenta ya ha comenzado.
- La alerta de tormenta tiene una tasa alta de falsos positivos (6-7 de cada 10 avisos) y captura menos de la mitad de los días de tormenta.
- La licencia no está declarada, por lo que el uso comercial queda sin marco legal explícito hasta que el autor la concrete.
- Requiere Python 3.12 y las versiones exactas de los paquetes de `requirements.txt`; el modelo es un objeto serializado de scikit-learn 1.9.1 y puede romperse con otras versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aliza-ayaz/tormenta
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/aliza-ayaz/tormenta
- Demo en Streamlit: https://tormenta.streamlit.app/
- Repositorio de código: https://github.com/Syeda-Aliza-Ayaz/Tormenta
