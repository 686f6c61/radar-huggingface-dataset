# dronefreak/OpenSTL-kitticaltech_predrnnpp_one_ep100

## Resumen

OpenSTL-kitticaltech_predrnnpp_one_ep100 es un checkpoint de prediccion video-espaciotemporal (spatiotemporal forecasting) que implementa el metodo PredRNN++ dentro del benchmark OpenSTL. Lo publica el usuario dronefreak como espejo no oficial del peso `kitticaltech_predrnnpp_one_ep100.pth` de la release `kitti-weights` del repositorio OpenSTL (CAIRI AI Lab, Westlake University). No es un modelo de lenguaje: es una red recurrente espaciotemporal que, dadas 10 observaciones consecutivas de un frame de 3x128x160 pixeles, predice el siguiente frame.

El modelo resuelve el problema de forecasting de video a corto plazo en el escenario de conduccion KITTI → Caltech Pedestrian. Con 38,49 millones de parametros, 1803 GFLOPs y 12 FPS, esta pensado para investigacion en prediccion de movimiento de peatones y escenas de trafico. Su relevancia actual es acotada: sirve como baseline reproducible del benchmark OpenSTL y como referencia para comparar metodos de prediccion espaciotemporal.

La arquitectura es una RNN espaciotemporal (PredRNN++) con celdas ST-LSTM y memoria en zigzag, entrenada 100 epocas con schedule OneCycle. El contexto de entrada es fijo (10 frames) y la salida es un unico frame, sin soporte de texto, tool calling ni capacidades de agente. La licencia del codigo es Apache-2.0, pero los datos de entrenamiento (KITTI) tienen terminos no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN++ (RNN espaciotemporal con ST-LSTM y memoria en zigzag) |
| Parametros totales | 38.494.208 (38,49 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 10 frames de entrada (10 x 3 x 128 x 160); salida de 1 frame |
| Tipos de cuantizacion | no disponible (checkpoint en precision original; no se documentan variantes GGUF/AWQ) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento KITTI con terminos no comerciales (CC BY-NC-SA 3.0) |
| Formato de pesos | safetensors y .pth (PyTorch) |

## Arquitectura y entrenamiento

PredRNN++ es una red neuronal recurrente espaciotemporal. Cada celda utiliza ST-LSTM (Spatio-Temporal LSTM) con una unidad de transicion en zigzag que propaga estado entre capas y a lo largo del tiempo, lo que permite modelar dependencias espacio-temporales de corto y medio plazo. La entrada es un tensor de forma 10 x 3 x 128 x 160 (10 frames RGB de 128x160) y la salida es 1 x 3 x 128 x 160. El checkpoint corresponde a la reimplementacion de PredRNN++ en OpenSTL v0.3.0.

El entrenamiento se realizo durante 100 epocas con schedule OneCycle sobre KITTI raw (Geiger et al., IJRR 2013) y se evalua sobre Caltech Pedestrian (Dollár et al., CVPR 2009). No se documentan en la informacion disponible detalles sobre numero de tokens, composicion exacta del dataset, ni uso de RLHF/DPO (no aplica a este tipo de modelo). El autor indica que las metricas provienen de la documentacion de OpenSTL y no fueron re-medidas; la conversion a safetensors se verifico como bit-exacta con carga estricta y forward pass en CPU con OpenSTL v0.3.0.

## Capacidades

- Prediccion de video a corto plazo: dado un historico de 10 frames, genera el siguiente frame de la secuencia.
- Forecasting espaciotemporal en escenas de conduccion y peatones (KITTI → Caltech Pedestrian).
- Modelado de movimiento y dinamica de escena a resolucion 128x160.
- Inferencia en CPU y GPU (se verifico forward pass en CPU con OpenSTL v0.3.0).
- Carga estricta de pesos desde safetensors o .pth mediante el loader `openstl_hub.py`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, texto, vision general, audio ni modo thinking.
- No dispone de capacidades multilingues (no procesa lenguaje).

## Casos de uso

- Baseline reproducible en investigacion: utilizar el checkpoint como referencia fija para comparar nuevos metodos de prediccion espaciotemporal dentro del benchmark OpenSTL, gracias a que las metricas y el protocolo estan documentados.
- Prediccion de trayectorias de peatones: en sistemas de asistencia a la conduccion, predecir el siguiente frame de una escena de Caltech Pedestrian para anticipar movimiento de viandantes a corto plazo.
- Deteccion temprana de colisiones en video de trafico: integrar la prediccion de frames en un pipeline que compare el frame predicho con el real para generar senales de anomalia en escenas KITTI.
- Estudio de metodos de memoria recurrente: analizar el comportamiento de ST-LSTM y la memoria en zigzag de PredRNN++ frente a alternativas como ConvLSTM o SimVP en tareas de forecasting.
- Prototipado de sistemas de vigilancia: forecasting de secuencias de video de baja resolucion (128x160) para anticipar eventos en escenas monitorizadas.
- Docencia y reproduccion de resultados: usar el checkpoint y el GIF de comparacion ground truth vs prediccion para ilustrar el funcionamiento de modelos de prediccion de video en cursos de vision por computador.
- Evaluacion de robustez de modelos espacio-temporales: medir MSE, MAE, SSIM, PSNR y LPIPS sobre el checkpoint para estudiar sensibilidad a dominios y condiciones de iluminacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 100 epoch | 38,5 M | 1803 G | 12 | 125,5 | 1453,2 | 0,9433 | 28,02 | 0,13210 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos (ConvLSTM, SimVP, PredRNN, etc.) para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: reducida; con 38,49 M de parametros en FP32 el peso ocupa aproximadamente 154 MB, y el coste dominante es la activacion de los 10 frames de entrada (10 x 3 x 128 x 160). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes. Tambien funciona en CPU (verificado forward pass en CPU con OpenSTL v0.3.0).
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0, `timm<=0.6.11`, `huggingface_hub` y `safetensors`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: 12 FPS segun la model card (1803 GFLOPs por inferencia).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de benchmarks de modelos alternativos comparables (PredRNN, ConvLSTM, SimVP u otros metodos del benchmark OpenSTL) sobre el mismo split KITTI → Caltech Pedestrian. Por tanto, la comparativa cuantitativa se marca como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| OpenSTL-kitticaltech_predrnnpp_one_ep100 | 38,49 M | 10 frames in / 1 out | Apache-2.0 (datos no comerciales) | Hugging Face | MSE 125,5; SSIM 0,9433; PSNR 28,02 |
| PredRNN (original) | no disponible | no disponible | no disponible | no disponible | no disponible |
| ConvLSTM (referencia OpenSTL) | no disponible | no disponible | no disponible | no disponible | no disponible |
| SimVP (referencia OpenSTL) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- Horizonte de prediccion muy corto: solo predice 1 frame a partir de 10; no esta disenado para forecasting de largo plazo.
- Resolucion fija y baja (128x160): no admite entradas de mayor resolucion sin reentrenamiento o adaptacion.
- Dominio restringido: entrenado en KITTI raw y evaluado en Caltech Pedestrian; el rendimiento puede degradarse fuera de escenas de conduccion o peatones.
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir frames plausibles pero incorrectos en escenas complejas o con oclusiones.
- Restricciones de licencia: aunque el codigo y los pesos son Apache-2.0, los datos de entrenamiento KITTI tienen terminos no comerciales (CC BY-NC-SA 3.0); hay que revisarlos antes de cualquier uso comercial de los pesos.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no fueron re-medidas por el publicador del espejo.
- Sesgos conocidos: no documentados en la informacion disponible; previsiblemente hereda los sesgos de composicion de KITTI y Caltech Pedestrian.
- Sin garantias de produccion: no se documentan pruebas de robustez, calibracion ni evaluacion en dominios distintos al de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kitticaltech_predrnnpp_one_ep100
- Repositorio benchmark en HF: https://huggingface.co/dronefreak/OpenSTL-KittiCaltech
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/kitti-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
