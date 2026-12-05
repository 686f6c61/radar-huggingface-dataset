# dronefreak/OpenSTL-mmnist_cifar_e3dlstm_one_ep200

## Resumen

OpenSTL-mmnist_cifar_e3dlstm_one_ep200 es un checkpoint de prediccion video-espaciotemporal entrenado con el metodo E3D-LSTM dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. No es un modelo de lenguaje: es un modelo de vision por computador especializado en forecasting de secuencias de video, concretamente en la tarea Moving MNIST-CIFAR, donde recibe 10 fotogramas de entrada de 3x64x64 y predice los 10 fotogramas siguientes.

El repositorio es un espejo no oficial del checkpoint original `mmnist_cifar_e3dlstm_one_ep200.pth` publicado en la release `mmnist-cifar-weights` del proyecto OpenSTL, convertido a safetensors de forma bit-exacta. El modelo tiene 52,79 millones de parametros y fue entrenado durante 200 epocas con un schedule OneCycle. Su relevancia es acotada: sirve como referencia reproducible para investigacion en prediccion espaciotemporal y como baseline del benchmark OpenSTL, no como modelo de proposito general.

La arquitectura E3D-LSTM combina convoluciones 3D con memoria LSTM para capturar dependencias temporales y espaciales en video. El checkpoint esta pensado para cargarse con la version OpenSTL v0.3.0 y ejecutarse sobre tensores de video normalizados en el rango [0, 1].

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | E3D-LSTM (convoluciones 3D + LSTM recurrente) |
| Parametros totales | 52.789.248 (52,79 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; secuencia fija de 10 fotogramas de entrada y 10 de salida |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors y .pth, sin variantes GGUF/quantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y .pth (PyTorch) |
| Resolucion de entrada | 3 x 64 x 64 por fotograma |
| FLOPs | 306,0 G |
| FPS | 18 |

## Arquitectura y entrenamiento

E3D-LSTM es una red recurrente convolucional que combina capas de convolucion 3D con celdas LSTM para modelar simultaneamente la estructura espacial de cada fotograma y su evolucion temporal. El checkpoint corresponde a la reimplementacion que hace OpenSTL del metodo original de otro grupo de investigacion, por lo que la autoria intelectual del diseno arquitectonico no es del equipo de OpenSTL.

El entrenamiento se realizo durante 200 epocas con un schedule OneCycle sobre el dataset sintetico Moving MNIST-CIFAR, generado por OpenSTL a partir de digitos MNIST y de imagenes de CIFAR-10 superpuestas. No se documenta en la informacion disponible el numero de tokens ni el volumen exacto del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de vision de este tipo). El checkpoint se distribuye como espejo bit-exacto del original, verificado con carga estricta y forward en CPU con OpenSTL v0.3.0; las metricas no se han reevaluado.

## Capacidades

- Prediccion de fotogramas futuros de video a partir de una secuencia observada de 10 fotogramas.
- Modelado espaciotemporal de movimiento de objetos en escenas sinteticas de baja resolucion (64x64).
- Forecasting de secuencias con multiples objetos superpuestos (la tarea Moving MNIST-CIFAR combina digitos y objetos de CIFAR-10).
- Inferencia determinista por lotes sobre tensores normalizados en [0, 1].
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues, de generacion de texto, codigo, matematicas, vision general ni audio.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Investigacion en prediccion espaciotemporal: sirve como baseline reproducible para comparar nuevos metodos de video prediction bajo el protocolo OpenSTL (10 a 10 fotogramas, 64x64).
- Reproduccion de resultados del benchmark OpenSTL: permite verificar las metricas publicadas (MSE 80,79, SSIM 0,9314) sin reentrenar, gracias a la carga estricta del checkpoint.
- Docencia y formacion: ejemplo didactico de arquitectura recurrente convolucional 3D aplicada a series de video sinteticas, con codigo de carga minimo.
- Pruebas de infraestructura de inferencia: modelo pequeno (52,79 M parametros, 0,4 GB de repo) util para validar pipelines de PyTorch, safetensors y entornos con `timm<=0.6.11`.
- Prototipado de sistemas de monitorizacion de movimiento en escenas controladas de baja resolucion, como paso previo a modelos de mayor escala.
- Generacion de visualizaciones comparativas ground truth vs prediccion para articulos o demos, usando el GIF incluido en el repositorio.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no reevaluados):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 52,8 M | 306,0 G | 18 | 80,79 | 214,86 | 0,9314 | 22,89 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos del benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en FP32 para lotes pequenos, dado el tamano de 52,79 M parametros y entradas de 10x3x64x64.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4090, A100 o H100 ejecutarian el modelo sin problemas, aunque el cuello de botella es la recurrencia, no la memoria.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1650 o superiores.
- Despliegue: PyTorch nativo con OpenSTL v0.3.0; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Throughput: 18 FPS segun la documentacion de OpenSTL; latencia por lote no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/secuencia | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL E3D-LSTM (este) | 52,79 M | 10 a 10 fotogramas, 64x64 | Moving MNIST-CIFAR | Apache-2.0 | Hugging Face |
| Otros metodos OpenSTL (SimVP, PredRNN, etc.) | no disponible | 10 a 10 fotogramas, 64x64 | Moving MNIST-CIFAR | Apache-2.0 | Repo OpenSTL |
| E3D-LSTM original (implementacion de referencia) | no disponible | no disponible | Video prediction | no disponible | Paper original |

No se dispone en la informacion proporcionada de cifras detalladas de los metodos alternativos de OpenSTL para una comparacion numerica completa.

## Limitaciones y advertencias

- Modelo de vision especializado: no genera texto, codigo ni mantiene conversaciones; no debe presentarse como un LLM.
- Entrenado exclusivamente en Moving MNIST-CIFAR sintetico; su generalizacion a video real es muy limitada.
- Resolucion fija de 64x64 y horizonte fijo de 10 fotogramas; no admite secuencias variables sin modificacion del codigo.
- Riesgo de artefactos y desenfoque en predicciones a largo plazo, inherente a los modelos recurrentes de video prediction.
- Es un espejo no oficial: los autores originales pueden solicitar cambios o retirada; no esta afiliado ni respaldado por OpenSTL.
- La licencia Apache-2.0 cubre el codigo y los pesos de OpenSTL, pero los datos de entrenamiento (MNIST y CIFAR-10) tienen sus propios terminos que pueden restringir ciertos usos.
- Las metricas no han sido reevaluadas por el autor del espejo; proceden de la documentacion de OpenSTL.
- Requiere `timm<=0.6.11` y la rama OpenSTLv0.3.0; versiones distintas pueden romper la carga estricta.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_cifar_e3dlstm_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST-CIFAR
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-cifar-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
