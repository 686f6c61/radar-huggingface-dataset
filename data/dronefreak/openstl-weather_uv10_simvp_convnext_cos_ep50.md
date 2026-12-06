# dronefreak/OpenSTL-weather_uv10_simvp_convnext_cos_ep50

## Resumen

OpenSTL-weather_uv10_simvp_convnext_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) sobre el benchmark WeatherBench a resolucion de 5.625 grados. No es un modelo de lenguaje: es una red convolucional SimVP con bloques ConvNeXt que predice las componentes u y v del viento a 10 metros para las 12 horas siguientes a partir de 12 horas de observaciones. El checkpoint alberga 10,09 millones de parametros y opera sobre tensores de forma 12 x 2 x 32 x 64 (tiempo, canal, latitud, longitud).

Este repositorio es un espejo no oficial del peso original `weather_uv10_simvp_convnext_cos_ep50.pth` publicado en el release `weather-5-625-weights` del proyecto OpenSTL. El autor del espejo (dronefreak) ha anadido una copia en safetensors verificada como bit-exacta, un `config.json` reconstruido a partir del log de entrenamiento y un script de carga (`openstl_hub.py`). El modelo original se presento en el articulo de OpenSTL en NeurIPS 2023 (Datasets and Benchmarks Track) y su relevancia radica en servir como referencia reproducible para tareas de nowcasting meteorologico a baja resolucion sobre ERA5.

Se trata de un modelo de investigacion: no es un servicio listo para produccion ni un sustituto de los sistemas operativos de prediccion numerica del tiempo. Su interes es comparativo y didactico, para evaluar arquitecturas de video-prediction aplicadas a campos atmosfericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con encoder/decoder ConvNeXt (CNN espacio-temporal) |
| Parametros totales | 10.087.906 (10,09 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 12 pasos temporales, salida de 12 pasos |
| Tipos de cuantizacion | no disponible (pesos en safetensors/pth en float32) |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |
| Resolucion espacial | 5.625 grados (32 x 64 celdas) |
| Variables | viento a 10 m, componentes u y v (2 canales) |
| FLOPs | 5,67 G |
| FPS (inferencia) | 682 |
| Forma de entrada | 12 x 2 x 32 x 64 |
| Forma de salida | 12 x 2 x 32 x 64 |

## Arquitectura y entrenamiento

SimVP es un modelo de prediccion de video que evita el uso de RNN o de mecanismos de atencion explicitos: un encoder espacial comprime cada fotograma en un espacio latente, un traductor aprende la dinamica temporal en ese espacio y un decoder reconstruye los fotogramas futuros. En esta variante, los bloques convolucionales del encoder y del decoder se sustituyen por bloques ConvNeXt, lo que aporta normalizacion por capas, convoluciones depthwise y una mayor capacidad de representacion espacial. El modelo procesa 12 fotogramas de entrada y genera 12 fotogramas de salida de forma directa, sin decodificacion autorregresiva.

El entrenamiento se realizo durante 50 epocas con un scheduler de tipo coseno sobre WeatherBench (Rasp et al., JAMES 2020), que es ERA5 remuestreado a 5.625 grados. No se reporta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset, ni si hubo etapas de RLHF/DPO (no aplica en un modelo de regresion). La metrica publicada en la documentacion de OpenSTL es MSE 1,6914, MAE 0,8698 y RMSE 1,3006 sobre el conjunto de evaluacion de WeatherBench para esta variable.

## Capacidades

- Prediccion determinista de las componentes u y v del viento a 10 metros para horizontes de 12 horas.
- Forecast espacio-temporal directo en una sola pasada, sin bucle autorregresivo.
- Manejo de campos atmosfericos en rejilla regular latitud-longitud de 32 x 64 celdas.
- Inferencia rapida: 682 FPS segun la documentacion de OpenSTL.
- Carga estricta verificada en CPU con OpenSTL v0.3.0 y `timm<=0.6.11`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No soporta vision general ni audio; su dominio es exclusivamente meteorologico.

## Casos de uso

- Evaluacion de arquitecturas de video-prediction: sirve como baseline SimVP+ConvNeXt para comparar con otros metodos de OpenSTL (PredRNN, SwinLSTM, PhyDNet, etc.) sobre WeatherBench.
- Prototipado de nowcasting a baja resolucion: permite generar rapidamente predicciones de viento a 10 m para experimentos academicos o docencia, sin depender de un sistema operativo de prediccion del tiempo.
- Reproducibilidad de resultados: al incluir `config.json` y `openstl_hub.py`, facilita replicar las metricas publicadas y verificar la equivalencia bit-exacta con el `.pth` original.
- Pipeline de investigacion en clima: se puede integrar en scripts de PyTorch para estudiar la sensibilidad del modelo a distintas condiciones iniciales o a perturbaciones en la entrada.
- Generacion de visualizaciones comparativas: el GIF incluido y la salida directa permiten crear animaciones de ground truth frente a prediccion para articulos o clases.
- Fine-tuning sobre otras variables o resoluciones: al ser un checkpoint Apache-2.0 de 10 M de parametros, se puede reentrenar con el codigo de OpenSTL para viento a otras alturas u otras variables de ERA5.

## Benchmarks y rendimiento

Resultados publicados en la documentacion de OpenSTL para este checkpoint (no re-evaluados por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 10,09 M | 5,67 G | 682 | 1,6914 | 0,8698 | 1,3006 |

No se han publicado en la informacion disponible comparaciones numericas con otros metodos de OpenSTL para esta misma variable y resolucion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para un batch de tamano 1, dado el tamano del modelo (10 M de parametros, ~40 MB de pesos) y las formas de entrada pequenas (12 x 2 x 32 x 64).
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo y en CPU: la verificacion del espejo incluye un forward pass en CPU con OpenSTL v0.3.0.
- Opciones de despliegue: PyTorch nativo con el codigo de OpenSTL (rama `OpenSTLv0.3.0`), `timm<=0.6.11`, `huggingface_hub` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 682 FPS segun la documentacion de OpenSTL; no se especifica el hardware usado para esa medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | MSE (WeatherBench 5.625) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + ConvNeXt (este) | 10,09 M | 12 -> 12 h | 1,6914 | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| Otros metodos OpenSTL (PredRNN, SwinLSTM, PhyDNet, etc.) | no disponible | 12 -> 12 h | no disponible en esta informacion | Apache-2.0 | release OpenSTL |
| Modelos operativos NWP (IFS, GFS) | no disponible | multi-dia | no comparable (distinta resolucion y variables) | propietaria / publica segun centro | servicios operativos |

No se dispone en la informacion proporcionada de resultados numericos de los metodos alternativos de OpenSTL para esta variable concreta, por lo que la comparacion cuantitativa queda pendiente.

## Limitaciones y advertencias

- Modelo de investigacion, no operativo: no sustituye a un sistema de prediccion numerica del tiempo y no ha sido validado para uso critico.
- Resolucion muy baja (5.625 grados, 32 x 64 celdas): inadecuado para prediccion local o regional.
- Horizonte fijo de 12 horas y ventana de entrada fija de 12 horas; no admite contextos variables ni extrapolacion a otros horizontes sin reentrenamiento.
- Prediccion determinista: no genera incertidumbre ni ensembles.
- Solo dos canales (u y v del viento a 10 m); no cubre temperatura, precipitacion, presion ni otras variables.
- Riesgo de alucinacion en sentido amplio: el modelo puede producir campos suavizados o fisicamente inconsistentes en situaciones extremas no vistas en entrenamiento.
- Sesgos derivados de ERA5: los datos de entrenamiento tienen sus propios sesgos y limitaciones, y la licencia de Copernicus para ERA5 puede restringir algunos usos derivados.
- Licencia Apache-2.0 para el codigo y los pesos, pero los terminos de los datos de entrenamiento son independientes y pueden limitar el uso comercial.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas por el autor del espejo.
- Dependencia de versiones concretas: `timm<=0.6.11` y la rama `OpenSTLv0.3.0`; otras versiones pueden romper la carga estricta.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_uv10_simvp_convnext_cos_ep50
- Repositorio agregado OpenSTL-WeatherBench: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Articulo OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- WeatherBench (Rasp et al., JAMES 2020): no disponible enlace directo en la informacion proporcionada
- Articulo ConvNeXt: no disponible enlace directo en la informacion proporcionada
