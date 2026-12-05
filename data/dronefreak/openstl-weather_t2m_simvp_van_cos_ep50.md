# dronefreak/OpenSTL-weather_t2m_simvp_van_cos_ep50

## Resumen

OpenSTL-weather_t2m_simvp_van_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado para el benchmark WeatherBench, concretamente para la tarea de predecir la temperatura a 2 metros sobre la superficie (t2m) a 12 horas vista, partiendo de 12 horas de observaciones. El modelo combina la arquitectura SimVP (un predictor espacio-temporal puramente convolucional) con un bloque VAN (Visual Attention Network) como extractor de caracteristicas, y fue entrenado durante 50 epocas con un schedule de learning rate coseno.

El desarrollo original corresponde al equipo de OpenSTL (CAIRI AI Lab, Westlake University), publicado en NeurIPS 2023 Datasets and Benchmarks Track. Este repositorio concreto es un espejo no oficial creado por el usuario dronefreak que convierte el checkpoint original `.pth` a `safetensors` con una copia bit-exacta, anade un `config.json` con los hiperparametros registrados y un loader (`openstl_hub.py`) para facilitar su uso desde Hugging Face.

Con 12,15 millones de parametros y una resolucion de rejilla de 5,625 grados (32 x 64 celdas), es un modelo muy ligero pensado para investigacion en prediccion meteorologica a medio plazo y para servir de baseline reproducible dentro del ecosistema OpenSTL, no para produccion operativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (encoder-decoder convolucional) con extractor VAN (Visual Attention Network) |
| Parametros totales | 12.158.625 (12,15 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12 pasos temporales de entrada (12 horas), salida de 12 pasos (12 horas); resolucion espacial 32 x 64, 1 canal |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no aplica (modelo de prediccion numerica, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |

## Arquitectura y entrenamiento

SimVP es una arquitectura de prediccion de video que prescinde de recurrencia y de atencion global: usa un encoder convolucional que comprime la secuencia de entrada, un traductor (translator) que modela la evolucion temporal en el espacio latente y un decoder que reconstruye los fotogramas futuros. En esta variante el extractor de caracteristicas se sustituye por un bloque VAN, que introduce atencion espacial de tipo kernel grande (large kernel attention) manteniendo un coste computacional bajo. La entrada es un tensor de forma 12 x 1 x 32 x 64 (12 horas, 1 canal de temperatura, rejilla 32 x 64) y la salida tiene la misma forma para las 12 horas siguientes.

El entrenamiento se realizo durante 50 epocas con schedule coseno sobre WeatherBench (Rasp et al., JAMES 2020), un dataset derivado de la reanalisis ERA5 del Copernicus Climate Change Service, remuestreado a 5,625 grados. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de regresion fisica. El checkpoint original se publico en el release `weather-5-625-weights` del repositorio OpenSTL; este espejo anade un `config.json` reconstruido a partir del log de entrenamiento y verifica la carga estricta y un forward en CPU con OpenSTL v0.3.0.

## Capacidades

- Prediccion espacio-temporal determinista de temperatura a 2 metros sobre una rejilla global de 5,625 grados.
- Forecast a 12 horas vista a partir de 12 horas de observaciones (ventana 12 a 12).
- Modelado de dependencias espaciales mediante atencion de kernel grande (VAN) y de dependencias temporales mediante el traductor de SimVP.
- Inferencia rapida: 523 FPS y 6,70 GFLOPs por muestra segun la documentacion de OpenSTL, lo que permite generar forecasts en lote con recursos modestos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues; es un modelo puramente numerico.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Baseline de investigacion en prediccion meteorologica: sirve como referencia reproducible para comparar nuevas arquitecturas espacio-temporales sobre WeatherBench a 5,625 grados, gracias a sus metricas publicadas (MSE 1,150, MAE 0,6803, RMSE 1,072).
- Prototipado rapido de pipelines de forecasting: al ocupar unos 0,1 GB y requerir 6,70 GFLOPs por muestra, se puede ejecutar en CPU o en una GPU consumer para validar un pipeline de datos ERA5 antes de escalar a modelos mayores.
- Experimentos de ablation sobre extractores de caracteristicas: al estar empaquetado con `config.json` y loader propio, permite sustituir o comparar el bloque VAN frente a otros backbones de OpenSTL en igualdad de condiciones.
- Docencia y formacion: su tamano reducido (12,15 M de parametros) y su naturaleza determinista lo hacen adecuado para explicar prediccion espacio-temporal y evaluacion con MSE/MAE/RMSE en cursos de machine learning cientifico.
- Generacion de visualizaciones comparativas: el repositorio incluye un GIF de ground truth frente a prediccion que facilita la divulgacion de resultados cualitativos en articulos y presentaciones.
- Integracion en entornos de investigacion con Hugging Face: el loader `openstl_hub.py` permite descargar y cargar el modelo con `hf_hub_download` y ejecutar un forward en pocas lineas, util para notebooks y scripts de evaluacion.

## Benchmarks y rendimiento

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 50 epocas | 12,15 M | 6,70 G | 523 | 1,150 | 0,6803 | 1,072 |

Datos tomados de la documentacion de OpenSTL, no re-medidos por el autor del espejo. No se han publicado en la informacion disponible comparaciones directas con otros checkpoints en esta misma ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32; el checkpoint ocupa unos 0,1 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; no se requiere A100 ni H100. Una RTX 4090 o una GTX 1650 son mas que suficientes.
- Cabe en GPU consumer y tambien en CPU: el forward de ejemplo de la model card se ejecuta en CPU sin problema.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 (rama `OpenSTLv0.3.0`), `huggingface_hub` y `safetensors`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: 523 FPS y 6,70 GFLOPs por muestra segun OpenSTL; la latencia real dependera del hardware y del tamano de lote.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros checkpoints de OpenSTL (por ejemplo, variantes con PredRNN, ConvLSTM o Earthformer) medidos sobre esta misma configuracion, por lo que la comparativa cuantitativa figura como no disponible. Cualitativamente, este checkpoint se situa en la categoria de modelos ligeros de prediccion espacio-temporal para WeatherBench 5,625 grados, junto con el resto de metodos incluidos en el benchmark OpenSTL.

| Modelo | Parametros | Contexto | MSE (WeatherBench 5,625, 12 a 12) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + VAN (este) | 12,15 M | 12 pasos x 32 x 64 | 1,150 | Apache-2.0 | Hugging Face y release OpenSTL |
| Otros metodos OpenSTL | no disponible | no disponible | no disponible | Apache-2.0 | release OpenSTL |
| Earthformer y similares | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo determinista: no genera ensembles ni incertidumbre calibrada, por lo que no es adecuado para prediccion operativa sin post-procesado.
- Resolucion muy gruesa (5,625 grados, rejilla 32 x 64) y un unico canal (t2m): no cubre otras variables meteorologicas ni resoluciones regionales.
- Horizonte fijo de 12 horas; no esta entrenado para horizontes mayores ni para asimilacion de datos en tiempo real.
- Riesgo de deriva y de errores sistematicos fuera de la distribucion de entrenamiento (por ejemplo, regimenes climaticos extremos no representados en ERA5).
- El checkpoint es un espejo no oficial: el autor declara no estar afiliado a OpenSTL y las metricas no han sido re-evaluadas, solo se verifico la carga estricta y el forward en CPU.
- Los datos de entrenamiento (ERA5) tienen su propia licencia de Copernicus, que puede restringir ciertos usos aunque los pesos sean Apache-2.0.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier uso conversacional seria un error de aplicacion.
- La fecha de creacion del repositorio (2026-12-05) y el hecho de tener 0 descargas y 0 likes sugieren que es un espejo reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_t2m_simvp_van_cos_ep50
- Repositorio agregado OpenSTL-WeatherBench: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Paper WeatherBench (Rasp et al., JAMES 2020): no disponible en la informacion proporcionada
- Paper VAN (Visual Attention Network): no disponible en la informacion proporcionada
