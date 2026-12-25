# keremath/ts-detection

## Resumen

`ts-detection` es un sistema de modelos entrenados por el usuario keremath (con contribuciones de Pınar Cemre Yazıcı en el pipeline de estacionalidad y los modelos CNN–BiLSTM) para describir series temporales univariantes: identifica el tipo base de la serie, detecta eventos (anomalías puntuales, colectivas, cambios de media, varianza y tendencia y, opcionalmente, anomalías contextuales), localiza cada evento y decide si la serie es estacionaria. No es un modelo generativo de texto sino un sistema de segmentación y clasificación sobre señales numéricas de 50 a 10.000 puntos y cualquier escala.

El repositorio agrupa dos conjuntos de modelos: un sistema por defecto formado por un ensamble de cinco U-Net 1D de 8 niveles (15,6 M parámetros cada uno, 320 MB en total) para segmentación de eventos y tipo base, más un ensamble de tres clasificadores InceptionTime (0,4 M parámetros cada uno, 5 MB) como puerta de estacionariedad; y seis redes CNN–BiLSTM independientes (entre 32.000 y 94.000 parámetros cada una, 1,9 MB en total), una por tipo de evento, que pueden sustituir la parte de eventos o añadir anomalías contextuales.

Es relevante porque cubre de forma conjunta tareas que habitualmente se abordan con modelos separados (detección de anomalías, change-point detection y test de estacionariedad) en un único pipeline con pesos en safetensors y una API de Python (`tsdetect`), con resultados publicados sobre un benchmark sintético generado con BeTiSe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema híbrido: ensamble de 5 U-Net 1D de 8 niveles (segmentación) + ensamble de 3 clasificadores InceptionTime (puerta de estacionariedad) + 6 redes CNN–BiLSTM opcionales (eventos) |
| Parametros totales | 15,6 M por U-Net (78 M en el ensamble de 5); 0,4 M por clasificador InceptionTime; 32.000 a 94.000 por red CNN–BiLSTM. Total del sistema: 320 MB de pesos (5 MB solo la puerta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como contexto de texto; entrada de 50 a 10.000 puntos por serie univariante |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | No aplica (modelo numérico sobre series temporales); no disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (`unet_0..4.safetensors`, `gate_0..2.safetensors`) + `config.json` |

## Arquitectura y entrenamiento

El pipeline consta de seis pasos: (1) extracción de estacionalidad con periodos candidatos 7, 12, 24 y 52 (pipeline BeTiSe, sin pesos entrenados), que elimina la componente estacional; (2) estandarización de la serie con su propia media y desviación típica y relleno con ceros más máscara de validez; (3) el ensamble de segmentación devuelve, por cada paso temporal, la probabilidad de cada tipo de evento y, para la serie, la probabilidad de cada tipo base; (4) la puerta de estacionariedad devuelve la probabilidad de que la serie sea estacionaria y libre de eventos; (5) si la puerta supera su umbral, la respuesta es "estacionaria, sin eventos"; en caso contrario se toma el tipo base más probable y se reporta un evento donde su probabilidad supera el umbral de su tipo; (6) con `events="cnn_bilstm"` los eventos provienen de las redes CNN–BiLSTM, que leen la serie tal cual con su propio preprocesado, y con `contextual=True` se añaden las anomalías contextuales que detectan.

El tipo base puede ser `stationary`, `deterministic_trend`, `stochastic_trend` o `volatility`; los tipos de evento son `point_anomaly`, `collective_anomaly`, `mean_shift`, `variance_shift`, `trend_shift` y opcionalmente `contextual_anomaly`. El entrenamiento se realizó sobre datos sintéticos generados con BeTiSe: 45 combinaciones de un tipo base con como máximo dos tipos de evento (las combinaciones no vistas en entrenamiento llevan de tres a cinco). No se indica en la información disponible el número de series de entrenamiento, la composición exacta del dataset ni el uso de RLHF/DPO (no aplica al ser un modelo discriminativo).

## Capacidades

- Clasificación del tipo base de una serie temporal univariante: estacionaria, tendencia determinista, tendencia estocástica o volatilidad.
- Detección y localización de anomalías puntuales y colectivas, con inicio, fin, ubicación y puntuación.
- Detección de cambios de media, de varianza y de tendencia (change-point detection).
- Detección opcional de anomalías contextuales mediante las redes CNN–BiLSTM (`contextual=True`).
- Decisión de estacionariedad mediante una puerta independiente (InceptionTime), con umbral configurable (`"default"`, `"balanced"` o `None`).
- Extracción automática de periodos estacionales (candidatos 7, 12, 24, 52, o personalizados).
- Entrada flexible: series de 50 a 10.000 puntos y cualquier escala (estandarización interna).
- Dos modos de inferencia de eventos intercambiables: segmentación U-Net (por defecto) o CNN–BiLSTM.
- No es un modelo de texto: no tiene tool calling, generación de código ni capacidades multilingües lingüísticas en el sentido habitual.

## Casos de uso

- Monitorización de infraestructura y telemetría: el modelo puede procesar series de métricas (CPU, memoria, latencia) de 50 a 10.000 puntos para identificar picos puntuales, anomalías colectivas y cambios de media o varianza, separando además la estacionalidad diaria o semanal con periodos candidatos 24 y 52.
- Detección de fraude en series de transacciones: las series de volumen o importe por cuenta pueden analizarse para localizar `point_anomaly` y `mean_shift`, con la puntuación de cada evento como criterio de alerta.
- Control de calidad industrial: sobre sensores de planta (temperatura, vibración, presión), el bloque `trend_shift` y `variance_shift` permite detectar deriva de proceso o degradación gradual, y la puerta de estacionariedad sirve como criba para no procesar series ya estables.
- Preprocesado para modelos de forecasting: la salida `stationary` y `seasonal_periods` permite decidir si una serie necesita diferenciación o desestacionalización antes de alimentar un modelo predictivo, integrable en un pipeline de Python con `StationarityClassifier`.
- Investigación y evaluación de métodos de detección de anomalías: al venir entrenado sobre un benchmark sintético BeTiSe con combinaciones vistas y no vistas documentadas (22.500 y 5.394 series de test, exact match 0,790 y 0,730), sirve como referencia reproducible para comparar detectores propios.
- Monitorización en salud o biomedicina: series de signos vitales con 50-10.000 muestras a escala arbitraria pueden analizarse con la estandarización interna y la detección de anomalías colectivas para señalar episodios anómalos sostenidos.
- Selección por modo ligero: con `events="cnn_bilstm"` las seis redes suman solo 1,9 MB, lo que permite despliegues con huella mínima donde el tipo base y la puerta se obtienen con el sistema por defecto y los eventos con el conjunto ligero.

## Benchmarks y rendimiento

| Test set | Series | Exact match | Base accuracy |
|---|---|---|---|
| Combinaciones vistas | 22.500 | 0,790 | 0,941 |
| Combinaciones no vistas | 5.394 | 0,730 | 0,969 |
| Combinaciones vistas, fresh | 22.500 | 0,789 | no disponible |
| Combinaciones no vistas, fresh | 5.397 | 0,742 | no disponible |

| `gate_threshold` | Uso | Exact match (combinaciones vistas) | F1 de estacionariedad (conjunto balanceado) |
|---|---|---|---|
| `"default"` (0,95) | Describir la serie | 0,790 | 0,921 |
| `"balanced"` (0,48) | Solo la respuesta de estacionariedad | 0,781 | 0,971 |
| `None` | Sin puerta | 0,790 | 0,876 |

La puerta sola alcanza F1 0,970 con umbral 0,48. La decisión de estacionariedad se evaluó sobre 22.000 series estacionarias libres de eventos y un número adicional de series cuya cifra queda truncada en la información disponible. Los resultados de los modelos CNN–BiLSTM los publica su autora en `betise_event_models/README.md`; la model card advierte de que provienen de conjuntos de test y métricas diferentes y no son comparables entre sí. La selección de red se hizo con el primer conjunto no visto tras observar sus resultados; los conjuntos "fresh" se usaron una sola vez.

## Requisitos de hardware

- VRAM estimada: el sistema completo pesa 320 MB en disco (78 M parámetros de U-Net + 1,2 M de la puerta); la inferencia cabe holgadamente en cualquier GPU consumer, y con `events="cnn_bilstm"` solo se añaden 1,9 MB de pesos.
- GPU recomendadas: no se especifica ninguna; por tamaño, cualquier GPU NVIDIA con transmisión de memoria suficiente para 320 MB (incluso GTX/RTX de gamas bajas) es apta; GPU de servidor (A100, H100) no son necesarias.
- Caber en consumer GPU: sí, en cualquier GPU consumer moderna y previsiblemente en CPU para el modo ligero; no se dan cifras de latencia en la información disponible.
- Opciones de despliegue: el paquete oficial es `pip install tsdetect` con la clase `Detector` y `StationarityClassifier`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| ts-detection (keremath) | U-Net 1D + InceptionTime + CNN–BiLSTM; estacionariedad, tipo base y 5-6 tipos de evento | Serie univariante de 50 a 10.000 puntos | No disponible | Hugging Face (keremath/ts-detection) y GitHub (KereMath/ts-detection) |
| Alternativas de la misma categoría | no disponible en la información proporcionada | no disponible | no disponible | no disponible |

No se dispone de datos sobre modelos comparables en la información proporcionada para establecer una comparativa numérica.

## Limitaciones y advertencias

- Ámbito univariante: solo procesa series de una variable; no cubre series multivariantes.
- Rango de longitud fijo: las series deben tener entre 50 y 10.000 puntos.
- Los periodos estacionales candidatos por defecto son 7, 12, 24 y 52; periodos distintos requieren indicarlos explícitamente.
- Los resultados publicados (exact match 0,790 en combinaciones vistas y 0,730 en no vistas, y hasta 0,742 en el conjunto fresh) proceden de un benchmark sintético BeTiSe; el rendimiento en series reales no está documentado en la información disponible.
- Los resultados del sistema por defecto y de los modelos CNN–BiLSTM no son comparables (conjuntos de test y métricas distintas), según advierte la propia model card.
- El umbral de la puerta altera el equilibrio entre exact match y F1 de estacionariedad (0,790/0,921 con `"default"` frente a 0,781/0,971 con `"balanced"`), por lo que hay que elegir según el uso.
- La licencia no está indicada: no puede asumirse su uso comercial sin consultar al autor.
- El repositorio registra 0 descargas y 0 likes en el momento de la información; no hay pipeline ni idiomas declarados, lo que sugiere un proyecto reciente (creado y actualizado el 2026-12-25) y sin validación comunitaria.
- Riesgo de alucinación: no aplica en sentido generativo; el riesgo es de falsos positivos o negativos en la detección de eventos, mitigable ajustando umbrales en `config.json`.
- No se documentan sesgos en el código ni en los datos, pero el entrenamiento sintético puede no reflejar la distribución de series reales de un dominio concreto.

## Enlaces

- Hugging Face: https://huggingface.co/keremath/ts-detection
- Repositorio de código, scripts de entrenamiento y tests: https://github.com/KereMath/ts-detection
- README de los modelos CNN–BiLSTM: `betise_event_models/README.md` dentro del repositorio
- Paper, blog o demo: no disponibles en la información proporcionada
