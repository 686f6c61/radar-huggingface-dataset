# dronefreak/OpenSTL-mmnist_cifar_predrnnpp_one_ep200

## Resumen

OpenSTL-mmnist_cifar_predrnnpp_one_ep200 es un checkpoint de prediccion video-espaciotemporal basado en PredRNN++, publicado como espejo no oficial dentro del ecosistema OpenSTL (CAIRI AI Lab, Westlake University). No es un modelo de lenguaje: es un modelo de forecasting de video que, dada una secuencia de 10 fotogramas de entrada de 3x64x64, predice los 10 fotogramas siguientes. El checkpoint se ha entrenado sobre el benchmark Moving MNIST-CIFAR, un dataset sintetico generado por OpenSTL combinando digitos de MNIST con fondos de CIFAR-10.

El modelo tiene 39,31 millones de parametros (38,6M segun la tabla de resultados del autor) y se distribuye en formato safetensors con copia bit-identica del .pth original. Se trata de una reproduccion de un experimento de investigacion, no de un modelo listo para produccion: su utilidad principal es la reproducibilidad de resultados del benchmark OpenSTL y la experimentacion con arquitecturas recurrentes espacio-temporales.

La relevancia actual es acotada: sirve como referencia para comparar metodos de prediccion video-espaciotemporal (PredRNN++, ConvLSTM, SimVP, etc.) dentro del benchmark OpenSTL, presentado en NeurIPS 2023 Datasets and Benchmarks Track. No soporta texto, codigo ni ninguna capacidad generativa de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN++ (red recurrente espacio-temporal con celdas ST-LSTM apiladas) |
| Parametros totales | 39.305.216 (38,6M segun tabla de resultados del autor) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; secuencia fija de 10 fotogramas de entrada y 10 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch .pth |
| Entrada | tensor (batch, 10, 3, 64, 64) en rango [0, 1] |
| Salida | tensor (batch, 10, 3, 64, 64) |
| FLOPs | 171,7G |
| FPS | 38 |
| Epocas de entrenamiento | 200, schedule OneCycle |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

PredRNN++ es una red recurrente espacio-temporal que apila celdas ST-LSTM con conexiones verticales y horizontales para modelar dependencias a corto y largo plazo en secuencias de video. La implementacion incluida es la reimplementacion de OpenSTL del metodo original de otro grupo de investigacion, por lo que la atribucion debe hacerse tanto a OpenSTL como a los autores originales de PredRNN++. El checkpoint se entreno durante 200 epocas con schedule OneCycle sobre Moving MNIST-CIFAR, un dataset sintetico en el que OpenSTL compone digitos en movimiento de MNIST sobre fondos de CIFAR-10.

No se dispone de informacion sobre el numero exacto de tokens o muestras de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en este dominio). El checkpoint es un espejo no oficial del archivo `mmnist_cifar_predrnnpp_one_ep200.pth` publicado en el release `mmnist-cifar-weights` del repositorio OpenSTL. El autor declara verificacion de round-trip bit-exacto a safetensors, carga estricta y forward pass en CPU con OpenSTL v0.3.0, pero no se re-evaluaron las metricas.

## Capacidades

- Prediccion de video-espaciotemporal: dada una secuencia de 10 fotogramas de 3x64x64, genera los 10 fotogramas siguientes.
- Forecasting de trayectorias y movimiento de objetos en escenas sinteticas (digitos moviendose sobre fondos CIFAR-10).
- Modelado de dependencias temporales a corto y largo plazo mediante celdas ST-LSTM.
- No soporta generacion de texto, codigo, matematicas ni razonamiento simbolico.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingues (no procesa lenguaje natural).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del video sintetico.
- Carga e inferencia via `openstl_hub.py` incluido en el repo, que reconstruye la configuracion a partir del log de entrenamiento.

## Casos de uso

- Reproduccion de benchmarks academicos: cargar el checkpoint con OpenSTL v0.3.0 y verificar las metricas publicadas (MSE 44,19, MAE 198,27, SSIM 0,9567, PSNR 25,60) sobre Moving MNIST-CIFAR para validar pipelines de evaluacion.
- Comparacion de metodos de prediccion espacio-temporal: usar este checkpoint como linea base PredRNN++ frente a ConvLSTM, SimVP u otros metodos del benchmark OpenSTL en experimentos controlados.
- Docencia e investigacion en video prediction: ilustrar el funcionamiento de celdas ST-LSTM y arquitecturas recurrentes espacio-temporales con un modelo pequeno (39M parametros) y entrenamiento rapido.
- Prototipado de forecasting de movimiento en escenas sinteticas: probar pipelines de prediccion de trayectorias sobre secuencias de 64x64 antes de escalar a datasets reales.
- Pruebas de infraestructura de inferencia: validar despliegues PyTorch en CPU o GPU con un modelo de bajo coste (0,3 GB de repo, 171,7 GFLOPs) antes de migrar a modelos mayores.
- Generacion de visualizaciones cualitativas: producir comparativas ground truth vs prediccion para articulos, charlas o documentacion tecnica, como el GIF incluido en el repo.
- Experimentos de ablation: modificar hiperparametros o el numero de epocas y comparar contra este checkpoint de referencia de 200 epocas con OneCycle.

## Benchmarks y rendimiento

Resultados publicados por el autor (procedentes de la documentacion de OpenSTL, no re-medidos en este repo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 38,6M | 171,7G | 38 | 44,19 | 198,27 | 0,9567 | 25,60 |

No se han publicado en la informacion disponible comparaciones directas con otros checkpoints en este repositorio. El benchmark de referencia es OpenSTL (NeurIPS 2023 D&B), donde pueden consultarse las tablas comparativas entre metodos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 39M parametros en fp32 el modelo ocupa aproximadamente 150-160 MB de pesos, y la inferencia completa (entrada 10x3x64x64, salida 10x3x64x64) cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090, RTX 3090, RTX 3060 o incluso GPUs de gama baja son mas que suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1-2 GB de VRAM libre.
- Tambien puede ejecutarse en CPU: el autor declara un forward pass en CPU verificado con OpenSTL v0.3.0.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py` incluido; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: 38 FPS segun la tabla del autor (sin especificar el hardware de medida). Para una secuencia de 10 fotogramas de salida, esto equivale a unos 0,26 segundos por secuencia en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / secuencia | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PredRNN++ (este checkpoint) | 39,3M | 10 -> 10 fotogramas 3x64x64 | MSE 44,19; SSIM 0,9567; PSNR 25,60 | Apache-2.0 | Hugging Face (espejo no oficial) |
| Otros metodos OpenSTL (ConvLSTM, SimVP, etc.) | no disponible en esta ficha | 10 -> 10 fotogramas 3x64x64 | no disponible en esta ficha | Apache-2.0 (OpenSTL) | GitHub OpenSTL / releases |
| PredRNN++ original (autores del metodo) | no disponible | no disponible | no disponible | no disponible | repositorio original del metodo |

No se dispone en la informacion proporcionada de cifras concretas de modelos alternativos para una comparacion cuantitativa rigurosa. Se recomienda consultar las tablas del paper OpenSTL (arXiv:2306.11249) para comparaciones entre metodos sobre Moving MNIST-CIFAR.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas conversacionales; cualquier uso en esos dominios es inaplicable.
- Entrenado exclusivamente sobre datos sinteticos (Moving MNIST-CIFAR); la generalizacion a video real no esta demostrada y probablemente sea muy limitada.
- Resolucion fija de 64x64 y secuencias fijas de 10 fotogramas; no admite otras resoluciones ni longitudes sin reentrenamiento.
- Es un espejo no oficial: el autor no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no se han re-evaluado en este repo.
- Los pesos son bit-identicos al release oficial, pero la configuracion se reconstruye a partir del log de entrenamiento, lo que introduce un riesgo de discrepancia si el log no refleja exactamente los hiperparametros usados.
- La licencia Apache-2.0 cubre el codigo y los pesos de OpenSTL, pero los datos de entrenamiento (MNIST y CIFAR-10) tienen sus propios terminos que pueden restringir algunos usos.
- Riesgo de alucinacion en el sentido de predicciones visualmente plausibles pero incorrectas: como todo modelo generativo de video, puede producir fotogramas que no corresponden al movimiento real.
- No hay informacion sobre sesgos especificos; al operar sobre digitos y fondos sinteticos, los sesgos se limitan a las distribuciones de MNIST y CIFAR-10.
- No apto para produccion en casos de uso reales de vision por computador sin validacion exhaustiva y reentrenamiento sobre datos del dominio objetivo.
- Dependencia de versiones concretas: OpenSTL v0.3.0 y `timm<=0.6.11`; versiones posteriores pueden romper la carga estricta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_cifar_predrnnpp_one_ep200
- Repositorio benchmark OpenSTL-MovingMNIST-CIFAR: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST-CIFAR
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos mmnist-cifar-weights: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-cifar-weights
- Release de visualizaciones vis-video: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
