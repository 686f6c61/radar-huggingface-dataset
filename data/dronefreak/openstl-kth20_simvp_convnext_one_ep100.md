# dronefreak/OpenSTL-kth20_simvp_convnext_one_ep100

## Resumen

OpenSTL-kth20_simvp_convnext_one_ep100 es un checkpoint de prediccion espacio-temporal de video entrenado con la arquitectura SimVP (Simplified Video Prediction) combinada con un backbone ConvNeXt, dentro del benchmark OpenSTL publicado en NeurIPS 2023 Datasets and Benchmarks Track. El modelo no es un modelo de lenguaje: es un modelo de vision puro que recibe 10 fotogramas de entrada de 128x128 en escala de grises y predice los 20 fotogramas siguientes de una secuencia de video. Lo desarrolla el CAIRI AI Lab de la Universidad de Westlake y este repositorio es un espejo no oficial publicado por el usuario dronefreak.

El modelo resuelve el problema de la prediccion de video a corto plazo sobre el dataset KTH Actions, un benchmark clasico de reconocimiento de acciones humanas (caminar, correr, saludar, etc.) con fondo estatico. Con 12,47 millones de parametros y 63,9 GFLOPs por inferencia, es un modelo extremadamente ligero pensado para investigacion en forecasting espacio-temporal, no para generacion de video de alta fidelidad.

Su relevancia actual es acotada: sirve como referencia reproducible del estado del arte en prediccion de video eficiente y como punto de partida para experimentos con arquitecturas convolucionales (ConvNeXt) aplicadas a series temporales de imagenes. La model card indica explicitamente que las metricas proceden de la documentacion de OpenSTL y no han sido re-medidas en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (Simplified Video Prediction) con backbone ConvNeXt |
| Parametros totales | 12.466.881 (12,47M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (ventana de 10 fotogramas de entrada, 20 de salida) |
| Tipos de cuantizacion | no disponible (pesos originales en safetensors y pth, sin variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (pesos); el dataset KTH Actions es de uso libre solo no comercial |
| Formato de pesos | safetensors, PyTorch .pth |
| Resolucion de entrada | 10 x 1 x 128 x 128 (T x C x H x W) |
| Resolucion de salida | 20 x 1 x 128 x 128 |
| FLOPs | 63,9G |
| FPS reportados | 72 |

## Arquitectura y entrenamiento

SimVP es una arquitectura convolucional pura que sustituye los componentes recurrentes (LSTM, ConvLSTM) y de atencion de los modelos clasicos de prediccion de video por un encoder, un traductor y un decoder enteramente convolucionales. En esta variante concreta el backbone es ConvNeXt, una red convolucional moderna inspirada en el diseno de los Vision Transformers (kernels grandes de 7x7, normalizacion LayerNorm, activacion GELU). El modelo procesa la pila de 10 fotogramas como un tensor espacio-temporal y genera los 20 fotogramas futuros en una sola pasada, sin decodificacion autorregresiva.

El entrenamiento se realizo durante 100 epocas con un scheduler OneCycle sobre el dataset KTH Actions, que contiene secuencias en escala de grises de 25 personas realizando seis acciones (andar, correr, saludar, aplaudir, boxear y correr en el sitio). No se reporta en la informacion disponible el numero exacto de tokens ni de fotogramas de entrenamiento, ni si hubo tecnicas de RLHF o DPO (no aplicables a un modelo de vision de este tipo). La innovacion principal es la eficiencia: 12,5M de parametros y 63,9 GFLOPs para predecir 20 fotogramas a 128x128, con 72 FPS en inferencia.

## Capacidades

- Prediccion de video a corto plazo: dado un contexto de 10 fotogramas, genera los 20 siguientes.
- Forecasting espacio-temporal de series de imagenes en escala de grises a 128x128.
- Modelado de movimiento humano en escenas con fondo relativamente estatico (KTH Actions).
- Inferencia rapida (72 FPS reportados) apta para prototipado en tiempo real.
- Exportacion a safetensors con carga estricta verificada y forward pass en CPU comprobado.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni procesamiento de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera del video.

## Casos de uso

- Investigacion en prediccion de video: sirve como baseline reproducible para comparar nuevas arquitecturas (transformers, SSM, modelos hibridos) contra SimVP+ConvNeXt en KTH.
- Deteccion temprana de anomalias en video de vigilancia: el error de prediccion (MSE/MAE) entre el fotograma real y el predicho puede usarse como senal de anomalia en escenas con patron de movimiento aprendido.
- Prototipado de sistemas de alerta en entornos controlados: con 72 FPS y 12,5M de parametros, el modelo cabe en GPUs de gama baja y permite iterar rapidamente sobre pipelines de video.
- Educacion y divulgacion: ejemplo didactico de forecasting espacio-temporal con arquitecturas convolucionales puras, sin atencion ni recurrencia.
- Compresion predictiva de video: los fotogramas predichos pueden usarse como referencia para codificacion residual en escenarios de bajo ancho de banda.
- Benchmarking de hardware: por su tamano reducido y FLOPs conocidos, es util para medir throughput de GPUs y frameworks (PyTorch, TensorRT) en cargas de vision.
- Reproduccion de resultados academicos: permite verificar las metricas publicadas de OpenSTL sin reentrenar desde cero.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL (no re-medidos en este repositorio), sobre KTH Actions 10 a 20 fotogramas:

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epocas | 12,5M | 63,9G | 72 | 45,48 | 428,3 | 0,9037 | 26,96 | 0,26253 |

No se han publicado en la informacion disponible resultados comparativos adicionales (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un batch de 1 (12,5M de parametros, ~50 MB de pesos, mas activaciones de 10x1x128x128 y 20x1x128x128).
- GPU recomendadas: cualquier GPU moderna sirve; el modelo es viable en CPU para pruebas puntuales. Para alcanzar los 72 FPS reportados se recomienda una GPU dedicada (RTX 3060 o superior, A100, H100).
- Cabe holgadamente en cualquier GPU de consumo, incluidas GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: PyTorch nativo (recomendado, con el loader `openstl_hub.py` incluido), exportacion a TorchScript o ONNX para produccion. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: 72 FPS reportados en la documentacion de OpenSTL; la latencia concreta depende del hardware y no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de entrada/salida | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + ConvNeXt (este) | 12,5M | 10 -> 20 fotogramas, 128x128 | Convolucional puro | Apache-2.0 | Hugging Face (espejo) |
| SimVP original (OpenSTL) | ~13M (segun variante) | 10 -> 20 fotogramas | Convolucional puro | Apache-2.0 | GitHub OpenSTL |
| PredRNN / ConvLSTM | mayor (recurrente) | variable | Recurrente | Apache-2.0 (implementaciones) | Multiples repos |
| Earthformer | mayor (transformer) | variable | Transformer espacio-temporal | Apache-2.0 | Amazon Science |

Los datos de parametros y contexto de los modelos alternativos no estan disponibles de forma detallada en la informacion proporcionada; las cifras indicadas son orientativas y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- El modelo solo predice video en escala de grises a 128x128; no genera color ni alta resolucion.
- Entrenado exclusivamente en KTH Actions: generaliza mal a dominios distintos (escenas urbanas, interiores, camaras en movimiento).
- El dataset KTH Actions esta declarado por sus autores como de uso libre solo no comercial; aunque los pesos sean Apache-2.0, el uso comercial derivado del entrenamiento debe revisarse con cautela.
- Las metricas no han sido re-medidas en este repositorio; proceden de la documentacion de OpenSTL y pueden no coincidir con una evaluacion independiente.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling, agentes ni razonamiento.
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir fotogramas plausibles pero fisicamente incorrectos, especialmente en horizontes largos (20 fotogramas).
- Requiere la version OpenSTLv0.3.0 y `timm<=0.6.11` para la carga estricta; versiones distintas pueden romper la compatibilidad.
- Sin garantias de soporte ni mantenimiento por parte del autor del espejo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kth20_simvp_convnext_one_ep100
- Dataset KTH Actions en Hugging Face: https://huggingface.co/datasets/dronefreak/KTH-Actions
- Repositorio benchmark OpenSTL-KTH: https://huggingface.co/dronefreak/OpenSTL-KTH
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/kth20-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
