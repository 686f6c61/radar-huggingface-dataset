# dronefreak/OpenSTL-kitticaltech_simvp_mlpmixer_one_ep100

## Resumen

OpenSTL-kitticaltech_simvp_mlpmixer_one_ep100 es un checkpoint de prediccion espacio-temporal de video perteneciente al benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y publicado en NeurIPS 2023 (Datasets and Benchmarks Track). El modelo implementa la arquitectura SimVP combinada con bloques MLP-Mixer, y esta entrenado para predecir el siguiente fotograma a partir de una secuencia de 10 fotogramas de entrada, con una resolucion de 128x160 pixeles y 3 canales RGB.

El checkpoint ha sido entrenado sobre el dataset KITTI raw (secuencias de conduccion) y evaluado sobre Caltech Pedestrian, un escenario de transferencia entre dominios que mide la capacidad de generalizacion del modelo. Con 22,24 millones de parametros y 83,5 GFLOPs por inferencia, es un modelo ligero orientado a investigacion en forecasting espacio-temporal, no a generacion de video general.

Este repositorio es un espejo no oficial del checkpoint original publicado en el release `kitti-weights` del repositorio OpenSTL en GitHub. Incluye una copia bit-exacta en safetensors, un `config.json` con los hiperparametros registrados y un script de carga (`openstl_hub.py`) verificado con OpenSTL v0.3.0. Su relevancia actual es como referencia reproducible para comparar metodos de prediccion espacio-temporal dentro del ecosistema OpenSTL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con bloques MLP-Mixer (CNN encoder + MLP-Mixer temporal) |
| Parametros totales | 22.236.163 (22,24 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | secuencia de 10 fotogramas de entrada, 1 de salida |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan variantes GGUF/AWQ) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento KITTI con CC BY-NC-SA 3.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |
| Resolucion de entrada/salida | 10 x 3 x 128 x 160 -> 1 x 3 x 128 x 160 |
| FLOPs por inferencia | 83,5 G |
| FPS reportados | 60 |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

SimVP es una arquitectura de prediccion espacio-temporal que sustituye los mecanismos de atencion por convoluciones y MLPs. El modelo consta de un encoder convolucional que comprime cada fotograma de entrada, un modulo de traduccion temporal (en esta variante implementado con bloques MLP-Mixer) que modela las dependencias entre fotogramas, y un decoder convolucional que reconstruye el fotograma predicho. La variante MLP-Mixer aplica mezclas de tokens y canales sobre la dimension temporal, lo que reduce el coste computacional frente a alternativas basadas en transformers.

El entrenamiento se realizo durante 100 epocas con un scheduler OneCycle sobre el dataset KITTI raw (Geiger et al., IJRR 2013) y se evaluo en Caltech Pedestrian (Dollár et al., CVPR 2009) en el protocolo 10 a 1 fotograma. No se documenta en la informacion disponible el numero exacto de tokens o fotogramas de entrenamiento, la composicion detallada del dataset, ni el uso de RLHF/DPO (no aplica en un modelo de vision). La innovacion principal es la propia combinacion SimVP + MLP-Mixer dentro del benchmark OpenSTL, que permite comparar de forma homogenea metodos de forecasting espacio-temporal.

## Capacidades

- Prediccion del siguiente fotograma en secuencias de video de 10 fotogramas de entrada a 128x160 px.
- Forecasting espacio-temporal en escenarios de conduccion y peatones.
- Transferencia entre dominios: entrenado en KITTI, evaluado en Caltech Pedestrian.
- Inferencia rapida (60 FPS reportados) gracias a su tamano reducido y arquitectura convolucional/MLP.
- No soporta tool calling, function calling ni agentes.
- No dispone de modo thinking, vision general, audio ni capacidades multilingues.
- No es un modelo de lenguaje: no genera texto ni codigo.

## Casos de uso

- Investigacion en prediccion de video: servir como baseline reproducible de SimVP + MLP-Mixer dentro del benchmark OpenSTL para comparar nuevos metodos de forecasting espacio-temporal.
- Prediccion de trayectorias en conduccion autonoma: dado un historico de 10 fotogramas de camara frontal, estimar el siguiente fotograma para anticipar movimiento de vehiculos y peatones en entornos urbanos.
- Deteccion temprana de peatones: el modelo, evaluado sobre Caltech Pedestrian, permite estudiar la anticipacion de la posicion de peatones en el siguiente instante, util en sistemas de asistencia a la conduccion.
- Validacion de pipelines de video: al ser ligero (22 M de parametros, 0,2 GB), sirve para probar infraestructuras de inferencia de video (preprocesado, batching, exportacion) antes de desplegar modelos mayores.
- Docencia y formacion: ejemplo didactico de arquitectura SimVP con MLP-Mixer y de evaluacion con metricas MSE, MAE, SSIM, PSNR y LPIPS.
- Reproducibilidad de experimentos: el repo incluye safetensors bit-exacto, log de entrenamiento y loader estricto, lo que facilita replicar resultados sin reentrenar.
- Benchmarking de hardware: sus 83,5 GFLOPs y 60 FPS permiten medir throughput de GPUs en tareas de vision por video.

## Benchmarks y rendimiento

Resultados reportados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epocas | 22,2 M | 83,5 G | 60 | 207,9 | 1835,9 | 0,9133 | 26,29 | 0,07750 |

No se han publicado en la informacion disponible comparaciones numericas con otros metodos del benchmark OpenSTL para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un batch de 1 (10 x 3 x 128 x 160 de entrada y 22 M de parametros).
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4090, A100 o H100 ejecutarian la inferencia sin problemas. No requiere GPU de datacenter.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1650 o superiores con 4 GB de VRAM.
- Despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de vision). El uso previsto es via PyTorch con el loader `openstl_hub.py` y OpenSTL v0.3.0, o mediante exportacion a TorchScript/ONNX por parte del usuario.
- Latencia y throughput: 60 FPS reportados en la documentacion de OpenSTL; la latencia exacta depende del hardware y no se especifica.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros checkpoints del benchmark OpenSTL (por ejemplo, variantes con ViT, ConvLSTM o PredRNN) para establecer una comparativa numerica fiable. Como referencia cualitativa:

| Modelo | Parametros | Contexto (frames) | Licencia | Disponibilidad |
|---|---|---|---|---|
| SimVP + MLP-Mixer (este) | 22,2 M | 10 -> 1 | Apache-2.0 (pesos) | Hugging Face (espejo) |
| Otras variantes OpenSTL | no disponible | no disponible | Apache-2.0 | GitHub / Hugging Face |
| Alternativas de prediccion de video | no disponible | no disponible | variable | variable |

## Limitaciones y advertencias

- Modelo de vision especializado: no genera texto, codigo ni mantiene conversaciones; no debe evaluarse como un LLM.
- Entrenado exclusivamente en KITTI raw y evaluado en Caltech Pedestrian; el rendimiento fuera de esos dominios (interiores, camaras fijas, otras resoluciones) no esta documentado.
- Resolucion fija de 128x160 px y horizonte de prediccion de un solo fotograma; no soporta secuencias mas largas ni resoluciones mayores sin reentrenamiento.
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir fotogramas plausibles pero incorrectos en escenas no vistas.
- Sesgos derivados de los datasets: KITTI y Caltech Pedestrian estan capturados en entornos de conduccion concretos (ciudades europeas y americanas), lo que puede introducir sesgos geograficos y de condiciones de iluminacion.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datos de entrenamiento KITTI tienen licencia CC BY-NC-SA 3.0 (no comercial). Es necesario revisar esos terminos antes de cualquier uso comercial de los pesos derivados.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas en este repositorio.
- Requiere OpenSTL v0.3.0 y `timm<=0.6.11`; versiones distintas pueden romper la carga estricta del checkpoint.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ) ni soporte para frameworks de inferencia de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kitticaltech_simvp_mlpmixer_one_ep100
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-KittiCaltech
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/kitti-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0 (texto): https://www.apache.org/licenses/LICENSE-2.0
