# dronefreak/OpenSTL-mmnist_simvp_s_mlp_one_ep2000

## Resumen

OpenSTL SimVP + MLP-Mixer sobre Moving MNIST es un checkpoint de investigación para predicción de vídeo y forecasting espaciotemporal. No es un modelo de lenguaje: es una red neuronal convolucional y de mezcla de tokens que recibe 10 fotogramas consecutivos de 64x64 en escala de grises y predice los 10 siguientes. Lo desarrolla el grupo CAIRI AI Lab de la Westlake University en el marco del benchmark OpenSTL, publicado en el track Datasets and Benchmarks de NeurIPS 2023.

El checkpoint concreto, `mmnist_simvp_s_mlp_one_ep2000`, es un mirror no oficial del peso original publicado en la release `mmnist-weights` del repositorio OpenSTL, convertido a safetensors de forma bit-exacta y acompañado de un `config.json` reconstruido a partir del log de entrenamiento. El modelo tiene 38,19 millones de parámetros y una ventana fija de 10 fotogramas de entrada y 10 de salida.

Su relevancia es acotada pero clara: sirve como referencia reproducible para evaluar arquitecturas de predicción espacio-temporal sobre un dataset sintético controlado (Moving MNIST), y como ejemplo de empaquetado de pesos de investigación en formato safetensors con un loader mínimo. No está pensado para producción ni para tareas generales de visión o lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con bloque de mezcla MLP-Mixer (encoder-decoder convolucional + mixer espacial/temporal) |
| Parametros totales | 38.192.449 (38,19 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 fotogramas de entrada y 10 de salida, 64x64, 1 canal |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes GGUF ni int8) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch `.pth` original |

## Arquitectura y entrenamiento

SimVP es una arquitectura de predicción de vídeo que sustituye la atención por bloques de mezcla de tipo MLP-Mixer. El encoder convolucional comprime los fotogramas de entrada, un bloque intermedio mezcla información espacial y temporal con capas MLP, y el decoder convolucional reconstruye los fotogramas futuros. En esta variante concreta, el bloque intermedio es un MLP-Mixer, lo que da nombre al checkpoint (`simvp_s_mlp`). La forma de entrada y salida es 10 x 1 x 64 x 64.

El entrenamiento se realizó sobre Moving MNIST (Srivastava et al., ICML 2015), un dataset sintético generado a partir de dígitos MNIST que se desplazan por el plano con rebotes. El checkpoint corresponde a 2000 épocas con schedule OneCycle. No se documentan en la información disponible detalles sobre número de tokens, composición exacta del dataset ni si hubo ajuste por RLHF o DPO (no aplica en este dominio). La innovación técnica destacable es el uso de MLP-Mixer como bloque de mezcla en lugar de atención, lo que reduce el coste computacional frente a alternativas tipo transformer para vídeo.

## Capacidades

- Predicción de vídeo a corto plazo: dado un clip de 10 fotogramas de 64x64 en escala de grises, genera los 10 fotogramas siguientes.
- Forecasting espaciotemporal sobre secuencias sintéticas de dígitos en movimiento.
- Reconstrucción de trayectorias simples con rebotes en el plano.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera del vídeo en escala de grises a 64x64.

## Casos de uso

- Evaluación de arquitecturas de predicción de vídeo: sirve como baseline reproducible sobre Moving MNIST para comparar SimVP + MLP-Mixer con otros métodos del benchmark OpenSTL (PredRNN, ConvLSTM, SwinLSTM, etc.) usando MSE, MAE, SSIM y PSNR.
- Docencia e investigación en forecasting espaciotemporal: el dataset sintético y la ventana fija permiten explicar conceptos de predicción de secuencias sin la complejidad de datos reales.
- Reproducción de resultados del paper OpenSTL: el checkpoint permite verificar las métricas publicadas (MSE 18,85, SSIM 0,9589) sin reentrenar.
- Pruebas de pipelines de inferencia en PyTorch: el loader `openstl_hub.py` y el `config.json` facilitan integrar el modelo en scripts de validación con carga estricta.
- Generación de visualizaciones comparativas ground truth vs predicción: útil para material divulgativo o figuras de artículos.
- Prototipado de sistemas de predicción de trayectorias en entornos controlados: aunque el dominio es sintético, el flujo (entrada de 10 frames, salida de 10 frames) es análogo al de tareas reales de forecasting de vídeo de baja resolución.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentación de OpenSTL, no re-medidos por el autor del mirror):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 2000 epoch | 38,2 M | 14,7 G | 334 | 18,85 | 59,86 | 0,9589 | 24,58 |

No se han publicado en la información disponible comparativas numéricas con otros checkpoints del mismo benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un batch de 1 (38,19 M de parámetros, ~153 MB de pesos, más activaciones de tamaño reducido).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU sin problema.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en iGPU.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: el autor reporta 334 FPS en el hardware usado para la medición original; no se especifica la GPU empleada.

## Comparativa con modelos similares

| Modelo | Params | Contexto / ventana | MSE (Moving MNIST) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + MLP-Mixer (este) | 38,2 M | 10 → 10 frames, 64x64 | 18,85 | Apache-2.0 | Hugging Face (mirror) |
| OpenSTL SimVP (variantes conv) | no disponible en la información | 10 → 10 frames, 64x64 | no disponible | Apache-2.0 | Repo OpenSTL |
| PredRNN / ConvLSTM (baselines OpenSTL) | no disponible en la información | 10 → 10 frames, 64x64 | no disponible | según implementación | Repo OpenSTL |

No se dispone de datos numéricos de los modelos alternativos en la información proporcionada; la comparativa queda limitada a la existencia de los baselines en el mismo benchmark.

## Limitaciones y advertencias

- Modelo de investigación: no es un modelo de propósito general ni un LLM; solo predice fotogramas de vídeo en escala de grises a 64x64.
- Dominio sintético: entrenado exclusivamente con Moving MNIST; no generaliza a vídeo real, color, alta resolución ni escenas complejas.
- Ventana fija: no admite secuencias de entrada o salida distintas de 10 fotogramas sin reentrenar.
- Mirror no oficial: el autor del repo no está afiliado a OpenSTL; los pesos son copia bit-exacta del release original, pero las métricas no se han re-evaluado.
- Riesgo de alucinación: en este contexto, el modelo puede generar trayectorias plausibles pero incorrectas cuando los dígitos se solapan o salen del marco; no hay mecanismo de calibración de incertidumbre.
- Sesgos: heredados del dataset MNIST (dígitos manuscritos estadounidenses) y de la dinámica sintética de rebotes.
- Licencia Apache-2.0 permite uso comercial del código y pesos, pero los datos de entrenamiento (Moving MNIST, derivado de MNIST) tienen sus propios términos que pueden restringir ciertos usos.
- No apto para producción en tareas reales de forecasting sin validación previa en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_simvp_s_mlp_one_ep2000
- Repo benchmark en HF: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 del proyecto: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Moving MNIST (Srivastava et al., ICML 2015): no disponible enlace directo en la información proporcionada
