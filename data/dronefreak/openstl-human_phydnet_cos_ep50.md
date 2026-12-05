# dronefreak/OpenSTL-human_phydnet_cos_ep50

## Resumen

OpenSTL-human_phydnet_cos_ep50 es un checkpoint de prediccion espacio-temporal de video publicado como espejo no oficial del release `human-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. El modelo resuelve la tarea de forecasting de fotogramas: recibe 4 imagenes RGB de 256x256 y predice los 4 fotogramas siguientes, aplicado al conjunto de datos Human3.6M de captura de movimiento humano.

A pesar del nombre, el checkpoint contiene en realidad una red SimVP, no una PhyDNet: el log de entrenamiento original registra `method: simvp` y los pesos cargan estrictamente con esa arquitectura. El autor del espejo lo advierte explicitamente en la model card. Con 4,22 millones de parametros, es un modelo muy ligero orientado a investigacion y benchmarking, no a generacion de video general.

Su relevancia es acotada: sirve como referencia reproducible del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track) para comparar metodos de prediccion espacio-temporal, y como ejemplo de empaquetado en safetensors de pesos originalmente distribuidos en formato `.pth`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (red convolucional espacio-temporal; etiquetada como PhyDNet en el release original) |
| Parametros totales | 4.227.011 (4,22 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 4 fotogramas de 3x256x256 |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth` en precision original) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, `.pth` (PyTorch) |

## Arquitectura y entrenamiento

El modelo es una SimVP: una arquitectura convolucional que codifica la secuencia de entrada, aplica un modulo de traduccion espacio-temporal en el espacio latente y decodifica para producir los fotogramas futuros. La entrada es un tensor de forma `(1, 4, 3, 256, 256)` con valores en `[0, 1]` y la salida `(1, 4, 3, 256, 256)`. El checkpoint incluye `config.json` con los hiperparametros registrados en el log y un cargador `openstl_hub.py` que reconstruye el metodo y hace carga estricta con OpenSTL v0.3.0.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno sobre Human3.6M, un dataset de captura de movimiento humano distribuido bajo licencia academica propia (Ionescu et al., TPAMI 2014). No se documentan en la informacion disponible el numero de tokens o muestras, la composicion exacta del dataset ni el uso de RLHF o DPO (no aplicable a un modelo de vision). El espejo verifica un round-trip bit-exacto a safetensors y un forward pass en CPU, pero no re-evalua las metricas.

## Capacidades

- Prediccion de fotogramas futuros de video a partir de 4 fotogramas observados (forecasting 4 a 4).
- Modelado de movimiento humano en secuencias de Human3.6M (pose y apariencia a nivel de pixel).
- Inferencia en CPU y GPU con PyTorch; requiere OpenSTL v0.3.0 y `timm<=0.6.11`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales.

## Casos de uso

- Benchmark de metodos espacio-temporales: usar el checkpoint como referencia SimVP con metricas publicadas (MSE 125,7; MAE 1614,7; SSIM 0,9804; PSNR 39,84; LPIPS 0,03709) para comparar nuevas arquitecturas en Human3.6M.
- Reproduccion de resultados academicos: cargar los pesos con `openstl_hub.py` y verificar el forward pass para replicar la tabla del paper OpenSTL sin reentrenar.
- Prototipado de prediccion de movimiento: alimentar secuencias de 4 fotogramas de 256x256 y obtener los 4 siguientes para explorar interpolacion o extrapolacion temporal en videos de personas.
- Validacion de pipelines de conversion de formato: el repo sirve de ejemplo de migracion bit-exacta de `.pth` a safetensors con carga estricta, util para integrar checkpoints antiguos en flujos modernos.
- Docencia e investigacion en vision por computador: modelo ligero (4,22 M de parametros) que cabe en cualquier GPU consumer y permite experimentar con forecasting espacio-temporal sin grandes recursos.
- Pruebas de infraestructura de inferencia: por su tamano reducido y sus 57 FPS reportados, es adecuado para validar despliegues de PyTorch en entornos con recursos limitados.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 50 epoch | 4,2 M | 19,1 | 57 | 125,7 | 1614,7 | 0,9804 | 39,84 | 0,03709 |

No se han publicado en la informacion disponible comparaciones directas con otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con entrada de 4x3x256x256 en precision FP32; el modelo tiene 4,22 M de parametros.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en A100, H100, RTX 4090 y tambien en GPUs integradas o CPU.
- Cabe holgadamente en GPU consumer (GTX 1050, RTX 2060, RTX 3060, etc.).
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 57 FPS reportados en la documentacion de OpenSTL; no se especifica el hardware de medida.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros checkpoints de OpenSTL (PredRNN, ConvLSTM, MIM, etc.) ni de modelos comparables de forecasting espacio-temporal, por lo que no es posible establecer una comparativa con cifras verificables.

## Limitaciones y advertencias

- El checkpoint esta etiquetado como PhyDNet pero contiene una red SimVP; el log original registra `method: simvp` y los pesos solo cargan con esa arquitectura.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL.
- El dataset Human3.6M tiene licencia academica propia que puede restringir usos comerciales; hay que revisar sus terminos antes de desplegar el modelo.
- Las metricas no han sido re-evaluadas por el autor del espejo; proceden de la documentacion de OpenSTL.
- Modelo de vision sin capacidades linguisticas, de razonamiento ni de agentes; no es un LLM.
- Entrada y salida fijas (4 fotogramas de 3x256x256); no admite longitudes de contexto variables.
- Riesgo de alucinacion visual: al ser un modelo generativo de pixeles, puede producir fotogramas plausibles pero incorrectos en escenarios fuera de la distribucion de Human3.6M.
- Sin sesgos documentados en la informacion disponible, aunque el dataset de entrenamiento (captura de movimiento en laboratorio) puede no representar condiciones reales diversas.
- Requiere versiones concretas de dependencias (`timm<=0.6.11`, OpenSTL v0.3.0), lo que puede complicar la integracion en entornos modernos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-human_phydnet_cos_ep50
- Repositorio benchmark Human3.6M: https://huggingface.co/dronefreak/OpenSTL-Human3.6M
- Paper OpenSTL (arXiv): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/human-weights
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Dataset Human3.6M: http://vision.imar.ro/human3.6m
