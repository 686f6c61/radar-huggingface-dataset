# dronefreak/OpenSTL-fmnist_simvp_gsta_one_ep200

## Resumen

OpenSTL-fmnist_simvp_gsta_one_ep200 es un checkpoint de investigacion para prediccion espacio-temporal de video, concretamente el modelo SimVP con modulo gSTA (gated Spatio-Temporal Attention) entrenado sobre el benchmark Moving Fashion-MNIST. No es un modelo de lenguaje: es una red convolucional/atencional que recibe 10 fotogramas de entrada de 64x64 en escala de grises y predice los 10 fotogramas siguientes. Lo publica el usuario dronefreak como espejo no oficial del checkpoint `fmnist_simvp_gsta_one_ep200.pth` del release oficial `mfmnist-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University.

El modelo tiene 46,77 millones de parametros, consume 16,5 GFLOPs por inferencia y alcanza 282 FPS segun la documentacion de OpenSTL (metricas no re-medidas por el autor del espejo). Su relevancia es acotada: sirve como referencia reproducible para investigacion en forecasting espacio-temporal, no para produccion general. La licencia es Apache-2.0 y los pesos se distribuyen en safetensors y PyTorch.

La ficha describe un artefacto de benchmark, no un modelo fundacional. Cualquier evaluacion de capacidades linguisticas, tool calling o agentes no aplica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con modulo gSTA (gated Spatio-Temporal Attention), red convolucional/atencional para prediccion de video |
| Parametros totales | 46.786.561 (46,77 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 fotogramas de entrada y 10 de salida |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors y .pth en fp32) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, PyTorch (.pth) |

Otros datos: forma de entrada 10 x 1 x 64 x 64, forma de salida 10 x 1 x 64 x 64, FLOPs 16,5 G, FPS 282, tamano del repo 0,4 GB.

## Arquitectura y entrenamiento

SimVP es un predictor espacio-temporal basado en un encoder convolucional, un traductor intermedio y un decoder, con el modulo gSTA anadido para capturar dependencias espacio-temporales mediante atencion con compuertas. El checkpoint corresponde a la configuracion `one` (OneCycle) entrenada durante 200 epocas sobre Moving Fashion-MNIST, un dataset sintetico generado a partir de Fashion-MNIST (Xiao et al., 2017) en el que las imagenes de prendas se desplazan por el plano. La tarea es de 10 a 10 fotogramas: dado un clip de 10 imagenes de 64x64 en un solo canal, predecir los 10 siguientes.

No se dispone de informacion sobre el numero exacto de tokens de entrenamiento (no aplica en el sentido de LLM), composicion detallada del dataset mas alla de su origen sintetico, ni sobre tecnicas de RLHF/DPO (no aplicables). La innovacion tecnica destacable es el modulo gSTA sobre SimVP, descrito en el paper de OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track) y en el paper original de gSTA. El espejo anade un `config.json` con hiperparametros registrados, un loader (`openstl_hub.py`) y verificacion de carga estricta con OpenSTL v0.3.0.

## Capacidades

- Prediccion de video a corto plazo: dado un clip de 10 fotogramas de 64x64 en escala de grises, genera los 10 fotogramas siguientes.
- Forecasting espacio-temporal sobre secuencias sinteticas de movimiento (Moving Fashion-MNIST).
- Reconstruccion de trayectorias de objetos simples en movimiento dentro de la ventana de prediccion.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales mas alla de la prediccion de video.
- Inferencia determinista por forward pass; no hay generacion autoregresiva mas alla de la ventana fija.

## Casos de uso

- Reproduccion de resultados de benchmark: cargar el checkpoint con `openstl_hub.py` y OpenSTL v0.3.0 para verificar las metricas publicadas (MSE 25,86, MAE 101,22, SSIM 0,8933, PSNR 22,61) en Moving Fashion-MNIST. Util para comparar nuevas variantes de SimVP o gSTA contra una referencia fija.
- Baseline en investigacion de prediccion espacio-temporal: usar el modelo como punto de partida para experimentos con arquitecturas alternativas (PredRNN, ConvLSTM, SwinLSTM) sobre el mismo dataset sintetico.
- Docencia y divulgacion: ilustrar el funcionamiento de un predictor de video con un ejemplo ligero (46,77 M de parametros) que cabe en CPU y permite ejecutar demos interactivas sin GPU.
- Pruebas de integracion de pipelines OpenSTL: validar la carga estricta de pesos safetensors, la conversion desde .pth y el forward pass en CPU antes de desplegar modelos mayores en el mismo framework.
- Generacion de clips sinteticos de ropa en movimiento para aumentar datasets de vision: el modelo puede producir 10 fotogramas plausibles a partir de una secuencia semilla, util como generador de datos aumentados en tareas de clasificacion o tracking sobre Fashion-MNIST.
- Verificacion de reproducibilidad y auditoria de releases: el espejo incluye SHA-256 de cada archivo y round trip bit-exacto, lo que permite auditar la integridad del checkpoint oficial sin depender del release de GitHub.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 46,8 M | 16,5 G | 282 | 25,86 | 101,22 | 0,8933 | 22,61 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos (PredRNN, ConvLSTM, SwinLSTM, etc.) para este checkpoint concreto. No se inventan cifras adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un batch de 1 (46,77 M de parametros, clip de 10x1x64x64); con batch mayor, el consumo crece de forma aproximadamente lineal con el numero de clips.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo esta pensado para ejecutarse en CPU sin problema. Para lotes grandes, una RTX 3060 o superior es mas que suficiente.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: OpenSTL v0.3.0 (con `timm<=0.6.11`), PyTorch nativo, loader `openstl_hub.py` proporcionado en el repo. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 282 FPS segun la documentacion de OpenSTL, medidos en hardware no especificado. No se dispone de latencia por batch en GPU concreta.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados comparativos de este checkpoint frente a alternativas de la misma categoria (PredRNN, ConvLSTM, SwinLSTM, PhyDNet, etc.) sobre Moving Fashion-MNIST. La model card solo incluye la fila del propio modelo. Se indica "no disponible" para cualquier comparacion numerica.

| Modelo | Parametros | Contexto (ventana) | MSE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + gSTA (este) | 46,77 M | 10 -> 10 frames | 25,86 | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| Alternativas (PredRNN, ConvLSTM, SwinLSTM) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo fundacional: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier uso en esos escenarios es inadecuado.
- Entrenado exclusivamente sobre Moving Fashion-MNIST sintetico (prendas en movimiento, 64x64, escala de grises); no generaliza a video real, color, alta resolucion ni dominios distintos sin reentrenamiento.
- Ventana fija de 10 fotogramas de entrada y 10 de salida; no admite contextos mas largos ni prediccion autoregresiva mas alla de la ventana.
- Riesgo de alucinacion visual: el modelo puede generar trayectorias plausibles pero incorrectas en escenarios con oclusiones, cambios de direccion o movimiento no representado en el dataset de entrenamiento.
- Sesgos heredados del dataset Fashion-MNIST (categorias de prendas limitadas, resolucion baja, fondo uniforme) y de la sintesis de movimiento del benchmark Moving Fashion-MNIST.
- Licencia Apache-2.0 para el codigo y los pesos, pero los datos de entrenamiento (Fashion-MNIST y su sintesis) tienen sus propios terminos que pueden restringir ciertos usos; revisar antes de uso comercial.
- Es un espejo no oficial: el autor no esta afiliado a OpenSTL ni a la Westlake University; las metricas no han sido re-evaluadas, solo se ha verificado la carga bit-exacta.
- No apto para produccion en sistemas de vision general; su uso previsto es investigacion y docencia.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-fmnist_simvp_gsta_one_ep200
- Repo benchmark MovingFMNIST: https://huggingface.co/dronefreak/OpenSTL-MovingFMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mfmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del repo OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
