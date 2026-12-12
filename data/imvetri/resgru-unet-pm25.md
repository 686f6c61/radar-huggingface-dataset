# imvetri/resgru-unet-pm25

## Resumen

ResGRU-UNet es un modelo de predicción espacio-temporal de PM2.5 superficial desarrollado por imvetri para el reto ANRF AISEHack 2026 (Phase 2, Theme 2, IIT Delhi). Predice las próximas 16 horas de concentración de partículas PM2.5 a partir de las últimas 10 horas de observaciones meteorológicas y de calidad del aire, celda a celda, sobre una rejilla de 140 x 124 puntos que cubre India con una resolución aproximada de 25 km (7,06 a 38,00 N, 67,79 a 97,93 E).

El modelo combina un encoder convolucional residual con un GRU convolucional y un decoder tipo U-Net. Cada uno de los 16 pasos de predicción se genera iterando el GRU sobre el cuello de botella y decodificando con el U-Net, lo que permite mantener coherencia espacial entre horas. Se publican cinco redes entrenadas con semillas distintas (42, 1337, 1, 2 y 3) que se promedian en espacio de concentración, junto con 16 factores de calibración por horizonte.

Es relevante porque acompaña al estudio "Pipeline Over Backbone: A Controlled Study of Deep Networks for PM2.5 Forecasting Over India", que compara arquitecturas bajo un pipeline idéntico, y porque los pesos publicados son la versión sin fugas de datos (leak-free) tras una auditoría que detectó dos entradas que leían horas de validación en los runs originales. Los pesos están disponibles en safetensors y ONNX, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual (encoder) + ConvGRU + decoder U-Net |
| Parametros totales | 7.122.113 por red (5 redes en el ensemble) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 10 horas de entrada, 16 horas de prediccion |
| Tipos de cuantizacion | no disponible (pesos ONNX en float16, computo en float32) |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX, numpy (.npy, .npz) |

## Arquitectura y entrenamiento

La entrada son 20 canales durante 10 horas, apilados como 200 canales: los 9 campos meteorologicos y de PM2.5 (cpm25, q2, t2, u10, v10, pblh, psfc, swdown, rain), velocidad del viento, ventilacion, adveccion, tendencia de PM2.5, hora del dia (seno y coseno), anomalia diurna y 4 canales estaticos (latitud, longitud, climatologia de PM2.5 y dispersion de residuos STL). El encoder usa bloques convolucionales residuales de 64, 128 y 256 canales hasta un cuello de botella de 256 canales en resolucion 18 x 16. Un GRU convolucional itera 16 veces desde el cuello de botella, un paso por hora de horizonte, y cada paso se decodifica con un U-Net (128, 64, 32 canales) con conexiones skip del encoder. La salida es el ultimo log(1 + PM2.5) observado mas el cambio predicho por hora; la prediccion final es max(exp(salida) - 1, 0). Las cinco redes se promedian en espacio de concentracion y luego cada hora se multiplica por su factor de calibracion.

El entrenamiento usa datos de abril, julio, octubre y diciembre de 2016 de simulaciones horarias WRF-Chem del reto. La validacion es el ultimo 18% de cada mes tras un hueco de 12 horas (214 ventanas); el entrenamiento usa 2.257 ventanas. La funcion de perdida combina 0,40 Huber en espacio logaritmico, 0,25 SMAPE global, 0,15 SMAPE por episodio y 0,20 (1 - correlacion por episodio). Optimizador AdamW (lr 2,5e-4, weight decay 1e-4), schedule one-cycle, 16 epocas, batch 4, EMA 0,999; unas 53 minutos por semilla en una NVIDIA T4. Las estadisticas de normalizacion, la climatologia, la dispersion STL y las mascaras de episodios usan solo horas de entrenamiento.

## Capacidades

- Prediccion espacio-temporal de PM2.5 superficial a 16 horas de horizonte sobre una rejilla de 140 x 124 celdas.
- Entrada multivariante: 9 campos meteorologicos y de calidad del aire durante 10 horas.
- Generacion de mapas de concentracion por hora de horizonte (tensor de salida 16 x 140 x 124 en ug/m3).
- Ensemble de 5 redes con calibracion por horizonte para mejorar el benchmark score.
- Estimacion de la hora del dia a partir de radiacion solar y temperatura, o fijacion manual con `start_hour=`.
- Inferencia en CPU o GPU mediante `Forecaster`.
- Exportacion ONNX para ejecucion en navegador (demo en Hugging Face Spaces).
- No soporta tool calling, agentes, vision ni capacidades linguisticas: es un modelo numerico de series temporales.

## Casos de uso

- Prediccion operativa de calidad del aire: generar mapas horarios de PM2.5 a 16 horas para alertas sanitarias en India, usando las 10 horas previas de un modelo meteorologico como WRF-Chem.
- Investigacion en contaminacion atmosferica: comparar el efecto de distintas variables meteorologicas (viento, altura de capa limite, radiacion) sobre la dispersion de PM2.5 usando el modelo como banco de pruebas controlado.
- Validacion de pipelines de forecasting: el estudio asociado compara arquitecturas bajo un pipeline identico, por lo que el modelo sirve como referencia reproducible para evaluar cambios en preprocesado, perdida o calibracion.
- Integracion en sistemas de alerta temprana: el ensemble de 5 redes y la calibracion por horizonte permiten desplegar predicciones con un benchmark score de 0,8915 en test privado, adecuado para umbrales de aviso.
- Educacion y divulgacion: la demo ONNX en el navegador permite visualizar predicciones sin infraestructura GPU, util para talleres sobre modelos espacio-temporales.
- Analisis de episodios de contaminacion: la perdida incluye correlacion por episodio, de modo que el modelo esta optimizado para capturar la forma temporal de episodios, no solo la media.
- Reproducibilidad de retos: los pesos leak-free y el codigo permiten reproducir exactamente la prediccion de test enviada al reto AISEHack 2026.

## Benchmarks y rendimiento

El benchmark score es la media de (1 - SMAPE global / 2), (1 + correlacion por episodio) / 2 y (1 - SMAPE por episodio / 2), con pesos iguales en validacion. El test es el conjunto oculto de 2017 del reto (218 ventanas), puntuado por el servidor de evaluacion.

| Prediccion | Val score | Test (privado) | Test (publico) |
|:--|--:|--:|--:|
| seed 42 | 0,9178 | 0,8806 | 0,8941 |
| seed 1337 | 0,9155 | 0,8799 | 0,8946 |
| seed 1 | 0,9170 | 0,8811 | 0,8936 |
| seed 2 | 0,9177 | 0,8801 | 0,8945 |
| seed 3 | 0,9169 | 0,8795 | 0,8936 |
| ensemble de 5 semillas | 0,9200 | 0,8840 | 0,8972 |
| ensemble + calibracion | 0,9220 (in sample) | 0,8915 | 0,9051 |

En validacion, el ensemble de 5 semillas tiene MAE 6,34 ug/m3, RMSE 18,20 ug/m3 y R2 0,890. La calibracion mejora el benchmark score pero empeora MAE, RMSE y R2; el autor recomienda `calibrate=False` cuando se evaluan errores absolutos o cuadraticos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 7,1 M de parametros por red y 5 redes, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: NVIDIA T4 (usada en entrenamiento, 53 minutos por semilla), cualquier GPU con al menos 4 GB de VRAM; tambien funciona en CPU.
- Cabe en GPU consumer: si, en cualquier RTX o GTX con memoria suficiente para el tensor de entrada (10 x 140 x 124 x 9 campos).
- Opciones de despliegue: PyTorch (`model.py` con `Forecaster`), ONNX Runtime (carpeta `onnx/`), ejecucion en navegador via la demo de Hugging Face Spaces.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada/salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResGRU-UNet (este) | 7,1 M por red, 5 redes | 10 h entrada, 16 h salida | Rejilla 140 x 124, 9 campos | MIT | Hugging Face, Kaggle, ONNX |
| Alternativas del estudio "Pipeline Over Backbone" | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de especificaciones detalladas de los modelos comparados en el estudio asociado (arquitecturas alternativas evaluadas bajo el mismo pipeline). El paper y el repositorio de GitHub son la fuente para esa comparativa.

## Limitaciones y advertencias

- Entrenado solo con datos de 2016 (abril, julio, octubre, diciembre) de simulaciones WRF-Chem; la generalizacion a otros anos o a observaciones reales no esta validada.
- Los datos del reto no se incluyen; el ejemplo `example_input.npz` es climatologico, no un dia real.
- La calibracion por horizonte se ajusto en validacion (in sample) y mejora el benchmark score pero empeora MAE, RMSE y R2; no usarla si se evaluan errores absolutos.
- Los runs originales tenian fuga de datos en dos entradas (dispersion de residuos STL y mascaras de episodios); los pesos publicados son la version corregida, con puntuaciones ligeramente superiores a las originales.
- La hora del dia se estima a partir de radiacion solar y temperatura, lo que puede introducir error en condiciones nubosas o nocturnas; se puede fijar manualmente con `start_hour=`.
- Modelo numerico sin capacidades linguisticas, de vision ni de agente; no admite tool calling.
- No se han publicado datos de sesgo, robustez ante eventos extremos ni evaluacion fuera de la rejilla de India.
- Licencia MIT permite uso comercial, pero la calidad de las predicciones en produccion depende de la disponibilidad de las 9 variables de entrada con la resolucion y unidades del reto.

## Enlaces

- Hugging Face: https://huggingface.co/imvetri/resgru-unet-pm25
- Demo: https://huggingface.co/spaces/imvetri/pm25-forecast-india
- Paper y codigo: https://github.com/Vetri-78640/pm2.5-backbone-study-pipeline-over-backbone
- Modelo en Kaggle: https://www.kaggle.com/models/imvetri0/resgru-unet-pm25
