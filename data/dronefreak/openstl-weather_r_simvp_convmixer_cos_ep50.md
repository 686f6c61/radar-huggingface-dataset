# dronefreak/OpenSTL-weather_r_simvp_convmixer_cos_ep50

## Resumen

OpenSTL-weather_r_simvp_convmixer_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) sobre el benchmark WeatherBench. La tarea concreta es la prediccion de humedad relativa a resolucion de 5.625 grados, con una ventana de entrada de 12 fotogramas y una ventana de salida de 12 fotogramas (12 a 12 horas). El modelo combina la arquitectura SimVP con un bloque ConvMixer y tiene 1.144.609 parametros totales, lo que lo situa en la categoria de modelos muy compactos.

Este repositorio es un espejo no oficial del checkpoint original `weather_r_simvp_convmixer_cos_ep50.pth`, publicado en la release `weather-5-625-weights` del repositorio GitHub de OpenSTL, con una copia en safetensors verificada como bit-exacta. No es un modelo de lenguaje: no genera texto, no soporta tool calling ni dispone de capacidades conversacionales. Es un modelo de vision por video para forecasting meteorologico, con entrada y salida tensoriales de forma `12 x 1 x 32 x 64`.

Su relevancia es la de un artefacto de referencia reproducible para investigacion en prediccion espacio-temporal: un baseline ligero (1.13M parametros, 0.95 GFLOPs, 1705 FPS) que permite validar pipelines de evaluacion en WeatherBench sin depender del entrenamiento completo. El checkpoint se entreno durante 50 epocas con schedule coseno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + ConvMixer (red convolucional espacio-temporal) |
| Parametros totales | 1.144.609 (1.14M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 12 fotogramas y ventana de salida de 12 fotogramas |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y .pth (PyTorch) |

## Arquitectura y entrenamiento

SimVP es un modelo de prediccion espacio-temporal puramente convolucional que aprende la dinamica entre fotogramas sin recurrencia explicita ni mecanismos de atencion. En esta variante, el bloque de traduccion del SimVP original se sustituye o complementa con ConvMixer, una arquitectura que mezcla informacion espacial y de canales mediante convoluciones depthwise y pointwise. La entrada es un tensor `12 x 1 x 32 x 64` (12 pasos temporales, 1 canal, 32 x 64 de rejilla) y la salida tiene la misma forma, correspondiente a las 12 horas siguientes.

El entrenamiento se realizo sobre WeatherBench (Rasp et al., JAMES 2020), un dataset de reanalisis ERA5 del Copernicus Climate Change Service remuestreado a 5.625 grados. El checkpoint corresponde a 50 epocas con schedule coseno, segun el log incluido en el repositorio. No se documentan en la informacion disponible detalles sobre composicion exacta del dataset, aumentos de datos ni tecnicas de regularizacion mas alla de lo registrado en el log de entrenamiento. El modelo se publica como espejo del checkpoint oficial de OpenSTL, sin reentrenamiento ni reevaluacion de metricas.

## Capacidades

- Prediccion espacio-temporal de humedad relativa a partir de 12 fotogramas de entrada, generando 12 fotogramas de salida.
- Forecasting meteorologico a resolucion de 5.625 grados sobre rejilla de 32 x 64.
- Inferencia muy rapida: 1705 FPS segun la documentacion de OpenSTL.
- Carga estricta en OpenSTL v0.3.0 mediante el loader `openstl_hub.py` incluido en el repositorio.
- Round-trip safetensors verificado como bit-exacto frente al `.pth` original.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni generacion de texto.
- No dispone de capacidades multilingues.

## Casos de uso

- Validacion de pipelines de evaluacion en WeatherBench: sirve como baseline reproducible para comprobar que un entorno de evaluacion (metricas MSE, MAE, RMSE) funciona correctamente antes de probar modelos mayores.
- Investigacion en prediccion espacio-temporal: punto de partida ligero para experimentos de ablation sobre arquitecturas convolucionales sin recurrencia.
- Prototipado rapido en CPU: con 1.14M parametros y 0.95 GFLOPs, permite iterar en local sin GPU dedicada.
- Ensenanza y divulgacion: ejemplo compacto de SimVP + ConvMixer con pesos publicos, util para cursos de deep learning aplicado a ciencias del clima.
- Benchmarking de hardware: sus 1705 FPS permiten medir throughput de frameworks de inferencia en tareas de video-prediction.
- Integracion en demos de forecasting meteorologico: genera predicciones de humedad relativa a 5.625 grados para visualizaciones comparativas con ground truth (ver GIF del repositorio).
- Reproducibilidad de resultados de OpenSTL: permite verificar las metricas publicadas sin necesidad de reentrenar el modelo.

## Benchmarks y rendimiento

Resultados publicados en la model card, procedentes de la documentacion de OpenSTL y no re-medidos por el autor del espejo:

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 1.13M | 0.95G | 1705 | 32.829 | 3.909 | 5.730 |

No se han publicado en la informacion disponible comparaciones directas con otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 1.14M parametros y opera sobre tensores de 12 x 1 x 32 x 64.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; no requiere A100 ni H100. Una RTX 4090 o similar queda sobredimensionada para este checkpoint.
- Cabe en cualquier GPU de consumo e incluso en CPU; el forward pass en CPU esta verificado por el autor del espejo.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 (rama `OpenSTLv0.3.0`) y `timm<=0.6.11`; el loader `openstl_hub.py` gestiona la descarga y carga estricta desde Hugging Face.
- Latencia y throughput: 1705 FPS segun la documentacion de OpenSTL; no se han publicado mediciones independientes.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros checkpoints de OpenSTL ni de modelos alternativos de prediccion espacio-temporal con los que establecer una comparacion cuantitativa fiable. Como referencia cualitativa, el propio repositorio menciona que este checkpoint esta tambien incluido en el bundle `OpenSTL-WeatherBench`, que agrupa otros pesos del mismo benchmark, pero no se aportan sus metricas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no soporta conversacion.
- Predice exclusivamente humedad relativa a 5.625 grados; no es un modelo meteorologico general ni multicanal.
- Resolucion muy baja (32 x 64) y horizonte corto (12 horas); no apto para prediccion operativa.
- El checkpoint se entreno solo 50 epocas; puede estar infraentrenado respecto a configuraciones mas largas.
- Las metricas publicadas no han sido re-medidas por el autor del espejo; proceden de la documentacion de OpenSTL.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL.
- Los datos de entrenamiento (ERA5 via WeatherBench) tienen sus propias condiciones de licencia (Copernicus Climate Change Service), que pueden restringir ciertos usos aunque el codigo y los pesos sean Apache-2.0.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero las predicciones pueden divergir de la realidad fisica fuera del dominio de entrenamiento.
- No se documentan sesgos especificos ni evaluaciones de robustez en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_r_simvp_convmixer_cos_ep50
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Bundle OpenSTL-WeatherBench: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del codigo OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
