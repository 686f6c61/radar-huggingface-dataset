# dronefreak/OpenSTL-kitticaltech_simvp_convnext_one_ep100

## Resumen

OpenSTL-kitticaltech_simvp_convnext_one_ep100 es un checkpoint de prediccion espacio-temporal de video perteneciente al benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track), desarrollado por el CAIRI AI Lab de la Westlake University. Concretamente implementa la arquitectura SimVP con un encoder ConvNeXt, entrenada para la tarea de forecasting de 10 fotogramas de entrada a 1 fotograma de salida sobre el par de datasets KITTI (entrenamiento) y Caltech Pedestrian (evaluacion). El modelo tiene 12,47 millones de parametros y opera sobre tensores de forma 10 x 3 x 128 x 160 (entrada) y 1 x 3 x 128 x 160 (salida).

No es un modelo de lenguaje ni un modelo generativo multimodal: es un modelo puramente visual de prediccion de video, pensado para investigacion en spatiotemporal forecasting, conduccion autonoma y deteccion de peatones. Su relevancia radica en que forma parte de un benchmark reproducible y con pesos abiertos que permite comparar metodos de prediccion espacio-temporal bajo condiciones controladas.

Este repositorio es un espejo no oficial del checkpoint original `kitticaltech_simvp_convnext_one_ep100.pth` publicado en el release `kitti-weights` del repositorio GitHub de OpenSTL, convertido a safetensors con verificacion bit a bit. No esta afiliado ni respaldado por los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con encoder ConvNeXt (CNN espacio-temporal) |
| Parametros totales | 12.468.163 (12,47 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 10 fotogramas (10 x 3 x 128 x 160) |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors y .pth en fp32) |
| Idiomas soportados | no aplica (modelo visual, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento KITTI con licencia CC BY-NC-SA 3.0 (no comercial) |
| Formato de pesos | safetensors, .pth (PyTorch), config.json, openstl_hub.py |
| FLOPs | 80,2 G |
| FPS (inferencia) | 54 |
| Resolucion de entrada | 128 x 160 px, 3 canales, 10 fotogramas |
| Resolucion de salida | 128 x 160 px, 3 canales, 1 fotograma |

## Arquitectura y entrenamiento

El modelo sigue el diseno SimVP (Simplified Video Prediction), que sustituye los mecanismos de atencion complejos por un encoder-decoder convolucional puro con bloques de agregacion espacio-temporal. En esta variante, el encoder se implementa con bloques ConvNeXt en lugar de las capas convolucionales estandar de SimVP, lo que aporta normalizacion por capas, convoluciones depthwise y activaciones GELU propias de ConvNeXt. La entrada son 10 fotogramas RGB normalizados en [0, 1] y la salida es un unico fotograma predicho, lo que configura una tarea de forecasting de horizonte corto.

El entrenamiento se realizo durante 100 epochs con el scheduler OneCycle sobre el dataset KITTI raw (Geiger et al., IJRR 2013), y la evaluacion se hace sobre Caltech Pedestrian (Dollar et al., CVPR 2009), un protocolo de transferencia entre dominios habitual en el benchmark OpenSTL. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset mas alla de la fuente KITTI. No se menciona uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de vision predictiva.

## Capacidades

- Prediccion de fotogramas de video: dado un clip de 10 fotogramas, genera el siguiente fotograma en una ventana de 128 x 160 px.
- Forecasting espacio-temporal de corto horizonte en escenas de conduccion y escenas peatonales.
- Transferencia entre dominios: el checkpoint esta entrenado en KITTI y evaluado en Caltech Pedestrian, por lo que generaliza entre dos dominios visuales distintos.
- No soporta tool calling, function calling ni agentes multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision multimodal ni audio.
- Integrable en pipelines PyTorch mediante el loader `openstl_hub.py` y la API `_predict` de OpenSTL.

## Casos de uso

- Prediccion de trayectorias de peatones en entornos urbanos: el modelo puede anticipar el siguiente fotograma de una secuencia de Caltech Pedestrian, lo que permite a un sistema de asistencia a la conduccion estimar el movimiento inmediato de un peaton en los proximos instantes.
- Investigacion en prediccion de video: sirve como baseline reproducible dentro del benchmark OpenSTL para comparar nuevas arquitecturas espacio-temporales bajo el mismo protocolo KITTI a Caltech.
- Deteccion temprana de obstaculos en conduccion autonoma: al predecir el fotograma siguiente en escenas de KITTI, se puede alimentar un modulo de planificacion que reaccione antes de que el obstaculo sea visible en el fotograma actual.
- Aumento de datos para entrenamiento de detectores: los fotogramas predichos pueden usarse como datos sinteticos para aumentar la variabilidad temporal de un dataset de peatones.
- Validacion de tecnicas de compresion o cuantizacion: al ser un modelo pequeno (12,47 M de parametros, 80,2 G FLOPs), es util para medir el impacto de optimizaciones de inferencia en tareas de vision.
- Docencia y prototipado rapido: su tamano reducido permite ejecutarlo en CPU o en GPUs de gama baja para demostrar conceptos de prediccion espacio-temporal sin infraestructura pesada.
- Benchmarking de hardware: sus 54 FPS documentados permiten usarlo como carga de referencia para medir throughput de GPUs en tareas de vision.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos en este espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epoch | 12,5 M | 80,2 G | 54 | 146,8 | 1630,0 | 0,9336 | 27,19 | 0,06987 |

No se han publicado en la informacion disponible comparaciones directas con otros checkpoints del benchmark en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 12,47 M de parametros en fp32 el peso del modelo ocupa aproximadamente 50 MB, y el tensor de activaciones para un batch de 1 con 10 fotogramas de 128 x 160 es del orden de decenas de MB. En la practica cabe en cualquier GPU consumer con 2 GB o mas.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para throughput alto, cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es suficiente. En entornos de servidor, A100 o H100 no aportan ventaja significativa por el reducido tamano del modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py` y la API `_predict` de OpenSTL v0.3.0; requiere `timm<=0.6.11`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: 54 FPS segun la documentacion de OpenSTL (no re-medidos en este espejo). La latencia por fotograma seria aproximadamente 18,5 ms en el hardware de referencia no especificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + ConvNeXt (este) | 12,47 M | 10 -> 1 fotograma, 128 x 160 | Prediccion de video KITTI->Caltech | Apache-2.0 (datos KITTI no comerciales) | Hugging Face (espejo no oficial) |
| SimVP original (OpenSTL) | no disponible en la informacion | 10 -> 1 fotograma | Prediccion de video | Apache-2.0 | GitHub OpenSTL |
| Otros checkpoints OpenSTL (PredRNN, PhyDNet, etc.) | no disponible en la informacion | 10 -> 1 fotograma | Prediccion de video | Apache-2.0 | GitHub OpenSTL |

No se dispone en la informacion proporcionada de datos de rendimiento de los modelos alternativos para una comparacion cuantitativa completa.

## Limitaciones y advertencias

- Modelo puramente visual: no procesa texto ni mantiene conversaciones; no debe evaluarse como un LLM.
- Horizonte de prediccion muy corto: solo genera 1 fotograma a partir de 10, lo que limita su uso en planificacion a medio o largo plazo.
- Resolucion fija de 128 x 160 px: no soporta entradas de mayor resolucion sin reentrenamiento o adaptacion.
- Sesgos de dominio: entrenado en KITTI (escenas de conduccion alemanas) y evaluado en Caltech Pedestrian; el rendimiento puede degradarse en otros dominios visuales (interiores, camaras fijas, condiciones nocturnas no representadas).
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir fotogramas plausibles pero incorrectos en escenas con oclusiones o movimiento rapido.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datos de entrenamiento KITTI tienen licencia CC BY-NC-SA 3.0 (no comercial), por lo que el uso comercial de estos pesos debe revisarse con atencion.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas en este repositorio.
- Dependencia de version: requiere OpenSTL v0.3.0 y `timm<=0.6.11`, lo que puede complicar la integracion en entornos con versiones mas recientes.
- Sin soporte documentado para cuantizacion ni para formatos de despliegue distintos de PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kitticaltech_simvp_convnext_one_ep100
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-KittiCaltech
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos KITTI: https://github.com/chengtan9907/OpenSTL/releases/tag/kitti-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
