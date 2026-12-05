# dronefreak/OpenSTL-human_predrnnpp_cos_ep50

## Resumen

OpenSTL-human_predrnnpp_cos_ep50 es un checkpoint de prediccion video-espaciotemporal entrenado con el metodo PredRNN++ dentro del benchmark OpenSTL. Lo publica el usuario dronefreak como espejo no oficial del peso `human_predrnnpp_cos_ep50.pth` liberado por el CAIRI AI Lab de la Westlake University en el repositorio oficial de OpenSTL. No es un modelo de lenguaje: es un modelo de vision que, dadas 4 imagenes consecutivas de 3x256x256 pixeles, predice los 4 fotogramas siguientes de una secuencia de movimiento humano del dataset Human3.6M.

El modelo tiene 39,3 millones de parametros y una ventana fija de 4 fotogramas de entrada y 4 de salida. Su relevancia es practica para quien quiera reproducir resultados del benchmark OpenSTL sin depender del formato `.pth` original: el autor anade una copia bit a bit en safetensors, un `config.json` con los hiperparametros registrados y un cargador (`openstl_hub.py`) que reconstruye el modelo con carga estricta. Las metricas publicadas (MSE 110,0, MAE 1452,2, SSIM 0,9832, PSNR 34,02, LPIPS 0,03196) proceden de la documentacion de OpenSTL y no han sido re-evaluadas por el autor del espejo.

El checkpoint se entreno durante 50 epocas con un schedule de learning rate coseno sobre Human3.6M. Es un modelo de investigacion, sin soporte de texto, tool calling ni agentes, y su uso comercial esta condicionado por la licencia academica del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN++ (red recurrente espaciotemporal con celdas ST-LSTM y GHU, reimplementada en OpenSTL) |
| Parametros totales | 39.305.216 (39,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 4 fotogramas de entrada (4 x 3 x 256 x 256) y 4 de salida |
| Tipos de cuantizacion | no disponible; pesos en safetensors y `.pth` en precision original (fp32) |
| Idiomas soportados | no disponible (modelo de vision, sin entrada de texto) |
| Licencia | Apache-2.0 (pesos y codigo OpenSTL); el dataset Human3.6M tiene licencia academica propia |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`.pth`) |
| FLOPs | 1033,0 (segun documentacion de OpenSTL) |
| FPS | 18 |
| Entrada / salida | 4 x 3 x 256 x 256 / 4 x 3 x 256 x 256 |

## Arquitectura y entrenamiento

PredRNN++ es una red recurrente espaciotemporal disenada para prediccion de video. Combina celdas ST-LSTM con un modulo de transicion de gradiente (GHU, Gradient Highway Unit) que mitiga el desvanecimiento del gradiente en secuencias largas y permite propagar informacion entre pasos temporales de forma mas estable que un LSTM apilado convencional. La implementacion incluida es la de OpenSTL, no la del paper original de PredRNN++, aunque el autor pide citar tambien el trabajo original.

El entrenamiento se realizo sobre Human3.6M (Ionescu et al., TPAMI 2014), un dataset de captura de movimiento humano con secuencias de video. El checkpoint corresponde a 50 epocas con schedule coseno; los hiperparametros exactos estan registrados en el `config.json` incluido. No hay informacion sobre el numero de tokens ni sobre tecnicas de RLHF o DPO, ya que no aplican a este tipo de modelo. El autor del espejo verifico la conversion: round trip bit-exacto a safetensors, carga estricta y forward pass en CPU con OpenSTL v0.3.0, con SHA-256 de cada fichero tras la subida. Las metricas no se re-evaluaron.

## Capacidades

- Prediccion de fotogramas futuros: dado un bloque de 4 imagenes RGB de 256x256, genera los 4 fotogramas siguientes de la secuencia.
- Modelado de movimiento humano: entrenado especificamente sobre Human3.6M, captura dinamica de cuerpos y articulaciones en video.
- Prediccion espaciotemporal determinista: produce una unica salida, sin muestreo estocastico ni modo de pensamiento.
- Evaluacion reproducible: incluye cargador (`openstl_hub.py`) y configuracion para reconstruir el modelo y verificar la carga.
- No soporta tool calling, function calling, agentes, texto, audio ni vision general fuera del dominio de video.
- No tiene capacidades multilingues: no procesa lenguaje.

## Casos de uso

- Reproduccion de benchmarks: cargar el checkpoint con `openstl_hub.py` y OpenSTL v0.3.0 para replicar las metricas publicadas (MSE, MAE, SSIM, PSNR, LPIPS) en Human3.6M sin depender del `.pth` original.
- Investigacion en prediccion de video: usar el modelo como baseline PredRNN++ en comparativas con otros metodos de OpenSTL (SimVP, ConvLSTM, etc.) sobre el mismo split 4 a 4.
- Prototipado de interpolacion temporal: generar los 4 fotogramas intermedios o posteriores de una secuencia corta de movimiento para tareas de aumento de frame rate en video de laboratorio.
- Docencia y divulgacion: el GIF incluido y la salida determinista facilitan demostraciones visuales de prediccion espaciotemporal en clases o articulos.
- Validacion de pipelines de conversion: servir como caso de prueba para verificar cargas estrictas, conversiones a safetensors y despliegues en CPU con OpenSTL.
- Analisis de movimiento en captura de video: alimentar el modelo con secuencias de 4 fotogramas de un sujeto para estudiar la evolucion prevista de la pose en los siguientes 4 instantes, dentro de entornos controlados.
- Pruebas de integracion en sistemas de vision: usar el forward pass en CPU como smoke test de un pipeline de inferencia antes de escalar a otros modelos de OpenSTL.

## Benchmarks y rendimiento

Resultados publicados en la documentacion de OpenSTL para el checkpoint `human_predrnnpp_cos_ep50` (no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 50 epoch | 39,3 M | 1033,0 | 18 | 110,0 | 1452,2 | 0,9832 | 34,02 | 0,03196 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos de OpenSTL para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 39,3 M de parametros (unos 157 MB en fp32). Con una entrada de 1 x 4 x 3 x 256 x 256 y 4 fotogramas de salida, la inferencia cabe holgadamente en menos de 1 GB de VRAM para batch 1.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo se ejecuta en CPU sin problemas, como verifica el propio autor.
- GPU de consumo: cabe en cualquier GPU consumer moderna (GTX 1060, RTX 2060, RTX 3060, RTX 4090) e incluso en iGPU con suficiente memoria compartida.
- Despliegue: no hay soporte nativo en vLLM, TGI, llama.cpp ni Ollama, ya que no es un modelo de lenguaje. El despliegue se hace con PyTorch y OpenSTL v0.3.0, usando el cargador `openstl_hub.py` incluido.
- Latencia y throughput: 18 FPS segun la documentacion de OpenSTL; el autor no ha medido latencia propia.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros checkpoints de OpenSTL sobre Human3.6M para establecer una comparativa numerica fiable. Como referencia cualitativa, el benchmark OpenSTL incluye alternativas de la misma categoria (prediccion espaciotemporal 4 a 4) como SimVP, ConvLSTM, PredCNN o MIM, pero sus metricas concretas para este split no estan disponibles en la informacion facilitada. Cualquier comparacion numerica requeriria consultar la documentacion oficial de OpenSTL.

## Limitaciones y advertencias

- Modelo de vision, no de lenguaje: no procesa texto, no responde preguntas y no soporta tool calling ni agentes.
- Ventana fija de 4 fotogramas de entrada y 4 de salida; no admite secuencias mas largas ni resoluciones distintas de 256x256 sin reentrenamiento o adaptacion.
- Entrenado exclusivamente sobre Human3.6M: el dominio es movimiento humano en video de laboratorio; el rendimiento fuera de ese dominio no esta garantizado.
- Licencia del dataset: Human3.6M se distribuye bajo licencia academica tras registro y sus terminos pueden restringir el uso comercial de modelos entrenados con el. Revisarlos antes de cualquier despliegue productivo.
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir fotogramas plausibles pero incorrectos en secuencias ambiguas o fuera de distribucion.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas y proceden de la documentacion oficial.
- Sin cuantizaciones publicadas: no hay versiones GGUF, int8 ni int4; el uso en produccion requiere conversion manual si se necesita reducir memoria.
- Modelo de investigacion con 0 descargas y 0 likes en el momento de la ficha: no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-human_predrnnpp_cos_ep50
- Repositorio benchmark OpenSTL-Human3.6M: https://huggingface.co/dronefreak/OpenSTL-Human3.6M
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/human-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Dataset Human3.6M: http://vision.imar.ro/human3.6m
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
