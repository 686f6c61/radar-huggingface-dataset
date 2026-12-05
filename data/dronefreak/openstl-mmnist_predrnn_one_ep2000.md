# dronefreak/OpenSTL-mmnist_predrnn_one_ep2000

## Resumen

OpenSTL-mmnist_predrnn_one_ep2000 es un checkpoint de PredRNN para prediccion espacio-temporal de video, entrenado sobre el conjunto de datos sintetico Moving MNIST en la configuracion de 10 fotogramas de entrada y 10 de salida, con resolucion de 64x64 pixeles en escala de grises. No es un modelo de lenguaje: es un modelo de vision por computador orientado a forecasting de secuencias, concretamente a predecir la continuacion de un video corto a partir de los fotogramas observados. Lo publica el usuario dronefreak como espejo no oficial de los pesos oficiales del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University.

El modelo cuenta con 23,84 millones de parametros y se distribuye en formato safetensors y PyTorch. Su relevancia es fundamentalmente como referencia reproducible: sirve para validar implementaciones de PredRNN, para comparar metodos de prediccion espacio-temporal dentro del ecosistema OpenSTL y como caso de estudio de modelos recurrentes convolucionales en tareas de video sintetico. No esta pensado para produccion ni para tareas genericas.

La ficha describe un artefacto de investigacion con metricas publicadas en la documentacion de OpenSTL (MSE 26,43, MAE 77,52, SSIM 0,9411, PSNR 22,90 sobre Moving MNIST), sin que el autor del espejo las haya re-evaluado. El checkpoint se corresponde con el entrenamiento de 2000 epocas con schedule OneCycle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN (red recurrente convolucional espacio-temporal, reimplementacion en OpenSTL) |
| Parametros totales | 23.838.720 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; secuencia fija de 10 fotogramas de entrada y 10 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch (.pth) |

## Arquitectura y entrenamiento

PredRNN es una arquitectura de prediccion de video basada en redes recurrentes convolucionales con una celda recurrente espacio-temporal (ST-LSTM) que propaga el estado oculto tanto en el tiempo como en la profundidad de la red. En esta implementacion de OpenSTL, el modelo procesa tensores de forma (batch, 10, 1, 64, 64) y produce (batch, 10, 1, 64, 64). El checkpoint corresponde a la variante entrenada durante 2000 epocas con schedule OneCycle, con 116,0 GFLOPs por inferencia y 54 FPS segun la documentacion de OpenSTL.

El entrenamiento se realizo sobre Moving MNIST, un dataset sintetico generado a partir de digitos MNIST que rebotan dentro de un marco de 64x64, con dos digitos superpuestos en movimiento. No se documenta en la informacion disponible el numero exacto de tokens ni de muestras, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). El espejo incluye el log de entrenamiento original y un `config.json` con los hiperparametros registrados, ademas de un script `openstl_hub.py` para cargar el modelo con carga estricta.

## Capacidades

- Prediccion de fotogramas futuros en secuencias de video cortas (10 fotogramas de entrada, 10 de salida).
- Forecasting espacio-temporal en blanco y negro a 64x64 pixeles.
- Modelado de movimiento de objetos multiples (dos digitos en Moving MNIST) con oclusiones parciales.
- Inferencia determinista por lote mediante `method._predict(x, y)`.
- Carga estricta de pesos verificada bit a bit frente al `.pth` original.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Validacion de implementaciones de PredRNN: sirve como referencia bit-exacta para comprobar que una reimplementacion del modelo produce las mismas salidas que el checkpoint oficial de OpenSTL.
- Benchmarking de metodos de prediccion espacio-temporal: permite reproducir las metricas publicadas (MSE, MAE, SSIM, PSNR) y comparar nuevos metodos bajo la misma configuracion de 10 a 10 fotogramas.
- Docencia y formacion: ejemplo didactico de red recurrente convolucional para forecasting de video, con dataset sintetico y resultados conocidos.
- Investigacion en video prediction: punto de partida para experimentos de ablation sobre arquitecturas recurrentes en OpenSTL.
- Pruebas de pipelines de inferencia: al ser pequeno (23,8M parametros) y determinista, es util para validar integraciones de PyTorch y safetensors en entornos de CI.
- Reproducibilidad de papers: permite verificar los resultados del paper de OpenSTL (NeurIPS 2023 Datasets and Benchmarks) sin reentrenar.
- Demostraciones visuales: el GIF incluido en el repositorio ilustra la comparacion entre ground truth y prediccion, util para presentaciones tecnicas.

## Benchmarks y rendimiento

Resultados publicados en la documentacion de OpenSTL (no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 2000 epocas | 23,8M | 116,0G | 54 | 26,43 | 77,52 | 0,9411 | 22,90 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos sobre el mismo checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para un lote de tamano 1 (23,8M parametros, aproximadamente 95 MB de pesos, mas activaciones de la secuencia de 10 fotogramas a 64x64).
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4060, RTX 4090, asi como en A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM; tambien es viable en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con el script `openstl_hub.py` del repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 54 FPS segun la documentacion de OpenSTL para la configuracion de referencia; el rendimiento real dependera del hardware y del tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/secuencia | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL PredRNN (este) | 23,8M | 10 a 10 fotogramas, 64x64 | Video prediction (Moving MNIST) | Apache-2.0 | Hugging Face (espejo) |
| Otros metodos OpenSTL (ConvLSTM, SimVP, etc.) | variable | 10 a 10 fotogramas, 64x64 | Video prediction (Moving MNIST) | Apache-2.0 | Repositorio OpenSTL |
| PredRNN original (Wang et al.) | no disponible | variable | Video prediction | no disponible | Repositorio de los autores |

No se dispone en la informacion proporcionada de una comparativa numerica detallada frente a ConvLSTM, SimVP u otros metodos de OpenSTL sobre Moving MNIST para este checkpoint concreto.

## Limitaciones y advertencias

- Modelo de vision especializado: no es un modelo de lenguaje ni un modelo generativo general; no admite prompts de texto ni conversacion.
- Dominio muy restringido: entrenado exclusivamente sobre Moving MNIST sintetico (digitos en movimiento sobre fondo negro a 64x64), por lo que no generaliza a video real ni a otras resoluciones.
- Sin capacidades multilingues ni de razonamiento: cualquier uso fuera de prediccion de secuencias de video sinteticas no es adecuado.
- Riesgo de alucinacion en el sentido de predicciones fisicamente implausibles: al ser un modelo probabilistico de forecasting, puede generar fotogramas futuros incoherentes, especialmente en horizontes largos o con oclusiones complejas.
- Licencia Apache-2.0 para el codigo y los pesos, pero los datos de entrenamiento (Moving MNIST, derivado de MNIST) tienen sus propios terminos que pueden restringir algunos usos.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas por el autor del espejo.
- PredRNN es una reimplementacion de un metodo de otro grupo; deben citarse tanto OpenSTL como el paper original de PredRNN.
- Sin soporte documentado para cuantizacion, despliegue en servidores de inferencia de alto nivel ni integracion con frameworks de agentes.
- Fecha de creacion del repositorio en 2026, lo que puede indicar un artefacto de investigacion sin mantenimiento activo.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_predrnn_one_ep2000
- Repositorio benchmark Moving MNIST: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
