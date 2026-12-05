# dronefreak/OpenSTL-mmnist_e3dlstm_one_ep2000

## Resumen

OpenSTL-mmnist_e3dlstm_one_ep2000 es un checkpoint de predicción espacio-temporal de vídeo publicado como espejo no oficial del release `mmnist-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. El modelo resuelve la tarea de forecasting de fotogramas: dado un clip de 10 fotogramas de entrada de 64x64 píxeles en escala de grises, predice los 10 fotogramas siguientes. Forma parte del benchmark Moving MNIST, un conjunto sintético generado a partir de dígitos MNIST en movimiento.

A pesar del nombre, el checkpoint contiene una red ConvLSTM y no una E3D-LSTM: el log de entrenamiento original registra `method: convlstm` y los pesos cargan estrictamente bajo esa arquitectura. El autor del espejo lo advierte explícitamente. El modelo tiene 15,08 millones de parámetros en los pesos safetensors, aunque la documentación de OpenSTL reporta 51,0M de parámetros y 298,9 GFLOPs para la configuración de 2000 épocas, una discrepancia que conviene tener en cuenta.

Es relevante como pieza de referencia para reproducir resultados del benchmark OpenSTL y como ejemplo de red convolucional recurrente para predicción de vídeo, no como modelo de propósito general. No es un modelo de lenguaje ni soporta texto, código ni tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvLSTM (etiquetado como E3D-LSTM en el nombre del checkpoint; el log confirma ConvLSTM) |
| Parametros totales | 15.083.520 (safetensors); la documentacion de OpenSTL reporta 51,0M para la configuracion de 2000 epocas |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 10 fotogramas de 1x64x64) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidad linguistica) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y .pth (PyTorch) |

## Arquitectura y entrenamiento

El modelo es una red convolucional recurrente (ConvLSTM) que opera sobre secuencias de fotogramas. La entrada tiene forma `10 x 1 x 64 x 64` (10 fotogramas, 1 canal, 64x64 píxeles) y la salida es `10 x 1 x 64 x 64`. La predicción se realiza mediante el método `_predict` de OpenSTL, que recibe los fotogramas observados y un tensor de salida de ceros. El checkpoint se entrenó durante 2000 épocas con un schedule OneCycle sobre Moving MNIST, un dataset sintético generado a partir de dígitos MNIST en movimiento (Srivastava et al., ICML 2015).

La innovación técnica relevante aquí es metodológica: OpenSTL es un benchmark unificado de aprendizaje predictivo espacio-temporal que reimplementa y compara múltiples familias de modelos bajo una misma interfaz. El checkpoint incluye un `config.json` con los hiperparámetros registrados en el log y un script `openstl_hub.py` que reconstruye la arquitectura a partir del log y carga los pesos de forma estricta. El autor verificó un round trip bit-exacto a safetensors, la carga estricta y un forward pass en CPU con OpenSTL v0.3.0. No se reportan detalles sobre RLHF, DPO ni composición ampliada del dataset más allá de Moving MNIST.

## Capacidades

- Predicción de vídeo a corto plazo: genera 10 fotogramas futuros a partir de 10 fotogramas observados en resolución 64x64 en escala de grises.
- Forecasting espacio-temporal sobre secuencias sintéticas de dígitos en movimiento.
- Reconstrucción y evaluación reproducible de un resultado concreto del benchmark OpenSTL (configuración de 2000 épocas).
- Carga estricta y forward pass en CPU verificados con OpenSTL v0.3.0.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües, de código, matemáticas, visión general, audio ni modo thinking.
- No es un modelo generativo de texto ni un modelo de propósito general.

## Casos de uso

- Reproducción de benchmarks: sirve para replicar la métrica reportada (MSE 24,07, MAE 77,49, SSIM 0,9436, PSNR 23,19) en la configuración de 2000 épocas y validar pipelines de evaluación de OpenSTL.
- Investigación en predicción de vídeo: permite estudiar el comportamiento de una ConvLSTM frente a alternativas como PredRNN, SimVP o MIM en el mismo benchmark, con una interfaz unificada.
- Docencia y divulgación: ejemplo compacto (15M de parámetros, repo de 0,1 GB) para explicar forecasting espacio-temporal sin requerir hardware especializado.
- Pruebas de integración de infraestructura: al caber en CPU y en GPUs de gama baja, es útil para validar pipelines de inferencia, serialización safetensors y carga de checkpoints.
- Baseline en experimentos de investigación: punto de partida para comparar variantes arquitectónicas o schedules de entrenamiento sobre Moving MNIST.
- Validación de herramientas de conversión de pesos: el round trip bit-exacto a safetensors lo convierte en un caso de prueba para utilidades de conversión y verificación de hashes.
- Prototipado de sistemas de predicción de trayectorias simples en entornos controlados, siempre que la resolución 64x64 y el dominio sintético sean aceptables.

## Benchmarks y rendimiento

Resultados reportados en la documentación de OpenSTL (no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 2000 epoch | 51,0M | 298,9G | 18 | 24,07 | 77,49 | 0,9436 | 23,19 |

No se han publicado resultados adicionales de benchmarks en la información disponible. Las métricas corresponden a Moving MNIST con entrada y salida de 10 fotogramas de 64x64.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 15,08M de parámetros en fp32 el modelo ocupa aproximadamente 60 MB, más los tensores de activación de un clip de 10x1x64x64, por lo que cabe holgadamente en cualquier GPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 (`git clone -b OpenSTLv0.3.0`), `huggingface_hub` para descarga y `safetensors` para carga. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la documentación reporta 18 FPS en la configuración de referencia; no se especifica el hardware empleado. No hay datos de latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL mmnist_e3dlstm_one_ep2000 (este) | 15,08M (pesos); 51,0M reportado | 10 fotogramas 1x64x64 | MSE 24,07, SSIM 0,9436 | Apache-2.0 | Hugging Face (espejo no oficial) |
| Otras variantes OpenSTL en Moving MNIST (PredRNN, SimVP, MIM) | no disponible en la informacion | 10 fotogramas 1x64x64 | no disponible en la informacion | Apache-2.0 | Repo OpenSTL y releases |
| ConvLSTM original (Shi et al.) | no disponible en la informacion | secuencias espacio-temporales | no disponible en la informacion | no disponible en la informacion | Implementaciones varias |

No se dispone de datos comparativos detallados de modelos alternativos en la información proporcionada. La comparación rigurosa requeriría consultar la tabla completa del paper de OpenSTL (NeurIPS 2023 Datasets and Benchmarks).

## Limitaciones y advertencias

- El nombre del checkpoint induce a error: contiene una ConvLSTM, no una E3D-LSTM, según el propio log de entrenamiento y la carga estricta de pesos.
- Discrepancia entre los 15,08M de parámetros de los pesos safetensors y los 51,0M reportados en la documentación de OpenSTL; conviene verificar antes de citar cifras.
- Dominio muy restringido: solo Moving MNIST sintético, resolución 64x64 en escala de grises; no generaliza a vídeo real ni a otras resoluciones.
- No es un modelo de lenguaje: no genera texto, código ni mantiene conversaciones; no soporta tool calling ni agentes.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero la predicción de fotogramas puede divergir y producir secuencias borrosas o incoherentes fuera de la distribución de entrenamiento.
- Sin datos de sesgos publicados; el dataset sintético hereda las limitaciones de MNIST.
- Licencia Apache-2.0 para el código y los pesos de OpenSTL, pero los datos de entrenamiento (Moving MNIST, derivado de MNIST) tienen sus propios términos que pueden restringir algunos usos.
- Es un espejo no oficial sin afiliación con los autores de OpenSTL; las métricas no fueron re-evaluadas por el autor del espejo.
- No se han publicado resultados de benchmarks adicionales ni evaluaciones independientes en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_e3dlstm_one_ep2000
- Repo del benchmark (espejo): https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos mmnist-weights: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
