# dronefreak/OpenSTL-mmnist_dmfvn_one_ep200

## Resumen

OpenSTL-mmnist_dmfvn_one_ep200 es un checkpoint de prediccion de video espacio-temporal entrenado sobre el benchmark Moving MNIST dentro del marco OpenSTL, un banco de pruebas de aprendizaje predictivo espacio-temporal publicado en NeurIPS 2023 (Datasets and Benchmarks Track) por el CAIRI AI Lab de la Westlake University. El modelo implementa DMVFN (Deformable Motion Vector Field Network), un metodo de prediccion de fotogramas futuros que modela el movimiento mediante campos vectoriales deformables, y se distribuye aqui como espejo no oficial del peso original `mmnist_dmfvn_one_ep200.pth` en formato safetensors con copia bit a bit.

El modelo resuelve una tarea muy acotada: dado un clip de 10 fotogramas de 1 canal y 64x64 pixeles, predecir los 10 fotogramas siguientes. No es un modelo de lenguaje ni un modelo generativo de proposito general; es una red convolucional recurrente de 3,52 millones de parametros pensada para investigacion en forecasting espacio-temporal y para servir de linea base reproducible frente a otros metodos del benchmark OpenSTL (SimVP, PredRNN, ConvLSTM, etc.).

Su relevancia es metodologica: permite reproducir con precision los resultados reportados en la documentacion de OpenSTL sobre Moving MNIST (MSE 123,67, MAE 179,96, SSIM 0,8140, PSNR 16,15) sin depender del formato PyTorch original, y ofrece un cargador (`openstl_hub.py`) que reconstruye la configuracion exacta a partir del log de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DMVFN (Deformable Motion Vector Field Network), red convolucional recurrente para prediccion de video |
| Parametros totales | 3.522.922 (3,52 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas de 1x64x64 |
| Tipos de cuantizacion | no disponible (no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no aplica (modelo de vision, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`mmnist_dmfvn_one_ep200.pth`) |

## Arquitectura y entrenamiento

DMVFN es una red neuronal convolucional recurrente que predice el siguiente fotograma estimando un campo de vectores de movimiento deformable entre fotogramas consecutivos y aplicando una deformacion espacial sobre el fotograma anterior. Este diseno sustituye el flujo optico clasico por un modulo aprendido de deformacion, lo que permite capturar movimiento no rigido con un coste computacional muy bajo: 0,2 GFLOPs por inferencia y 1145 FPS segun la documentacion de OpenSTL. La entrada es un tensor de forma `(batch, 10, 1, 64, 64)` y la salida un unico fotograma `(batch, 1, 64, 64)` que se realimenta de forma autorregresiva para generar los 10 fotogramas de salida.

El entrenamiento se realizo durante 200 epocas con planificador OneCycle sobre Moving MNIST (Srivastava et al., ICML 2015), un dataset sintetico generado combinando digitos MNIST en movimiento dentro de un lienzo de 64x64. No se documenta el numero exacto de tokens ni de muestras, ni el uso de RLHF/DPO (no aplica a un modelo de vision). El checkpoint es un espejo no oficial del release `mmnist-weights` del repositorio OpenSTL; la unica modificacion respecto al original es el empaquetado en safetensors, un `config.json` con los hiperparametros registrados y el script `openstl_hub.py`. El autor declara verificacion bit a bit del round trip safetensors, carga estricta y forward en CPU con OpenSTL v0.3.0, pero las metricas no se han re-evaluado.

## Capacidades

- Prediccion de video espacio-temporal: genera los 10 fotogramas siguientes a partir de 10 fotogramas de entrada de 64x64 en escala de grises.
- Forecasting autorregresivo: la salida de cada paso se realimenta como entrada del siguiente.
- Modelado de movimiento deformable mediante campos vectoriales aprendidos (DMVFN).
- Inferencia en CPU y GPU con un unico forward pass; no requiere VGG19 (solo el wrapper de entrenamiento lo descarga para la perdida).
- Integracion con el ecosistema OpenSTL v0.3.0 mediante `openstl_hub.load_openstl`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingues, vision general, audio ni modo thinking.

## Casos de uso

- Reproduccion de lineas base en investigacion: sirve para verificar resultados de DMVFN sobre Moving MNIST frente a otros metodos del benchmark OpenSTL (SimVP, PredRNN, ConvLSTM, PhyDNet) con las mismas condiciones de entrada y salida.
- Docencia y divulgacion de prediccion espacio-temporal: su tamano de 3,52 M de parametros y su inferencia en CPU permiten ejecutarlo en un portatil para ilustrar conceptos de forecasting de video sin infraestructura GPU.
- Pruebas de pipelines de video: util para validar codigo de carga, preprocesado y postprocesado de tensores `(B, T, C, H, W)` en frameworks propios antes de escalar a modelos mayores.
- Benchmarking de hardware: con 1145 FPS y 0,2 GFLOPs por inferencia, es un candidato para medir throughput y latencia de frameworks de inferencia (PyTorch eager, TorchScript, ONNX) en GPUs de gama baja.
- Generacion de datos sinteticos de movimiento: puede emplearse para producir secuencias de digitos en movimiento con fines de aumento de datos o test de algoritmos de tracking.
- Comparacion de metodos de deformacion: permite aislar el efecto del campo de vectores deformable frente a arquitecturas basadas en atencion o en convoluciones recurrentes puras en tareas de movimiento simple.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL para el checkpoint de 200 epocas (no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 3,5 M | 0,2 G | 1145 | 123,67 | 179,96 | 0,8140 | 16,15 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos del benchmark OpenSTL.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para un batch de 1; el modelo tiene 3,52 M de parametros (unos 14 MB en fp32).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, RTX 4090, RTX 3090, RTX 2080 o superiores funcionan sin problema.
- Cabe en cualquier GPU de consumo, incluidas GTX 1650, RTX 3050 o incluso iGPU con suficiente memoria compartida.
- Despliegue: PyTorch nativo (recomendado), exportacion a ONNX o TorchScript; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tamano).
- Latencia y throughput: 1145 FPS y 0,2 GFLOPs por inferencia segun la documentacion de OpenSTL; el forward en CPU es viable para pruebas puntuales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL DMVFN (este) | 3,52 M | 10 fotogramas 1x64x64 | Moving MNIST 10 a 10 | Apache-2.0 | Hugging Face (espejo) |
| OpenSTL SimVP | no disponible en la informacion | Moving MNIST | Moving MNIST 10 a 10 | Apache-2.0 | Repo OpenSTL |
| OpenSTL PredRNN | no disponible en la informacion | Moving MNIST | Moving MNIST 10 a 10 | Apache-2.0 | Repo OpenSTL |
| OpenSTL ConvLSTM | no disponible en la informacion | Moving MNIST | Moving MNIST 10 a 10 | Apache-2.0 | Repo OpenSTL |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada; las cifras de MSE, MAE, SSIM y PSNR de cada metodo deben consultarse en la documentacion oficial de OpenSTL.

## Limitaciones y advertencias

- Modelo de proposito muy especifico: solo predice fotogramas de 1x64x64 en escala de grises; no admite otras resoluciones, canales ni longitudes de secuencia sin reentrenamiento.
- Entrenado exclusivamente sobre Moving MNIST (digitos sinteticos en movimiento); no generaliza a video real ni a dominios distintos.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; el autor original puede solicitar cambios o retirada.
- Las metricas no han sido re-evaluadas por el autor del espejo; proceden de la documentacion de OpenSTL.
- Riesgo de degradacion acumulativa en predicciones autorregresivas largas (drift) por la realimentacion de la salida.
- Sin sesgos linguisticos ni de contenido, pero el dataset MNIST subyacente puede presentar sesgos de representacion de digitos manuscritos.
- Licencia Apache-2.0 permite uso comercial del codigo y pesos, pero los terminos del dataset Moving MNIST (derivado de MNIST) pueden restringir algunos usos; el autor lo advierte explicitamente.
- No apto para produccion en tareas de vision general, NLP, agentes o tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_dmfvn_one_ep200
- Repo benchmark Moving MNIST en HF: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
