# dronefreak/OpenSTL-mmnist_cifar_simvp_hornet_one_ep200

## Resumen

Este repositorio contiene un checkpoint del modelo SimVP + HorNet, un sistema de prediccion espacio-temporal de video entrenado sobre el benchmark Moving MNIST-CIFAR dentro del framework OpenSTL. No es un modelo de lenguaje: es un modelo de vision por computador especializado en pronosticar los proximos fotogramas de una secuencia a partir de los fotogramas observados. El checkpoint fue entrenado durante 200 epocas con un schedule OneCycle y contiene 45,74 millones de parametros.

El modelo lo desarrollan los autores de OpenSTL (CAIRI AI Lab, Westlake University) y se publico originalmente en el track de datasets y benchmarks de NeurIPS 2023. Este repositorio concreto es un espejo no oficial creado por el usuario dronefreak, que convierte los pesos originales en `.pth` a safetensors con una copia bit a bit identica y anade un cargador (`openstl_hub.py`) y un fichero de configuracion con los hiperparametros registrados.

Su relevancia es acotada: sirve como referencia reproducible para investigacion en prediccion de video y como ejemplo de empaquetado de checkpoints de investigacion en formato safetensors. No esta pensado para tareas generativas de texto, codigo ni dialogo, y sus entradas y salidas son tensores de video de forma fija (10 x 3 x 64 x 64 a la entrada y a la salida).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + HorNet (red convolucional espacio-temporal para prediccion de video) |
| Parametros totales | 45.739.587 (45,74 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 fotogramas de entrada y 10 de salida, 3 canales, 64 x 64 pixeles |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors y `.pth`, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de vision, no procesa lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |

## Arquitectura y entrenamiento

SimVP es un predictor espacio-temporal puro de tipo convolutional: codifica la secuencia de entrada, transforma las representaciones latentes con bloques de traduccion y decodifica los fotogramas futuros, sin mecanismos de atencion. En esta variante, los bloques internos se sustituyen por HorNet, que emplea convoluciones con producto recursivo (recursive gated convolutions) para capturar interacciones de orden superior manteniendo un coste computacional bajo. El resultado es un modelo de 45,7 M de parametros y 16,3 GFLOPs por inferencia, con una tasa de 287 FPS segun la documentacion de OpenSTL.

El entrenamiento se realizo durante 200 epocas con un schedule OneCycle sobre el dataset sintetico Moving MNIST-CIFAR, generado por OpenSTL combinando digitos de MNIST con imagenes de CIFAR-10 en movimiento. No consta que se aplicaran tecnicas de RLHF, DPO ni ajuste por preferencias, algo esperable en un modelo de vision supervisado. La model card indica que las metricas provienen de la documentacion de OpenSTL y no se han vuelto a medir; tampoco se detalla la composicion exacta del dataset ni el numero de tokens o muestras de entrenamiento.

## Capacidades

- Prediccion de video a corto plazo: dado un tensor de 10 fotogramas de 3 x 64 x 64, genera los 10 fotogramas siguientes.
- Pronostico espacio-temporal en dominios sinteticos (Moving MNIST-CIFAR) con objetos en movimiento.
- Inferencia en CPU y GPU mediante PyTorch, con carga estricta verificada en OpenSTL v0.3.0.
- Integracion con el ecosistema OpenSTL para evaluacion y comparacion con otros metodos de prediccion espacio-temporal.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento (thinking mode), vision general, audio ni otras modalidades fuera del video sintetico.

## Casos de uso

- Investigacion en prediccion de video: sirve como baseline reproducible para comparar metodos de forecasting espacio-temporal en el benchmark Moving MNIST-CIFAR, con metricas publicadas (MSE, MAE, SSIM, PSNR) y un cargador listo para usar.
- Reproduccion de experimentos: el repositorio incluye el log de entrenamiento y un `config.json` con los hiperparametros registrados, lo que permite reconstruir el modelo y verificar resultados sin depender del `.pth` original.
- Validacion de pipelines de empaquetado: el checkpoint es un ejemplo de conversion bit a bit exacta de `.pth` a safetensors, util para probar flujos de publicacion de pesos en Hugging Face.
- Docencia y demostraciones: el GIF comparativo de ground truth frente a prediccion y la API de carga simplificada permiten mostrar como funciona un modelo de prediccion de video en un cuaderno o demo.
- Pruebas de infraestructura de inferencia: al ser un modelo pequeno, se puede usar para validar entornos con PyTorch, timm y OpenSTL antes de escalar a modelos mayores.
- Benchmarking de hardware: sus 16,3 GFLOPs y 287 FPS documentados permiten medir throughput y latencia en distintas GPU o CPU como referencia ligera.

## Benchmarks y rendimiento

| Setting | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 45,7 M | 16,3 G | 287 | 55,79 | 202,73 | 0,9456 | 24,49 |

Los datos proceden de la documentacion de OpenSTL y no se han vuelto a medir en este repositorio. No se han publicado resultados comparativos adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB en FP32 dado el tamano del modelo (45,7 M de parametros, aproximadamente 183 MB en FP32 y unos 91 MB en FP16).
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; funciona en A100, H100, RTX 4090 y tambien en GPUs de gama baja.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU.
- Opciones de despliegue: PyTorch con OpenSTL v0.3.0 y `timm<=0.6.11`; no consta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: 287 FPS segun la documentacion de OpenSTL, con 16,3 GFLOPs por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + HorNet (este) | 45,7 M | 10 x 3 x 64 x 64 | MSE 55,79; SSIM 0,9456 | Apache-2.0 | Hugging Face (espejo no oficial) |
| Otros metodos OpenSTL | no disponible | 10 x 3 x 64 x 64 | no disponible en esta ficha | Apache-2.0 | Repositorio OpenSTL |
| Alternativas fuera de OpenSTL | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros metodos en la informacion proporcionada; la comparativa completa esta en el benchmark OpenSTL.

## Limitaciones y advertencias

- Modelo de vision especializado: no genera texto, codigo ni mantiene dialogos; usarlo fuera de prediccion de video no tiene sentido.
- Entrada y salida de forma fija: 10 fotogramas de 3 x 64 x 64; no admite resoluciones ni longitudes arbitrarias sin reentrenamiento.
- Entrenado solo en datos sinteticos (Moving MNIST-CIFAR); su generalizacion a video real no esta demostrada.
- Las metricas no se han re-evaluado en este repositorio y proceden de la documentacion de OpenSTL.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL, que pueden solicitar cambios o retirada.
- La licencia Apache-2.0 cubre el codigo y los pesos, pero los datos de entrenamiento tienen sus propios terminos, que pueden restringir algunos usos.
- Riesgo de alucinacion en el sentido de predicciones plausibles pero incorrectas: al ser un modelo generativo de fotogramas, puede producir continuaciones visualmente coherentes que no correspondan a la realidad.
- Sin informacion sobre sesgos: no se han documentado sesgos especificos, aunque al entrenarse con MNIST y CIFAR-10 hereda las limitaciones de esos datasets.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_cifar_simvp_hornet_one_ep200
- Repositorio benchmark: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST-CIFAR
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-cifar-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
