# dronefreak/OpenSTL-fmnist_simvp_uniformer_one_ep200

## Resumen

OpenSTL-fmnist_simvp_uniformer_one_ep200 es un checkpoint de prediccion espacio-temporal (video prediction) entrenado sobre el benchmark Moving Fashion-MNIST. Combina la arquitectura SimVP, un predictor de video puramente convolucional, con un backbone UniFormer para la extraccion de caracteristicas espaciotemporales. El modelo toma 10 fotogramas de entrada de 64x64 píxeles en escala de grises (canal unico) y predice los 10 fotogramas siguientes, es decir, un horizonte de prediccion de 10 pasos.

El modelo no es un LLM ni un modelo de lenguaje: es un componente de vision por computador orientado a la prediccion de secuencias de video. Lo desarrolla el equipo de OpenSTL (CAIRI AI Lab, Westlake University) y esta publicado bajo licencia Apache-2.0. El repositorio de Hugging Face es un espejo no oficial creado por el usuario dronefreak que convierte el checkpoint original en `.pth` a safetensors, anade un `config.json` con los hiperparametros de entrenamiento y un cargador (`openstl_hub.py`).

Con 44,83 millones de parametros y 16,5 GFLOPs por inferencia, es un modelo ligero pensado para investigacion en forecasting espacio-temporal y para servir como referencia reproducible del benchmark OpenSTL. Su relevancia es academica: permite reproducir resultados del paper de NeurIPS 2023 sin depender del formato de pesos original de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (predictor convolucional) con backbone UniFormer |
| Parametros totales | 44.839.425 (44,83 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de 10 fotogramas de entrada (10 x 1 x 64 x 64) y 10 de salida |
| Tipos de cuantizacion | no disponible (pesos en FP32 en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y `.pth` (PyTorch) |

## Arquitectura y entrenamiento

SimVP es un modelo de prediccion de video que prescinde de mecanismos de atencion complejos y de arquitecturas recurrentes: usa un encoder convolucional que comprime la dimension espacial y temporal, un traductor intermedio y un decoder que reconstruye la secuencia futura. En esta variante, el encoder incorpora bloques UniFormer, que combinan atencion local (dentro de la ventana espacial) con atencion global (a traves del eje temporal) para capturar dependencias espacio-temporales de forma eficiente. La entrada es un tensor de forma `10 x 1 x 64 x 64` (10 fotogramas, 1 canal, 64x64) y la salida tiene la misma forma.

El entrenamiento se realizo durante 200 epocas con un scheduler OneCycle sobre el dataset Moving Fashion-MNIST, una version sintetica con movimiento del conocido Fashion-MNIST (Xiao et al., 2017). No se documenta el numero exacto de tokens ni la composicion detallada del dataset mas alla de su origen sintetico. No hay informacion sobre RLHF, DPO ni tecnicas de alineacion, ya que no es un modelo generativo de lenguaje. La innovacion tecnica principal es la combinacion de SimVP con UniFormer dentro del framework OpenSTL, que unifica la evaluacion de metodos de prediccion espacio-temporal bajo una misma interfaz.

## Capacidades

- Prediccion de video a corto plazo: dado un clip de 10 fotogramas, genera los 10 siguientes.
- Forecasting espacio-temporal sobre secuencias de imagenes en escala de grises de 64x64.
- Reconstruccion de movimiento en datasets sinteticos tipo Moving MNIST / Moving Fashion-MNIST.
- Inferencia por lotes en CPU y GPU mediante PyTorch.
- Carga estricta de pesos y forward pass verificado con OpenSTL v0.3.0.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del video.

## Casos de uso

- Reproduccion de benchmarks academicos: sirve como checkpoint de referencia para validar implementaciones de SimVP + UniFormer dentro de OpenSTL, comparando MSE, MAE, SSIM y PSNR contra los valores publicados (29,56 / 111,72 / 0,8779 / 21,97).
- Investigacion en prediccion espacio-temporal: permite experimentar con variantes de arquitectura o funciones de perdida partiendo de un modelo ya entrenado en Moving Fashion-MNIST.
- Docencia y divulgacion: el modelo es lo bastante pequeno (44,83 M de parametros) para ejecutarse en portatiles y demostrar conceptos de video prediction sin infraestructura pesada.
- Pruebas de pipelines de vision: util para validar el preprocesado de secuencias (normalizacion a [0,1], forma 10x1x64x64) antes de escalar a datasets reales.
- Generacion de visualizaciones comparativas: el GIF incluido en el repo permite comparar ground truth frente a prediccion en articulos y presentaciones.
- Baseline en estudios de eficiencia: con 16,5 GFLOPs y 296 FPS, sirve como referencia ligera para comparar metodos mas costosos en terminos de latencia y calidad.
- Integracion en prototipos de analitica de movimiento sobre datos sinteticos, como paso previo a modelos entrenados con video real.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 44,8 M | 16,5 G | 296 | 29,56 | 111,72 | 0,8779 | 21,97 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos del benchmark (PredRNN, ConvLSTM, PhyDNet, etc.) para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un lote pequeno, dado el tamano del modelo (44,83 M de parametros, ~180 MB de pesos).
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso una GPU integrada pueden ejecutar el forward pass.
- Cabe holgadamente en GPU de consumo y en CPU: el forward pass en CPU esta verificado segun la model card.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 296 FPS segun la documentacion de OpenSTL (no re-medidos); 16,5 GFLOPs por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + UniFormer (este) | 44,83 M | 10 x 1 x 64 x 64 | Video prediction (Moving Fashion-MNIST) | Apache-2.0 | Hugging Face (espejo) |
| SimVP (variante base OpenSTL) | no disponible en la informacion | 10 x 1 x 64 x 64 | Video prediction | Apache-2.0 | GitHub OpenSTL |
| Otros metodos OpenSTL (PredRNN, ConvLSTM, PhyDNet) | no disponible en la informacion | 10 x 1 x 64 x 64 | Video prediction | Apache-2.0 | GitHub OpenSTL |

No se dispone de datos comparativos de rendimiento entre estos metodos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de vision especializado: no es un LLM, no genera texto ni mantiene conversaciones; no debe evaluarse con criterios de modelos de lenguaje.
- Dominio muy restringido: entrenado exclusivamente sobre Moving Fashion-MNIST sintetico en escala de grises y 64x64; no generaliza a video real, color ni resoluciones superiores sin reentrenamiento.
- Horizonte corto: solo predice 10 fotogramas hacia adelante; no soporta predicciones de largo plazo.
- Riesgo de degradacion acumulativa: como todo modelo de video prediction, los errores se amplifican con el horizonte de prediccion.
- Metricas no re-medidas: los valores de MSE, MAE, SSIM y PSNR proceden de la documentacion de OpenSTL y no han sido verificados por el autor del espejo.
- Espejo no oficial: no esta afiliado ni respaldado por los autores originales; cambios o eliminacion pueden solicitarse via discussion.
- Restricciones de licencia: el codigo y los pesos son Apache-2.0, pero los datos de entrenamiento (Fashion-MNIST) tienen sus propios terminos que pueden limitar ciertos usos.
- Dependencias fragiles: requiere `timm<=0.6.11` y OpenSTL v0.3.0; versiones mas recientes pueden romper la carga estricta de pesos.
- Sin informacion sobre sesgos: no se documentan analisis de sesgo ni evaluaciones de robustez fuera de distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-fmnist_simvp_uniformer_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingFMNIST
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mfmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
