# dronefreak/OpenSTL-mmnist_tau_one_ep200

## Resumen

OpenSTL-mmnist_tau_one_ep200 es un checkpoint de prediccion espacio-temporal (spatiotemporal forecasting) entrenado sobre el conjunto de datos sintetico Moving MNIST. No es un modelo de lenguaje: es un modelo de vision por computador especializado en predecir los 10 fotogramas siguientes de una secuencia de video a partir de 10 fotogramas observados, con resolucion de 64x64 pixeles en escala de grises. Lo desarrolla el CAIRI AI Lab de la Westlake University dentro del benchmark OpenSTL, publicado en NeurIPS 2023 (Datasets and Benchmarks Track).

El modelo implementa el metodo TAU (Temporal Attention Unit), presentado originalmente por el mismo grupo en CVPR 2023. Cuenta con 44,66 millones de parametros y un coste de 16,0 GFLOPs por inferencia, lo que lo situa en el rango de modelos ligeros aptos para experimentacion en una sola GPU. Su interes actual es fundamentalmente como referencia reproducible: forma parte del benchmark OpenSTL, que estandariza la evaluacion de metodos de prediccion espacio-temporal bajo condiciones controladas.

Este repositorio concreto es un espejo no oficial del checkpoint original `mmnist_tau_one_ep200.pth` publicado en el release `mmnist-weights` del repositorio GitHub de OpenSTL. El autor del espejo anade una copia en safetensors bit-identica, un `config.json` con los hiperparametros extraidos del log de entrenamiento y un script de carga (`openstl_hub.py`). La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAU (Temporal Attention Unit), red neuronal recurrente convolucional con atencion temporal |
| Parametros totales | 44.672.897 (44,66 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; secuencia de entrada de 10 fotogramas, salida de 10 fotogramas |
| Tipos de cuantizacion | no disponible (checkpoint en precision de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision, no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch (.pth) |
| Resolucion de entrada | 10 x 1 x 64 x 64 (T x C x H x W) |
| Resolucion de salida | 10 x 1 x 64 x 64 (T x C x H x W) |
| Coste computacional | 16,0 GFLOPs por inferencia |
| FPS reportado | 283 |
| Epocas de entrenamiento | 200, schedule OneCycle |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

TAU (Temporal Attention Unit) es un metodo de prediccion espacio-temporal que combina convoluciones para la modelizacion espacial con una unidad de atencion temporal que agrega informacion a lo largo del eje de tiempo. La arquitectura procesa la secuencia de entrada de forma recurrente y genera los fotogramas futuros; el checkpoint esta configurado para el escenario 10 a 10 fotogramas (10 de entrada, 10 de salida) sobre imagenes de 64x64 en un unico canal.

El entrenamiento se realizo durante 200 epocas con schedule OneCycle sobre Moving MNIST (Srivastava et al., ICML 2015), un dataset sintetico generado a partir de digitos MNIST que se mueven y rebotan dentro del encuadre, con posibles solapamientos entre digitos. No se documentan en la informacion disponible fases de RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable al tratarse de un modelo de vision y no de lenguaje. Los hiperparametros exactos de entrenamiento estan recogidos en el `config.json` incluido en el repositorio, reconstruido a partir del log original.

## Capacidades

- Prediccion de video a corto plazo: genera los 10 fotogramas siguientes a partir de 10 fotogramas observados de 64x64 en escala de grises.
- Modelizacion de movimiento y trayectorias: aprende a predecir el desplazamiento de objetos (digitos) en el plano de la imagen, incluyendo cruces y solapamientos.
- Prediccion espacio-temporal determinista: produce una unica salida por entrada, sin muestreo estocastico.
- Inferencia en CPU y GPU: el checkpoint carga en modo estricto y ejecuta un forward pass en CPU con OpenSTL v0.3.0, segun verificacion del autor del espejo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo de razonamiento explicito (thinking mode), vision general, audio ni otras modalidades fuera del video en escala de grises.

## Casos de uso

- Reproduccion de resultados del benchmark OpenSTL: sirve para verificar las metricas publicadas (MSE 24,60; MAE 71,93; SSIM 0,9454; PSNR 23,19) en el escenario Moving MNIST 10 a 10, usando el loader incluido y la version v0.3.0 del framework.
- Linea base para investigacion en prediccion espacio-temporal: permite comparar metodos nuevos (SimVP, PredRNN, ConvLSTM, etc.) contra un checkpoint de referencia con metricas conocidas y coste computacional acotado (16 GFLOPs).
- Docencia y prototipado: su tamano (44,66 M de parametros, 0,4 GB de repositorio) y su entrada de baja resolucion lo hacen adecuado para experimentos en una unica GPU consumer o incluso en CPU para pruebas de integracion.
- Validacion de pipelines de carga de modelos: el repositorio incluye `openstl_hub.py`, que reconstruye la configuracion desde el log y hace carga estricta; util para probar flujos de descarga, conversion a safetensors y verificacion de integridad (SHA-256).
- Pruebas de inferencia por lotes en sistemas de vision: con 283 FPS reportados, puede integrarse en prototipos que requieran prediccion de fotogramas a alta cadencia sobre secuencias sinteticas de 64x64.
- Estudio de atencion temporal: al ser una implementacion concreta de TAU, permite analizar el comportamiento de la unidad de atencion temporal en tareas controladas de movimiento de objetos.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 44,7 M | 16,0 G | 283 | 24,60 | 71,93 | 0,9454 | 23,19 |

No se han publicado en la informacion disponible resultados comparativos frente a otros metodos del benchmark (SimVP, PredRNN, ConvLSTM, etc.) para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision de entrenamiento (44,66 M de parametros en float32 ocupan aproximadamente 179 MB, mas activaciones de la secuencia 10x1x64x64, muy reducidas).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se ha verificado el forward pass en CPU.
- Cabe en cualquier GPU consumer: GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.
- Opciones de despliegue: el repositorio esta pensado para cargarse con OpenSTL v0.3.0 (rama `OpenSTLv0.3.0`) y `timm<=0.6.11`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 283 FPS reportados en la documentacion de OpenSTL, aunque no se especifica el hardware de medida.

## Comparativa con modelos similares

La informacion proporcionada no incluye datos de otros checkpoints del benchmark OpenSTL ni de metodos alternativos de prediccion espacio-temporal (SimVP, PredRNN, ConvLSTM, PhyDNet, etc.), por lo que no es posible establecer una comparativa numerica fiable.

| Modelo | Parametros | Contexto/secuencia | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL TAU (este) | 44,66 M | 10 a 10 fotogramas, 64x64 | MSE 24,60 / SSIM 0,9454 | Apache-2.0 | Hugging Face (espejo) y GitHub OpenSTL |
| Otros metodos OpenSTL | no disponible | no disponible | no disponible | Apache-2.0 | GitHub OpenSTL |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; el autor del repositorio puede retirarlo a peticion de estos.
- Las metricas no han sido re-evaluadas por el autor del espejo; proceden de la documentacion de OpenSTL.
- Entrenado exclusivamente sobre Moving MNIST, un dataset sintetico de digitos en movimiento; no generaliza a video real ni a otras resoluciones o dominios sin reentrenamiento.
- Entrada limitada a 10 fotogramas de 64x64 en escala de grises; no admite color, mayor resolucion ni secuencias mas largas sin adaptacion.
- Prediccion determinista: no modela incertidumbre ni genera multiples futuros posibles.
- Riesgo de degradacion en horizontes largos o en escenas con oclusiones complejas, comun en este tipo de modelos recurrentes.
- La licencia Apache-2.0 cubre el codigo y los pesos de OpenSTL, pero los datos de entrenamiento (MNIST/Moving MNIST) tienen sus propios terminos, que pueden restringir algunos usos.
- No es un modelo de lenguaje: no debe evaluarse con criterios de MMLU, HumanEval o GSM8K.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_tau_one_ep200
- Repositorio del benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Codigo OpenSTL (GitHub): https://github.com/chengtan9907/OpenSTL
- Release de pesos Moving MNIST: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia en el repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
