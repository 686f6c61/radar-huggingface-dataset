# balllvin/crystal-intra-1.0

## Resumen

Crystal Intra 1.0 es un modelo de forecasting de series temporales financieras intradía desarrollado por el usuario balllvin y publicado en Hugging Face. Deriva del modelo base mistralai/Timestral-5M y se distribuye en formato ONNX para su uso con onnxruntime. Su propósito es generar predicciones actualizadas cada cinco minutos durante una sesión bursátil completa: retorno del día, distribución del retorno de la próxima hora y cierre proyectado, junto con estimaciones de volatilidad realizada en cada horizonte.

El modelo se presenta explícitamente como un research release. Según la model card, sobre 24 instrumentos nuevos el modelo acierta la dirección en el 51,29% de los retornos no nulos a cinco minutos, y el experimento de entrada larga retardada arrojó -22,82 puntos básicos por operación simulada tras costes. Las señales de trading están desactivadas y no se reclaman beneficios en vivo. Su interés radica en la evaluación honesta y detallada de calibración de intervalos y errores frente a baselines naïf, algo poco habitual en modelos financieros publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de mistralai/Timestral-5M) |
| Parámetros totales | 9.010.096 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos cuantizados respecto al base según tag `base_model:quantized`) |
| Idiomas soportados | no disponible |
| Licencia | mistral-modified-mit (etiquetada como `other` en el Hub) |
| Formato de pesos | ONNX y safetensors |
| Librería | onnxruntime |
| Pipeline | time-series-forecasting |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna ni el proceso de entrenamiento. El modelo se construye sobre mistralai/Timestral-5M, un modelo base de aproximadamente 5 millones de parámetros según su nombre, y el checkpoint final tiene 9.010.096 parámetros en los metadatos del Hub, lo que sugiere cabezas o componentes adicionales sobre el backbone. Se distribuye una versión cuantizada en ONNX, coherente con el tag `base_model:quantized`.

La model card describe experimentos de ablación de entradas con pesos congelados sobre 33.752 ventanas horarias completas emparejadas: comparan el modelo completo frente a variantes sin momentum (sin resúmenes explícitos de retornos previos), sin contexto de mercado (sin barras sincronizadas de SPY) y con una sola sesión de historial. Los resultados muestran que el historial más largo reduce el error de volatilidad y mejora la distribución de retornos a una hora, mientras que el efecto sobre la dirección a cinco minutos es pequeño y su intervalo de confianza pareado incluye cero. El modelo predice distribuciones (pérdida pinball) y estima volatilidad realizada por horizonte.

## Capacidades

- Forecasting de series temporales financieras intradía con actualizaciones cada barra de cinco minutos.
- Predicción del retorno acumulado del día, del retorno de la próxima hora y del cierre proyectado.
- Estimación de intervalos de confianza (rango central del 80% para el cierre; cobertura del 90% reportada entre 88,63% y 90,15% según horizonte).
- Estimación de volatilidad realizada (RMS) en cada horizonte.
- Horizontes evaluados: 5, 15, 30 y 60 minutos, y hasta el cierre.
- Uso de contexto de mercado sincronizado (barras de SPY) e historial de sesiones previas.
- No dispone de generación de texto, código, tool calling ni capacidades multimodales: es un modelo puramente numérico de forecasting.
- Capacidades multilingües: no aplica / no disponible.

## Casos de uso

- Monitorización intradía de ETFs y acciones: el modelo actualiza cada cinco minutos la distribución del retorno de la próxima hora y el cierre proyectado, lo que permite a mesas de análisis seguir la evolución de la previsión a lo largo de la sesión con intervalos calibrados.
- Investigación cuantitativa y validación de baselines: los resultados publicados frente a baselines naïf (no-change, always-up) y frente a peers (Alpha, Beta, Perf/Vol) sirven como referencia reproducible para comparar nuevos modelos de forecasting.
- Gestión de riesgo basada en volatilidad: la estimación de volatilidad realizada por horizonte puede alimentar cálculos de VaR intradía o ajustes de tamaño de posición, aunque el propio autor advierte de que las señales de trading están desactivadas.
- Evaluación de calibración de intervalos: con coberturas del 90% cercanas al nominal (88,63%-90,15%), el modelo es útil para estudiar la fiabilidad de intervalos de predicción en datos financieros ruidosos.
- Integración en pipelines de datos con ONNX Runtime: al distribuirse en ONNX y ocupar 0,1 GB, puede desplegarse en entornos de baja latencia sin GPU de gran tamaño para inferencia por lotes sobre barras de cinco minutos.
- Análisis de sensibilidad a entradas: las ablaciones publicadas (sin momentum, sin contexto de mercado, una sola sesión) permiten a investigadores reproducir y extender estudios sobre qué información aporta valor predictivo real en horizontes cortos.
- Herramienta docente sobre límites de la predicción financiera: el caso documentado de -22,82 bp por operación tras costes es un ejemplo concreto para ilustrar por qué una precisión direccional del ~51% no genera rentabilidad neta.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 24 instrumentos nuevos (errores en log basis points; la dirección excluye resultados planos):

| Horizonte | Pronósticos | MAE mediana | MAE sin cambio | Dirección | Always up | Cobertura 90% |
|---|---:|---:|---:|---:|---:|---:|
| 5 min | 207.663 | 12,186 | 12,188 | 51,29% | 49,92% | 89,47% |
| 15 min | 202.245 | 20,506 | 20,503 | 50,65% | 49,94% | 89,92% |
| 30 min | 194.118 | 28,253 | 28,254 | 50,46% | 49,72% | 89,70% |
| 60 min | 177.864 | 38,556 | 38,544 | 50,01% | 49,43% | 90,15% |
| Hasta cierre | 207.652 | 63,267 | 63,142 | 49,48% | 47,62% | 88,63% |

Actualización de la previsión de cierre: sobre 204.944 pares adyacentes, el MAE de la estimación previa fue 63,899 bp y el de la actualizada 62,456 bp, con intervalo pareado del 95% de [-1,5503, -1,3359] bp; el 53,6% de las actualizaciones mejoraron.

Ablación de entradas (33.752 ventanas horarias emparejadas, pesos congelados):

| Configuración | MAE 5 min | Dirección 5 min | Pérdida de retorno | MAE volatilidad |
|---|---:|---:|---:|---:|
| Completa | 12,3593 | 51,24% | 19,1762 | 9,9582 |
| Sin momentum | 12,3594 | 51,03% | 19,1768 | 9,9584 |
| Sin mercado | 12,3608 | 51,26% | 19,1946 | 9,9825 |
| Una sesión | 12,3597 | 51,15% | 19,1902 | 10,0655 |

Comparaciones emparejadas (pérdida = doble de la pérdida pinball media):

| Panel | Peer | Orígenes | Pérdida 1.0 | Pérdida peer | Cambio, IC 95% | Vol MAE 1.0 | Vol MAE peer |
|---|---|---:|---:|---:|---:|---:|---:|
| Nuevos 24 | Alpha | 172.448 | 18,5743 | 18,6148 | [-0,0655, -0,0183] | 9,613 | 9,782 |
| Nuevos 24 | Beta | 172.448 | 18,5743 | 18,5973 | [-0,0471, +0,0019] | 9,613 | 9,815 |
| Adicionales 16 | Alpha | 38.694 | 18,2353 | 18,2608 | [-0,0492, -0,0014] | 9,563 | 9,699 |
| Adicionales 16 | Beta | 38.694 | 18,2353 | 18,2461 | [-0,0345, +0,0154] | 9,563 | 9,711 |
| Originales 65 | Alpha | 160.072 | 17,4737 | 17,4978 | [-0,0498, +0,0003] | 8,962 | 9,083 |
| Originales 65 | Beta | 160.072 | 17,4737 | 17,4924 | [-0,0405, +0,0048] | 8,962 | 9,144 |
| Originales 65 | Perf / Vol | 2.046 | 17,7849 | 18,5819 | [-1,0080, -0,5867] | 8,963 | 10,762 |

Precisión direccional por tamaño relativo de la previsión (|mediana| / RMS, resultados exploratorios):

| Ratio | Resultados | Dirección correcta | IC 95% |
|---|---:|---:|---:|
| Menos del 1% | 80.088 | 50,30% | 49,96% a 50,61% |
| 1% a menos del 2% | 47.297 | 51,16% | 50,77% a 51,57% |
| 2% a menos del 5% | 73.006 | 52,45% | 51,92% a 53,01% |
| 5% o más | 834 | 52,40% | 47,47% a 56,02% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 9.010.096 parámetros, el modelo en fp32 ocupa aproximadamente 36 MB y en fp16 unos 18 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- GPU recomendadas: no se especifican; el tamaño del modelo hace que cualquier GPU moderna sea suficiente y que la CPU sea una opción viable para inferencia por lotes.
- Despliegue: el formato publicado es ONNX con onnxruntime; los pesos safetensors también están en el repositorio. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card advierte de que el replay interactivo no simula la latencia del proveedor de datos.
- Tamaño del repositorio: 0,1 GB, lo que facilita el despliegue en entornos con recursos limitados.

## Comparativa con modelos similares

La model card compara el modelo con dos peers anonimizados (Alpha y Beta) y con una referencia Perf / Vol, sin identificar sus arquitecturas ni detalles. Los resultados emparejados se muestran en la tabla de benchmarks: frente a Alpha, la pérdida de Crystal Intra 1.0 es menor con intervalos de confianza que excluyen cero en los paneles de 24 y 16 instrumentos; frente a Beta, los intervalos incluyen cero en todos los paneles; frente a Perf / Vol, la mejora es clara (17,7849 frente a 18,5819). En MAE de volatilidad, el modelo supera a los tres peers en todos los paneles.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Crystal Intra 1.0 | 9.010.096 | no disponible | mistral-modified-mit | Hugging Face (ONNX, safetensors) |
| Alpha (peer anonimizado) | no disponible | no disponible | no disponible | no disponible |
| Beta (peer anonimizado) | no disponible | no disponible | no disponible | no disponible |
| Perf / Vol (baseline) | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de forecasting intradía en la documentación proporcionada.

## Limitaciones y advertencias

- Precisión direccional muy cercana al azar: 51,29% a cinco minutos y 49,48% hasta el cierre sobre retornos no nulos; el MAE a cinco minutos (12,186) es prácticamente idéntico al baseline sin cambio (12,188).
- El experimento de entrada larga retardada produjo -22,82 bp por operación simulada tras costes en 55 entradas; las señales de trading están desactivadas y no se reclaman beneficios en vivo.
- Los pronósticos se solapan en el tiempo, por lo que las métricas agregadas no son independientes.
- La cobertura del 90% es ligeramente inferior al nominal en algunos horizontes (88,63% hasta el cierre).
- Los resultados por ratio de tamaño de previsión son exploratorios, examinados después del scoring y sin papel en la selección del modelo; el bucket de ratio ≥5% tiene solo 834 resultados y su intervalo de confianza es amplio (47,47% a 56,02%).
- El replay interactivo usa observaciones históricas y no simula la latencia del proveedor de datos.
- Licencia mistral-modified-mit (etiquetada como `other` en el Hub): deben revisarse los términos del archivo LICENSE antes de cualquier uso comercial.
- Es un research release; no se documentan sesgos, idiomas (no aplica) ni límites de contexto.
- No se dispone de información sobre el proceso de entrenamiento, la composición del dataset ni posibles sesgos de los datos financieros utilizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/crystal-intra-1.0
- Dataset de benchmarks: https://huggingface.co/datasets/balllvin/crystal-intra-benchmarks
- Vídeo de actualizaciones: https://huggingface.co/balllvin/crystal-intra-1.0/resolve/main/assets/updates.mp4
- Replay interactivo (HTML descargable): https://huggingface.co/balllvin/crystal-intra-1.0/resolve/main/assets/Crystal.html?download=true
- Modelo base: https://huggingface.co/mistralai/Timestral-5M
- Licencia: https://huggingface.co/balllvin/crystal-intra-1.0/blob/main/LICENSE
