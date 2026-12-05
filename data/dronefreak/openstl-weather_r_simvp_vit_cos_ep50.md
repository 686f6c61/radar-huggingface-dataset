# dronefreak/OpenSTL-weather_r_simvp_vit_cos_ep50

## Resumen

OpenSTL-weather_r_simvp_vit_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado sobre WeatherBench a resolucion de 5.625 grados, especializado en pronosticar humedad relativa a 12 horas vista. No es un modelo de lenguaje: es una red neuronal convolucional con atencion tipo Vision Transformer (SimVP + ViT) que opera sobre tensores de 12 x 1 x 32 x 64 (12 fotogramas de entrada, 1 canal, 32 x 64 celdas de rejilla) y produce 12 fotogramas de salida de la misma forma. Lo desarrolla el CAIRI AI Lab de la Westlake University dentro del benchmark OpenSTL, publicado en NeurIPS 2023 Datasets and Benchmarks Track.

El modelo tiene 12,41 millones de parametros y se entrena durante 50 epocas con schedule coseno. Este repositorio concreto es un espejo no oficial subido por el usuario dronefreak que convierte el checkpoint original `weather_r_simvp_vit_cos_ep50.pth` a safetensors de forma bit-exacta, anade un `config.json` con los hiperparametros y un cargador (`openstl_hub.py`) compatible con OpenSTL v0.3.0.

Es relevante porque ofrece un punto de partida reproducible para investigacion en prediccion climatica a corto plazo con un coste computacional minimo (7,99 GFLOPs por inferencia, 432 FPS en la referencia) y licencia Apache-2.0, lo que facilita su uso en entornos academicos y de prototipado. No obstante, conviene subrayar que es un checkpoint de investigacion, no un sistema operativo de pronostico meteorologico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + ViT (convolucional espacio-temporal con bloques de atencion Vision Transformer) |
| Parametros totales | 12.414.497 (12,41 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de 12 fotogramas de entrada (12 h) y 12 de salida (12 h) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | Apache-2.0 (pesos y codigo OpenSTL); datos ERA5 sujetos a licencia Copernicus |
| Formato de pesos | safetensors y .pth (PyTorch) |
| Entrada / salida | 12 x 1 x 32 x 64 → 12 x 1 x 32 x 64 (humedad relativa, 5.625 grados) |
| FLOPs por inferencia | 7,99 G |
| FPS (referencia) | 432 |
| Epocas de entrenamiento | 50, schedule coseno |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

SimVP es un predictor espacio-temporal puramente convolucional que aprende la dinamica temporal mediante un encoder, un translator y un decoder. La variante "SimVP + ViT" sustituye o complementa parte del translator con bloques de atencion tipo Vision Transformer, lo que permite modelar dependencias globales entre celdas de la rejilla sin recurrir a recurrencia. La entrada es un tensor de 12 fotogramas de humedad relativa en una rejilla equirectangular de 32 x 64 (resolucion 5.625 grados) y la salida son los 12 fotogramas siguientes, es decir, un pronostico determinista a 12 horas.

El entrenamiento se realizo sobre WeatherBench (Rasp et al., JAMES 2020), un conjunto de reanalysis ERA5 regrillado del Copernicus Climate Change Service. El checkpoint se entreno durante 50 epocas con schedule coseno; no se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset mas alla de la fuente ERA5. No hay indicios de RLHF, DPO ni tecnicas de alineacion, algo coherente con un modelo de regresion fisica. La innovacion principal es la combinacion de convoluciones eficientes con atencion global para capturar patrones atmosfericos a escala planetaria con un coste de 7,99 GFLOPs.

## Capacidades

- Prediccion espacio-temporal determinista de humedad relativa a 12 horas vista sobre rejilla global de 5.625 grados.
- Modelado de dependencias globales gracias a los bloques ViT, util para patrones atmosfericos de gran escala.
- Inferencia rapida (432 FPS de referencia) apta para barridos de hiperparametros y experimentacion.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingues: no procesa texto.
- No dispone de modo thinking, vision general, audio ni otras modalidades fuera de la rejilla de humedad.
- Integrable en el framework OpenSTL para comparacion con otros metodos (ConvLSTM, PredRNN, SwinLSTM, etc.).

## Casos de uso

- Investigacion en prediccion climatica a corto plazo: sirve como baseline reproducible para comparar metodos espacio-temporales sobre WeatherBench a 5.625 grados, con metricas MSE, MAE y RMSE ya reportadas.
- Prototipado de pipelines de pronostico: el cargador `openstl_hub.py` permite integrar el checkpoint en scripts de evaluacion con muy pocas lineas y validar la cadena de datos ERA5 antes de escalar a resoluciones mayores.
- Docencia y formacion: su tamano reducido (12,41 M de parametros, 0,1 GB) permite ejecutarlo en CPU o en una GPU consumer para ilustrar tecnicas de prediccion espacio-temporal.
- Generacion de visualizaciones animadas: el repositorio incluye un GIF de comparacion ground truth vs prediccion, util para comunicacion cientifica y divulgacion.
- Benchmarking de hardware: con 7,99 GFLOPs y 432 FPS de referencia, es un candidato comodo para medir throughput de frameworks de inferencia (PyTorch eager, TorchScript, ONNX) sin grandes requerimientos de memoria.
- Experimentos de transferencia: al ser un checkpoint de 50 epocas, puede servir como inicializacion para fine-tuning sobre otras variables (temperatura, geopotencial) o resoluciones dentro de OpenSTL.
- Validacion de reproducibilidad: el espejo verifica round-trip bit-exacto a safetensors y carga estricta con OpenSTL v0.3.0, lo que lo hace util para auditar pipelines de publicacion de pesos.

## Benchmarks y rendimiento

Los resultados proceden de la documentacion de OpenSTL y no han sido re-medidos por el autor del espejo.

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 50 epocas | 12,41 M | 7,99 G | 432 | 32,616 | 3,852 | 5,711 |

No se han publicado en la informacion disponible resultados comparativos adicionales (MMLU, HumanEval, GSM8K u otros) porque el modelo no es linguistico y no aplica.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para un lote de tamano 1 (12,41 M de parametros equivalen a unos 50 MB de pesos); el grueso del consumo es el tensor de activaciones, tambien muy reducido.
- GPU recomendadas: cualquier GPU moderna sirve; para reproducir los 432 FPS de referencia se recomienda una GPU de datacenter (A100, H100) o una RTX 4090.
- Cabe holgadamente en GPU consumer: GTX 1650, RTX 3060, RTX 4060 o superiores, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo (recomendado, es el unico soportado oficialmente por OpenSTL v0.3.0); exportacion a ONNX o TorchScript es posible pero no esta documentada en la informacion disponible; vLLM, llama.cpp, Ollama y TGI no aplican porque no es un modelo de lenguaje.
- Latencia y throughput: 432 FPS de referencia segun OpenSTL, lo que equivale a unos 2,3 ms por inferencia en el hardware de referencia (no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + ViT (este) | 12,41 M | 12 → 12 h, 32 x 64 | Humedad relativa 5.625 grados | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| SimVP (variante convolucional pura) | del orden de 10-15 M en configuraciones similares | 12 → 12 h | Prediccion espacio-temporal WeatherBench | Apache-2.0 | OpenSTL |
| ConvLSTM | no disponible en la informacion | 12 → 12 h | Prediccion espacio-temporal WeatherBench | Apache-2.0 | OpenSTL |
| PredRNN / SwinLSTM | no disponible en la informacion | 12 → 12 h | Prediccion espacio-temporal WeatherBench | Apache-2.0 | OpenSTL |

No se dispone en la informacion proporcionada de cifras de parametros ni metricas de las alternativas para una comparacion cuantitativa rigurosa; las variantes ConvLSTM, PredRNN y SwinLSTM estan implementadas en el mismo benchmark OpenSTL y son las referencias naturales.

## Limitaciones y advertencias

- Modelo de investigacion: no es un sistema operativo de pronostico meteorologico y no debe usarse para toma de decisiones criticas.
- Resolucion gruesa: 5.625 grados implica celdas de cientos de kilometros; no captura fenomenos locales ni convectivos.
- Variable unica: solo predice humedad relativa; no entrega temperatura, viento, presion ni otras variables sin reentrenamiento.
- Horizonte corto: 12 horas de salida; no es adecuado para pronosticos a medio o largo plazo.
- Riesgo de alucinacion en sentido fisico: al ser un modelo determinista puede producir predicciones suavizadas o fisicamente inconsistentes en regimenes extremos.
- Sesgos derivados del dataset: entrenado sobre ERA5 regrillado, hereda los sesgos del reanalysis y del periodo cubierto por WeatherBench.
- Licencia de los datos: aunque los pesos son Apache-2.0, ERA5 esta sujeto a la licencia de Copernicus, que puede restringir algunos usos derivados.
- Es un espejo no oficial: no esta avalado por los autores de OpenSTL y no se han re-evaluado las metricas; los resultados son los publicados en la documentacion original.
- Sin soporte de cuantizacion documentado ni pipelines de despliegue estandar fuera de PyTorch/OpenSTL.
- Sin idiomas ni capacidades de texto: cualquier uso que requiera lenguaje, tool calling o agentes queda fuera de su alcance.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_r_simvp_vit_cos_ep50
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- WeatherBench (Rasp et al., JAMES 2020): no disponible enlace directo en la informacion proporcionada
- Copernicus Climate Change Service (ERA5): no disponible enlace directo en la informacion proporcionada
