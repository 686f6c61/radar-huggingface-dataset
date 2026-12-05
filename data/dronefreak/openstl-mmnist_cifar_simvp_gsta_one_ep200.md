# dronefreak/OpenSTL-mmnist_cifar_simvp_gsta_one_ep200

## Resumen

Este repositorio contiene un checkpoint del modelo SimVP con el modulo de atencion espacio-temporal gSTA, entrenado para prediccion de video sobre el benchmark Moving MNIST-CIFAR. No es un modelo de lenguaje: es un modelo de vision por computador orientado a forecasting espacio-temporal, desarrollado originalmente por el CAIRI AI Lab de la Westlake University en el marco del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track). El repositorio es un espejo no oficial del checkpoint oficial `mmnist_cifar_simvp_gsta_one_ep200.pth`, publicado por el usuario dronefreak con una copia bit-identica en formato safetensors.

El modelo toma como entrada 10 fotogramas de 3 canales y 64x64 pixeles y predice los 10 fotogramas siguientes. Con 46,8 millones de parametros y 16,5 GFLOPs por inferencia, esta pensado como referencia reproducible para investigacion en prediccion espacio-temporal, no como componente de produccion. La tarea Moving MNIST-CIFAR combina digitos de MNIST con imagenes de CIFAR-10 desplazandose por el plano, lo que exige al modelo aprender tanto el movimiento como la identidad visual de los objetos.

Su relevancia actual es la de un artefacto de benchmark: permite reproducir resultados de OpenSTL sin depender de la release de GitHub, y sirve como punto de partida para comparar arquitecturas de prediccion de video (SimVP, PredRNN, ConvLSTM, etc.) bajo una misma configuracion experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con modulo de atencion espacio-temporal gSTA |
| Parametros totales | 46.787.843 (46,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 10 fotogramas de 3x64x64) |
| Tipos de cuantizacion | no disponible (checkpoint en precision original; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, PyTorch `.pth`, config.json, script de carga `openstl_hub.py` |

## Arquitectura y entrenamiento

SimVP es una arquitectura de prediccion de video que prescinde de modulos recurrentes complejos: un encoder convolucional comprime cada fotograma, un modulo de traduccion modela la evolucion temporal en el espacio latente y un decoder reconstruye los fotogramas futuros. La variante gSTA anade un mecanismo de atencion espacio-temporal agrupada (grouped Spatio-Temporal Attention) que captura dependencias de largo alcance entre regiones y fotogramas, mejorando la modelizacion del movimiento sin recurrir a RNN.

El entrenamiento se realizo durante 200 epocas con un scheduler OneCycle sobre el dataset sintetico Moving MNIST-CIFAR, generado por OpenSTL a partir de digitos MNIST y fotografias CIFAR-10. No se documenta en la informacion disponible el numero exacto de tokens o muestras, la composicion detallada del dataset ni si hubo tecnicas de alineamiento tipo RLHF o DPO (no aplicables a este tipo de modelo). La innovacion principal es la combinacion de SimVP con gSTA, que reduce el coste computacional frente a alternativas recurrentes manteniendo calidad de prediccion.

## Capacidades

- Prediccion de video a corto plazo: dado un clip de 10 fotogramas, genera los 10 siguientes.
- Forecasting espacio-temporal en resolucion 64x64 con 3 canales RGB.
- Modelizacion de movimiento de multiples objetos superpuestos (digitos sobre fondos CIFAR).
- Razonamiento implicito sobre trayectorias y oclusiones parciales dentro del clip de entrada.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- Sin capacidades multilingues: no procesa texto.
- Sin modo thinking, vision general, audio ni otras modalidades fuera del video.

## Casos de uso

- Reproduccion de benchmarks academicos: sirve para replicar la fila "200 epoch" de la tabla de resultados de OpenSTL y comparar con PredRNN, ConvLSTM o variantes de SimVP bajo la misma configuracion.
- Investigacion en prediccion de video: base para experimentar con modificaciones de gSTA, cambios en el scheduler o ablaciones sobre el numero de epocas.
- Docencia en vision por computador: ejemplo autocontenido de modelo espacio-temporal con pesos publicos y script de carga, util para practicas de PyTorch.
- Validacion de pipelines de inferencia: al ser pequeno (0,4 GB) y con forward pass en CPU verificado, permite probar herramientas de despliegue (TorchServe, ONNX export) sin coste de GPU.
- Generacion de datos sinteticos de video: el modelo puede usarse como generador de trayectorias plausibles para aumentar datasets de juguete en experimentos de tracking.
- Estudio de eficiencia computacional: con 16,5 GFLOPs y 282 FPS reportados, es un caso de referencia para medir throughput en distintas GPUs.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 46,8 M | 16,5 G | 282 | 51,13 | 185,13 | 0,9512 | 24,93 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otras arquitecturas.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para inferencia por lotes pequenos (46,8 M de parametros, ~187 MB en FP32).
- GPU recomendadas: cualquier GPU moderna es suficiente; se beneficia de A100/H100 solo para lotes grandes o entrenamiento.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU (forward pass verificado en CPU por el autor).
- Opciones de despliegue: PyTorch nativo con el script `openstl_hub.py`; exportacion a ONNX o TorchScript posible pero no documentada; no hay soporte oficial en vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 282 FPS reportados en la configuracion del benchmark; la latencia real dependera del hardware y del tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + gSTA (este) | 46,8 M | 10 x 3 x 64 x 64 | Prediccion de video | Apache-2.0 | Hugging Face (espejo) |
| SimVP (variante base) | no disponible | 10 x 3 x 64 x 64 | Prediccion de video | Apache-2.0 | OpenSTL |
| PredRNN / PredRNN++ | no disponible | 10 x 3 x 64 x 64 | Prediccion de video | Apache-2.0 | OpenSTL |
| ConvLSTM | no disponible | 10 x 3 x 64 x 64 | Prediccion de video | Apache-2.0 | OpenSTL |

No se dispone en la informacion proporcionada de cifras de parametros ni de metricas de los modelos alternativos; la comparativa se limita a categoria, tarea y licencia.

## Limitaciones y advertencias

- Modelo de vision especializado: no genera texto, codigo ni mantiene conversaciones; no debe evaluarse con criterios de LLM.
- Entrenado exclusivamente sobre Moving MNIST-CIFAR sintetico; no generaliza a video real sin reentrenamiento.
- Resolucion fija de 64x64 y horizonte fijo de 10 fotogramas: no admite entradas de distinta forma sin adaptacion.
- Riesgo de artefactos y desenfoque en predicciones a largo plazo, habitual en forecasting espacio-temporal.
- No se documentan sesgos especificos, pero el dataset hereda posibles sesgos de MNIST y CIFAR-10.
- La licencia Apache-2.0 cubre el codigo y los pesos, pero los datos de entrenamiento (MNIST, CIFAR-10) tienen sus propios terminos que pueden restringir ciertos usos.
- Es un espejo no oficial: el autor no esta afiliado a OpenSTL y las metricas no han sido re-evaluadas.
- Requiere la version OpenSTLv0.3.0 y `timm<=0.6.11` para la carga estricta; versiones posteriores pueden romper la compatibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_cifar_simvp_gsta_one_ep200
- Repositorio benchmark asociado: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST-CIFAR
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-cifar-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
