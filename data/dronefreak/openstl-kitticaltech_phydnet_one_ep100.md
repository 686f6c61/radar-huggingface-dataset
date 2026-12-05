# dronefreak/OpenSTL-kitticaltech_phydnet_one_ep100

## Resumen

OpenSTL-kitticaltech_phydnet_one_ep100 es un checkpoint de prediccion espacio-temporal de video basado en el metodo PhyDNet, publicado como espejo no oficial dentro del ecosistema OpenSTL (CAIRI AI Lab, Westlake University). Resuelve una tarea concreta: dado un historial de 10 fotogramas RGB de 128x160 pixeles, predecir el siguiente fotograma. No es un modelo de lenguaje ni un modelo generativo multimodal, sino una red convolucional recurrente especializada en forecasting visual.

El checkpoint contiene 5.831.917 parametros segun el archivo safetensors (la model card indica 3,09M, probablemente contando solo pesos de la red y no buffers o parametros auxiliares). Se entreno durante 100 epocas con schedule OneCycle sobre KITTI raw y se evalua sobre Caltech Pedestrian, el split estandar "kitticaltech" del benchmark OpenSTL. Su relevancia es acotada: sirve como referencia reproducible para investigacion en prediccion de video y como ejemplo de integracion de pesos OpenSTL en formato safetensors.

La licencia del codigo es Apache-2.0, pero los datos de entrenamiento (KITTI raw) tienen terminos no comerciales (CC BY-NC-SA 3.0), lo que condiciona el uso de los pesos en produccion. El modelo no soporta texto, tool calling ni agentes: es exclusivamente un modelo de vision para prediccion de fotogramas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PhyDNet (red convolucional recurrente con rama fisica y rama de prediccion residual), implementada en OpenSTL |
| Parametros totales | 5.831.917 (safetensors); la model card indica 3,09M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 10 fotogramas de entrada, 1 fotograma de salida; resolucion 3x128x160 |
| Tipos de cuantizacion | no disponible (no se documentan variantes GGUF, INT8 ni FP16) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento KITTI con terminos no comerciales |
| Formato de pesos | safetensors y .pth (PyTorch), mas config.json y log de entrenamiento |
| FLOPs | 40,4G por inferencia (segun model card) |
| Throughput | 117 FPS (segun model card, no re-medido) |

## Arquitectura y entrenamiento

PhyDNet combina una rama de dinamica fisica (que descompone el estado oculto en componentes de evolucion conocida) con una rama convolucional recurrente que modela la dinamica residual. La implementacion incluida es la de OpenSTL v0.3.0, que reproduce el metodo original de Guen y Thome (2020) dentro de un framework comun de benchmarking espacio-temporal. La entrada es un tensor de forma (batch, 10, 3, 128, 160) con valores en [0, 1] y la salida es (batch, 1, 3, 128, 160).

El entrenamiento se realizo durante 100 epocas con schedule OneCycle sobre KITTI raw (Geiger et al., IJRR 2013) y la evaluacion se hace sobre Caltech Pedestrian (Dollár et al., CVPR 2009). No se documenta el numero exacto de tokens o fotogramas vistos, ni si hubo aumentos de datos mas alla de los habituales en OpenSTL. No hay RLHF, DPO ni etapas de alineacion: es un modelo puramente supervisado con perdida de reconstruccion (MSE/MAE y posiblemente terminos perceptuales, segun la configuracion de OpenSTL). El checkpoint es un espejo bit a bit del .pth oficial de la release kitti-weights, con un safetensors verificado y un loader (openstl_hub.py) que reconstruye la configuracion desde el log de entrenamiento.

## Capacidades

- Prediccion del siguiente fotograma en secuencias de video de escenas de conduccion y peatones.
- Forecasting espacio-temporal a corto plazo (1 paso) con resolucion 128x160.
- Modelado de dinamicas fisicas mediante la rama PhyDNet, orientado a movimiento coherente.
- Evaluacion reproducible con metricas MSE, MAE, SSIM, PSNR y LPIPS.
- Carga estricta en OpenSTL v0.3.0 y forward en CPU verificado.
- No soporta tool calling, function calling, agentes, texto, audio ni vision multimodal.
- No soporta modo thinking ni razonamiento simbolico.
- Capacidades multilingues: no aplica.

## Casos de uso

- Investigacion en prediccion de video: usar el checkpoint como baseline PhyDNet en el split kitticaltech para comparar nuevos metodos de forecasting espacio-temporal con metricas estandar (MSE, SSIM, LPIPS).
- Reproduccion de resultados OpenSTL: cargar el modelo con openstl_hub.py y verificar los valores publicados (MSE 312,2; SSIM 0,8615) en un entorno controlado.
- Deteccion temprana de peatones en video de conduccion: predecir el siguiente fotograma para anticipar trayectorias y complementar un detector de objetos en pipelines de seguridad vial.
- Prototipado de sistemas ADAS: integrar la prediccion de fotograma como modulo de anticipacion visual en un simulador o banco de pruebas, dado su bajo coste computacional (40,4 GFLOPs, 117 FPS).
- Docencia y formacion: ejemplo didactico de red recurrente convolucional con rama fisica, util para explicar forecasting espacio-temporal con pesos reproducibles.
- Benchmarking de infraestructura: modelo pequeno (3-6M parametros) para validar pipelines de inferencia PyTorch, carga de safetensors y despliegue en CPU/GPU sin coste elevado.
- Generacion de datos sinteticos de video a corto plazo: aumentar datasets de conduccion con fotogramas predichos para tareas de augmentation controlada.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epoch | 3,1M | 40,4G | 117 | 312,2 | 2754,8 | 0,8615 | 23,26 | 0,32194 |

No se han publicado resultados comparativos adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un batch de 1 (modelo de ~6M parametros y entrada 10x3x128x160); en FP16 se reduce a unos 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); tambien A100/H100 si se integra en pipelines mayores, aunque el modelo no las aprovecha.
- Cabe en GPU consumer y en CPU: el forward en CPU esta verificado por el autor del espejo.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0, carga via huggingface_hub y safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 117 FPS segun la model card (no re-medido); con 40,4 GFLOPs por inferencia, una RTX 4090 deberia superar ampliamente esa cifra, pero no hay datos verificados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (frames) | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhyDNet (este checkpoint) | 3,1M-5,8M | 10 -> 1 | Forecasting kitticaltech | Apache-2.0 (datos NC) | Hugging Face, espejo no oficial |
| PredRNN / PredRNN-v2 (OpenSTL) | no disponible | 10 -> 1 | Forecasting kitticaltech | Apache-2.0 (OpenSTL) | Release kitti-weights |
| SimVP (OpenSTL) | no disponible | 10 -> 1 | Forecasting kitticaltech | Apache-2.0 (OpenSTL) | Release kitti-weights |
| ConvLSTM (OpenSTL) | no disponible | 10 -> 1 | Forecasting kitticaltech | Apache-2.0 (OpenSTL) | Release kitti-weights |

No se dispone de cifras comparativas de PredRNN, SimVP o ConvLSTM en la informacion proporcionada; consultar la documentacion de OpenSTL para los valores exactos por metodo.

## Limitaciones y advertencias

- Modelo de vision especializado: no procesa texto, no responde preguntas y no sirve como sustituto de un LLM.
- Predice un unico fotograma a partir de 10; no soporta horizontes largos ni contextos variables sin reentrenamiento.
- Resolucion fija 128x160 y 3 canales; cualquier otra entrada requiere adaptacion.
- Entrenado en KITTI raw y evaluado en Caltech Pedestrian: el dominio esta limitado a escenas de conduccion y peatones; el rendimiento fuera de ese dominio no esta caracterizado.
- Los datos de entrenamiento (KITTI) tienen licencia CC BY-NC-SA 3.0, lo que puede restringir el uso comercial de los pesos aunque el codigo sea Apache-2.0.
- Es un espejo no oficial: no hay garantia de soporte, actualizaciones ni correccion de errores por parte de los autores originales de OpenSTL.
- Las metricas no han sido re-evaluadas por el autor del espejo; solo se verifico la carga estricta y el forward en CPU.
- Riesgo de alucinacion visual: en escenas con oclusiones o movimiento no modelado, la prediccion puede generar fotogramas plausibles pero incorrectos.
- Sin cuantizaciones publicadas: no hay GGUF, INT8 ni ONNX verificados en el repo.
- El numero de parametros difiere entre la model card (3,09M) y el safetensors (5,83M); conviene verificar que se esta cargando el estado completo.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kitticaltech_phydnet_one_ep100
- Repo benchmark espejo: https://huggingface.co/dronefreak/OpenSTL-KittiCaltech
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos kitti-weights: https://github.com/chengtan9907/OpenSTL/releases/tag/kitti-weights
- Release de visualizaciones vis-video: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
