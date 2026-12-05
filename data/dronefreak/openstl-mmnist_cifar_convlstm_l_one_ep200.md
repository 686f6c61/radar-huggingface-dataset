# dronefreak/OpenSTL-mmnist_cifar_convlstm_l_one_ep200

## Resumen

OpenSTL ConvLSTM-L es un checkpoint de prediccion espacio-temporal de video entrenado sobre el benchmark Moving MNIST-CIFAR, publicado como espejo no oficial de los pesos originales del proyecto OpenSTL (CAIRI AI Lab, Westlake University). El modelo recibe 10 fotogramas de entrada de 3 canales y 64x64 pixeles y predice los 10 fotogramas siguientes, resolviendo la tarea de forecasting de video a corto plazo mediante una red convolucional recurrente.

La arquitectura es ConvLSTM-L, una reimplementacion de OpenSTL de la ConvLSTM original: combina convoluciones con celdas LSTM para capturar dependencias espaciales y temporales de forma conjunta. Con 34,4 millones de parametros y una huella de repositorio de 0,3 GB, es un modelo compacto orientado a investigacion y validacion de metodos de prediccion espacio-temporal, no a generacion de video de proposito general.

Su relevancia es metodologica: sirve como linea base reproducible del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track) para comparar tecnicas de video prediction. No es un modelo de lenguaje ni un modelo multimodal conversacional; sus pesos son un artefacto de investigacion empaquetado en safetensors con carga estricta verificada contra OpenSTL v0.3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvLSTM-L (red convolucional recurrente, reimplementacion OpenSTL de ConvLSTM) |
| Parametros totales | 34.403.328 (34,40 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (secuencia fija de 10 fotogramas de entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, .pth (PyTorch), config.json, openstl_hub.py |

## Arquitectura y entrenamiento

ConvLSTM-L sustituye las operaciones totalmente conectadas de una LSTM estandar por convoluciones, de modo que el estado oculto y las compuertas mantienen la estructura espacial de los fotogramas. El modelo opera sobre tensores de forma 10 x 3 x 64 x 64 (entrada) y 10 x 3 x 64 x 64 (salida), es decir, 10 fotogramas observados y 10 fotogramas predichos con 3 canales y resolucion 64x64. El checkpoint reporta 130,0 GFLOPs y 50 FPS segun la documentacion de OpenSTL.

El entrenamiento se realizo durante 200 epocas con planificador OneCycle sobre el dataset Moving MNIST-CIFAR, sintetizado por OpenSTL a partir de digitos MNIST y de imagenes CIFAR-10. No se documenta en la informacion disponible el numero exacto de tokens ni de muestras, ni si hubo etapas de RLHF o DPO (no aplicables a esta tarea). El checkpoint es una copia bit a bit del fichero original `mmnist_cifar_convlstm_l_one_ep200.pth` de la release `mmnist-cifar-weights`, con una verificacion de ida y vuelta exacta en safetensors y una carga estricta en CPU con OpenSTL v0.3.0.

## Capacidades

- Prediccion de video a corto plazo: genera 10 fotogramas futuros a partir de 10 fotogramas observados.
- Forecasting espacio-temporal: modela la evolucion de objetos en movimiento sobre fondos estaticos o dinamicos.
- Procesamiento de secuencias de imagenes RGB de 64x64 con 3 canales.
- Inferencia determinista con `method._predict(x, y)` bajo `torch.no_grad()`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-step.
- No dispone de capacidades multilingues (no es un modelo de lenguaje).
- No incluye modo thinking, vision de proposito general, audio ni otras capacidades multimodales.

## Casos de uso

- Linea base en investigacion de video prediction: permite reproducir el resultado de referencia de ConvLSTM-L en Moving MNIST-CIFAR (MSE 62,86; MAE 291,05; SSIM 0,9337; PSNR 23,83) para comparar nuevos metodos contra un punto de partida conocido y verificado.
- Validacion de pipelines de forecasting espacio-temporal: se integra en OpenSTL v0.3.0 para comprobar que el flujo de datos, la forma de los tensores y las metricas funcionan antes de escalar a modelos mayores.
- Docencia y divulgacion: su tamano reducido (34,4 M de parametros) y su resolucion de 64x64 lo hacen adecuado para explicar el funcionamiento de las redes convolucionales recurrentes en cursos de aprendizaje profundo.
- Pruebas de infraestructura de despliegue: sirve para verificar carga estricta de safetensors, inferencia en CPU y compatibilidad con entornos PyTorch/timm antes de desplegar modelos de mayor coste.
- Experimentos de ablation: al ser un checkpoint fijo de 200 epocas con OneCycle, permite aislar el efecto de cambios en preprocesado o metricas sin reentrenar.
- Reproducibilidad de resultados publicados: al ser una copia bit a bit con SHA-256 de cada fichero, facilita la replicacion de experimentos del benchmark OpenSTL.

## Benchmarks y rendimiento

Resultados reportados en la model card, procedentes de la documentacion de OpenSTL y no re-medidos por el autor del espejo:

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 200 epocas | 34,4 M | 130,0 G | 50 | 62,86 | 291,05 | 0,9337 | 23,83 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de lenguaje, por no ser aplicables a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para un lote de un elemento con 10 fotogramas de 3x64x64; el checkpoint ocupa 0,3 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el modelo cabe holgadamente en A100, H100, RTX 4090, RTX 3090 y GPUs de gama media.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: 50 FPS segun la documentacion de OpenSTL; la latencia concreta depende del hardware y no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/secuencia | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL ConvLSTM-L (este) | 34,4 M | 10 -> 10 fotogramas 3x64x64 | Video prediction | Apache-2.0 | Hugging Face (espejo) |
| Otros metodos OpenSTL (p. ej. PredRNN, SimVP) | no disponible en la informacion | 10 -> 10 fotogramas | Video prediction | Apache-2.0 | Repositorio OpenSTL |
| ConvLSTM original | no disponible en la informacion | variable | Video prediction | no disponible | Publicacion original |

No se dispone en la informacion proporcionada de cifras comparativas de rendimiento frente a PredRNN, SimVP u otros metodos del benchmark OpenSTL.

## Limitaciones y advertencias

- Modelo de investigacion: no es un modelo de lenguaje ni un generador de video de proposito general; su uso esta acotado a forecasting espacio-temporal sobre secuencias de 64x64.
- Dominio restringido: entrenado exclusivamente sobre Moving MNIST-CIFAR, sintetizado a partir de MNIST y CIFAR-10; el rendimiento fuera de ese dominio no esta garantizado.
- Resolucion y horizonte fijos: entrada y salida de 10 fotogramas de 3x64x64; no admite variaciones de forma sin adaptacion.
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir fotogramas plausibles pero incorrectos en escenarios con movimiento complejo.
- Sesgos: no documentados en la informacion disponible; los datos de entrenamiento heredan posibles sesgos de MNIST y CIFAR-10.
- Licencia: Apache-2.0 permite uso comercial del codigo y pesos, pero los datos de entrenamiento tienen sus propios terminos, que pueden restringir algunos usos.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas por el autor del espejo.
- ConvLSTM-L es una reimplementacion de OpenSTL de un metodo de otro grupo; deben citarse tambien los autores originales de ConvLSTM.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_cifar_convlstm_l_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST-CIFAR
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-cifar-weights
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
