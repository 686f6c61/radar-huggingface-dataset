# dronefreak/OpenSTL-kitticaltech_simvp_gsta_one_ep100

## Resumen

OpenSTL-kitticaltech_simvp_gsta_one_ep100 es un checkpoint de prediccion de video espacio-temporal que implementa la arquitectura SimVP con el modulo de atencion gSTA (gated Spatio-Temporal Attention), entrenado sobre el par de benchmarks KITTI y Caltech Pedestrian en la configuracion de 10 frames de entrada a 1 frame de salida. Lo publica el usuario dronefreak como espejo no oficial del peso original `kitticaltech_simvp_gsta_one_ep100.pth` liberado por el proyecto OpenSTL de CAIRI AI Lab (Westlake University), acompanado de una copia bit-identica en safetensors, un `config.json` con los hiperparametros registrados y un script de carga (`openstl_hub.py`).

El modelo no es un LLM ni un modelo de lenguaje: es una red convolucional espacio-temporal de 15,63 millones de parametros que predice el siguiente frame de una secuencia de video de conduccion o de peatones. Su relevancia es fundamentalmente practica para investigacion en forecasting visual: permite reproducir el resultado del benchmark OpenSTL (MSE 129,7, SSIM 0,9454, PSNR 27,89) sin tener que descargar los pesos desde GitHub, y sirve como referencia para comparar metodos de prediccion espacio-temporal.

El checkpoint fue entrenado durante 100 epochs con schedule OneCycle y trabaja con tensores de forma `10 x 3 x 128 x 160` en entrada y `1 x 3 x 128 x 160` en salida. La licencia del codigo y de los pesos es Apache-2.0, pero los datos de entrenamiento (KITTI raw) tienen terminos no comerciales, lo que condiciona el uso productivo de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con modulo gSTA (gated Spatio-Temporal Attention), red convolucional espacio-temporal |
| Parametros totales | 15.641.923 (15,63 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 frames de entrada y 1 frame de salida |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan variantes GGUF, INT8 ni FP16) |
| Idiomas soportados | no disponible (modelo de vision, no procesa lenguaje) |
| Licencia | Apache-2.0 (pesos y codigo); datos de entrenamiento KITTI con licencia CC BY-NC-SA 3.0, no comercial |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`kitticaltech_simvp_gsta_one_ep100.pth`) |
| Resolucion de entrada | 3 x 128 x 160 (C x H x W) por frame |
| Secuencia de entrada | 10 frames |
| Secuencia de salida | 1 frame |
| FLOPs | 96,3 G |
| FPS (inferencia) | 40 |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

SimVP es un predictor espacio-temporal puramente convolucional que evita el uso de recurrencia o de transformers completos: un encoder reduce la resolucion espacial, un modulo intermedio modela la evolucion temporal y un decoder reconstruye el frame predicho. En esta variante, el modulo intermedio incorpora gSTA (gated Spatio-Temporal Attention), que aplica atencion espacial y temporal con compuertas para capturar dependencias de largo alcance entre parches y entre frames sin el coste cuadratico de un transformer de video completo. El resultado es un modelo compacto de 15,63 M de parametros y 96,3 GFLOPs por muestra, con 40 FPS de inferencia reportados.

El entrenamiento se realizo durante 100 epochs con schedule OneCycle sobre KITTI raw (Geiger et al., IJRR 2013) y se evalua sobre Caltech Pedestrian (Dollar et al., CVPR 2009), en el protocolo estandar de OpenSTL para el par KITTI-to-Caltech. No se documenta en la informacion disponible el numero exacto de tokens ni de clips de entrenamiento, ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de vision). Las metricas publicadas (MSE 129,7, MAE 1507,7, SSIM 0,9454, PSNR 27,89, LPIPS 0,05736) proceden de la documentacion de OpenSTL y no han sido re-medidas por el autor del espejo; el autor solo verifica la carga estricta, el round-trip bit-exacto a safetensors y un forward en CPU con OpenSTL v0.3.0.

## Capacidades

- Prediccion del siguiente frame en secuencias de video de 10 frames a 1 frame, con resolucion fija de 128 x 160.
- Forecasting espacio-temporal en escenarios de conduccion (KITTI) y de peatones (Caltech Pedestrian).
- Modelado de movimiento y de apariencia a corto plazo mediante atencion espacial y temporal con compuertas.
- Inferencia en CPU y GPU con un unico forward pass sin estado recurrente.
- Carga estricta desde safetensors o PyTorch con el loader `openstl_hub.py` incluido en el repo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de vision puro sin interfaz de texto.
- No dispone de modo thinking, vision general, audio ni generacion de lenguaje.

## Casos de uso

- Reproduccion de benchmarks academicos: cargar el checkpoint con `openstl_hub.py` y evaluar MSE, MAE, SSIM, PSNR y LPIPS sobre el split KITTI-to-Caltech para comparar con otros metodos de OpenSTL sin depender de la release de GitHub.
- Baseline en investigacion de prediccion de video: usar los 15,63 M de parametros y los 96,3 GFLOPs como referencia ligera frente a metodos transformer o de difusion en articulos de forecasting espacio-temporal.
- Prediccion de trayectorias de peatones en video de vigilancia: el modelo fue evaluado sobre Caltech Pedestrian y puede emplearse para anticipar el siguiente frame en secuencias peatonales de baja resolucion (128 x 160).
- Anticipacion de escenas de conduccion: aplicar el modelo sobre clips de KITTI para estudiar la evolucion del entorno viario frame a frame en tareas de perception forecasting.
- Docencia y divulgacion: el checkpoint, el GIF comparativo ground truth vs prediccion y el loader incluido facilitan demostraciones reproducibles de prediccion espacio-temporal en cursos de vision por computador.
- Validacion de pipelines de despliegue: con 40 FPS y un unico forward pass, sirve para probar integraciones en servicios de inferencia (TorchServe, Triton, ONNX Runtime) antes de escalar a modelos mayores.
- Pruebas de robustez y compresion: al ser un modelo pequeno y con pesos en FP32, es util para experimentar con cuantizacion, pruning o destilacion en forecasting de video.

## Benchmarks y rendimiento

Resultados publicados en la model card, procedentes de la documentacion de OpenSTL y no re-medidos por el autor del espejo:

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 100 epoch | 15,6 M | 96,3 G | 40 | 129,7 | 1507,7 | 0,9454 | 27,89 | 0,05736 |

No se han publicado en la informacion disponible comparaciones numericas con otros checkpoints del benchmark mas alla de estos valores absolutos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un batch de 1 con entrada `1 x 10 x 3 x 128 x 160`; el modelo pesa unos 62 MB en FP32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta limitado por su tamano y no aprovechara GPUs de gama alta.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo con `openstl_hub.py`, exportacion a ONNX o TorchScript, TorchServe o Triton Inference Server. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia y throughput: 40 FPS reportados por OpenSTL en la configuracion de referencia; la latencia por muestra es de aproximadamente 25 ms en el hardware de medida no especificado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada / salida | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + gSTA (este checkpoint) | 15,63 M | 10 frames / 1 frame, 128 x 160 | 10 frames | Apache-2.0 (datos no comerciales) | Hugging Face y GitHub OpenSTL |
| SimVP base (OpenSTL) | no disponible en esta informacion | 10 frames / 1 frame | 10 frames | Apache-2.0 | GitHub OpenSTL |
| PredRNN / PredRNN++ (referencias clasicas) | no disponible en esta informacion | secuencia a secuencia | variable | codigo de investigacion | repos academicos |
| Earthformer / MetNet (familia de forecasting) | no disponible en esta informacion | variable | variable | variable | repos academicos |

No se dispone en la informacion proporcionada de cifras comparativas re-medidas entre estos metodos sobre el mismo split KITTI-to-Caltech; las comparaciones cuantitativas deben consultarse en el paper de OpenSTL (arXiv:2306.11249).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no responde a prompts y no soporta tool calling ni agentes.
- Resolucion y horizonte fijos: entrada de 10 frames a 128 x 160 y salida de 1 frame; no admite otras resoluciones ni horizontes sin reentrenamiento.
- Entrenado sobre KITTI y evaluado sobre Caltech Pedestrian; la generalizacion a otros dominios visuales (interiores, satelite, medica) no esta documentada.
- Riesgo de desenfoque y de perdida de detalle en el frame predicho, habitual en forecasting convolucional a corto plazo.
- Licencia de los datos: KITTI raw se distribuye con CC BY-NC-SA 3.0 (no comercial), por lo que el uso comercial de estos pesos requiere revisar esos terminos aunque el codigo y los pesos sean Apache-2.0.
- Es un espejo no oficial: el autor no esta afiliado a OpenSTL y las metricas no han sido re-evaluadas; solo se verifico la carga estricta y el round-trip a safetensors.
- Sin datos de sesgo documentados; al entrenarse con escenas de conduccion alemanas y peatones de Caltech, puede reflejar sesgos de esos dominios (iluminacion, clima, geografia, demografia).
- No se documentan variantes cuantizadas ni soporte oficial en frameworks de inferencia de alto nivel.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kitticaltech_simvp_gsta_one_ep100
- Repo del benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-KittiCaltech
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos KITTI: https://github.com/chengtan9907/OpenSTL/releases/tag/kitti-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
