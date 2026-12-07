# cisco-ai/cisco-time-series-model-1.5

## Resumen

Cisco Time Series Model 1.5 (CTSM 1.5) es un modelo fundacional de predicción de series temporales desarrollado por Cisco AI, orientado a datos de máquina como observabilidad, redes e infraestructura. Es la evolución de CTSM 1.0 y mantiene su diseño de contexto multirresolución, pero pone un énfasis explícito en las estructuras estacionales (patrones diarios, semanales y otros periodos) que aparecen en este tipo de telemetría. El modelo resuelve el problema de generar pronósticos probabilísticos zero-shot sin entrenamiento específico por serie, algo crítico en entornos de monitorización donde las métricas cambian constantemente.

Con 254.315.920 parámetros, el modelo es lo bastante compacto para desplegarse en infraestructura modesta, pero incorpora innovaciones de arquitectura pensadas para contexto largo y estacionalidad. Combina hasta 4.096 observaciones a la cadencia original con hasta 512 medias gruesas, y añade covariables de calendario (hora del día y día de la semana) alineadas con el contexto fino. La salida es una distribución de 15 cuantiles, lo que permite construir intervalos de predicción además del pronóstico puntual (mediana, cuantil 0,5).

Su relevancia actual radica en que supera a alternativas como Toto-2.0-313M, Chronos-2 y su predecesor CTSM-1.0 en los benchmarks internos de observabilidad (O11y y O11y-Seasonal) y en GIFT-Eval, con licencia Apache 2.0 y publicación de pesos en safetensors. La versión 1.5 se publicó en noviembre de 2026 y está disponible vía PyPI como `cisco-tsm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención axial, contexto multirresolución y cabecera de cuantiles |
| Parametros totales | 254.315.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 4.096 observaciones a cadencia original y hasta 512 medias gruesas (cada media cubre 60 observaciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

CTSM 1.5 es un transformer con atención axial que procesa el historial en dos vistas: una fina (observaciones a la cadencia original) y una gruesa (medias de 60 observaciones). Ambas vistas terminan en el mismo origen de pronóstico y pueden solaparse. La normalización en ejecución se calcula por resolución usando los parches hasta el parche actual, y la cabecera de pronóstico invierte esa normalización con las estadísticas del contexto fino final. El decodificador aplica 24 capas de atención temporal seguidas de una capa que permite a la fila de valores atender a las filas de calendario (hora del día y día de la semana). En modo solo valores, ambas filas de calendario se enmascaran.

La decodificación del horizonte usa una cabecera residual compartida sobre cuatro consultas aprendidas; cada consulta emite 15 cuantiles para 32 pasos futuros, lo que da 128 pasos por pasada del decodificador. Cuando se proporcionan marcas de tiempo, el modelo extrapola las características de calendario futuras a partir de las dos últimas observaciones. El entrenamiento emplea ciclos warmup-stable-decay (WSD) con planificación cuidadosa de datos, mezcla de datos con y sin marcas de tiempo (entrenamiento heterogéneo), más resoluciones del dominio de observabilidad y un conjunto más rico de generadores sintéticos centrados en estacionalidad. Algunos ciclos WSD usan generación adversarial de datos mediante muestreo multi-armed bandit (MAB). El pronóstico puntual es la mediana (cuantil 0,5).

En inferencia incorpora controles específicos: decodificación en tres rutas que comparten el primer bloque de 128 pasos y usan trayectorias de retroalimentación independientes P25, P50 y P75 para los bloques siguientes; ordenación de los 15 cuantiles en cada paso; recorte de pronósticos negativos a cero o redondeo a enteros cuando la serie observada cumple la condición; y equivarianza a inversión de signo activada por defecto (promedia pronósticos del historial original y negado con cuantiles complementarios), desactivable con `flip_equivariance=False`.

## Capacidades

- Pronóstico zero-shot de series temporales univariadas sin entrenamiento específico por serie.
- Pronóstico probabilístico: emite 15 cuantiles por paso, lo que permite intervalos de predicción además del valor puntual.
- Contexto largo multirresolución: hasta 4.096 observaciones finas más 512 medias gruesas.
- Modelado explícito de estacionalidad diaria y semanal mediante covariables de calendario.
- Modo solo valores (sin marcas de tiempo) o modo con reloj, configurable con `use_timestamps`.
- Extrapolación de características de calendario futuras a partir de las dos últimas marcas de tiempo observadas.
- Control de equivarianza a inversión de signo para pronósticos más estables.
- Recorte y redondeo automáticos según las características de la serie observada.
- No soporta tool calling, agentes, visión, audio ni capacidades lingüísticas: es un modelo numérico de forecasting.

## Casos de uso

- Monitorización de observabilidad: predecir métricas de latencia, errores o throughput en sistemas distribuidos para detectar desviaciones antes de que se conviertan en incidentes, aprovechando el contexto de hasta 4.096 observaciones y las covariables de calendario.
- Capacidad y planificación de red: pronosticar tráfico de interfaces, utilización de enlaces o consumo de ancho de banda con patrones diarios y semanales, usando el modo con marcas de tiempo para capturar la estacionalidad.
- Alertas proactivas con umbrales probabilísticos: emplear los cuantiles P25/P50/P75 para definir bandas de confianza y disparar alertas solo cuando la predicción exceda un umbral con probabilidad suficiente, reduciendo falsos positivos.
- Dimensionamiento de infraestructura: estimar demanda futura de CPU, memoria o almacenamiento a partir de telemetría histórica y planificar el escalado con antelación.
- Detección de anomalías: comparar la observación real con el intervalo de predicción; una desviación fuera de la banda cuantílica es candidata a anomalía, útil en seguridad y operaciones.
- Pronóstico de series financieras o de negocio con estacionalidad marcada (ventas diarias, picos semanales), en modo solo valores si no hay marcas de tiempo fiables.
- Integración en pipelines de MLOps: desplegar el modelo vía `cisco-tsm` en servicios de inferencia que reciban historiales y devuelvan pronósticos con cuantiles para dashboards o sistemas de decisión.

## Benchmarks y rendimiento

Resultados publicados en la model card (menor es mejor en MASE y CRPS):

| Benchmark | Modelo | MASE | CRPS |
|---|---|---:|---:|
| O11y | CTSM-1.5 | 0.298 | 0.019 |
| O11y | Toto-2.0-313M | 0.319 | 0.020 |
| O11y | CTSM-1.0 | 0.328 | 0.021 |
| O11y | Chronos-2 | 0.403 | 0.025 |
| O11y-Seasonal | CTSM-1.5 | 0.404 | 0.030 |
| O11y-Seasonal | Toto-2.0-313M | 0.427 | 0.031 |
| O11y-Seasonal | CTSM-1.0 | 0.500 | 0.037 |
| O11y-Seasonal | Chronos-2 | 0.503 | 0.037 |
| GIFT-Eval | CTSM-1.5 | 0.689 | 0.478 |
| GIFT-Eval | Chronos-2 | 0.698 | 0.485 |
| GIFT-Eval | Toto-2.0-313M | 0.703 | 0.481 |
| GIFT-Eval | CTSM-1.0 | 0.766 | 0.548 |

Notas de evaluación: los benchmarks O11y son internos, con datos fuera de dominio (ninguna parte de las series aparece en entrenamiento) y en el futuro (posteriores al periodo de entrenamiento). La estacionalidad se define mediante descomposición STL: una serie es estacional cuando la componente estacional explica una parte sustancial de su varianza, y O11y-Seasonal es el subconjunto así identificado. En GIFT-Eval se sigue el protocolo estándar y se usan marcas de tiempo cuando están disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 254 millones de parámetros en fp32 los pesos ocupan aproximadamente 1 GB, y en fp16/bf16 alrededor de 0,5 GB, más memoria para activaciones y contexto.
- GPU recomendadas: no se especifican en la model card; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM libre debería ser suficiente, incluidas consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de tarjetas modernas con 8 GB o más, dado el tamaño del modelo.
- Opciones de despliegue: paquete oficial `cisco-tsm` desde PyPI (Python 3.11 o superior), con builds de CPU y CUDA; el repositorio de GitHub incluye notebooks y configuración de serving. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MASE O11y | MASE GIFT-Eval | Licencia |
|---|---|---:|---:|---:|---|
| CTSM-1.5 | 254M | 4.096 obs. finas + 512 medias | 0.298 | 0.689 | Apache 2.0 |
| Toto-2.0-313M | 313M | no disponible | 0.319 | 0.703 | no disponible |
| Chronos-2 | no disponible | no disponible | 0.403 | 0.698 | no disponible |
| CTSM-1.0 | no disponible | no disponible | 0.328 | 0.766 | Apache 2.0 |

CTSM-1.5 lidera en MASE y CRPS tanto en O11y como en O11y-Seasonal y en GIFT-Eval frente a las tres alternativas comparadas. La ventaja es especialmente amplia en O11y-Seasonal, donde su predecesor y Chronos-2 quedan muy por detrás, lo que respalda el foco en estacionalidad de esta versión.

## Limitaciones y advertencias

- Modelo numérico de series temporales: no procesa texto, imágenes ni audio, y no soporta tool calling ni razonamiento multi-paso.
- Los benchmarks O11y son internos y no reproducibles públicamente; la evaluación externa se limita a GIFT-Eval.
- El rendimiento puede degradarse en series sin estacionalidad clara o con regímenes cambiantes no representados en entrenamiento.
- El uso de covariables de calendario requiere marcas de tiempo fiables o una hora de inicio y cadencia; en modo solo valores se pierde parte de la señal estacional.
- Riesgo de pronósticos poco calibrados en horizontes muy largos o series con huecos y valores atípicos.
- No se documentan sesgos específicos ni composición detallada del dataset de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las dependencias del paquete `cisco-tsm` y los términos de los datos de entrenamiento no publicados.
- La model card está incompleta en la información proporcionada (el ejemplo de código se corta), por lo que algunos detalles de uso pueden faltar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cisco-ai/cisco-time-series-model-1.5
- Modelo predecesor CTSM 1.0: https://huggingface.co/cisco-ai/cisco-time-series-model-1.0
- Repositorio GitHub (código, notebooks y serving): https://github.com/splunk/cisco-time-series-model
- Paquete PyPI: https://pypi.org/project/cisco-tsm/
- Artículo arXiv referenciado: arxiv:2511.19841
- PyTorch (instalación de wheels CPU/CUDA): https://pytorch.org/get-started/locally/
