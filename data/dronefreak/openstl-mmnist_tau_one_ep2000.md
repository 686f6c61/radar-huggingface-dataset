# dronefreak/OpenSTL-mmnist_tau_one_ep2000

## Resumen

OpenSTL-mmnist_tau_one_ep2000 es un checkpoint del método TAU (Temporal Attention Unit) entrenado sobre el benchmark Moving MNIST para la tarea de predicción espacio-temporal de vídeo: recibe 10 fotogramas de 64x64 en escala de grises y predice los 10 siguientes. No es un modelo de lenguaje ni un modelo generativo de propósito general, sino una red neuronal convolucional-recurrente especializada en forecasting de secuencias de vídeo, publicada como espejo no oficial de los pesos oficiales del proyecto OpenSTL.

El modelo lo desarrollan los autores de OpenSTL (CAIRI AI Lab, Westlake University), presentado en el track Datasets and Benchmarks de NeurIPS 2023. TAU es un método previo del mismo grupo (Tan et al., CVPR 2023) que combina atención temporal con codificación convolucional de cada fotograma. Este repositorio concreto lo mantiene el usuario `dronefreak` como mirror con pesos en safetensors bit-idénticos al `.pth` original.

Su relevancia es acotada: sirve como referencia reproducible para investigar y comparar métodos de predicción espacio-temporal sobre un dataset sintético controlado (Moving MNIST), y como ejemplo de empaquetado de checkpoints de investigación en formato safetensors. Tiene 44,66 millones de parámetros, una ventana de entrada/salida fija de 10+10 fotogramas y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAU (Temporal Attention Unit): codificador convolucional por fotograma con módulo de atención temporal; implementación OpenSTL |
| Parametros totales | 44.672.897 (44,66 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 fotogramas de entrada y 10 de salida |
| Tipos de cuantizacion | no disponible (checkpoint en precisión nativa, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (no procesa texto; entrada de vídeo en escala de grises) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch `.pth` (`mmnist_tau_one_ep2000.pth`) |
| Resolución de entrada | 1 canal x 64 x 64 píxeles por fotograma |
| Secuencia entrada/salida | 10 -> 10 fotogramas |
| FLOPs | 16,0 G |
| FPS (medido por los autores) | 283 |
| Tamaño del repo | 0,4 GB |

## Arquitectura y entrenamiento

TAU es una arquitectura híbrida convolucional y de atención. Cada fotograma de entrada se procesa con capas convolucionales que extraen representaciones espaciales; sobre la secuencia de representaciones se aplica un módulo de atención temporal (Temporal Attention Unit) que modela dependencias entre fotogramas y produce el estado latente con el que se decodifican los fotogramas futuros. El modelo está implementado dentro del framework OpenSTL, que unifica la interfaz de entrenamiento y evaluación de métodos de predicción espacio-temporal.

El entrenamiento se realizó sobre Moving MNIST (Srivastava et al., ICML 2015), un dataset sintético generado a partir de dígitos MNIST que rebotan dentro de un fotograma de 64x64. El checkpoint corresponde a 2000 épocas con schedule OneCycle. No se detalla en la información disponible el número de tokens ni la composición exacta del split, ni si hubo etapas de RLHF/DPO (no aplica en este dominio). La innovación técnica destacable es el uso de atención temporal para capturar la dinámica de movimiento con un coste computacional contenido (16,0 G FLOPs, 283 FPS).

## Capacidades

- Predicción de vídeo a corto plazo: dado un clip de 10 fotogramas, genera los 10 siguientes de forma determinista.
- Forecasting espacio-temporal sobre secuencias sintéticas de dígitos en movimiento (Moving MNIST).
- Modelado de dinámicas de movimiento simple: trayectorias, colisiones y rebotes de objetos.
- Inferencia rápida: 283 FPS según las métricas publicadas por los autores.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera del vídeo en escala de grises.

## Casos de uso

- Reproducción de resultados académicos: sirve como baseline exacto para comparar nuevos métodos de predicción espacio-temporal contra TAU en Moving MNIST, cargando el checkpoint con `load_openstl` y ejecutando `_predict` sobre clips de 10 fotogramas.
- Docencia y divulgación: dataset sintético y modelo pequeño permiten demostrar el funcionamiento de la predicción de vídeo en un portátil sin GPU dedicada.
- Pruebas de integración de pipelines de vídeo: el formato safetensors y la interfaz OpenSTL facilitan validar cargadores, preprocesado y postprocesado antes de escalar a datasets reales.
- Investigación en atención temporal: al ser una arquitectura con módulo de atención sobre secuencias cortas, es útil para estudiar ablaciones de mecanismos de atención en dominios de bajo coste.
- Benchmark de eficiencia: con 16,0 G FLOPs y 283 FPS, permite medir throughput de frameworks de inferencia (PyTorch, TensorRT) en tareas de forecasting de vídeo.
- Generación de datos sintéticos de movimiento: las predicciones pueden usarse para aumentar datasets de trayectorias simples en prototipos de robótica o visión.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentación de OpenSTL, no re-medidos en este repositorio):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 2000 epoch | 44,7 M | 16,0 G | 283 | 15,69 | 51,46 | 0,9661 | 25,71 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un batch de tamaño 1 (44,66 M de parámetros ~ 179 MB en FP32, más activaciones de 10 fotogramas de 64x64).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU sin problema.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna (GTX 1050, RTX 2060, RTX 4090, etc.) e incluso en iGPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0; no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput estimados: 283 FPS según los autores en su configuración de referencia; en CPU la latencia será mayor pero sigue siendo viable para clips de 10 fotogramas.

## Comparativa con modelos similares

| Modelo | Params | Contexto/secuencia | MSE (Moving MNIST) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TAU (este checkpoint) | 44,7 M | 10 -> 10 fotogramas | 15,69 | Apache-2.0 | Hugging Face (mirror) |
| Otros métodos OpenSTL (SimVP, PredRNN, etc.) | no disponible en esta ficha | 10 -> 10 fotogramas | no disponible | Apache-2.0 | Repositorio OpenSTL |
| Modelos de predicción de vídeo genéricos | no disponible | no disponible | no disponible | variable | no disponible |

La comparación cuantitativa con alternativas concretas no está disponible en la información proporcionada; se recomienda consultar la tabla completa de resultados de OpenSTL para contrastar TAU con SimVP, PredRNN, ConvLSTM y demás métodos incluidos en el benchmark.

## Limitaciones y advertencias

- Es un modelo de investigación especializado: no genera texto, no responde preguntas y no sirve como asistente.
- Entrenado exclusivamente sobre Moving MNIST (dígitos sintéticos en movimiento); no generaliza a vídeo real ni a otras resoluciones sin reentrenamiento.
- La ventana es fija: 10 fotogramas de entrada y 10 de salida; no admite secuencias más largas sin adaptación.
- Riesgo de alucinación en el sentido de predicciones plausibles pero incorrectas de trayectorias, especialmente en colisiones y oclusiones.
- No se han evaluado sesgos sociales ni de otro tipo; el dataset sintético limita este análisis.
- Licencia Apache-2.0 para el código y los pesos, pero los datos de entrenamiento (MNIST y Moving MNIST) tienen sus propios términos que pueden restringir ciertos usos.
- Es un mirror no oficial: los autores de OpenSTL no lo respaldan y podrían solicitar cambios o retirada.
- Las métricas no han sido re-evaluadas en este repositorio; proceden de la documentación oficial.
- No hay versiones cuantizadas publicadas ni soporte para frameworks de serving de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_tau_one_ep2000
- Repositorio benchmark en HF: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper de TAU (Tan et al., CVPR 2023): no disponible en la información proporcionada
