# dronefreak/OpenSTL-kitticaltech_simvp_poolformer_one_ep100

## Resumen

OpenSTL-kitticaltech_simvp_poolformer_one_ep100 es un checkpoint de prediccion espacio-temporal de video publicado en Hugging Face por el usuario dronefreak como espejo no oficial del release oficial de OpenSTL. Implementa la arquitectura SimVP con un backbone PoolFormer, entrenada para la tarea de prediccion de fotogramas futuros sobre el par de datasets KITTI (entrenamiento) y Caltech Pedestrian (evaluacion). El modelo recibe 10 fotogramas RGB de 128x160 pixeles y predice el siguiente fotograma.

El modelo es relevante como referencia reproducible del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track), un marco de evaluacion homogeneo para aprendizaje predictivo espacio-temporal. Con 12,38 millones de parametros y 79,8 GFLOPs por inferencia, es un modelo ligero disenado para investigacion en forecasting de video, no para generacion de texto ni tareas de lenguaje. No es un modelo de lenguaje: no procesa ni genera texto.

La ficha describe un checkpoint de vision por computador orientado a prediccion de video, con licencia Apache-2.0 en el codigo pero con datos de entrenamiento (KITTI) bajo terminos no comerciales, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con backbone PoolFormer (red convolucional/transformer para prediccion espacio-temporal) |
| Parametros totales | 12.377.923 (12,38 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas de 3x128x160 |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en fp32) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidad linguistica) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento KITTI con terminos no comerciales |
| Formato de pesos | safetensors y PyTorch .pth |
| Entrada | tensor (batch, 10, 3, 128, 160) en rango [0, 1] |
| Salida | tensor (batch, 1, 3, 128, 160) |
| FLOPs | 79,8 G |
| FPS | 51 |
| Epocas de entrenamiento | 100 (schedule OneCycle) |

## Arquitectura y entrenamiento

El modelo combina SimVP (Simplified Video Prediction), un marco de prediccion de video que prescinde de modulos recurrentes complejos y emplea un encoder-decoder convolucional con un modulo de traduccion intermedio, con un backbone PoolFormer. PoolFormer sustituye el mecanismo de atencion por operaciones de pooling como token mixer, lo que reduce el coste computacional frente a transformers clasicos manteniendo capacidad de modelado espacial. La entrada son 10 fotogramas consecutivos de 3x128x160 y la salida es un unico fotograma predicho de la misma resolucion.

El entrenamiento se realizo durante 100 epocas con schedule OneCycle sobre el dataset KITTI raw (Geiger et al., IJRR 2013) y la evaluacion se hace sobre Caltech Pedestrian (Dollar et al., CVPR 2009). No se documenta el numero exacto de tokens ni la composicion detallada del dataset mas alla de estas dos fuentes. No hay RLHF ni DPO: es un modelo de regresion de pixeles entrenado con perdida de reconstruccion, no un modelo generativo de lenguaje. El checkpoint es un espejo bit-identico del release oficial kitti-weights de OpenSTL, verificado con carga estricta y forward en CPU con OpenSTL v0.3.0.

## Capacidades

- Prediccion de fotogramas de video: dado un historial de 10 fotogramas, genera el siguiente fotograma RGB de 128x160.
- Forecasting espacio-temporal en escenarios de conduccion y peatones (dominio KITTI y Caltech Pedestrian).
- Inferencia en CPU y GPU (verificado forward en CPU con OpenSTL v0.3.0).
- Integracion con el ecosistema OpenSTL mediante el loader `openstl_hub.py` incluido en el repo.
- No soporta tool calling, function calling ni agentes: es un modelo puramente visual.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del video.

## Casos de uso

- Investigacion en prediccion de video: servir como baseline reproducible para comparar metodos de forecasting espacio-temporal dentro del benchmark OpenSTL, gracias a sus metricas publicadas (MSE, MAE, SSIM, PSNR, LPIPS).
- Prediccion de trayectorias de peatones: el modelo se entrena con KITTI y se evalua en Caltech Pedestrian, por lo que es adecuado para experimentos de anticipacion de movimiento de peatones en escenas urbanas a baja resolucion.
- Sistemas de asistencia a la conduccion en fase de prototipo: prediccion del siguiente fotograma para deteccion temprana de obstaculos o cambios de escena en video de camara frontal, siempre en entorno de investigacion por las restricciones de licencia de KITTI.
- Validacion de pipelines de vision: al ser un modelo pequeno (12,38 M de parametros) y rapido (51 FPS), sirve para probar infraestructura de inferencia de video, carga de safetensors y despliegue en CPU antes de escalar a modelos mayores.
- Docencia y formacion: ejemplo didactico de arquitectura SimVP + PoolFormer y de evaluacion con metricas de reconstruccion de imagen (SSIM, PSNR, LPIPS).
- Reproduccion de experimentos: el repo incluye el log de entrenamiento y el config.json con hiperparametros, lo que permite reproducir el entrenamiento y verificar resultados del paper OpenSTL.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epocas | 12,4 M | 79,8 G | 51 | 153,4 | 1613,5 | 0,9334 | 27,38 | 0,07000 |

No se han publicado en la informacion disponible comparaciones con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamano del modelo (12,38 M de parametros, aproximadamente 50 MB de pesos) mas el coste de activaciones para un batch de 10 fotogramas de 3x128x160.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Funciona en GTX 1060, RTX 3060, RTX 4090 y similares.
- Cabe en GPU consumer y en CPU: el forward en CPU esta verificado con OpenSTL v0.3.0.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py` del repo; OpenSTL v0.3.0 (rama OpenSTLv0.3.0); requiere `timm<=0.6.11`, `huggingface_hub` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Throughput: 51 FPS segun la model card; latencia por inferencia aproximadamente 19,6 ms en el hardware de referencia no especificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP+PoolFormer (este) | 12,38 M | 10 fotogramas 3x128x160 | Prediccion de video | Apache-2.0 (datos KITTI no comercial) | Hugging Face (espejo no oficial) |
| Otros checkpoints OpenSTL (SimVP, ConvLSTM, PredRNN, etc.) | variable | variable | Prediccion de video | Apache-2.0 | Release oficial kitti-weights en GitHub |
| Modelos de prediccion de video generativos (p. ej. diffusion video) | cientos de M a miles de M | variable | Generacion de video | variable | variable |

No se dispone en la informacion proporcionada de una comparativa numerica con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no responde preguntas ni genera codigo. Cualquier uso en ese sentido es invalido.
- Entrada y salida fijas: solo acepta 10 fotogramas de 3x128x160 y predice un unico fotograma; no escala a otras resoluciones o longitudes sin reentrenamiento.
- Licencia de datos: aunque los pesos son Apache-2.0, el entrenamiento usa KITTI raw (CC BY-NC-SA 3.0), de uso no comercial; verificar terminos antes de cualquier uso comercial de los pesos.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no fueron re-medidas por el autor del espejo.
- Riesgo de alucinacion visual: al ser un modelo de regresion de pixeles, puede generar fotogramas borrosos o fisicamente inconsistentes en escenas fuera de la distribucion de KITTI/Caltech.
- Dominio limitado: rendimiento optimizado para escenas de conduccion y peatones; no se garantiza en otros dominios de video.
- Sin informacion sobre sesgos demograficos o geograficos mas alla de los inherentes a los datasets de origen.
- Descargas y likes nulos en el momento de la consulta: no hay validacion comunitaria del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kitticaltech_simvp_poolformer_one_ep100
- Repo benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-KittiCaltech
- Paper OpenSTL (arXiv): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos kitti-weights: https://github.com/chengtan9907/OpenSTL/releases/tag/kitti-weights
- Release de visualizaciones vis-video: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- GIF de demostracion: https://huggingface.co/dronefreak/OpenSTL-kitticaltech_simvp_poolformer_one_ep100/resolve/main/assets/kitticaltech_SimVP_Poolformer.gif
