# jreed1701/deepnado

## Resumen

deepnado es un detector de tornados basado en un transformer espacio-temporal que opera sobre muestras de radar meteorológico WSR-88D level-II del benchmark TorNet (Veillette et al. 2025). Lo desarrolla el usuario jreed1701 y extiende la CNN original de TorNet añadiendo atención temporal entre cuatro volúmenes de radar consecutivos (15 minutos, del más antiguo al más reciente) para producir un mapa de verosimilitud y una probabilidad global de tornado.

El modelo tiene 5.555.905 parámetros y se distribuye en cinco variantes entrenadas con la misma receta y semillas aleatorias distintas; la versión por defecto (modelo 2) se eligió por mejor AUC-PD de validación. Es relevante porque demuestra que añadir atención espacio-temporal sobre las características de una CNN mejora la detección de tornados fuertes (EF2+) respecto al modelo de un solo fotograma, con un coste computacional moderado (unas 5,3 horas de entrenamiento por modelo en seis GTX 1070/1080).

No es un modelo de lenguaje: es un modelo de visión aplicado a radar polarimétrico, con entradas de tensor `[batch, time, tilt, az, rng]` y salida `[batch, 1, 8, 15]`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (bloques 1-3 con pesos compartidos por volumen) + transformer de 2 capas + bloque 4 CNN + cabeza de clasificación y máximo global |
| Parametros totales | 5.555.905 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana temporal de 4 volúmenes de radar, 15 min) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | AGPL-3.0-only |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo procesa cuatro volúmenes de radar consecutivos (15 minutos, ordenados del más antiguo al más reciente). Los bloques 1-3 de la CNN se aplican a cada volumen con pesos compartidos; a continuación, un transformer de 2 capas permite que las características del bloque 3 del volumen más reciente atiendan a los cuatro volúmenes; finalmente, el bloque 4, la cabeza y un máximo global convierten las características del volumen más reciente en una probabilidad de tornado. Las ramas residuales del transformer se inicializan a cero, de modo que el modelo arranca como la CNN de un solo fotograma y aprende a aprovechar la información temporal durante el entrenamiento.

Se entrenó sobre la partición de entrenamiento de TorNet (2013-2022), reservando un 10% de episodios de tormenta para validación. Optimizador AdamW con learning rate pico de 3e-4, warmup de una época y decaimiento coseno, weight decay 0.05, dropout 0.1, label smoothing 0.1, rotación aleatoria alrededor del radar de hasta ±24 bins de azimut, 10 épocas y 192 muestras por actualización (16 por GPU × 2 pasos acumulados × 6 GPU). El checkpoint elegido es la época con mejor AUC-PD de validación entre aquellas cuya brecha train-validación de AUC-PD es como máximo 0.05. El entrenamiento de cada modelo requirió unas 5,3 horas en seis GTX 1070/1080.

## Capacidades

- Detección de tornados a partir de muestras de radar WSR-88D level-II (TorNet).
- Clasificación binaria con mapa de verosimilitud `[batch, 1, 8, 15]` y probabilidad global `sigmoid(2 × max del mapa)`.
- Procesamiento de secuencias temporales de cuatro volúmenes de radar (15 minutos).
- Atención espacio-temporal entre volúmenes mediante transformer de 2 capas.
- Manejo de entradas multicanal polarimétricas y multi-tilt (canales primero).
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación en detección de tornados: sirve como línea base reproducible para comparar arquitecturas espacio-temporales frente a la CNN de TorNet en el benchmark público, con cinco semillas para estimar varianza.
- Prototipado de sistemas de alerta temprana: el mapa de verosimilitud y la probabilidad global permiten construir un pipeline de puntuación por episodio de tormenta que priorice casos para revisión humana, siempre con recalibración previa.
- Análisis retrospectivo de episodios severos: aplicar el modelo sobre archivos históricos de radar (2013-2022) para estudiar la evolución temporal de la probabilidad en tornados EF2+ y tornados en tierra durante toda la ventana de 15 minutos.
- Evaluación comparativa de arquitecturas: usar las cinco variantes publicadas para medir la sensibilidad a la semilla y validar metodologías de selección de checkpoint (mejor AUC-PD de validación con brecha train-val limitada).
- Detección de tornados fuertes en datos de radar: el modelo rinde especialmente en tornados EF2+ y en tornados en tierra durante toda la ventana, por lo que es adecuado para escenarios donde el objetivo es priorizar eventos de alta severidad.
- Integración en pipelines de investigación meteorológica: la API de Python (`deepnado` + `TornadoDataLoader`) permite cargar muestras TorNet con las cuatro tramas y obtener puntuaciones por lote en entornos de análisis con GPU consumer.
- Docencia y divulgación: ejemplo didáctico de cómo añadir atención temporal sobre una CNN con inicialización residual a cero, con código y paper públicos.

## Benchmarks y rendimiento

Resultados en la partición de test de TorNet (2013-2022), media ± desviación estándar sobre los cinco modelos:

| Vista | AUC | AUC-PD | Max CSI | Max ACC |
|---|---|---|---|---|
| NC (todos los nulos vs confirmados) | 0.889 ± 0.002 | 0.553 ± 0.010 | 0.354 ± 0.002 | 0.951 ± 0.001 |
| RC (celdas aleatorias vs confirmados) | 0.937 ± 0.002 | 0.787 ± 0.005 | 0.570 ± 0.010 | 0.952 ± 0.001 |
| WC (avisos vs confirmados) | 0.804 ± 0.005 | 0.585 ± 0.012 | 0.369 ± 0.005 | 0.880 ± 0.002 |

Resultados por modelo individual (vista NC):

| Modelo | Semilla | Época | Brecha train-val | Val AUC-PD | Test AUC-PD (NC) | Test AUC (NC) |
|---|---|---|---|---|---|---|
| 1 | 6 | 10 | 0.039 | 0.631 | 0.563 | 0.889 |
| 2 (por defecto) | 7 | 9 | 0.022 | 0.632 | 0.563 | 0.892 |
| 3 | 8 | 9 | 0.035 | 0.610 | 0.546 | 0.886 |
| 4 | 9 | 8 | 0.031 | 0.603 | 0.543 | 0.888 |
| 5 | 10 | 9 | 0.046 | 0.599 | 0.548 | 0.888 |

Referencia: la CNN publicada de TorNet obtiene AUC-PD de 0.529 ± 0.009 en todos-los-nulos, y la reimplementación de un solo fotograma de los autores obtiene 0.524 ± 0.008. Max CSI y Max ACC se calculan con el mejor umbral sobre el propio test, por lo que son optimistas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,5 M de parámetros en fp32 los pesos ocupan unos 22 MB, por lo que la memoria dominada por las activaciones de las muestras de radar es reducida y cabe holgadamente en GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el entrenamiento se realizó en GTX 1070/1080, lo que indica que la inferencia funciona en hardware consumer modesto.
- Cabe en GPU consumer: sí, en GTX 1070/1080 y superiores.
- Opciones de despliegue: PyTorch nativo mediante el paquete `deepnado` (`pip install git+https://github.com/deepnado/deepnado`) y carga de pesos con `safetensors`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de radar).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | AUC-PD (NC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deepnado (este modelo) | 5.555.905 | 4 volúmenes (15 min) | 0.553 ± 0.010 | AGPL-3.0-only | Hugging Face + GitHub |
| CNN TorNet publicada | no disponible | 1 volumen | 0.529 ± 0.009 | no disponible | benchmark TorNet |
| Reimplementación single-frame de los autores | no disponible | 1 volumen | 0.524 ± 0.008 | AGPL-3.0-only (código deepnado) | GitHub deepnado |

## Limitaciones y advertencias

- Las verosimilitudes no son probabilidades calibradas: la receta de entrenamiento (pesos de muestra 2.0 para tornados EF2+ y 0.5 para avisos, label smoothing 0.1) hace que salgan altas (media 0.131 en test, cuya tasa de tornados es 0.063). Recalibrar antes de interpretarlas como probabilidades.
- El modelo necesita los volúmenes anteriores de la misma tormenta; si se le da el historial de otra tormenta, puntúa muy por debajo de un modelo de un solo fotograma. Un sistema en tiempo real necesita un fallback para escaneos ausentes o desalineados.
- La mejora frente al modelo de un solo fotograma se concentra en tornados fuertes (EF2+) y en tornados en tierra durante toda la ventana de 15 minutos; los tornados débiles y los que se forman dentro de la ventana no se detectan con más frecuencia.
- Durante el desarrollo, las configuraciones se compararon con puntuaciones de test de una sola ejecución; los cinco modelos reportados no se compararon así.
- Es un modelo de investigación, no un sistema operativo de avisos.
- Licencia AGPL-3.0-only: impone obligaciones de copyleft sobre el código derivado, lo que puede restringir su uso en productos propietarios.
- El modelo se entrenó exclusivamente con datos TorNet (2013-2022); no hay evidencia de generalización a otras redes de radar, regiones o periodos.
- No se han publicado datos sobre sesgos, idiomas ni cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/jreed1701/deepnado
- Repositorio de código y paper: https://github.com/deepnado/deepnado
- Paper (PDF): https://github.com/deepnado/deepnado/blob/main/docs/paper/deepnado-temporal-paper.pdf
- Benchmark TorNet: https://github.com/mit-ll/tornet
- Cita de TorNet: Veillette, M. S., J. M. Kurdzo, P. M. Stepanian, J. Y. N. Cho, T. Reis, S. Samsi, J. McDonald, and N. Chisler, 2025: A benchmark dataset for tornado detection and prediction using full-resolution polarimetric weather radar data. *Artif. Intell. Earth Syst.*, **4**, e240006, https://doi.org/10.1175/AIES-D-24-0006.1
