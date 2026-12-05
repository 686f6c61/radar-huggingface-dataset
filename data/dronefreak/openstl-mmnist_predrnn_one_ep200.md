# dronefreak/OpenSTL-mmnist_predrnn_one_ep200

## Resumen

OpenSTL-mmnist_predrnn_one_ep200 es un checkpoint de PredRNN entrenado sobre el benchmark Moving MNIST dentro del proyecto OpenSTL, un marco de evaluacion de aprendizaje predictivo espacio-temporal desarrollado por el CAIRI AI Lab de la Universidad de Westlake y presentado en el track Datasets and Benchmarks de NeurIPS 2023. No es un modelo de lenguaje: es un modelo de prediccion de video que, a partir de 10 fotogramas observados de 64x64 pixeles en escala de grises, genera los 10 fotogramas siguientes. El repositorio es un espejo no oficial del peso original `mmnist_predrnn_one_ep200.pth` publicado en el release `mmnist-weights` de GitHub, con una copia en safetensors verificada como bit a bit identica.

El modelo tiene 23,84 millones de parametros, consume 116,0 GFLOPs por inferencia y alcanza 54 FPS segun la documentacion de OpenSTL. Su relevancia es fundamentalmente academica y de referencia: sirve como linea base reproducible para investigacion en forecasting espacio-temporal, no como componente de produccion. El entrenamiento se realizo durante 200 epocas con un schedule OneCycle sobre Moving MNIST, un dataset sintetico generado a partir de digitos MNIST que se desplazan y rebotan dentro del encuadre.

La ficha se limita a lo documentado en la model card y el repositorio; los datos de rendimiento proceden de la documentacion de OpenSTL y no han sido re-medidos por el autor del espejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN (recurrente espacio-temporal con celdas ST-LSTM, reimplementacion de OpenSTL) |
| Parametros totales | 23.838.720 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; secuencia fija de entrada de 10 fotogramas y salida de 10 fotogramas |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, PyTorch .pth, config.json, log de entrenamiento |
| Entrada | tensor (B, 10, 1, 64, 64) en rango [0, 1] |
| Salida | tensor (B, 10, 1, 64, 64) |
| FLOPs | 116,0 G |
| FPS | 54 |
| Tamano del repositorio | 0,2 GB |
| Libreria | PyTorch (OpenSTL v0.3.0, timm <= 0.6.11) |

## Arquitectura y entrenamiento

PredRNN es una red recurrente espacio-temporal que apila celdas ST-LSTM (Spatio-Temporal LSTM) con una memoria global compartida entre capas, disenada para modelar dependencias espacio-temporales en secuencias de video. En esta configuracion concreta procesa 10 fotogramas de entrada de 1 canal y 64x64 pixeles y predice los 10 siguientes, con 23,84 millones de parametros y un coste de 116 GFLOPs por muestra. La implementacion es la de OpenSTL, no la del grupo original de PredRNN, por lo que la model card pide citar tambien el paper original del metodo.

El entrenamiento se realizo durante 200 epocas con un scheduler OneCycle sobre Moving MNIST (Srivastava et al., ICML 2015), un dataset sintetico de secuencias de digitos MNIST en movimiento rebotando dentro del encuadre. No se documenta el numero exacto de tokens ni de muestras, la composicion detallada del dataset, ni si hubo tecnicas de refinamiento por preferencias (RLHF/DPO), algo que no aplica a este tipo de modelo. El checkpoint es el resultado de un unico experimento del benchmark OpenSTL y no se ha reentrenado ni ajustado en el espejo.

## Capacidades

- Prediccion de video a corto plazo: genera 10 fotogramas futuros a partir de 10 fotogramas observados en resolucion 64x64 y escala de grises.
- Forecasting espacio-temporal: modela el movimiento y la trayectoria de objetos simples (digitos) dentro de una escena sintetica.
- Reproducibilidad de benchmark: sirve como linea base de PredRNN en Moving MNIST para comparaciones dentro de OpenSTL.
- Carga estricta verificada: el espejo incluye un loader (`openstl_hub.py`) que reconstruye la configuracion desde el log y realiza una carga estricta del estado del modelo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni capacidades multilingues.

## Casos de uso

- Investigacion en prediccion espacio-temporal: usar el checkpoint como linea base de PredRNN para comparar nuevas arquitecturas en Moving MNIST con las mismas metricas (MSE, MAE, SSIM, PSNR) y condiciones de evaluacion.
- Reproduccion de resultados de OpenSTL: validar pipelines de evaluacion y comprobar que las metricas publicadas se reproducen con la configuracion del log incluido.
- Docencia y divulgacion: demostrar de forma visual el funcionamiento de un modelo recurrente de prediccion de video sobre secuencias sinteticas de digitos en movimiento.
- Pruebas de integracion de infraestructura: validar cargas de safetensors, forward en CPU y pipelines de inferencia en PyTorch con un modelo pequeno de 23,84 M de parametros.
- Prototipado de sistemas de forecasting: servir como referencia minima antes de escalar a modelos mas grandes o a datasets reales de trafico, clima o video.
- Benchmarking de hardware: medir FPS y latencia en distintas GPUs con una carga conocida de 116 GFLOPs y 54 FPS de referencia.
- Generacion de visualizaciones comparativas: producir GIFs de ground truth frente a prediccion para articulos o informes tecnicos.

## Benchmarks y rendimiento

Resultados publicados en la documentacion de OpenSTL para el checkpoint de 200 epocas (no re-medidos por el autor del espejo):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 23,8 M | 116,0 G | 54 | 23,97 | 72,82 | 0,9462 | 23,28 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos dentro de esta ficha.

## Requisitos de hardware

- VRAM estimada: muy reducida; con 23,84 M de parametros el peso ocupa del orden de 95 MB en fp32. La inferencia cabe holgadamente en cualquier GPU consumer con 2 GB o mas, e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; para maximizar FPS, una RTX 3060/4060 o superior. Una A100 o H100 no aportan ventaja practica por el reducido tamano del modelo.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1650, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y timm <= 0.6.11; carga via `openstl_hub.py` con huggingface_hub y safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 54 FPS de referencia segun la documentacion de OpenSTL; la latencia concreta dependera del hardware y no se ha re-medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/secuencia | Entrada/salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL PredRNN (este) | 23,84 M | 10 -> 10 fotogramas | 1x64x64 | Apache-2.0 | Hugging Face (espejo) |
| Otros metodos de OpenSTL (p. ej. ConvLSTM, SimVP) | no disponible en esta ficha | 10 -> 10 fotogramas | 1x64x64 | Apache-2.0 | Repositorio OpenSTL |
| PredRNN original (paper) | no disponible | no disponible | no disponible | no disponible | Codigo de los autores originales |

No se dispone en la informacion proporcionada de metricas comparativas de estos metodos para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente sobre Moving MNIST sintetico; no generaliza a video real, color, mayor resolucion ni escenas complejas.
- Resolucion y canales fijos: entrada y salida de 1x64x64; no admite otras resoluciones sin reentrenamiento.
- Horizonte fijo: predice exactamente 10 fotogramas; no es un modelo autorregresivo de horizonte variable.
- Sin capacidades linguisticas ni multimodales: no procesa texto, audio ni imagenes naturales.
- Metricas no re-medidas: los valores de MSE, MAE, SSIM y PSNR provienen de la documentacion de OpenSTL y no han sido verificados por el autor del espejo.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; el credito corresponde al CAIRI AI Lab y a los autores originales de PredRNN.
- Licencia: Apache-2.0 para el codigo y los pesos de OpenSTL, pero los datos de entrenamiento (Moving MNIST, derivado de MNIST) tienen sus propios terminos que pueden restringir ciertos usos.
- Riesgo de alucinacion: en el sentido de predicciones visualmente plausibles pero incorrectas a medida que crece el horizonte; las predicciones a 10 pasos pueden desviarse de la trayectoria real.
- Sin soporte documentado de cuantizacion ni de despliegue en frameworks de servido de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_predrnn_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos Moving MNIST: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
