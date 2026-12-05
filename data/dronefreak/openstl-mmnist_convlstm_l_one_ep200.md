# dronefreak/OpenSTL-mmnist_convlstm_l_one_ep200

## Resumen

OpenSTL ConvLSTM-L sobre Moving MNIST es un checkpoint de un modelo convolucional recurrente (ConvLSTM) para prediccion espacio-temporal de video, entrenado para la tarea de forecasting de 10 a 10 fotogramas sobre el conjunto sintetico Moving MNIST. Lo desarrolla el CAIRI AI Lab de la Westlake University en el marco del benchmark OpenSTL, publicado en el track Datasets and Benchmarks de NeurIPS 2023. Este repositorio concreto es un espejo no oficial creado por el usuario dronefreak que convierte el peso original `.pth` a safetensors de forma bit-exacta y anade un `config.json` y un script de carga.

El modelo no es un LLM ni un modelo generativo de lenguaje: es una red neuronal espacio-temporal de vision que recibe una secuencia de 10 fotogramas de 64x64 píxeles en escala de grises (1 canal) y predice los 10 fotogramas siguientes. Con 33,78 millones de parametros y una ventana fija de 10 fotogramas de entrada y 10 de salida, su relevancia es fundamentalmente como referencia reproducible y baseline del benchmark OpenSTL, no como modelo de produccion.

La arquitectura ConvLSTM-L sustituye las operaciones de producto matricial de una LSTM clasica por convoluciones, lo que permite preservar la estructura espacial en cada paso temporal. El checkpoint fue entrenado 200 epocas con un schedule OneCycle y reporta, segun la documentacion de OpenSTL (no re-medido en este repo), MSE de 27,78, MAE de 86,14, SSIM de 0,9343 y PSNR de 22,44 dB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvLSTM-L (red convolucional recurrente espacio-temporal) |
| Parametros totales | 33.782.784 (33,78 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 10 fotogramas de entrada, 10 de salida (ventana fija) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth` original) |
| Idiomas soportados | no disponible (no aplica, modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (principal) y `.pth` (PyTorch original) |

## Arquitectura y entrenamiento

ConvLSTM-L es una variante de ConvLSTM en la que las compuertas de la celda recurrente se calculan mediante convoluciones en lugar de multiplicaciones matriciales densas. La entrada tiene forma `(batch, 10, 1, 64, 64)` y la salida `(batch, 10, 1, 64, 64)`. La "L" del nombre indica una configuracion de mayor capacidad dentro de la familia ConvLSTM de OpenSTL. El modelo se entreno durante 200 epocas con un schedule OneCycle, segun los hiperparametros registrados en el log incluido en el repositorio.

Los datos de entrenamiento son Moving MNIST (Srivastava et al., ICML 2015), un conjunto sintetico generado a partir de digitos MNIST que se mueven por el plano con rebotes y oclusiones. No se reporta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset mas alla de su origen sintetico. No consta que se haya aplicado RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de vision de este tipo. La innovacion tecnica relevante es la propia formulacion convolucional recurrente, que mantiene la coherencia espacial a lo largo del tiempo sin aplanar la imagen.

## Capacidades

- Prediccion de video a corto plazo: dado un clip de 10 fotogramas, genera los 10 siguientes.
- Forecasting espacio-temporal sobre secuencias de 64x64 en escala de grises.
- Modelado de movimiento y trayectorias de objetos sinteticos (digitos en movimiento).
- Inferencia determinista por secuencia, sin muestreo estocastico.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras modalidades.

## Casos de uso

- Baseline de investigacion en prediccion de video: sirve como referencia reproducible para comparar nuevos metodos de forecasting espacio-temporal en el benchmark OpenSTL.
- Validacion de pipelines de entrenamiento: al ser un checkpoint bit-exacto con log de hiperparametros, permite verificar que un entorno de entrenamiento reproduce los resultados esperados.
- Docencia y divulgacion: ejemplo didactico de red convolucional recurrente aplicada a video, con un dataset sintetico facil de interpretar.
- Pruebas de integracion de safetensors: util para validar flujos de carga estricta y conversion de pesos en proyectos PyTorch.
- Prototipado de sistemas de prediccion de movimiento en dominios controlados (por ejemplo, trayectorias de objetos en entornos simulados) antes de escalar a datos reales.
- Benchmarking de hardware: con 127 GFLOPs y 50 FPS reportados, puede emplearse para medir throughput de GPU en cargas de video pequenas.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL (no re-medidos en este repositorio):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 33,8 M | 127,0 G | 50 | 27,78 | 86,14 | 0,9343 | 22,44 |

No se han publicado en la informacion disponible resultados comparativos adicionales con otros metodos del benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 33,78 M de parametros en FP32 ocupa aproximadamente 135 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM efectiva; RTX 3060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo con el script `openstl_hub.py` incluido; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 50 FPS reportados por OpenSTL para este checkpoint; el calculo requiere 127 GFLOPs por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (frames) | MSE (Moving MNIST) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvLSTM-L (este) | 33,78 M | 10 → 10 | 27,78 | Apache-2.0 | Hugging Face (espejo) |
| Otros metodos OpenSTL (p. ej. PredRNN, SimVP) | no disponible en la informacion | 10 → 10 | no disponible en la informacion | Apache-2.0 | Repositorio OpenSTL |
| ConvLSTM original (Shi et al.) | no disponible | variable | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de cifras concretas de los metodos alternativos del benchmark para una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre Moving MNIST sintetico; no generaliza a video real sin reentrenamiento.
- Resolucion fija de 64x64 en escala de grises y ventana fija de 10 fotogramas; no admite entradas de otra forma.
- No es un modelo de lenguaje ni un modelo multimodal: no procesa texto, audio ni imagenes naturales.
- Riesgo de alucinacion entendido como predicciones fisicamente implausibles en secuencias fuera de distribucion.
- No se han re-evaluado las metricas en este repositorio; los valores proceden de la documentacion de OpenSTL.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL.
- La licencia Apache-2.0 cubre el codigo y los pesos, pero los datos de entrenamiento (MNIST/Moving MNIST) tienen sus propios terminos que pueden restringir ciertos usos.
- ConvLSTM-L es una reimplementacion de OpenSTL de un metodo de otro grupo; conviene citar tambien el paper original de ConvLSTM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_convlstm_l_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos mmnist: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Licencia Apache-2.0: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0 (texto oficial): https://www.apache.org/licenses/LICENSE-2.0
