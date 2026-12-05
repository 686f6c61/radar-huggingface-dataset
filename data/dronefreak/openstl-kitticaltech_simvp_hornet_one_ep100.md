# dronefreak/OpenSTL-kitticaltech_simvp_hornet_one_ep100

## Resumen

OpenSTL-kitticaltech_simvp_hornet_one_ep100 es un checkpoint de prediccion espacio-temporal de video perteneciente al benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Universidad de Westlake y publicado en la track de Datasets and Benchmarks de NeurIPS 2023. El modelo combina la arquitectura SimVP (un codificador-decodificador convolucional para forecasting de video) con bloques HorNet (convoluciones con funciones de orden superior) para predecir el siguiente fotograma a partir de una secuencia de 10 fotogramas de entrada. Este repositorio concreto es un espejo no oficial del peso original `kitticaltech_simvp_hornet_one_ep100.pth` publicado en la release `kitti-weights` del repositorio GitHub de OpenSTL, con una copia bit a bit en formato safetensors.

El modelo opera sobre tensores de forma `10 x 3 x 128 x 160` (10 fotogramas RGB de 128x160) y produce una salida de `1 x 3 x 128 x 160`. Con 15,26 millones de parametros, es un modelo compacto pensado para experimentacion en prediccion de video y no para generacion de texto ni tareas de lenguaje. Su relevancia radica en que sirve como referencia reproducible del benchmark KITTI-to-Caltech Pedestrian de OpenSTL, util para comparar metodos de forecasting espacio-temporal.

La licencia del codigo y los pesos es Apache-2.0, pero los datos de entrenamiento (KITTI raw) tienen licencia CC BY-NC-SA 3.0, lo que impone restricciones de uso no comercial que deben revisarse antes de cualquier despliegue productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + HorNet (codificador-decodificador convolucional con convoluciones de orden superior) |
| Parametros totales | 15.262.723 (15,26 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada fija de 10 fotogramas) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo de vision, no procesa lenguaje) |
| Licencia | Apache-2.0 (pesos y codigo); datos de entrenamiento KITTI con CC BY-NC-SA 3.0 |
| Formato de pesos | safetensors y .pth (PyTorch) |

## Arquitectura y entrenamiento

SimVP es una arquitectura de forecasting de video basada en un codificador-decodificador convolucional que comprime la secuencia de entrada en un espacio latente y la expande para predecir los fotogramas futuros. En esta variante, los bloques internos se sustituyen por HorNet, que emplea convoluciones con funciones de orden superior (gnConv) para capturar dependencias espaciales de mayor alcance sin recurrir a atencion global. La entrada es una secuencia de 10 fotogramas de 3 canales y 128x160 pixeles, y la salida es un unico fotograma de la misma resolucion.

El entrenamiento se realizo durante 100 epocas con un scheduler OneCycle sobre el dataset KITTI raw (Geiger et al., IJRR 2013) y se evaluo en Caltech Pedestrian (Dollár et al., CVPR 2009). No se documenta el numero exacto de tokens ni composicion del dataset mas alla de estas dos fuentes, ni si hubo RLHF/DPO (no aplica a un modelo de vision). El checkpoint se distribuye con un `config.json` que recoge los hiperparametros registrados en el log de entrenamiento y un script `openstl_hub.py` para reconstruir el modelo y cargar los pesos de forma estricta.

## Capacidades

- Prediccion del siguiente fotograma en secuencias de video de 10 a 1 fotograma.
- Forecasting espacio-temporal sobre escenas de conduccion y peatones.
- Reconstruccion de un fotograma futuro a partir de contexto visual corto (10 frames).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del video.
- Salida limitada a un unico fotograma de 3x128x160; no genera secuencias largas de forma nativa.

## Casos de uso

- Benchmark reproducible de prediccion de video: sirve como referencia fija para comparar nuevos metodos de forecasting espacio-temporal contra el resultado publicado de OpenSTL (MSE 152,8; SSIM 0,9365) en el split KITTI-to-Caltech.
- Investigacion en conduccion autonoma: permite estudiar la evolucion de escenas de trafico prediciendo el siguiente fotograma a partir de 10 observaciones, util para analizar oclusiones y movimiento de peatones.
- Deteccion temprana de peatones: al predecir el fotograma siguiente en Caltech Pedestrian, puede alimentar pipelines de alerta que anticipen la posicion de un peaton antes de que aparezca en el frame real.
- Validacion de arquitecturas convolucionales: el bloque HorNet puede aislarse para medir su aportacion frente a SimVP base en tareas de forecasting, usando este checkpoint como linea base.
- Prototipado de sistemas de vigilancia: prediccion de movimiento en secuencias de camaras fijas de baja resolucion (128x160), adecuado para entornos con recursos limitados.
- Educacion y docencia: ejemplo compacto (15,26 M de parametros) para ensenar forecasting de video, carga de safetensors y evaluacion con MSE/SSIM/PSNR/LPIPS.
- Pruebas de integracion de OpenSTL: el script `openstl_hub.py` permite verificar instalaciones de OpenSTL v0.3.0 y el flujo de carga estricta en CPU o GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 100 epoch | 15,3 M | 94,4 G | 43 | 152,8 | 1637,9 | 0,9365 | 27,09 | 0,06004 |

No se han publicado resultados comparativos adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (15,26 M de parametros, ~61 MB de pesos en fp32; ~30 MB en fp16). El cuello de botella es el tensor de entrada (10x3x128x160) y las activaciones intermedias, no los pesos.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo con holgura. Tambien funciona en CPU para inferencia puntual.
- Cabe en cualquier GPU consumer, incluidas GTX 1650 o integradas con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0, carga via `openstl_hub.py` y `safetensors`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: el benchmark reporta 43 FPS en la configuracion de evaluacion de OpenSTL; el hardware exacto no se especifica en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + HorNet (este) | 15,26 M | 10 frames 3x128x160 | MSE 152,8; SSIM 0,9365 | Apache-2.0 (datos NC) | Hugging Face (espejo) |
| SimVP base (OpenSTL) | no disponible en esta ficha | 10 frames 3x128x160 | no disponible | Apache-2.0 | OpenSTL GitHub |
| Otros metodos OpenSTL (PredRNN, ConvLSTM, etc.) | no disponible | 10 frames 3x128x160 | no disponible | Apache-2.0 | OpenSTL GitHub |

No se dispone de datos numericos de los modelos alternativos en la informacion proporcionada; la comparativa completa esta en el paper de OpenSTL (arXiv:2306.11249).

## Limitaciones y advertencias

- Modelo de vision especializado: no genera texto, no razona y no responde a instrucciones en lenguaje natural.
- Entrada y salida fijas: 10 fotogramas de 3x128x160 de entrada y 1 fotograma de salida; no admite otras resoluciones ni longitudes sin reentrenamiento.
- Restriccion de licencia de datos: KITTI raw esta bajo CC BY-NC-SA 3.0, por lo que el uso comercial de estos pesos debe revisarse aunque el codigo sea Apache-2.0.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no se han re-evaluado, solo se verifico la carga estricta y el round-trip bit a bit.
- Riesgo de alucinacion visual: como cualquier modelo generativo de video, puede producir fotogramas plausibles pero incorrectos en escenas con oclusiones o movimiento rapido.
- Sesgos derivados de los datos: entrenado en KITTI (conduccion en entornos urbanos alemanes) y evaluado en Caltech Pedestrian; el rendimiento puede degradarse en dominios visuales distintos.
- Sin soporte documentado de cuantizacion: no hay variantes GGUF/INT8 oficiales, lo que limita optimizaciones agresivas de despliegue.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria adicional mas alla de la del autor del espejo.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kitticaltech_simvp_hornet_one_ep100
- Repositorio benchmark en HF: https://huggingface.co/dronefreak/OpenSTL-KittiCaltech
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/kitti-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
