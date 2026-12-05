# dronefreak/OpenSTL-kth20_simvp_poolformer_one_ep100

## Resumen

OpenSTL-kth20_simvp_poolformer_one_ep100 es un checkpoint de prediccion espacio-temporal de video entrenado sobre el conjunto de datos KTH Actions. Implementa la combinacion SimVP + PoolFormer dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y publicado en la conferencia NeurIPS 2023 (track Datasets and Benchmarks). El modelo recibe 10 fotogramas de entrada de 128x128 en escala de grises y predice los 20 fotogramas siguientes, una tarea de forecasting de movimiento humano.

No es un modelo de lenguaje ni un modelo generativo de proposito general: es un modelo de vision por computador especializado en prediccion de video, con 12,38 millones de parametros y un coste de 63,6 GFLOPs por inferencia. Su relevancia radica en servir como referencia reproducible y ligera para investigacion en aprendizaje predictivo espacio-temporal, con pesos en safetensors de carga estricta y una licencia Apache-2.0 sobre el codigo.

Este repositorio de Hugging Face es un espejo no oficial del checkpoint `kth20_simvp_poolformer_one_ep100.pth` publicado por los autores de OpenSTL, con una copia en safetensors bit a bit identica y un cargador (`openstl_hub.py`) que reconstruye la configuracion a partir del log de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + PoolFormer (red convolucional de traduccion temporal acoplada a un backbone PoolFormer) |
| Parametros totales | 12.376.641 (12,38 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana fija de 10 fotogramas de entrada; salida de 20 fotogramas) |
| Tipos de cuantizacion | no disponible (pesos en precision completa; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (pesos y codigo); el dataset KTH Actions tiene terminos propios de uso no comercial |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`kth20_simvp_poolformer_one_ep100.pth`) |
| Entrada / salida | 10 x 1 x 128 x 128 -> 20 x 1 x 128 x 128 (escala de grises) |
| FLOPs por inferencia | 63,6 G |
| FPS medidos | 67 |
| Entrenamiento | 100 epocas, schedule OneCycle |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue el diseno SimVP: un encoder convolucional que comprime cada fotograma de entrada, un traductor que modela la evolucion temporal entre representaciones latentes y un decoder que reconstruye los fotogramas futuros. En esta variante el traductor se sustituye por un PoolFormer, un backbone basado en capas de pooling en lugar de atencion, lo que reduce el coste computacional manteniendo la capacidad de agregar informacion espacial y temporal. La entrada es un tensor de 10 fotogramas en escala de grises de 128x128 y la salida son 20 fotogramas del mismo tamano.

El entrenamiento se realizo durante 100 epocas con schedule OneCycle sobre el dataset KTH Actions (Schüldt, Laptev y Caputo, ICPR 2004), que contiene secuencias de video de seis acciones humanas (andar, correr, correr en el sitio, caminar en el sitio, saltar y saludar) grabadas en cuatro escenarios. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). La innovacion principal es el uso de PoolFormer como traductor temporal dentro del framework SimVP, evaluado de forma sistematica en el benchmark OpenSTL.

## Capacidades

- Prediccion de video: genera 20 fotogramas futuros a partir de 10 fotogramas observados de 128x128 en escala de grises.
- Forecasting espacio-temporal: modela la evolucion de movimiento humano en secuencias de KTH Actions.
- Reconstruccion de movimiento: adecuado para tareas de interpolacion y extrapolacion temporal de video.
- Inferencia ligera: 12,38 M de parametros y 63,6 GFLOPs, ejecutable en CPU y GPU de gama baja.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del video en escala de grises.

## Casos de uso

- Investigacion en prediccion de video: sirve como baseline reproducible para comparar metodos de aprendizaje predictivo espacio-temporal dentro del benchmark OpenSTL, con metricas MSE, MAE, SSIM, PSNR y LPIPS ya publicadas.
- Prototipado de vigilancia y monitorizacion de movimiento: el modelo puede predecir la continuacion de secuencias de personas en movimiento, util para experimentos de deteccion temprana de anomalias en video de baja resolucion.
- Generacion de interpolacion temporal: a partir de 10 fotogramas observados, los 20 predichos pueden usarse para estudiar tecnicas de aumento de tasa de fotogramas en video de vigilancia o robótica.
- Docencia y formacion en vision por computador: su tamano reducido y su licencia permisiva lo hacen adecuado para ejercicios practicos de forecasting con PyTorch y OpenSTL.
- Evaluacion de tecnicas de compresion de modelos: al ser un modelo pequeno con metricas de referencia, permite medir el impacto de cuantizacion o poda sobre la calidad de prediccion.
- Benchmarking de hardware: con 63,6 GFLOPs y 67 FPS documentados, puede emplearse para comparar throughput de GPUs y CPUs en cargas de vision.
- Reproduccion de experimentos academicos: el checkpoint permite replicar los resultados del paper OpenSTL sin reentrenar, gracias a la carga estricta verificada con OpenSTL v0.3.0.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos en este repositorio):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epocas | 12,4 M | 63,6 G | 67 | 45,44 | 400,9 | 0,9065 | 27,22 | 0,24763 |

No se han publicado en la informacion disponible resultados comparativos con otros checkpoints de OpenSTL ni con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa para un batch de 1 (12,38 M de parametros y tensores de 10x1x128x128 y 20x1x128x128).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en GTX 1650, RTX 3050, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con el cargador `openstl_hub.py` y OpenSTL v0.3.0; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 67 FPS documentados en la configuracion de referencia; no se especifica el hardware empleado en esa medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL-kth20_simvp_poolformer (este) | 12,38 M | 10 -> 20 fotogramas 128x128 | Prediccion de video KTH | Apache-2.0 (dataset con terminos propios) | Hugging Face (espejo no oficial) |
| SimVP baseline (OpenSTL) | no disponible en la informacion | 10 -> 20 fotogramas | Prediccion de video KTH | Apache-2.0 | Repositorio OpenSTL |
| Otros checkpoints OpenSTL KTH | no disponible en la informacion | 10 -> 20 fotogramas | Prediccion de video KTH | Apache-2.0 | Repositorio OpenSTL / espejos en Hugging Face |

No se dispone en la informacion proporcionada de datos numericos de modelos alternativos para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Dominio restringido: entrenado exclusivamente sobre KTH Actions (seis acciones humanas, escala de grises, 128x128); no generaliza a otros dominios de video sin reentrenamiento.
- Resolucion y modalidad limitadas: solo escala de grises y 128x128; no procesa color ni alta resolucion.
- Ventana fija: entrada de exactamente 10 fotogramas y salida de 20; no admite longitudes variables sin adaptacion.
- Riesgo de alucinacion visual: como todo modelo predictivo, puede generar fotogramas plausibles pero incorrectos en secuencias ambiguas o fuera de distribucion.
- Licencia del dataset: los autores de KTH Actions declaran el dataset para uso no comercial, por lo que conviene revisar esos terminos antes de cualquier uso comercial de los pesos, pese a que el codigo y los pesos se distribuyan bajo Apache-2.0.
- Espejo no oficial: el repositorio no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas y proceden de la documentacion original.
- Sin soporte de texto ni de lenguaje: no es adecuado para tareas de NLP, tool calling ni agentes.
- Sesgos: no documentados en la informacion disponible; el dataset KTH tiene una composicion acotada de sujetos y escenarios que puede introducir sesgos de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kth20_simvp_poolformer_one_ep100
- Dataset KTH Actions en Hugging Face: https://huggingface.co/datasets/dronefreak/KTH-Actions
- Repositorio benchmark OpenSTL-KTH: https://huggingface.co/dronefreak/OpenSTL-KTH
- Paper OpenSTL (arXiv): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL (GitHub): https://github.com/chengtan9907/OpenSTL
- Release de pesos kth20-weights: https://github.com/chengtan9907/OpenSTL/releases/tag/kth20-weights
- Release de visualizaciones vis-video: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
