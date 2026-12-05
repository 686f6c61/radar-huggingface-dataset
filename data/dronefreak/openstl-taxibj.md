# dronefreak/OpenSTL-TaxiBJ

## Resumen

OpenSTL-TaxiBJ es un repositorio espejo no oficial que reúne 23 checkpoints preentrenados del framework OpenSTL (Open Spatio-Temporal Learning), desarrollado por el CAIRI AI Lab de la Westlake University. El repositorio no contiene un modelo único, sino una colección de arquitecturas de predicción espacio-temporal entrenadas sobre el benchmark TaxiBJ de flujo de tráfico en Pekín, en la configuración de 4 a 4 fotogramas. Cada checkpoint se publica junto a su log de entrenamiento y una copia en formato safetensors bit-idéntica al state dict original en `.pth`.

El problema que resuelve es la predicción de mapas futuros de flujo de entrada y salida de taxis en una rejilla de 32x32 píxeles, partiendo de 4 mapas observados. Es un benchmark clásico de aprendizaje predictivo espacio-temporal, relevante para quienes investigan modelos de vídeo, forecasting de tráfico o dinámica de multitudes. El repositorio añade un cargador (`openstl_hub.py`) que reconstruye cada arquitectura a partir de su log de entrenamiento, lo que facilita la reproducibilidad.

Los checkpoints corresponden a métodos como ConvLSTM, E3D-LSTM, PhyDNet, PredNet, PredRNN, SimVP, MIM, CrevNet, MAU, DMVFN y variantes, con tamaños que van desde los 3,09M hasta los 50,99M de parámetros. El repositorio pesa 2,6 GB y se distribuye bajo licencia Apache-2.0. No es un modelo de lenguaje: es una colección de modelos convolucionales y recurrentes para forecasting de vídeo, por lo que muchas de las filas de especificaciones habituales (idiomas, tool calling, contexto) no aplican y se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Múltiples: ConvLSTM, E3D-LSTM, PhyDNet, PredNet, PredRNN, SimVP, MIM, CrevNet, MAU, DMVFN (según checkpoint) |
| Parámetros totales | Entre 3,09M (PhyDNet) y 50,99M (E3D-LSTM) según checkpoint |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija de 4 fotogramas de 32x32 |
| Tipos de cuantización | No disponible (pesos en fp32; safetensors y `.pth`) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pth` (PyTorch) y `model.safetensors` |

## Arquitectura y entrenamiento

El repositorio agrupa implementaciones de varias familias de modelos espacio-temporales. ConvLSTM y PredRNN combinan convoluciones con celdas recurrentes LSTM para capturar dependencias temporales; E3D-LSTM extiende la convolución 3D con memoria; PhyDNet separa dinámica física y residuo; PredNet es un modelo predictivo jerárquico inspirado en el córtex visual; SimVP emplea un encoder-decoder convolucional puro sin recurrencia; MIM y CrevNet usan modelos generativos; MAU y DMVFN aportan mecanismos de atención y flujo óptico. Cada checkpoint se entrena de forma independiente con su configuración.

Todos los métodos se entrenan con el optimizador Adam y un scheduler de Cosine Annealing (5 épocas de warmup, learning rate mínimo de 1e-6) en una sola GPU, durante 50 épocas en la mayoría de los casos. El dataset TaxiBJ procede del trabajo de Zhang, Zheng y Qi (ST-ResNet, AAAI 2017) y contiene mapas de flujo de entrada y salida de taxis de Pekín. La tarea es predecir 4 mapas futuros de 32x32 a partir de 4 observados. Las métricas se reportan como la mejor de tres ejecuciones. No se documenta el número exacto de tokens ni composición del dataset más allá de la referencia original.

## Capacidades

- Predicción espacio-temporal de mapas de flujo de tráfico (4 a 4 fotogramas de 32x32).
- Forecasting de vídeo genérico sobre rejillas bidimensionales con evolución temporal.
- Reconstrucción de arquitecturas desde el log de entrenamiento mediante `openstl_hub.py`.
- Comparación de métodos STL bajo un mismo protocolo de entrenamiento y evaluación.
- Evaluación con métricas MSE, MAE, SSIM y PSNR.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general ni audio.

## Casos de uso

- Predicción de congestión de tráfico urbano: usar los checkpoints de ConvLSTM o PredRNN para anticipar mapas de flujo de entrada y salida de taxis en una rejilla de 32x32, útil para planificación de rutas y gestión de flotas.
- Investigación en aprendizaje predictivo de vídeo: comparar arquitecturas (SimVP frente a PredRNN, por ejemplo) bajo el mismo protocolo de 4 a 4 fotogramas y las mismas métricas para publicar resultados reproducibles.
- Reproducción de benchmarks STL: emplear los logs y checkpoints para verificar cifras de MSE, MAE, SSIM y PSNR reportadas en el paper de OpenSTL (NeurIPS 2023 D&B).
- Desarrollo de sistemas de alerta temprana: integrar un checkpoint de bajo coste (PhyDNet, 3,09M de parámetros, 982 FPS en V100) en pipelines que requieran inferencia en tiempo real sobre rejillas pequeñas.
- Docencia y experimentación: usar el cargador `openstl_hub.py` para reconstruir arquitecturas y estudiar el efecto de distintas familias (recurrentes, convolucionales puras, generativas) en una tarea concreta.
- Base para transferencia a otros dominios espacio-temporales: adaptar los pesos preentrenados en TaxiBJ a datasets de multitudes, tráfico o climatología con rejillas similares, aprovechando que los checkpoints son bit-idénticos a los originales.
- Auditoría de releases: verificar discrepancias documentadas, como el checkpoint `taxibj_prednet_cos_ep50.pth`, que en realidad contiene una red SimVP según su propio log.

## Benchmarks y rendimiento

Resultados reportados en la model card para TaxiBJ (4 a 4 fotogramas), copiados de la documentación de OpenSTL y no re-medidos en este repositorio.

| Método | Épocas | Params | FLOPs | FPS (V100) | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|---|
| ConvLSTM-S | 50 | 14,98M | 20,74G | 815 | 0,3358 | 15,32 | 0,9836 | 39,45 |
| E3D-LSTM | 50 | 50,99M | 98,19G | 60 | 0,3427 | 14,98 | 0,9842 | 39,64 |
| PhyDNet | 50 | 3,09M | 5,60G | 982 | 0,3622 | 15,53 | 0,9828 | 39,46 |
| PredNet | 50 | 12,5M | 0,85G | 5031 | 0,3516 | 15,91 | 0,9828 | 39,29 |
| PredRNN | 50 | 23,66M | 42,40G | 416 | 0,3194 | 15,31 | 0,9838 | 39,51 |

El resto de métodos del model zoo (SimVP, MIM, CrevNet, MAU, DMVFN y variantes) no se detallan en la información proporcionada; sus cifras están en la documentación upstream de OpenSTL.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para todos los checkpoints, dado que el mayor (E3D-LSTM) tiene 50,99M de parámetros en fp32 (unos 204 MB de pesos) más activaciones de una entrada de 4x32x32.
- GPU recomendadas: cualquiera con al menos 2 GB de VRAM; los benchmarks se reportan en V100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: PyTorch nativo con el cargador `openstl_hub.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: FPS en V100 entre 60 (E3D-LSTM) y 5031 (PredNet) según método; PhyDNet alcanza 982 FPS.

## Comparativa con modelos similares

| Modelo | Params | Contexto/entrada | MSE (TaxiBJ 4→4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvLSTM-S (este repo) | 14,98M | 4x32x32 | 0,3358 | Apache-2.0 | Hugging Face |
| PredRNN (este repo) | 23,66M | 4x32x32 | 0,3194 | Apache-2.0 | Hugging Face |
| PhyDNet (este repo) | 3,09M | 4x32x32 | 0,3622 | Apache-2.0 | Hugging Face |
| E3D-LSTM (este repo) | 50,99M | 4x32x32 | 0,3427 | Apache-2.0 | Hugging Face |

No se dispone de datos de modelos comparables externos al repositorio en la información proporcionada. La comparación interna muestra que PredRNN obtiene el mejor MSE entre los métodos detallados, mientras que PhyDNet ofrece el menor coste computacional y PredNet el mayor throughput.

## Limitaciones y advertencias

- Repositorio espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; el crédito corresponde al CAIRI AI Lab.
- Varios métodos son reimplementaciones de trabajos de otros autores (ConvLSTM, PredNet, PredRNN, E3D-LSTM, MIM, CrevNet, PhyDNet, MAU, DMVFN) y requieren atribución adicional.
- El checkpoint `taxibj_prednet_cos_ep50.pth` contiene en realidad una red SimVP según su log; la fila de PredNet en la tabla debe tratarse con cautela.
- Las cifras de benchmarks, parámetros, FLOPs y FPS se copian de la documentación upstream y no se han re-medido en este repositorio.
- Dominio muy restringido: solo predice flujo de taxis en una rejilla de 32x32 de Pekín; no generaliza a otros dominios sin reentrenamiento o ajuste.
- No es un modelo de lenguaje: no soporta idiomas, tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinación no aplica en el sentido habitual, pero las predicciones pueden divergir de la dinámica real fuera de la distribución de entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero debe conservarse la atribución a los autores originales y a los trabajos reimplementados.
- El tamaño del repositorio (2,6 GB) incluye los `.pth` y los safetensors duplicados, lo que puede ser relevante para el almacenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-TaxiBJ
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Paper TaxiBJ (ST-ResNet, AAAI 2017): https://arxiv.org/abs/1610.00081
- Paper adicional referenciado (arxiv:2211.12509): https://arxiv.org/abs/2211.12509
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release original de pesos TaxiBJ: https://github.com/chengtan9907/OpenSTL/releases/tag/taxibj-weights
- Documentación del model zoo: https://github.com/chengtan9907/OpenSTL/tree/OpenSTL-Lightning/docs/en/model_zoos
- Configuraciones TaxiBJ: https://github.com/chengtan9907/OpenSTL/tree/OpenSTLv0.3.0/configs/taxibj
