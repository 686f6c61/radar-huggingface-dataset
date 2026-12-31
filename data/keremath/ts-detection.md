# keremath/ts-detection

## Resumen

`ts-detection` es un sistema de modelos de aprendizaje profundo desarrollado por el usuario keremath (con contribuciones de Pınar Cemre Yazıcı en el pipeline de estacionalidad y en los modelos de eventos CNN–BiLSTM) para el análisis automático de series temporales univariantes. Dado un vector de entre 50 y 10.000 puntos, el sistema describe la serie: identifica su tipo base (estacionaria, tendencia determinista, tendencia estocástica o volatilidad), detecta eventos (anomalías puntuales, colectivas y contextuales, cambios de media, varianza y tendencia) con su localización temporal y decide si la serie es estacionaria.

La relevancia práctica del modelo reside en que empaqueta en un único repositorio de 0,3 GB tanto un ensemble de cinco redes U-Net 1D de 15,6 M de parámetros cada una (segmentación de eventos y tipo base) como una compuerta de estacionariedad basada en InceptionTime (tres clasificadores de 0,4 M de parámetros), además de seis modelos CNN–BiLSTM independientes de entre 32.000 y 94.000 parámetros. Todo ello se distribuye como pesos safetensors y se consume mediante el paquete Python `tsdetect`.

Se trata de un modelo de nicho, con 64 descargas y sin likes en el momento de redactar esta ficha, orientado a pipelines de monitorización y detección de anomalías más que a generación de texto. Su valor diferencial es que combina detección de eventos y diagnóstico de estacionariedad en una sola llamada, con opciones para sustituir el motor de eventos o añadir anomalías contextuales sin cambiar el resto del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de segmentación: 5 × U-Net 1D de 8 niveles (15,6 M de parámetros cada una); compuerta de estacionariedad: 3 × InceptionTime (0,4 M de parámetros cada uno); modelos de eventos alternativos: 6 × CNN–BiLSTM (32.000 a 94.000 parámetros cada uno) |
| Parametros totales | Aproximadamente 79,2 M en el sistema completo (5 × 15,6 M de las U-Net + 3 × 0,4 M de la compuerta); 1,9 M adicionales en los seis modelos CNN–BiLSTM |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No es un modelo de contexto de tokens: entrada de una serie univariante de 50 a 10.000 puntos de tiempo, a cualquier escala |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; la model card no documenta variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo numérico de series temporales; no procesa texto) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`unet_0.safetensors` a `unet_4.safetensors`, `gate_0.safetensors` a `gate_2.safetensors`, directorio `betise_event_models/`), más `config.json` con etiquetas, niveles de padding, umbrales por tipo de evento y los dos umbrales de la compuerta |

## Arquitectura y entrenamiento

El sistema tiene dos bloques entrenados. El primero es un ensemble de cinco redes U-Net 1D de ocho niveles que recibe la serie ya estandarizada (media y desviación estándar propias) y con padding de ceros más una máscara de validez; produce, para cada paso temporal, la probabilidad de cada tipo de evento (`point_anomaly`, `collective_anomaly`, `mean_shift`, `variance_shift`, `trend_shift`) y, para la serie completa, la probabilidad de cada tipo base (`stationary`, `deterministic_trend`, `stochastic_trend`, `volatility`). El segundo es una compuerta de estacionariedad formada por tres clasificadores InceptionTime que devuelven la probabilidad de que la serie sea estacionaria y esté libre de eventos.

Antes de la red de segmentación se ejecuta un paso de extracción de estacionalidad sin pesos entrenados (pipeline BeTiSe de Pınar Cemre Yazıcı), que busca periodos candidatos (7, 12, 24 y 52 por defecto, salvo que se especifiquen otros) y elimina la componente estacional. La decisión final es jerárquica: si la puntuación de la compuerta supera su umbral, la respuesta es "estacionaria, sin eventos"; en caso contrario se elige el tipo base más probable y se informa de un evento allí donde su probabilidad supera el umbral de su tipo. Los umbrales residen en `config.json`.

Los seis modelos CNN–BiLSTM alternativos (obra de Pınar Cemre Yazıcı) leen la serie tal como se entrega, con su propio preprocesamiento, y cubren los cinco tipos de evento más `contextual_anomaly`; no producen tipo base. El entrenamiento se realizó sobre un banco sintético generado con BeTiSe, usando 45 combinaciones de tipo base con hasta dos tipos de evento; las combinaciones no vistas llevan de tres a cinco eventos. No se documentan en la información disponible detalles sobre volumen de tokens, composición completa del dataset, ni si hubo etapas de ajuste fino con preferencias (RLHF/DPO), algo que en cualquier caso no aplica a un modelo numérico de este tipo.

## Capacidades

- Descripción del tipo base de una serie temporal univariante: estacionaria, tendencia determinista, tendencia estocástica o volatilidad.
- Detección de eventos con localización temporal: anomalía puntual, anomalía colectiva, cambio de media, cambio de varianza y cambio de tendencia.
- Detección opcional de anomalías contextuales mediante los modelos CNN–BiLSTM (`contextual=True`).
- Decisión explícita de estacionariedad con puntuación de confianza, disponible también de forma aislada mediante `StationarityClassifier`.
- Extracción automática de periodos estacionales (candidatos 7, 12, 24 y 52, configurables).
- Entrada de 50 a 10.000 puntos de tiempo a cualquier escala, con estandarización interna por serie.
- Dos umbrales de compuerta configurables (`"default"` a 0,95 y `"balanced"` a 0,48) o desactivación de la compuerta (`None`).
- No soporta tool calling, ni agentes, ni capacidades multilingües, ni visión o audio: es un modelo puramente numérico sobre series temporales.

## Casos de uso

- Monitorización de métricas de infraestructura: alimentar una serie de uso de CPU, latencia o memoria (con periodicidad horaria o diaria) y obtener automáticamente cambios de media o varianza para disparar alertas, aprovechando la entrada de hasta 10.000 puntos.
- Detección de anomalías en telemetría industrial: series de sensores de 50 a 10.000 lecturas que se clasifican entre anomalías puntuales y colectivas, con localización del tramo afectado (inicio y fin del evento).
- Control de calidad en series financieras o de ventas: identificar tendencias deterministas frente a estocásticas y cambios de tendencia para decidir si procede aplicar diferenciación o modelos ARIMA/Prophet antes del forecasting.
- Preprocesamiento automático para pipelines de forecasting: usar la salida `stationary` y `seasonal_periods` como paso previo que determine si una serie necesita diferenciación o desestacionalización antes de entrar en un modelo predictivo.
- Auditoría de datos de sensores en investigación: el modo `events="cnn_bilstm"` permite sustituir el motor de eventos por modelos ligeros (1,9 M de parámetros en total) y añadir anomalías contextuales sin cambiar el resto del sistema.
- Despliegue en el navegador o en entornos sin GPU: la compuerta de estacionariedad aislada pesa 5 MB, lo que permite clasificar estacionariedad en cliente o en servicios con recursos muy limitados; existe una demo web en ts-detect.com.
- Monitorización de series con estacionalidad conocida (por ejemplo, patrones semanales o diarios): la extracción de periodos candidatos 7, 12, 24 y 52 permite separar la componente estacional antes de detectar cambios.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a un banco sintético generado con BeTiSe y se expresan como coincidencia exacta y F1 de estacionariedad según la configuración de la compuerta:

| Configuracion de `gate_threshold` | Uso | Coincidencia exacta (combinaciones vistas) | F1 de estacionariedad (conjunto balanceado) |
|---|---|---|---|
| `"default"` (0,95) | Describir la serie | 0,790 | 0,921 |
| `"balanced"` (0,48) | Solo la respuesta de estacionariedad | 0,781 | 0,971 |
| `None` | Sin compuerta | 0,790 | 0,876 |

La compuerta aislada alcanza F1 0,970 con umbral 0,48. Los resultados de los modelos CNN–BiLSTM son reportados por su autora en `betise_event_models/README.md` y, según la propia model card, provienen de conjuntos de prueba y medidas distintas, por lo que no son comparables con los de la tabla anterior. No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros), que además no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 320 MB en disco (pesos safetensors del sistema completo); la inferencia sobre una serie de hasta 10.000 puntos con las cinco U-Net de 15,6 M de parámetros es viable en GPU de consumo, aunque no se publican cifras exactas de VRAM.
- La compuerta aislada (`StationarityClassifier`) descarga solo 5 MB y puede ejecutarse en CPU sin problemas.
- Los modelos CNN–BiLSTM suman 1,9 MB en total y son adecuados para entornos muy restringidos.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño (79,2 M de parámetros en el sistema completo) no se requieren aceleradores de datacenter como A100 o H100.
- Opciones de despliegue: paquete Python `tsdetect` (`pip install tsdetect`) con `Detector.from_pretrained("keremath/ts-detection")`; también hay un notebook de inicio rápido en Colab y una demo web en el navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `keremath/ts-detection` (sistema completo) | Ensemble U-Net 1D + InceptionTime | ~79,2 M | Serie de 50 a 10.000 puntos | Coincidencia exacta 0,790; F1 estacionariedad hasta 0,971 | No disponible | Hugging Face, PyPI (`tsdetect`), GitHub, demo web |
| `keremath/ts-detection` (CNN–BiLSTM) | 6 × CNN–BiLSTM | 1,9 M en total | Serie tal cual, con preprocesamiento propio | Reportado en `betise_event_models/README.md`, no comparable | No disponible | Incluido en el mismo repositorio y en Zenodo |
| Alternativas de detección de anomalías en series temporales | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría con datos verificables; la comparativa se limita a las dos configuraciones del propio sistema.

## Limitaciones y advertencias

- Solo admite series univariantes: no hay soporte documentado para series multivariantes ni para entradas de texto, imagen o audio.
- Rango de entrada restringido a entre 50 y 10.000 puntos de tiempo; las series más cortas o más largas quedan fuera de las especificaciones.
- Los resultados publicados proceden de un banco sintético generado con BeTiSe y de combinaciones vistas (45 combinaciones de tipo base con hasta dos eventos); el rendimiento en datos reales y en combinaciones no vistas (tres a cinco eventos) no está cuantificado en la información disponible.
- Los resultados del sistema completo y de los modelos CNN–BiLSTM no son comparables entre sí, según advierte la propia model card.
- Riesgo de falsos positivos y negativos en la detección de eventos dependiente de los umbrales de `config.json`; el umbral de la compuerta cambia el compromiso entre coincidencia exacta y F1 de estacionariedad.
- La licencia no está disponible, por lo que no puede confirmarse si el uso comercial está permitido; conviene consultar al autor antes de integrarlo en producción.
- No se documentan sesgos conocidos ni riesgo de alucinación en el sentido habitual de modelos generativos, pero sí la posibilidad de clasificaciones erróneas en series con estacionalidades fuera de los candidatos 7, 12, 24 y 52 si no se configuran periodos adicionales.
- El repositorio tiene un uso muy bajo (64 descargas, 0 likes) y fue creado el 25 de diciembre de 2026, por lo que la madurez y el soporte de la comunidad son limitados.
- El paso de extracción de estacionalidad no tiene pesos entrenados y depende de heurísticas de búsqueda de periodos candidatos.

## Enlaces

- Hugging Face: https://huggingface.co/keremath/ts-detection
- Código, scripts de entrenamiento y tests: https://github.com/KereMath/ts-detection
- Paquete Python: https://pypi.org/project/tsdetect/
- Demo web: https://www.ts-detect.com
- Notebook de inicio rápido en Colab: https://colab.research.google.com/github/KereMath/ts-detection/blob/main/notebooks/quickstart.ipynb
- Archivo Zenodo de los modelos de eventos CNN–BiLSTM: https://doi.org/10.5281/zenodo.25627752
