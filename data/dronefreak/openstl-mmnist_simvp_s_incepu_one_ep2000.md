# dronefreak/OpenSTL-mmnist_simvp_s_incepu_one_ep2000

## Resumen

OpenSTL-mmnist_simvp_s_incepu_one_ep2000 es un checkpoint de prediccion espacio-temporal de video entrenado sobre el conjunto de datos sintetico Moving MNIST. Lo desarrolla originalmente el CAIRI AI Lab de la Westlake University en el marco del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track), y esta publicacion concreta en Hugging Face es un espejo no oficial creado por el usuario dronefreak que convierte los pesos originales en `.pth` a safetensors con carga estricta verificada.

El modelo implementa la arquitectura SimVP (Simpler yet Powerful Video Prediction) combinada con el encoder IncepU, un diseno convolucional puro que evita mecanismos de atencion y transformers para la tarea de forecasting. Recibe 10 fotogramas de 64x64 en escala de grises y predice los 10 siguientes, con 57,95 millones de parametros y 19,4 GFLOPs por inferencia.

Es relevante como referencia reproducible para investigacion en prediccion de video y series espacio-temporales: ofrece un baseline ligero, con licencia Apache-2.0 y pesos verificados bit a bit respecto al release oficial, util para comparar metodos de video prediction sin necesidad de reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con encoder IncepU (CNN pura, sin atencion) |
| Parametros totales | 57.946.113 (57,95 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 10 fotogramas de 1x64x64) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth` en FP32) |
| Idiomas soportados | no aplica (modelo de vision, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |
| FLOPs por inferencia | 19,4 GFLOPs |
| FPS reportado | 209 |
| Entrada / salida | 10 x 1 x 64 x 64 → 10 x 1 x 64 x 64 |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

SimVP es un modelo convolucional puro para prediccion de video que sustituye los mecanismos de atencion por bloques de convolucion separables en el tiempo y el espacio. El encoder IncepU, inspirado en Inception, procesa cada fotograma con ramas paralelas de distinto tamano de kernel para capturar patrones a multiples escalas. El predictor intermedio modela la dinamica temporal y el decoder reconstruye los fotogramas futuros. El resultado es una arquitectura mas simple y rapida que los transformers de video, con 19,4 GFLOPs y 209 FPS en la configuracion reportada.

El entrenamiento se realizo durante 2000 epocas con el scheduler OneCycle sobre Moving MNIST, un dataset sintetico generado a partir de digitos MNIST que se mueven con velocidad y trayectoria aleatorias y rebotan en los bordes del encuadre. No se emplearon tecnicas de RLHF ni DPO, ya que no es un modelo de lenguaje. La model card indica que las metricas provienen de la documentacion oficial de OpenSTL y no han sido re-evaluadas por el autor del espejo; la verificacion realizada se limita a la conversion bit a bit a safetensors, la carga estricta y un forward pass en CPU con OpenSTL v0.3.0.

## Capacidades

- Prediccion de video a corto plazo: genera 10 fotogramas futuros a partir de 10 fotogramas observados.
- Forecasting espacio-temporal sobre secuencias de 64x64 en un canal (escala de grises).
- Modelado de movimiento y trayectorias de objetos simples, como los digitos de Moving MNIST.
- Inferencia rapida en CPU y GPU gracias a su naturaleza convolucional (209 FPS reportados).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del video en escala de grises.

## Casos de uso

- Investigacion en prediccion de video: sirve como baseline reproducible para comparar nuevos metodos de forecasting espacio-temporal sobre Moving MNIST con metricas MSE, MAE, SSIM y PSNR estandarizadas.
- Docencia y demostraciones: su tamano reducido (58 M de parametros) y su rapidez permiten ejecutar ejemplos de video prediction en portatiles o entornos sin GPU dedicada.
- Validacion de pipelines de conversion de pesos: el repo incluye la verificacion bit a bit safetensors frente a `.pth`, util como referencia para auditar conversiones de checkpoints.
- Pruebas de integracion con OpenSTL: el loader `openstl_hub.py` y el `config.json` reconstruido a partir del log facilitan probar la libreria en pipelines de CI.
- Prototipado de sistemas de vigilancia o seguimiento de objetos simples: aunque limitado a 64x64 y un canal, permite validar arquitecturas de forecasting antes de escalar a datos reales.
- Benchmarking de hardware: con 19,4 GFLOPs y 209 FPS, es un candidato para medir throughput de GPUs y CPUs en tareas de inferencia convolucional de video.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Configuracion | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 2000 epocas, OneCycle | 58,0 M | 19,4 G | 209 | 21,15 | 64,15 | 0,9536 | 23,99 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos sobre el mismo benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un lote de 1 (58 M de parametros, ~232 MB de pesos mas activaciones de 10x1x64x64).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso una GPU integrada pueden ejecutar el modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM.
- Tambien funciona en CPU: la model card verifica un forward pass en CPU con OpenSTL v0.3.0.
- Opciones de despliegue: OpenSTL v0.3.0 (rama `OpenSTLv0.3.0`), PyTorch nativo, `huggingface_hub` para descarga y `safetensors` para carga. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 209 FPS reportados en la configuracion de referencia; la latencia real dependera del hardware y del tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + IncepU (este) | 57,95 M | 10 x 1 x 64 x 64 | MSE 21,15 / SSIM 0,9536 | Apache-2.0 | Hugging Face (espejo) y release oficial |
| Otros metodos de OpenSTL (p. ej. PredRNN, ConvLSTM) | no disponible en la informacion | 10 x 1 x 64 x 64 | no disponible en la informacion | Apache-2.0 en el repo OpenSTL | GitHub OpenSTL |
| SimVP con otros encoders (p. ej. ViT, Uniformer) | no disponible en la informacion | 10 x 1 x 64 x 64 | no disponible en la informacion | Apache-2.0 | GitHub OpenSTL |

La informacion proporcionada no incluye resultados numericos de los metodos alternativos de OpenSTL, por lo que no es posible una comparacion cuantitativa detallada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre Moving MNIST: no generaliza a video real, color, alta resolucion ni escenas complejas.
- Entrada y salida fijas de 10 fotogramas de 1x64x64; no admite otras resoluciones ni longitudes sin reentrenamiento.
- Es un espejo no oficial: el autor no esta afiliado a OpenSTL y las metricas no han sido re-evaluadas, solo verificada la integridad de los pesos.
- Riesgo de alucinacion en el sentido de predicciones fisicamente implausibles fuera de la distribucion de entrenamiento.
- No es un modelo de lenguaje: no tiene sesgos linguisticos pero si las limitaciones propias de un dataset sintetico de digitos.
- La licencia Apache-2.0 cubre el codigo y los pesos, pero los datos de entrenamiento (MNIST) tienen sus propios terminos que pueden restringir ciertos usos.
- No apto para produccion en tareas de vision general; su uso previsto es investigacion y benchmarking.
- Requiere instalar OpenSTL v0.3.0 y `timm<=0.6.11` para cargar el modelo correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_simvp_s_incepu_one_ep2000
- Repo agregado OpenSTL-MovingMNIST: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del repo OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
