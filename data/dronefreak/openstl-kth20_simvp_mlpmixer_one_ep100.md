# dronefreak/OpenSTL-kth20_simvp_mlpmixer_one_ep100

## Resumen

OpenSTL-kth20_simvp_mlpmixer_one_ep100 es un checkpoint de prediccion espacio-temporal de video entrenado sobre el conjunto de datos KTH Actions, publicado como espejo no oficial del release `kth20-weights` del proyecto OpenSTL (CAIRI AI Lab, Westlake University). No es un modelo de lenguaje: es un modelo de vision que, dada una secuencia de 10 fotogramas de 128x128 en escala de grises, predice los 20 fotogramas siguientes. Implementa la arquitectura SimVP combinada con bloques MLP-Mixer, una variante puramente MLP sin atencion ni convoluciones para el modelado temporal y espacial.

El modelo tiene 20,26 millones de parametros y un coste computacional de 66,6 GFLOPs, con un rendimiento de 34 FPS en inferencia. Se entrena durante 100 epocas con un schedule OneCycle sobre KTH Actions, un benchmark clasico de reconocimiento de acciones humanas (caminar, correr, saludar, etc.) que aqui se reformula como tarea de forecasting de video.

Su relevancia es acotada pero clara: sirve como referencia reproducible y ligera para investigacion en prediccion espacio-temporal, y como punto de partida para experimentos de forecasting de video con arquitecturas eficientes en coste. El checkpoint es un espejo bit-exacto del `.pth` original, convertido a safetensors y verificado con carga estricta en OpenSTL v0.3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + MLP-Mixer (red puramente MLP para forecasting espacio-temporal) |
| Parametros totales | 20.262.657 (20,26 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 10 fotogramas x 1 canal x 128 x 128 |
| Tipos de cuantizacion | no disponible (no se publican variantes cuantizadas; FP32 por defecto) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento KTH con terminos propios |
| Formato de pesos | safetensors, PyTorch `.pth` |
| Entrada | 10 x 1 x 128 x 128 (fotogramas en [0, 1]) |
| Salida | 20 x 1 x 128 x 128 |
| FLOPs | 66,6 G |
| FPS | 34 |
| Epocas de entrenamiento | 100 (schedule OneCycle) |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

SimVP es un modelo de prediccion espacio-temporal que sustituye la atencion por bloques de convolucion y MLP para reducir coste. En esta variante, el modulo de traduccion espacio-temporal se implementa con bloques MLP-Mixer, que alternan mezclado de tokens (dimension temporal) y mezclado de canales (dimension espacial) mediante perceptrones multicapa. El resultado es una red sin atencion ni mecanismos recurrentes, con 20,26 M de parametros y 66,6 GFLOPs por muestra.

El entrenamiento se realiza sobre KTH Actions durante 100 epocas con un schedule OneCycle. La tarea es de forecasting: 10 fotogramas de entrada predicen 20 de salida. No se documentan en la informacion disponible detalles sobre composicion exacta del dataset, aumentos de datos, ni uso de RLHF/DPO (no aplicable a este tipo de modelo). El checkpoint procede del release oficial `kth20-weights` de OpenSTL y se ha verificado con carga estricta y forward pass en CPU usando OpenSTL v0.3.0; las metricas no se han re-evaluado.

## Capacidades

- Prediccion de video a corto plazo: genera 20 fotogramas futuros a partir de 10 observados, en resolucion 128x128 y un solo canal.
- Forecasting espacio-temporal de movimiento humano sobre secuencias tipo KTH (acciones como caminar, correr, saludar).
- Modelado puramente MLP: sin atencion, sin convoluciones en el modulo de mezclado, lo que simplifica el despliegue y el analisis.
- Inferencia rapida: 34 FPS en el hardware de referencia del benchmark.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No tiene capacidades multilingues ni modo thinking: no procesa texto.
- No soporta vision general (VQA, deteccion, segmentacion): su unica tarea es la prediccion de fotogramas.

## Casos de uso

- Investigacion en prediccion espacio-temporal: sirve como baseline reproducible de SimVP + MLP-Mixer sobre KTH para comparar nuevas arquitecturas con las mismas metricas (MSE, MAE, SSIM, PSNR, LPIPS).
- Prototipado de forecasting de video de bajo coste: con 20,26 M de parametros y 66,6 GFLOPs, permite iterar rapido en CPU o en una sola GPU consumer sin infraestructura pesada.
- Docencia y reproduccion de experimentos: el repo incluye `config.json`, el log de entrenamiento y un loader (`openstl_hub.py`) que reconstruye el modelo con carga estricta, lo que facilita replicar el pipeline en cursos o talleres.
- Validacion de pipelines de video: util para probar preprocesado, normalizacion y metricas de forecasting antes de escalar a modelos mayores o a otros datasets.
- Estudio de arquitecturas sin atencion: permite analizar el comportamiento de MLP-Mixer en tareas temporales frente a variantes con atencion o SSM.
- Generacion de secuencias sinteticas de movimiento humano para aumentar datasets de acciones en entornos controlados, siempre que se respeten los terminos del dataset KTH.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 100 epoch | 20,3 M | 66,6 G | 34 | 57,74 | 517,4 | 0,8886 | 25,72 | 0,28799 |

No se han publicado en la informacion disponible comparaciones directas con otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para una muestra (20,26 M de parametros y tensores de 10x1x128x128 y 20x1x128x128); el modelo completo en FP32 ocupa aproximadamente 81 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el checkpoint se ha verificado en CPU. Una RTX 4090 o A100 no son necesarias y no aportan ventaja significativa por el reducido tamano.
- Cabe holgadamente en GPU consumer: GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; el loader `openstl_hub.py` reconstruye el modelo desde el log. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 34 FPS segun el benchmark de OpenSTL; la latencia por muestra no se detalla en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + MLP-Mixer (este) | 20,26 M | 10 x 1 x 128 x 128 | Forecasting KTH 10→20 | Apache-2.0 | Hugging Face (espejo) |
| Otras variantes OpenSTL (SimVP, PredRNN, etc.) | no disponible | 10 x C x H x W | Forecasting espacio-temporal | Apache-2.0 | GitHub OpenSTL |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos numericos de modelos comparables para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Dominio muy restringido: entrenado solo en KTH Actions, con resolucion 128x128 y un canal; no generaliza a video en color, alta resolucion ni escenas arbitrarias.
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir fotogramas plausibles pero incorrectos; las metricas publicadas (SSIM 0,8886, LPIPS 0,288) reflejan error no despreciable.
- Terminos del dataset: los autores de KTH declaran el dataset para uso no comercial; conviene revisar esos terminos antes de cualquier uso comercial de los pesos, pese a la licencia Apache-2.0 del codigo.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no se han re-evaluado y proceden de la documentacion oficial.
- Dependencia de version: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; versiones distintas pueden romper la carga estricta.
- Sin cuantizaciones publicadas ni soporte documentado para motores de inferencia alternativos.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kth20_simvp_mlpmixer_one_ep100
- Dataset KTH Actions (espejo): https://huggingface.co/datasets/dronefreak/KTH-Actions
- Repo benchmark OpenSTL-KTH: https://huggingface.co/dronefreak/OpenSTL-KTH
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/kth20-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
