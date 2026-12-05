# dronefreak/OpenSTL-human_predrnn_cos_ep50

## Resumen

OpenSTL-human_predrnn_cos_ep50 es un checkpoint de predicción espacio-temporal de vídeo basado en PredRNN, publicado como espejo no oficial dentro del ecosistema OpenSTL. No es un modelo de lenguaje: es una red recurrente convolucional que, dadas 4 fotogramas consecutivos de una secuencia de movimiento humano, predice los 4 fotogramas siguientes. Lo mantiene el usuario dronefreak en Hugging Face a partir de los pesos oficiales del release `human-weights` del repositorio OpenSTL (CAIRI AI Lab, Westlake University), con licencia Apache-2.0.

El modelo resuelve la tarea de *spatiotemporal forecasting* sobre el conjunto de datos Human3.6M: entradas y salidas de forma 4 × 3 × 256 × 256 (4 fotogramas, 3 canales RGB, 256×256 píxeles). Con 24,56 millones de parámetros y un entrenamiento de 50 épocas con schedule coseno, es un checkpoint ligero y reproducible pensado para investigación en predicción de vídeo, no para despliegue en producción de texto.

Su relevancia es metodológica: sirve como referencia reproducible de PredRNN dentro del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track) y como pieza de comparación frente a otros métodos espacio-temporales (SimVP, ConvLSTM, SwinLSTM, etc.). No soporta generación de texto, tool calling ni razonamiento simbólico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN (red recurrente espacio-temporal convolucional, reimplementación de OpenSTL) |
| Parametros totales | 24.559.616 (24,56 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 4 fotogramas de entrada (4 × 3 × 256 × 256) y 4 de salida |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no aplica (modelo de visión, no lingüístico) |
| Licencia | Apache-2.0 (pesos y código OpenSTL); el dataset Human3.6M tiene licencia académica propia |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`human_predrnn_cos_ep50.pth`) |

## Arquitectura y entrenamiento

PredRNN es una arquitectura recurrente espacio-temporal en la que las celdas convolucionales comparten un estado de memoria global (la *spatiotemporal LSTM memory*) que se propaga tanto en el tiempo como entre capas, lo que permite modelar dependencias espacio-temporales de corto y medio plazo. La implementación incluida es la de OpenSTL, que reproduce el método original de Wang et al. y lo integra en su framework de benchmarking. El checkpoint tiene 24,56 M de parámetros y consume 704,0 FLOPs (según la tabla del autor, presumiblemente GFLOPs por muestra), con un rendimiento de 25 FPS.

El entrenamiento se realizó sobre Human3.6M (Ionescu et al., TPAMI 2014), un corpus de captura de movimiento humano con vídeo RGB sincronizado. Se entrenó durante 50 épocas con un schedule de learning rate coseno. No se documentan en la información disponible detalles sobre el número exacto de tokens/fotogramas vistos, composición del split, ni si hubo aumentos de datos o regularización adicional. No hay RLHF ni DPO: es un modelo puramente supervisado con pérdida de reconstrucción espacio-temporal (MSE/MAE sobre píxeles, más métricas de percepción como SSIM, PSNR y LPIPS para evaluación).

## Capacidades

- Predicción de vídeo a corto plazo: dado un tensor de 4 fotogramas RGB de 256×256, genera los 4 fotogramas siguientes.
- Modelado de movimiento humano: entrenado específicamente sobre secuencias de Human3.6M (pose, acciones cotidianas).
- Forecasting espacio-temporal denso: salida por píxel, no por etiqueta; útil para evaluar calidad de reconstrucción futura.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo *thinking*, visión general, audio ni otras modalidades fuera del vídeo RGB.
- Inferencia determinista con `_predict` bajo `torch.no_grad()`; no se documenta muestreo estocástico.

## Casos de uso

- Benchmark de métodos espacio-temporales: usar este checkpoint como baseline PredRNN reproducible dentro de OpenSTL para comparar MSE, MAE, SSIM, PSNR y LPIPS frente a SimVP, ConvLSTM o SwinLSTM en Human3.6M.
- Investigación en predicción de movimiento humano: evaluar la capacidad de una red recurrente convolucional para anticipar 4 fotogramas (~0,13 s a 30 FPS) de secuencias de acciones humanas.
- Estudio de propagación de error a largo plazo: encadenar predicciones de 4 en 4 fotogramas para analizar la degradación de la calidad visual y la acumulación de error.
- Reproducción de resultados de papers: el checkpoint permite replicar las métricas publicadas en la documentación de OpenSTL sin reentrenar.
- Docencia y experimentación con RNNs convolucionales: ejemplo didáctico de PredRNN con carga estricta, safetensors y forward en CPU.
- Prototipado de vigilancia o análisis de vídeo controlado: como componente de un pipeline de forecasting de movimiento en entornos de investigación con datos similares a Human3.6M (no recomendado para producción sin validación adicional).
- Validación de infraestructura de despliegue: probar carga de safetensors, DDP-prefix stripping y forward pass en CPU/GPU antes de escalar a modelos mayores del benchmark.

## Benchmarks y rendimiento

Resultados publicados por el autor (procedentes de la documentación de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 50 epoch | 24,6 M | 704,0 | 25 | 113,2 | 1458,3 | 0,9831 | 33,94 | 0,03245 |

No se han publicado en la información disponible comparaciones numéricas con otros métodos del benchmark (SimVP, ConvLSTM, etc.) para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 24,56 M de parámetros en FP32 el modelo ocupa ~100 MB de pesos, y un batch de 1 con entrada 4 × 3 × 256 × 256 cabe holgadamente en GPUs de 4-6 GB.
- GPU recomendadas: cualquier GPU moderna con ≥4 GB; RTX 3060/4060, RTX 4090, A100, H100 funcionan sin problema. El modelo es lo bastante pequeño para ejecutarse en CPU con latencia aceptable.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer de los últimos 8 años, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo (recomendado), con el loader `openstl_hub.py` proporcionado; requiere `timm<=0.6.11` y OpenSTL v0.3.0. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: 25 FPS según la tabla del autor; el forward en CPU se ha verificado correctamente, aunque sin métricas de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Params | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL-human_predrnn_cos_ep50 (este) | 24,56 M | 4 → 4 fotogramas 256×256 | Predicción de vídeo (Human3.6M) | Apache-2.0 (dataset con licencia académica) | Hugging Face (espejo no oficial) |
| PredRNN original (Wang et al.) | ~24 M (según variante) | Configurable | Predicción espacio-temporal | Código de investigación | Repos originales de los autores |
| SimVP (OpenSTL) | ~10-50 M según variante | Configurable | Predicción espacio-temporal | Apache-2.0 | OpenSTL / Hugging Face |
| ConvLSTM (OpenSTL) | ~10-30 M | Configurable | Predicción espacio-temporal | Apache-2.0 | OpenSTL / Hugging Face |

No se dispone de comparación numérica directa publicada en la información proporcionada entre este checkpoint y las alternativas; los datos de la tabla de resultados solo cubren este modelo.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no hace tool calling ni razonamiento simbólico; cualquier uso en ese sentido es un error de categoría.
- Dominio muy restringido: entrenado sobre Human3.6M; el rendimiento fuera de secuencias de movimiento humano similar al dataset decaerá con probabilidad alta.
- Ventana fija de 4 fotogramas de entrada y 4 de salida; no admite contexto variable sin reentrenamiento o adaptación.
- Riesgo de alucinación visual: como todo modelo generativo de vídeo, puede producir fotogramas plausibles pero incorrectos, especialmente en predicciones encadenadas.
- Sesgos del dataset: Human3.6M tiene una composición demográfica y de acciones concreta; el modelo hereda esos sesgos.
- Restricciones de licencia: los pesos son Apache-2.0, pero Human3.6M se distribuye bajo licencia académica tras registro y sus términos pueden restringir usos comerciales de modelos derivados. Verificar antes de cualquier uso comercial.
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; los pesos y el log son idénticos al release oficial, pero las métricas no se han re-evaluado.
- Requiere `timm<=0.6.11` y OpenSTL v0.3.0; versiones más recientes pueden romper la carga estricta.
- Sin garantías de mantenimiento: 0 descargas y 0 likes en el momento de la consulta; el repositorio puede quedar sin actualizar.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-human_predrnn_cos_ep50
- Repositorio benchmark Human3.6M: https://huggingface.co/dronefreak/OpenSTL-Human3.6M
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `human-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/human-weights
- Release de visualizaciones `vis-video`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Dataset Human3.6M: http://vision.imar.ro/human3.6m
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
