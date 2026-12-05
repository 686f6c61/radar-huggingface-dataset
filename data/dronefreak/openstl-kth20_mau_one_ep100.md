# dronefreak/OpenSTL-kth20_mau_one_ep100

## Resumen

OpenSTL-kth20_mau_one_ep100 es un checkpoint de prediccion video-espaciotemporal entrenado con el metodo MAU (Motion-Aware Unit) dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. El modelo resuelve una tarea concreta de forecasting: dado un clip de 10 fotogramas de 1 canal a 128x128 pixeles, predice los 20 fotogramas siguientes de la misma secuencia, es decir, una extension temporal de tipo many-to-many sobre video en escala de grises.

No es un modelo de lenguaje ni un modelo generativo multimodal: es una red convolucional recurrente de 20,14 millones de parametros especializada en movimiento humano, entrenada sobre el dataset KTH Actions (Schüldt, Laptev y Caputo, ICPR 2004). Su relevancia es acotada pero clara para investigacion en video prediction: sirve como referencia reproducible del metodo MAU en el split kth20, con pesos identicos bit a bit al release oficial y un loader listo para usar.

Este repositorio es un espejo no oficial del checkpoint `kth20_mau_one_ep100.pth` publicado en el release `kth20-weights` de OpenSTL, convertido a safetensors y acompanado de config.json y openstl_hub.py. La licencia del codigo y los pesos es Apache-2.0, pero los terminos del dataset de entrenamiento limitan el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MAU (Motion-Aware Unit), red convolucional espaciotemporal recurrente para video prediction |
| Parametros totales | 20.138.372 (20,14 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas x 1 canal x 128 x 128 |
| Tipos de cuantizacion | no disponible (no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (pesos y codigo); dataset KTH Actions con terminos propios |
| Formato de pesos | safetensors (principal), .pth (original de PyTorch), config.json, openstl_hub.py |
| Entrada | 10 x 1 x 128 x 128 (B, T, C, H, W) en rango [0, 1] |
| Salida | 20 x 1 x 128 x 128 (B, T, C, H, W) |
| FLOPs | 399,0 G |
| FPS reportado | 8 |
| Epocas de entrenamiento | 100, scheduler OneCycle |
| Tamano del repo | 0,2 GB |
| Framework | PyTorch, OpenSTL v0.3.0, timm <= 0.6.11 |

## Arquitectura y entrenamiento

MAU es una unidad de atencion al movimiento que combina convoluciones espaciales con un mecanismo de agregacion temporal para modelar dependencias entre fotogramas. La red opera sobre secuencias de 10 fotogramas de entrada y genera 20 de salida, manteniendo resolucion 128x128 y un unico canal. El checkpoint corresponde a la reimplementacion de OpenSTL del metodo MAU original, no a la implementacion de los autores primigenios, por lo que la atribucion debe incluir a ambos equipos.

El entrenamiento se realizo durante 100 epocas con scheduler OneCycle sobre el dataset KTH Actions, que contiene seis acciones humanas (walking, jogging, running, boxing, handwaving y handclapping) grabadas en cuatro escenarios. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada de splits, ni si hubo tecnicas de refinamiento posteriores tipo RLHF o DPO, algo por otra parte esperable en un modelo de vision supervisado. El autor del espejo verifico round-trip bit-exacto a safetensors, carga estricta y forward pass en CPU con OpenSTL v0.3.0, pero no re-evaluo las metricas.

## Capacidades

- Prediccion de video a corto plazo: extiende una secuencia de 10 fotogramas a 20 fotogramas futuros coherentes.
- Forecasting espaciotemporal en escala de grises a 128x128, orientado a movimiento humano.
- Modelado de movimiento mediante la unidad MAU, con agregacion temporal de features.
- Inferencia determinista: no genera multiples muestras, produce una unica prediccion por clip.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de texto.
- No dispone de thinking mode, vision general, audio ni otras modalidades fuera del video en grises.
- No es un modelo de difusion ni un generador condicionado por texto.

## Casos de uso

- Investigacion en video prediction: sirve como baseline reproducible del metodo MAU en el split kth20 para comparar nuevas arquitecturas bajo las mismas metricas (MSE, MAE, SSIM, PSNR, LPIPS).
- Reproduccion de resultados de OpenSTL: el loader openstl_hub.py permite cargar el checkpoint con carga estricta y ejecutar un forward pass en CPU o GPU sin reentrenar.
- Prototipado de sistemas de vigilancia: prediccion de la continuacion inmediata de una secuencia de movimiento humano en camaras en grises de baja resolucion, util para detectar anomalias de trayectoria.
- Analisis de movimiento en biomecanica: extension de clips cortos de acciones KTH para estudiar la continuidad del gesto antes de un evento.
- Benchmarking de infraestructura: con 399 GFLOPs y 20,14 M de parametros, es un candidato ligero para medir latencia y throughput de pipelines de inferencia de video en GPUs de gama baja.
- Educacion y docencia: ejemplo compacto de red convolucional recurrente para ensenar forecasting espaciotemporal sin la complejidad de un modelo generativo grande.
- Preprocesado en pipelines de compresion de video: la prediccion de fotogramas futuros puede emplearse como referencia para codificacion diferencial en escenarios controlados.

## Benchmarks y rendimiento

Resultados publicados en la model card, procedentes de la documentacion de OpenSTL y no re-medidos por el autor del espejo:

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 100 epoch | 20,1 M | 399,0 G | 8 | 51,02 | 471,2 | 0,8945 | 26,73 | 0,25442 |

No se han publicado en la informacion disponible comparaciones directas con otros metodos del benchmark kth20 (PredRNN, SimVP, ConvLSTM, etc.) ni resultados por split.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con precision FP32 para un batch de 1 y entrada 10x1x128x128; el modelo pesa aproximadamente 80 MB en FP32.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son validas y en la mayoria de casos la carga es despreciable frente al modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y timm <= 0.6.11; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: el FPS reportado es 8, medido en el entorno de referencia de OpenSTL; el throughput real dependera del hardware y del tamano de batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL-kth20_mau_one_ep100 | 20,14 M | 10x1x128x128 | Video prediction KTH 10->20 | Apache-2.0 (dataset con terminos propios) | Hugging Face (espejo) |
| Otros checkpoints OpenSTL kth20 (PredRNN, SimVP, ConvLSTM) | no disponible en la informacion | 10x1x128x128 | Video prediction KTH 10->20 | Apache-2.0 | Release oficial OpenSTL |
| MAU original (implementacion de los autores) | no disponible en la informacion | no disponible | Video prediction | no disponible | No disponible en la informacion |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo acciones humanas del dataset KTH, en escala de grises y a 128x128; no generaliza a video en color, alta resolucion ni escenas arbitrarias.
- Entrada y salida fijas: 10 fotogramas de entrada y 20 de salida; no admite longitudes variables sin cambios en el codigo.
- Sesgos del dataset: KTH sobrerrepresenta acciones y escenarios concretos (cuatro escenarios de grabacion), con diversidad demografica limitada.
- Riesgo de alucinacion visual: al ser un modelo determinista de prediccion, puede generar fotogramas plausibles pero incorrectos en secuencias fuera de distribucion.
- Restricciones de licencia: aunque los pesos son Apache-2.0, los terminos del dataset KTH Actions limitan el uso a fines no comerciales; conviene revisarlos antes de cualquier despliegue productivo.
- Estado del repositorio: es un espejo no oficial, con 0 descargas y 0 likes en el momento de la consulta; no hay garantia de mantenimiento ni soporte.
- Sin cuantizaciones publicadas: no hay variantes GGUF, AWQ ni GPTQ, por lo que el despliegue en entornos con restricciones de memoria debe hacerse en FP32 o mediante cuantizacion manual.
- Sin metricas re-evaluadas: las cifras del benchmark proceden de la documentacion de OpenSTL y no han sido verificadas por el autor del espejo.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kth20_mau_one_ep100
- Repositorio benchmark OpenSTL-KTH: https://huggingface.co/dronefreak/OpenSTL-KTH
- Dataset KTH Actions (espejo): https://huggingface.co/datasets/dronefreak/KTH-Actions
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos kth20: https://github.com/chengtan9907/OpenSTL/releases/tag/kth20-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
