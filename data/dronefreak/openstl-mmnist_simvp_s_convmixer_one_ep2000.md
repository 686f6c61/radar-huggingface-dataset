# dronefreak/OpenSTL-mmnist_simvp_s_convmixer_one_ep2000

## Resumen

Este repositorio contiene un checkpoint de SimVP con bloques ConvMixer, entrenado para predicción espacio-temporal de vídeo sobre el benchmark Moving MNIST. Lo publica el usuario dronefreak como espejo no oficial de los pesos originales del proyecto OpenSTL (CAIRI AI Lab, Westlake University), presentados en el paper de NeurIPS 2023 Datasets and Benchmarks Track. El modelo resuelve una tarea muy acotada: dado un clip de 10 fotogramas de 64x64 en escala de grises con dígitos en movimiento, predecir los 10 fotogramas siguientes.

No es un modelo de lenguaje ni un modelo generativo de propósito general: es un modelo de visión por computador para forecasting espacio-temporal, con 3,93 millones de parámetros y una ventana fija de entrada y salida de 10 fotogramas. Su interés es fundamentalmente académico y de referencia: sirve como baseline reproducible del benchmark Moving MNIST dentro del ecosistema OpenSTL, y como ejemplo de arquitectura convolucional pura (sin atención) para predicción de vídeo.

El checkpoint se ofrece en formato safetensors con conversión verificada bit a bit desde el `.pth` original, junto con un `config.json` reconstruido a partir del log de entrenamiento y un script de carga (`openstl_hub.py`) compatible con OpenSTL v0.3.0. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con bloques ConvMixer (codificador-decodificador convolucional espacio-temporal) |
| Parametros totales | 3.936.257 (3,92 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana fija de 10 fotogramas de entrada y 10 de salida, 1 canal, 64x64 píxeles |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones; el checkpoint se distribuye en precisión de entrenamiento) |
| Idiomas soportados | No aplica (modelo de visión, no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch `.pth` (`mmnist_simvp_s_convmixer_one_ep2000.pth`) |

## Arquitectura y entrenamiento

SimVP es una arquitectura de predicción de vídeo que prescinde por completo de mecanismos de atención y de módulos recurrentes: un codificador convolucional comprime cada fotograma a un espacio latente, un traductor (en esta variante, bloques ConvMixer) modela la evolución temporal en ese espacio latente, y un decodificador reconstruye los fotogramas futuros. ConvMixer aporta convoluciones depthwise y pointwise que mezclan información espacial y entre canales con un coste computacional bajo. El resultado son 3,9 M de parámetros y 5,5 GFLOPs por inferencia, con 658 FPS según la documentación de OpenSTL.

El entrenamiento se realizó durante 2000 épocas con schedule OneCycle sobre Moving MNIST, un dataset sintético generado a partir de dígitos MNIST que rebotan dentro de un marco de 64x64. La model card no detalla el número de tokens ni composición del dataset más allá de esa fuente, ni menciona fases de RLHF o DPO (no aplicables a esta tarea). No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Predicción de fotogramas futuros en vídeo: recibe 10 fotogramas y genera los 10 siguientes.
- Forecasting espacio-temporal sobre secuencias sintéticas de dígitos en movimiento (Moving MNIST).
- Entrada y salida en un único canal (escala de grises) a resolución fija de 64x64.
- Inferencia determinista y ligera: 3,9 M de parámetros, apta para CPU.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa lenguaje).
- No dispone de modo thinking, visión general, audio ni otras modalidades.

## Casos de uso

- Baseline reproducible en investigación: sirve como referencia de comparación para nuevos métodos de predicción espacio-temporal evaluados sobre Moving MNIST, ya que reproduce las métricas publicadas por OpenSTL.
- Validación de pipelines de forecasting: permite comprobar de extremo a extremo la carga de pesos, el preprocesado de clips y el cálculo de métricas (MSE, MAE, SSIM, PSNR) antes de escalar a modelos mayores.
- Docencia y experimentación: ejemplo mínimo y ejecutable en CPU para ilustrar arquitecturas codificador-traductor-decodificador sin atención en predicción de vídeo.
- Pruebas de integración de OpenSTL: el script `openstl_hub.py` permite verificar la compatibilidad con OpenSTL v0.3.0 y el ciclo de carga estricta de pesos.
- Prototipado de sistemas de seguimiento de objetos sintéticos: útil para experimentar con seguimiento y extrapolación de trayectorias en entornos controlados antes de pasar a datos reales.
- Benchmarking de hardware: con 658 FPS documentados y 5,5 GFLOPs, sirve para medir throughput de inferencia en distintas GPUs o CPUs con una carga reproducible y de tamaño reducido.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentación de OpenSTL, no re-medidos en este repositorio):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 2000 épocas | 3,9 M | 5,5 G | 658 | 22,30 | 67,37 | 0,9507 | 23,73 |

No se incluyen comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 3,9 M de parámetros el peso de los pesos en FP32 ronda los 16 MB, y las activaciones para un lote de 10 fotogramas de 64x64 son mínimas.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; funciona correctamente en CPU. Una RTX 4090 o A100 no aportan ventaja práctica frente a una GPU de gama baja para esta carga.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU con soporte CUDA; también en CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 658 FPS según la documentación de OpenSTL; no se especifica el hardware de medida.

## Comparativa con modelos similares

No se dispone de datos de otros checkpoints de OpenSTL en la información proporcionada para establecer una comparativa cuantitativa fiable. Como referencia cualitativa, la familia OpenSTL incluye variantes como PredRNN, PhyDNet, MIM, PredNet o SwinLSTM sobre el mismo benchmark, pero no se aportan sus métricas en este repositorio.

| Modelo | Params | Contexto | MSE (Moving MNIST) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + ConvMixer (este) | 3,9 M | 10 → 10 fotogramas | 22,30 | Apache-2.0 | Hugging Face (espejo) |
| Otras variantes OpenSTL | No disponible | No disponible | No disponible | Apache-2.0 | GitHub OpenSTL |

## Limitaciones y advertencias

- Modelo altamente especializado: solo predice secuencias sintéticas de dígitos en movimiento a 64x64 en escala de grises; no generaliza a vídeo real ni a otras resoluciones sin reentrenamiento.
- Ventana fija de 10 fotogramas de entrada y 10 de salida; no admite contexto variable.
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL, que pueden solicitar cambios o retirada.
- Las métricas no se han re-evaluado en este repositorio; proceden de la documentación de OpenSTL.
- Riesgo de alucinación no aplica en el sentido de lenguaje, pero sí puede generar predicciones plausibles pero incorrectas en trayectorias complejas o solapamientos de dígitos.
- Los datos de entrenamiento (Moving MNIST, derivado de MNIST) tienen sus propios términos de uso, que pueden restringir ciertos usos pese a la licencia Apache-2.0 del código y los pesos.
- Requiere la rama OpenSTLv0.3.0 y `timm<=0.6.11`; versiones posteriores pueden romper la carga estricta de pesos.
- No debe presentarse como herramienta de producción para forecasting real; su valor es de benchmark y experimentación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_simvp_s_convmixer_one_ep2000
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos Moving MNIST: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
