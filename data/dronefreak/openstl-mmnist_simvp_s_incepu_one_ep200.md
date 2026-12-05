# dronefreak/OpenSTL-mmnist_simvp_s_incepu_one_ep200

## Resumen

OpenSTL-mmnist_simvp_s_incepu_one_ep200 es un checkpoint de prediccion espacio-temporal entrenado sobre el benchmark Moving MNIST, espejo no oficial del peso `mmnist_simvp_s_incepu_one_ep200.pth` publicado por el equipo de OpenSTL (CAIRI AI Lab, Westlake University). El modelo implementa la arquitectura SimVP con un encoder IncepU: un modelo convolucional puro, sin atencion ni recurrencia, disenado para predecir los 10 fotogramas siguientes a partir de 10 fotogramas observados de secuencias de digitos en movimiento.

El modelo forma parte de OpenSTL, un benchmark exhaustivo de aprendizaje predictivo espacio-temporal presentado en NeurIPS 2023 (Datasets and Benchmarks Track). Su relevancia es fundamentalmente metodologica y de investigacion: sirve como referencia reproducible para comparar tecnicas de forecasting video y para validar pipelines de entrenamiento en tareas sinteticas controladas, no como modelo de proposito general.

Con 57,95 millones de parametros, entrada y salida de 10 x 1 x 64 x 64, y un coste de 19,4 GFLOPs por inferencia, es un modelo ligero que cabe en cualquier GPU consumer. La licencia es Apache-2.0 y los pesos se distribuyen en safetensors y PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con encoder IncepU (CNN espacio-temporal, sin atencion) |
| Parametros totales | 57.946.113 (57,95 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 fotogramas de entrada y 10 de salida (10 x 1 x 64 x 64) |
| Tipos de cuantizacion | no disponible (checkpoint en fp32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no procesa lenguaje; entrada visual sintetica) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch (.pth) |

## Arquitectura y entrenamiento

SimVP es un predictor espacio-temporal enteramente convolucional que sigue el paradigma de "aprender a predecir el futuro" sin mecanismos de atencion. El encoder IncepU transforma cada fotograma de entrada en representaciones latentes mediante bloques tipo Inception; un modulo intermedio de traduccion modela la evolucion temporal en el espacio latente, y un decoder convolucional reconstruye los fotogramas futuros. La entrada y la salida tienen la misma forma: 10 fotogramas de 1 canal a 64 x 64 pixeles.

El entrenamiento se realizo durante 200 epocas con un scheduler OneCycle sobre Moving MNIST, un dataset sintetico generado a partir de digitos MNIST que rebotan dentro de un marco (Srivastava et al., ICML 2015). No se documenta el numero exacto de tokens ni composicion detallada del dataset mas alla de su origen sintetico. No hay RLHF ni DPO: es un modelo de regresion/forecasting entrenado con perdida de reconstruccion. El checkpoint es un espejo bit-identico del release oficial, verificado con carga estricta y forward pass en CPU con OpenSTL v0.3.0.

## Capacidades

- Prediccion de video sintetico: genera los 10 fotogramas siguientes a partir de 10 observados en secuencias Moving MNIST.
- Forecasting espacio-temporal de baja resolucion (64 x 64, 1 canal, escala de grises).
- Modelado de dinamica de movimiento de objetos simples (digitos que rebotan) con alta fidelidad estructural (SSIM 0,9268).
- Inferencia rapida: 209 FPS segun la documentacion de OpenSTL.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingues ni de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales.
- Integracion con el framework OpenSTL v0.3.0 mediante el loader `openstl_hub.py` incluido en el repo.

## Casos de uso

- Reproduccion de benchmarks academicos: sirve como baseline SimVP+IncepU para comparar nuevos metodos de prediccion espacio-temporal en Moving MNIST con las metricas publicadas (MSE 32,15; MAE 89,05; SSIM 0,9268).
- Validacion de pipelines de entrenamiento: al ser un checkpoint ligero y bien documentado, permite verificar que un entorno OpenSTL v0.3.0 funciona correctamente antes de lanzar experimentos mayores.
- Docencia e investigacion en forecasting de video: ejemplo didactico de arquitectura convolucional pura para prediccion de secuencias, sin dependencia de transformers.
- Pruebas de infraestructura de inferencia: con 57,95 M de parametros y 19,4 GFLOPs, es adecuado para medir latencia y throughput en GPUs consumer o entornos CPU antes de escalar a modelos mayores.
- Generacion de datos sinteticos de video para aumento de dataset: las predicciones pueden usarse como secuencias sinteticas controladas en experimentos de aprendizaje autosupervisado.
- Benchmarking de cuantizacion y optimizacion: al ser un modelo pequeno y con metricas de referencia claras, permite evaluar el impacto de cuantizacion o compilacion sobre la calidad de reconstruccion.
- Comparacion de encoders: permite contrastar IncepU frente a otros encoders de OpenSTL (ViT, Uniformer, etc.) manteniendo el resto del pipeline constante.

## Benchmarks y rendimiento

Resultados publicados en la model card, procedentes de la documentacion de OpenSTL y no re-medidos por el autor del espejo. Nota: la model card muestra dos filas identicas con PSNR distinto (37,97 y 21,84); se reproducen tal cual, sin corregir, por ser el dato disponible.

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 58,0 M | 19,4 G | 209 | 32,15 | 89,05 | 0,9268 | 37,97 |
| 200 epoch | 58,0 M | 19,4 G | 209 | 32,15 | 89,05 | 0,9268 | 21,84 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 57,95 M de parametros en fp32 el peso ocupa aproximadamente 0,23 GB, por lo que la inferencia cabe holgadamente en menos de 1 GB de VRAM para lotes pequenos.
- GPU recomendadas: cualquier GPU moderna es suficiente; A100, H100, RTX 4090, RTX 3090 o incluso GPUs de gama baja como GTX 1650.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1-2 GB de VRAM.
- Tambien puede ejecutarse en CPU para inferencia puntual, como demuestra la verificacion del autor (forward pass en CPU con carga estricta).
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py` y OpenSTL v0.3.0; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 209 FPS segun la documentacion de OpenSTL para el setting de 200 epocas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros metodos de OpenSTL en Moving MNIST para establecer una comparativa numerica fiable. Como referencia cualitativa, dentro del propio benchmark OpenSTL existen variantes como SimVP con encoder ViT, PredRNN, ConvLSTM o Earthformer, pero no se aportan sus metricas en este material.

| Modelo | Parametros | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| SimVP + IncepU (este) | 57,95 M | 10 -> 10 fotogramas, 64 x 64 | Apache-2.0 | Hugging Face (espejo) y release oficial OpenSTL |
| Otras variantes OpenSTL | no disponible | no disponible | Apache-2.0 | Repositorio OpenSTL |
| Alternativas de la misma tarea | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente sobre Moving MNIST sintetico: no generaliza a video real, escenas naturales ni resoluciones distintas de 64 x 64 en escala de grises.
- No es un modelo de lenguaje ni multimodal; no procesa texto, audio ni imagenes naturales.
- Las metricas no han sido re-evaluadas por el autor del espejo; proceden de la documentacion de OpenSTL y la model card contiene una inconsistencia en PSNR (37,97 frente a 21,84) que conviene verificar en la fuente original.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL, que pueden solicitar cambios o retirada.
- Los terminos de los datos de entrenamiento (Moving MNIST, derivado de MNIST) pueden imponer restricciones adicionales al uso, independientemente de la licencia Apache-2.0 del codigo y los pesos.
- Requiere la version concreta de OpenSTL (v0.3.0) y `timm<=0.6.11` para la carga estricta; otras versiones pueden no ser compatibles.
- No apto para produccion en tareas del mundo real: su uso previsto es investigacion y benchmarking.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_simvp_s_incepu_one_ep200
- Repo benchmark Moving MNIST: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
