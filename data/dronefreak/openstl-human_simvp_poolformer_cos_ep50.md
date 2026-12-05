# dronefreak/OpenSTL-human_simvp_poolformer_cos_ep50

## Resumen

OpenSTL-human_simvp_poolformer_cos_ep50 es un checkpoint de prediccion espacio-temporal de video basado en la combinacion SimVP + PoolFormer, publicado como espejo no oficial de los pesos oficiales del proyecto OpenSTL (CAIRI AI Lab, Westlake University). El modelo resuelve una tarea concreta: dado un historico de 4 fotogramas de video (4 x 3 x 256 x 256), predecir los 4 fotogramas siguientes, es decir, forecasting de video a corto plazo. No es un modelo de lenguaje ni un modelo generativo multimodal: es un modelo de vision por computador especializado en prediccion de movimiento humano sobre el dataset Human3.6M.

Con 31,21 millones de parametros totales, es un modelo compacto y ligero (repo de 0,3 GB) que se ejecuta en una unica GPU consumer. La arquitectura combina el paradigma SimVP (Simple Video Prediction) con un backbone PoolFormer, un transformer sin atencion basado en pooling por token. El checkpoint se entreno durante 50 epocas con un scheduler de tipo coseno y se distribuye en formato safetensors con copia identica en bits del .pth original.

Su relevancia actual es la de servir como referencia reproducible y facil de cargar para investigacion en prediccion espacio-temporal, dentro del benchmark OpenSTL presentado en NeurIPS 2023 Datasets and Benchmarks Track. No es un modelo de proposito general ni compite con modelos fundacionales: su valor esta en la evaluacion controlada y en la comparacion de metodos de video prediction.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + PoolFormer (transformer sin atencion, metaformer con pooling por token) |
| Parametros totales | 31.212.291 (31,21 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 4 fotogramas (4 x 3 x 256 x 256) |
| Tipos de cuantizacion | no disponible (no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | no aplica (modelo de vision, no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, .pth (PyTorch), config.json, openstl_hub.py |
| FLOPs | 156,0 (segun tabla de resultados de la model card) |
| FPS reportados | 30 |
| Entrada / salida | 4 x 3 x 256 x 256 -> 4 x 3 x 256 x 256 |
| Entrenamiento | 50 epocas, scheduler coseno |
| Dataset | Human3.6M (Ionescu et al., TPAMI 2014) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma SimVP, un framework de prediccion de video que aprende la dinamica temporal de forma puramente convolucional o hibrida, y sustituye el encoder por un PoolFormer. PoolFormer es un MetaFormer que reemplaza el mecanismo de self-attention por una operacion de average pooling por token, lo que reduce drasticamente el coste computacional manteniendo una mezcla global de informacion entre tokens. La combinacion resultante procesa secuencias de 4 fotogramas RGB de 256 x 256 y genera los 4 fotogramas siguientes con la misma resolucion.

El entrenamiento se realizo sobre Human3.6M, un dataset de captura de movimiento humano con licencia academica propia, durante 50 epocas con un scheduler de learning rate coseno. No se documentan en la informacion disponible detalles sobre el numero exacto de tokens de entrenamiento, composicion del dataset mas alla de Human3.6M, ni si se aplico RLHF/DPO (no aplicable en este dominio). El checkpoint publicado es un espejo no oficial: se ha verificado la conversion bit-exacta a safetensors, la carga estricta y un forward pass en CPU con OpenSTL v0.3.0, pero las metricas de la model card provienen de la documentacion oficial de OpenSTL y no se han re-evaluado.

## Capacidades

- Prediccion de video a corto plazo: dado un historico de 4 fotogramas, genera los 4 fotogramas siguientes (4 -> 4 frames).
- Forecasting espacio-temporal de movimiento humano sobre secuencias de 256 x 256 RGB.
- Modelado de dinamicas temporales mediante SimVP y mezcla espacial mediante PoolFormer.
- Inferencia ligera: 31,21 M de parametros y 156,0 FLOPs, con 30 FPS reportados.
- Integracion con el ecosistema OpenSTL v0.3.0 mediante el loader `openstl_hub.py`.
- Carga estricta verificada en CPU y conversion bit-exacta a safetensors.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, texto, audio ni capacidades multilingues.

## Casos de uso

- Investigacion en prediccion de video: usar el checkpoint como baseline reproducible de SimVP + PoolFormer sobre Human3.6M para comparar con otros metodos del benchmark OpenSTL, gracias a que las metricas y la configuracion estan documentadas.
- Evaluacion de arquitecturas MetaFormer: el modelo sirve para estudiar el impacto de sustituir self-attention por pooling en tareas de forecasting espacio-temporal, con un coste de 156,0 FLOPs y 30 FPS.
- Prototipado de sistemas de analisis de movimiento: en laboratorios de vision por computador, el modelo puede predecir la continuacion de secuencias de pose o movimiento capturadas con camaras RGB para tareas de analisis offline.
- Docencia y reproduccion de experimentos: al ser un repo de 0,3 GB con script de carga verificado, es adecuado para cursos y tutoriales sobre video prediction y OpenSTL.
- Benchmarking de hardware: con 31,21 M de parametros y 30 FPS reportados, sirve para medir throughput y latencia de GPUs consumer en cargas de vision temporal.
- Generacion de secuencias sinteticas de movimiento para aumento de datos: los 4 fotogramas predichos pueden emplearse como datos aumentados en pipelines de entrenamiento de modelos de reconocimiento de accion, siempre que la licencia del dataset lo permita.
- Comparacion de metodos de prediccion: integrado en OpenSTL, permite lanzar experimentos cruzados con otros checkpoints del mismo benchmark (p. ej. variantes SimVP puras o ConvLSTM) bajo la misma configuracion.

## Benchmarks y rendimiento

Resultados reportados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 50 epoch | 31,2 M | 156,0 | 30 | 118,4 | 1484,1 | 0,9827 | 33,78 | 0,03313 |

No se han publicado en la informacion disponible comparaciones con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 31,21 M de parametros y entradas de 4 x 3 x 256 x 256, la inferencia cabe holgadamente en GPUs consumer de 8 GB o menos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para pruebas puntuales (verificado en la model card).
- Cabe en GPU consumer: si, sin problemas, dado el tamano reducido del modelo.
- Opciones de despliegue: OpenSTL v0.3.0 con PyTorch, `timm<=0.6.11`, `huggingface_hub` y `safetensors`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 30 FPS reportados en la model card; no se detalla el hardware empleado para esa medicion.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros modelos comparables bajo la misma configuracion. Como referencia cualitativa, dentro del benchmark OpenSTL existen otras variantes (SimVP puro, ConvLSTM, PredRNN, MIM, etc.) evaluadas sobre Human3.6M, pero no se han incluido sus numeros en esta ficha para no inventar datos.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL-human_simvp_poolformer_cos_ep50 | 31,21 M | 4 x 3 x 256 x 256 | MSE 118,4 / PSNR 33,78 | Apache-2.0 | Hugging Face (espejo) |
| Otras variantes OpenSTL | no disponible | no disponible | no disponible | Apache-2.0 | GitHub OpenSTL |
| Modelos fundacionales de video | no disponible | no disponible | no disponible | variable | variable |

## Limitaciones y advertencias

- Modelo especializado: no es un modelo de lenguaje ni multimodal; no procesa texto, audio ni instrucciones.
- Entrada y salida fijas: 4 fotogramas de 3 x 256 x 256 a 4 fotogramas de 3 x 256 x 256; no admite otras resoluciones o longitudes sin reentrenamiento.
- Dominio limitado: entrenado exclusivamente sobre Human3.6M, por lo que su generalizacion a otros dominios de video no esta garantizada.
- Licencia del dataset: Human3.6M se distribuye bajo licencia academica propia tras registro; sus terminos pueden restringir el uso comercial de modelos entrenados con el, aunque los pesos se publiquen como Apache-2.0.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no se han re-evaluado, solo se ha verificado la carga estricta y la conversion bit-exacta.
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir fotogramas plausibles pero incorrectos en movimiento rapido, oclusiones o secuencias fuera de distribucion.
- Sesgos: no documentados en la informacion disponible; al entrenarse sobre un dataset academico de captura de movimiento, puede heredar sesgos de composicion del mismo.
- Sin soporte de cuantizacion documentado: no se ofrecen variantes GGUF ni INT8/INT4, lo que limita optimizaciones de despliegue en entornos sin PyTorch.
- Dependencia de version: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; versiones mas recientes pueden romper la carga estricta.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-human_simvp_poolformer_cos_ep50
- Repo del benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-Human3.6M
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos oficiales: https://github.com/chengtan9907/OpenSTL/releases/tag/human-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Dataset Human3.6M: http://vision.imar.ro/human3.6m
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
