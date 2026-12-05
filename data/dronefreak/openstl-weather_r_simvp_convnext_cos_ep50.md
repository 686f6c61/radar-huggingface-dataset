# dronefreak/OpenSTL-weather_r_simvp_convnext_cos_ep50

## Resumen

OpenSTL-weather_r_simvp_convnext_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado sobre el benchmark WeatherBench para la variable de humedad relativa a resolucion de 5.625 grados. No es un modelo de lenguaje: se trata de una red convolucional SimVP con backbone ConvNeXt que aprende a predecir las siguientes 12 horas de un campo atmosferico a partir de las 12 horas previas. Lo publica el usuario dronefreak como espejo no oficial del checkpoint original `weather_r_simvp_convnext_cos_ep50.pth` de la release `weather-5-625-weights` del proyecto OpenSTL (CAIRI AI Lab, Westlake University).

El modelo resuelve un problema concreto de forecasting meteorologico a corto plazo sobre rejillas ERA5 de baja resolucion (32 x 64 celdas). Con 10.087.585 parametros y un coste de 5.66 GFLOPs por muestra, es un modelo muy ligero pensado para investigacion y comparacion de metodos de prediccion espacio-temporal, no para operacion meteorologica real.

Es relevante ahora porque forma parte del ecosistema OpenSTL, un benchmark NeurIPS 2023 D&B que estandariza la evaluacion de metodos de video prediction aplicados a clima. La ficha sirve para quien necesite reproducir resultados de SimVP+ConvNeXt en WeatherBench sin depender de los ficheros `.pth` originales, con pesos en safetensors y un loader listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con backbone ConvNeXt (red convolucional espacio-temporal) |
| Parametros totales | 10.087.585 (10.09M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 frames de entrada (12 h) y 12 de salida (12 h) |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch `.pth` original |
| Entrada / salida | tensores 12 x 1 x 32 x 64 (T x C x H x W) |
| Resolucion de rejilla | 5.625 grados (32 x 64 celdas) |
| FLOPs | 5.66G por muestra |
| FPS | 689 |
| Epocas de entrenamiento | 50, con schedule coseno |

## Arquitectura y entrenamiento

SimVP es un modelo de prediccion de video puro-convolucional que sustituye el encoder-decoder con mecanismos de atencion por un encoder, un traductor y un decoder convolucionales. En esta variante el backbone es ConvNeXt, lo que aporta bloques residuales con convoluciones depthwise y normalizacion LayerNorm, mas modernos que los bloques VGG-style del SimVP original. El modelo opera sobre secuencias de 12 frames de un unico canal (humedad relativa) en una rejilla de 32 x 64 y produce 12 frames futuros.

El entrenamiento se realizo durante 50 epocas con schedule coseno sobre WeatherBench, un dataset de reanalisis ERA5 regrillado por Rasp et al. (JAMES 2020) y distribuido por el Copernicus Climate Change Service. No se documenta en la model card el numero exacto de tokens ni la composicion detallada del split, mas alla de la tarea 12 a 12 horas. No hay RLHF ni DPO: es un modelo de regresion supervisada con perdida MSE. La innovacion tecnica es la combinacion SimVP + ConvNeXt dentro del benchmark OpenSTL, que permite comparar metodos espacio-temporales bajo un protocolo comun.

## Capacidades

- Prediccion espacio-temporal de campos de humedad relativa: dado un tensor de 12 frames, genera los 12 siguientes.
- Forecasting meteorologico a corto plazo (12 h) sobre rejilla de 5.625 grados.
- Inferencia rapida: 689 FPS segun la documentacion de OpenSTL.
- Carga estricta en OpenSTL v0.3.0 con verificacion bit-exacta del round trip safetensors.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras modalidades fuera del campo atmosferico 2D.

## Casos de uso

- Reproduccion de benchmarks academicos: cargar el checkpoint con `openstl_hub.py` y evaluar MSE/MAE/RMSE sobre el split de test de WeatherBench para comparar con otros metodos de OpenSTL.
- Baseline en investigacion de prediccion espacio-temporal: usar los 10.09M parametros y 5.66 GFLOPs como referencia ligera frente a modelos mas pesados (Transformers, SSM) en experimentos de ablacion.
- Prototipado de pipelines de nowcasting: integrar la prediccion de humedad relativa a 12 h en un flujo de demostracion para validar preprocesado ERA5 y visualizacion de campos.
- Docencia y divulgacion: el modelo cabe en CPU y permite explicar paso a paso como funciona un predictor convolucional de video aplicado a clima.
- Generacion de GIFs comparativos ground truth vs prediccion: util para articulos y presentaciones sobre metodos de forecasting.
- Test de infraestructura de inferencia: por su tamano minimo (0.1 GB de repo) sirve para validar entornos PyTorch, timm y safetensors antes de desplegar modelos mayores.
- Fine-tuning sobre otras variables o resoluciones: al ser Apache-2.0 y pequeno, es un punto de partida razonable para adaptar SimVP+ConvNeXt a otros campos de ERA5.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epoch | 10.09M | 5.66G | 689 | 33.179 | 3.928 | 5.760 |

No se han publicado en la informacion disponible comparaciones numericas con otros checkpoints de OpenSTL para esta misma variable.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para un batch de 1 (10.09M parametros y activaciones de 12 x 1 x 32 x 64).
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GTX 1650 son suficientes.
- Cabe en GPU consumer y en CPU: el forward pass esta verificado en CPU con OpenSTL v0.3.0.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: 689 FPS segun la documentacion de OpenSTL; el rendimiento real dependera del hardware y del batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP+ConvNeXt (este) | 10.09M | 12 h a 12 h, rejilla 32 x 64 | Humedad relativa WeatherBench 5.625 grados | Apache-2.0 | Hugging Face (espejo no oficial) |
| Otros checkpoints OpenSTL WeatherBench | no disponible | 12 h a 12 h | Distintas variables y metodos | Apache-2.0 | Release `weather-5-625-weights` en GitHub |
| SimVP original (paper 2022) | no disponible | variable | Video prediction generico | no disponible | Repositorio oficial |

No se dispone de datos numericos de modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un asistente: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- Predice una unica variable (humedad relativa) a una resolucion muy baja (5.625 grados); no sirve para prediccion operativa real.
- Horizonte fijo de 12 horas; no admite ventanas de contexto variables sin reentrenamiento.
- Riesgo de error acumulado: los campos predichos pueden desviarse rapidamente de la realidad en regimenes no vistos durante el entrenamiento.
- Los datos de entrenamiento (ERA5) tienen su propia licencia de Copernicus, que puede restringir ciertos usos comerciales aunque los pesos sean Apache-2.0.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas por el publicador del espejo.
- Requiere dependencias especificas (`timm<=0.6.11`, OpenSTL v0.3.0) que pueden entrar en conflicto con entornos mas recientes.
- Sin garantias de mantenimiento ni soporte; 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_r_simvp_convnext_cos_ep50
- Repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Repo del benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
