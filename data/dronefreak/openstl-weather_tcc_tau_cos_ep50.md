# dronefreak/OpenSTL-weather_tcc_tau_cos_ep50

## Resumen

OpenSTL-weather_tcc_tau_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el metodo TAU (Temporal Attention Unit) dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. El modelo resuelve una tarea concreta de prediccion meteorologica: dado un horizonte de 12 horas de cobertura nubosa total (total cloud cover), predecir las 12 horas siguientes sobre una rejilla global de 5.625 grados (32 x 64 celdas). No es un modelo de lenguaje: es un modelo de vision por video aplicado a campos atmosfericos.

El repositorio es un espejo no oficial del checkpoint original `weather_tcc_tau_cos_ep50.pth` publicado en la release `weather-5-625-weights` de GitHub, convertido a safetensors con verificacion bit a bit y acompanado de un `config.json` con los hiperparametros registrados y un cargador (`openstl_hub.py`). El modelo tiene 12,22 millones de parametros y una huella de repo de 0,1 GB.

Su relevancia es practica para quien trabaja en nowcasting meteorologico con datos ERA5/WeatherBench: ofrece un baseline reproducible, de licencia Apache-2.0, que cabe en cualquier GPU consumer y sirve como punto de comparacion frente a arquitecturas mas grandes (SimVP, PredRNN, SwinLSTM) en la misma tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAU (Temporal Attention Unit), red convolucional espacio-temporal con atencion temporal |
| Parametros totales | 12.228.257 (12,22 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 12 pasos temporales (12 x 1 x 32 x 64) |
| Tipos de cuantizacion | no disponible (checkpoint en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |

## Arquitectura y entrenamiento

TAU es una arquitectura de prediccion espacio-temporal presentada por el mismo grupo en CVPR 2023. Combina un extractor espacial convolucional con una unidad de atencion temporal que agrega informacion de los fotogramas pasados antes de decodificar los futuros. La entrada y la salida tienen la misma forma, 12 x 1 x 32 x 64 (12 pasos, 1 canal, 32 x 64 de rejilla), lo que la hace adecuada para pronostico autorregresivo por bloques de 12 horas.

El entrenamiento se realizo durante 50 epocas con un schedule de coseno sobre WeatherBench 5.625 grados (Rasp et al., JAMES 2020), es decir, ERA5 reanalisis del Copernicus Climate Change Service remuestreado a esa rejilla. La variable objetivo es la cobertura nubosa total. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset, ni si hubo etapas de ajuste fino adicionales. El checkpoint se sirve con los hiperparametros registrados en el log de entrenamiento y el cargador reconstruye el modelo de forma estricta con OpenSTL v0.3.0.

## Capacidades

- Prediccion espacio-temporal de campos de cobertura nubosa total a 5.625 grados de resolucion.
- Pronostico de 12 horas a partir de 12 horas de observaciones, con salida de la misma forma que la entrada.
- Inferencia sobre rejillas globales de 32 x 64 celdas, un canal por variable.
- Ejecucion en CPU verificada (forward pass estricto) y en GPU mediante PyTorch.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras modalidades fuera del campo numerico.

## Casos de uso

- Baseline de nowcasting de nubosidad: usar el modelo como referencia minima en experimentos de prediccion de cobertura nubosa a 12 horas sobre WeatherBench, comparando MSE, MAE y RMSE frente a arquitecturas mas pesadas.
- Prototipado rapido en investigacion: al ocupar 12,22 M de parametros y 0,1 GB, permite iterar en un portatil con GPU consumer sin infraestructura dedicada.
- Validacion de pipelines de datos ERA5: el modelo sirve para comprobar que el preprocesado (remuestreo a 5.625 grados, normalizacion a [0, 1], ventanas de 12 pasos) esta bien construido antes de escalar a modelos mayores.
- Ensenanza y divulgacion: ejemplo autocontenido de prediccion espacio-temporal con OpenSTL, con cargador incluido y pesos en safetensors para inspeccion.
- Generacion de pronosticos de nubosidad para estudios de radiacion solar: la cobertura nubosa a 12 horas es una variable de entrada en modelos de irradiancia; este checkpoint puede alimentar esos calculos en un prototipo.
- Pruebas de integracion en produccion ligera: con 6,70 GFLOPs y 511 FPS declarados, puede ejecutarse en servicios de inferencia por lotes sin GPU dedicada.
- Comparacion de metodos dentro de OpenSTL: sirve para reproducir la tabla del benchmark en la configuracion de 50 epocas y coseno.

## Benchmarks y rendimiento

Datos de la model card (procedentes de la documentacion de OpenSTL, no re-medidos en este espejo):

| Configuracion | Parametros | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas, schedule coseno | 12,22 M | 6,70 G | 511 | 0,04723 | 0,14604 | 0,21733 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos en esta misma ficha; la model card remite a la documentacion de OpenSTL para el resto de la tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para un lote pequeno; el checkpoint pesa 0,1 GB y la activacion es minima.
- GPU recomendadas: cualquier GPU con soporte CUDA moderna; no requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso una GPU integrada son suficientes.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: PyTorch nativo con el cargador `openstl_hub.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 511 FPS y 6,70 GFLOPs declarados en la model card; el forward pass en CPU esta verificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL TAU (este) | 12,22 M | 12 -> 12 pasos, 32 x 64 | Cobertura nubosa WeatherBench 5.625 | Apache-2.0 | Hugging Face (espejo) |
| Otros metodos OpenSTL (SimVP, PredRNN, SwinLSTM) | no disponible en esta ficha | misma ventana en el benchmark | misma tarea | Apache-2.0 | release `weather-5-625-weights` |
| Modelos de prediccion meteorologica de gran escala (FourCastNet, Pangu-Weather) | no disponible en esta ficha | resoluciones y variables distintas | prediccion global multi-variable | varía | varía |

La comparacion cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; la model card remite a la tabla completa de OpenSTL.

## Limitaciones y advertencias

- Modelo de proposito muy especifico: solo predice cobertura nubosa total a 5.625 grados; no es reutilizable para otras variables sin reentrenamiento.
- Resolucion gruesa (32 x 64 celdas globales): no apta para prediccion local o regional de alta resolucion.
- Horizonte fijo de 12 horas por bloque; los pronosticos mas largos requieren encadenamiento autorregresivo y acumulan error.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL, que pueden solicitar cambios o retirada.
- Las metricas no se han re-evaluado en este repositorio; proceden de la documentacion de OpenSTL.
- Los datos de entrenamiento (ERA5, Copernicus Climate Change Service) tienen sus propias condiciones de licencia, que pueden restringir algunos usos aunque el codigo sea Apache-2.0.
- Riesgo de alucinacion en el sentido de predicciones fisicamente inconsistentes fuera del dominio de entrenamiento; no hay garantias de calibracion.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a regimenes climaticos extremos.
- No dispone de soporte multilingue ni de texto: cualquier uso fuera de campos numericos es inadecuado.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_tcc_tau_cos_ep50
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del codigo OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
