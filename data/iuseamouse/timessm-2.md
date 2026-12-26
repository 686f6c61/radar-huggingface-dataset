# IUseAMouse/TimeSSM-2

## Resumen
TimeSSM-2 es un modelo de prediccion de series temporales en modo zero-shot desarrollado por IUseAMouse, un autor individual sin adscripcion a laboratorio o empresa. Con 9,62 millones de parametros, aborda el pronostico multivariante con covarianzas: lee una serie junto a otras series del mismo item, covarianzas observadas hasta el origen del pronostico, covarianzas conocidas a lo largo del horizonte y acciones. La arquitectura combina capas de espacio de estados (state space) con atencion, y genera nueve cuantiles para cualquier horizonte en una sola pasada.

El modelo se entrena desde cero con contextos de hasta 32.768 puntos y horizontes de prediccion de hasta 720 puntos. En fev-bench (100 tareas) alcanza un skill SQL del 50,49 % y un skill MASE del 39,59 % frente a Seasonal Naive, lo que le situa en septima posicion de 55 entradas de la leaderboard publica y primero entre los modelos de menos de 10 millones de parametros. En GIFT-Eval (97 configuraciones) obtiene MASE 0,6901 y CRPS 0,4687 normalizados por seasonal naive.

Su relevancia actual radica en que demuestra que un modelo de ~10 M de parametros puede competir con sistemas de decenas o centenares de millones en prediccion zero-shot, con soporte nativo de covarianzas y con licencia Apache 2.0, lo que facilita su adopcion en entornos de produccion y en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | State space model (SSM) con atencion; tronco de capas SSM por fila univariante y lectura cruzada entre filas del mismo item en cada capa |
| Parametros totales | 9.622.576 (~9,62 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32.768 puntos de entrenamiento; horizonte de prediccion hasta 720 puntos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico de series temporales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | timessm |
| Pipeline | time-series-forecasting |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento
TimeSSM-2 es un modelo de espacio de estados hibrido con atencion. Cada fila (target) se procesa como una serie univariante a traves de un tronco de capas SSM y atencion; en cada capa, cada fila target lee las demas filas del mismo item en el mismo paso temporal. De este modo, una serie aislada se predice como lo haria un modelo univariante, mientras que en presencia de covarianzas el modelo aprovecha las interacciones entre series. La salida son nueve cuantiles para cualquier horizonte en una unica pasada, lo que permite pronosticos probabilisticos sin muestreo iterativo.

El entrenamiento se realizo desde cero por un autor individual. Se usaron contextos de hasta 32.768 puntos y se entreno para horizontes de hasta 720 puntos. No se dispone en la informacion proporcionada de detalles sobre el numero total de tokens o puntos de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF, DPO u otras tecnicas de ajuste por preferencias. La model card menciona un "rate knob" (control de tasa) y un mecanismo por el cual un target lee sus covarianzas, aunque no se detalla su implementacion interna en la informacion disponible.

## Capacidades
- Prediccion de series temporales en modo zero-shot, sin reentrenamiento por serie.
- Pronostico multivariante con covarianzas: otras series del mismo item, covarianzas observadas hasta el origen, covarianzas conocidas durante el horizonte y acciones.
- Prediccion probabilistica mediante nueve cuantiles generados en una sola pasada.
- Soporte de horizontes de prediccion de hasta 720 puntos y contextos de hasta 32.768 puntos.
- Funcionamiento tanto en modo univariante (serie aislada) como multivariante.
- Evaluado en fev-bench (100 tareas) y GIFT-Eval (97 configuraciones), cubriendo frecuencias de 10 segundos a anual.
- No dispone de capacidades de generacion de texto, codigo, vision, audio ni tool calling, al ser un modelo especifico de forecasting numerico.

## Casos de uso
- Pronostico de precios de electricidad: la model card muestra un pronostico real de precios de Nord Pool con covarianzas; el modelo puede incorporar variables exogenas conocidas en el horizonte (por ejemplo, calendario o previsiones de demanda) gracias al soporte de covarianzas conocidas a lo largo del horizonte.
- Prediccion de demanda energetica y electrica a escala horaria: los resultados en GIFT-Eval a frecuencia horaria (31 configuraciones, CRPS 0,412) lo hacen adecuado para planificacion de carga con contextos largos de hasta 32.768 puntos.
- Monitorizacion de infraestructura y almacenamiento: las configuraciones bitbrains en GIFT-Eval cubren series de almacenamiento y rendimiento; el modelo puede pronosticar metricas operativas a partir de series historicas y covarianzas del sistema.
- Meteorologia y energia solar: con configuraciones solar en GIFT-Eval, puede usarse para pronosticar produccion fotovoltaica aprovechando covarianzas como irradiancia o temperatura.
- Series de negocio a frecuencia diaria, semanal, mensual, trimestral y anual: los datos por tasa de muestreo muestran cobertura en todas esas frecuencias, util para planificacion financiera y de ventas con horizonte de hasta 720 puntos.
- Forecasting en entornos con recursos limitados: al tener 9,62 M de parametros y pesos safetensors en un repositorio de 0,1 GB, puede desplegarse en CPU o en GPU de consumo para pronosticos en tiempo real o por lotes.
- Evaluacion comparativa de modelos de series temporales: sirve como linea base zero-shot bajo licencia Apache 2.0 en pipelines de investigacion sobre fev-bench o GIFT-Eval.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados) en el model-index y la model card.

fev-bench (100 tareas). Skill = 1 menos la media geometrica del ratio frente a Seasonal Naive, en porcentaje. Mayor es mejor.

| Metrica | Todas (100) | Con covarianzas (42) | Conocidas en horizonte (30) | Sin covarianzas (58) |
|---|---|---|---|---|
| SQL skill | 50,49 | 52,30 | 52,66 | 49,14 |
| MASE skill | 39,59 | no disponible | no disponible | no disponible |

Comparativa en fev-bench (modelos de menos de 10 M de parametros):

| Modelo | Parametros | SQL skill | MASE skill |
|---|---|---|---|
| TimeSSM-2 | 9,62 M | 50,49 | 39,59 |
| ChakraTS-OS-10M | 10 M | 49,92 | 38,72 |
| PDM-Femto | 6 M | 47,90 | 36,60 |
| Timestral-5M | 5 M | 46,19 | 34,54 |
| TimeH2O-v1-tiny | 5,83 M | 45,49 | 33,26 |
| Toto-2.0-4m | 4 M | 40,71 | 28,04 |

Modelos mayores para contexto (SQL skill): ci-proto 51,51; TimeH2O-v1 50,83; Timestral-209M 50,39; PDM-Nano 50,33; TimesFM-3 48,99; Chronos-2 47,28; TiRex 42,58; TimesFM-2.5 42,20. El informe de Chronos-3 indica 49,9 para su variante Tiny (25 M) y 53,5 para Large, pero no aparece en la leaderboard.

GIFT-Eval (97 configuraciones, zero-shot). MASE y CRPS son medias geometricas del ratio frente a seasonal naive. Menor es mejor.

| Metrica | Valor |
|---|---|
| MASE | 0,6901 |
| CRPS | 0,4687 |

Comparativa en GIFT-Eval (menos de 10 M de parametros, resultados oficiales del 25 de diciembre de 2026):

| Modelo | Parametros | CRPS | MASE |
|---|---|---|---|
| ChakraTS-OS-10M | 10 M | 0,4613 | 0,6737 |
| PDM-Femto | 6 M | 0,4676 | 0,6843 |
| TimeH2O-v1-tiny | 5,83 M | 0,4683 | 0,6874 |
| TimeSSM-2 | 9,62 M | 0,4687 | 0,6901 |
| TimeSSM-10M | 9,98 M | 0,4763 | 0,6948 |
| Timestral-5M | 5 M | 0,4789 | 0,7049 |

Modelos mayores para contexto (CRPS): Chronos-3 Large 0,4299; PDM-Nano 0,4333; Chronos-3 Base 0,4354; TimeH2O-v1 0,4405; Timestral-209M 0,4460; TimesFM-3 0,4557; Chronos-3 Tiny 0,4606; Timestral-28M 0,4610; Chronos-2 0,4854; TiRex 0,4885; TimesFM-2.5 0,4903.

GIFT-Eval por tasa de muestreo (CRPS):

| Tasa | Configuraciones | CRPS |
|---|---|---|
| 10 segundos | 6 | 0,575 |
| 5 a 15 minutos | 30 | 0,473 |
| Horaria | 31 | 0,412 |
| Diaria | 15 | 0,413 |
| Semanal | 8 | 0,588 |
| Mensual | 5 | 0,653 |
| Trimestral | 1 | 0,735 |
| Anual | 1 | 0,764 |

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo tiene 9,62 M de parametros y el repositorio ocupa 0,1 GB; en precision completa (por ejemplo, float32) los pesos rondan 38 MB, y en float16 aproximadamente 19 MB. La VRAM real dependera de la longitud de contexto (hasta 32.768 puntos) y del tamano del batch, pero el peso de los parametros es minimo.
- GPU recomendadas: al ser un modelo de ~10 M de parametros, puede ejecutarse en cualquier GPU moderna, incluidas NVIDIA RTX 4090, A100 y H100, sin necesidad de estas ultimas. Tambien es viable en GPU de consumo de gama media y en CPU para contextos moderados.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU de consumo actual, y en muchos casos en CPU.
- Opciones de despliegue: el modelo usa la libreria `timessm` y el codigo esta disponible en el repositorio de GitHub del autor. No se dispone de informacion sobre integracion con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje. Tampoco se ha indicado soporte de cuantizacion.
- Latencia y throughput estimados: no disponibles. La model card no proporciona datos de latencia ni de rendimiento en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | fev-bench SQL skill | GIFT-Eval CRPS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TimeSSM-2 | 9,62 M | 32.768 / 720 | 50,49 | 0,4687 | Apache 2.0 | Hugging Face (IUseAMouse/TimeSSM-2) |
| ChakraTS-OS-10M | 10 M | no disponible | 49,92 | 0,4613 | no disponible | leaderboards publicas |
| PDM-Femto | 6 M | no disponible | 47,90 | 0,4676 | no disponible | leaderboards publicas |
| TimeH2O-v1-tiny | 5,83 M | no disponible | 45,49 | 0,4683 | no disponible | leaderboards publicas |
| Timestral-5M | 5 M | no disponible | 46,19 | 0,4789 | no disponible | leaderboards publicas |
| TimeSSM-10M (modelo previo) | 9,98 M | no disponible | no disponible | 0,4763 | Apache 2.0 (segun repositorio) | Hugging Face (IUseAMouse/timessm-10m) |

## Limitaciones y advertencias
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`) en el model-index.
- Modelo desarrollado por un autor individual sin proceso de revision por pares ni validacion externa conocida; conviene replicar los resultados antes de usarlo en produccion.
- Sesgos conocidos: no se ha documentado analisis de sesgos. En series temporales, el modelo puede heredar sesgos de los datos de entrenamiento no publicados.
- Riesgo de degradacion fuera de distribucion: el rendimiento es peor en frecuencias muy bajas (CRPS 0,735 en trimestral y 0,764 en anual) y en configuraciones de 10 segundos (0,575), segun los datos por tasa de muestreo.
- Algunas configuraciones de GIFT-Eval presentan MASE superior a 1 (por ejemplo, bizitobs_application/10S/long con 1,022), lo que indica casos donde el modelo no supera al baseline seasonal naive.
- La longitud de contexto de entrenamiento es de hasta 32.768 puntos y el horizonte de hasta 720; no se garantiza el rendimiento fuera de esos rangos.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los terminos del repositorio y del codigo asociado.
- El modelo es exclusivamente numerico y no procesa texto ni idiomas; no es adecuado para tareas de lenguaje.
- No se dispone de informacion sobre cuantizacion, latencia, throughput ni requisitos de memoria en produccion, lo que exige validacion propia antes del despliegue.

## Enlaces
- Hugging Face: https://huggingface.co/IUseAMouse/TimeSSM-2
- Codigo en GitHub: https://github.com/IUseAMouse/TimeSSM
- Modelo previo TimeSSM-10M: https://huggingface.co/IUseAMouse/timessm-10m
- Video explicativo: https://huggingface.co/IUseAMouse/TimeSSM-2/resolve/main/assets/timessm2_explainer.mp4
- Poster del video: https://huggingface.co/IUseAMouse/TimeSSM-2/resolve/main/assets/timessm2_explainer_poster.jpg
- Datasets de evaluacion mencionados: `autogluon/fev_bench` y `Salesforce/GiftEval`
