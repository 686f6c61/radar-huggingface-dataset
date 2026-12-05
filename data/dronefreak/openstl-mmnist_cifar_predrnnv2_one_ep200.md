# dronefreak/OpenSTL-mmnist_cifar_predrnnv2_one_ep200

## Resumen

OpenSTL PredRNN.V2 para Moving MNIST-CIFAR es un checkpoint de investigación para predicción espacio-temporal de vídeo, no un modelo de lenguaje. Lo publica el usuario dronefreak como espejo no oficial de los pesos `mmnist_cifar_predrnnv2_one_ep200` del release `mmnist-cifar-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. El modelo resuelve la tarea de forecasting de vídeo: dado un clip de 10 fotogramas de entrada de 3x64x64 píxeles, genera los 10 fotogramas siguientes.

La arquitectura es PredRNN.V2, una red recurrente espacio-temporal con celdas ST-LSTM y memoria dual (memoria temporal y memoria espacial en forma de "zigzag"), reimplementada dentro del framework OpenSTL. El checkpoint tiene 24,58 millones de parámetros (frente a los 23,9M que documenta el repositorio original, una discrepancia que el propio autor del espejo advierte) y se entrenó durante 200 épocas con schedule OneCycle sobre el benchmark sintético Moving MNIST-CIFAR.

Su relevancia es acotada: sirve como referencia reproducible para comparar métodos de predicción espacio-temporal y para validar pipelines de OpenSTL, no para aplicaciones de producción generales. La licencia es Apache-2.0, aunque los datos de entrenamiento (MNIST y CIFAR-10) tienen sus propios términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN.V2 (red recurrente espacio-temporal con ST-LSTM y memoria dual) |
| Parametros totales | 24.576.000 (24,58M); la documentación de OpenSTL indica 23,9M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas de 3x64x64 |
| Tipos de cuantizacion | no disponible (checkpoint en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (copia bit a bit) y PyTorch `.pth` original |

## Arquitectura y entrenamiento

PredRNN.V2 es una red recurrente para predicción de vídeo que extiende las celdas LSTM con un mecanismo de memoria dual: una memoria temporal que se propaga entre pasos de tiempo y una memoria espacial que se propaga entre capas en forma de zigzag. Esto permite capturar dependencias tanto temporales como espaciales en secuencias de imágenes. La implementación incluida es la de OpenSTL, que reimplementa el método original de otro grupo de investigación.

El entrenamiento se realizó durante 200 épocas con schedule OneCycle sobre Moving MNIST-CIFAR, un dataset sintético generado por OpenSTL combinando dígitos de MNIST con imágenes de CIFAR-10. La entrada y la salida son clips de 10 fotogramas de 3x64x64 píxeles. No se documenta el número de tokens ni el tamaño exacto del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo). El checkpoint consume 116,6 GFLOPs por inferencia según la documentación de OpenSTL.

## Capacidades

- Predicción de vídeo a corto plazo: genera 10 fotogramas futuros a partir de 10 fotogramas observados, con resolución fija de 64x64 y 3 canales.
- Forecasting espacio-temporal sobre secuencias sintéticas de dígitos y objetos en movimiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento, visión general, audio ni otras modalidades más allá del vídeo.
- Inferencia determinista mediante `method._predict(x, y)` con el loader `openstl_hub.py`.

## Casos de uso

- Validación de pipelines de OpenSTL: sirve para comprobar que la instalación de OpenSTL v0.3.0, la carga estricta del checkpoint y el forward en CPU funcionan correctamente antes de entrenar modelos propios.
- Reproducción de benchmarks: permite recalcular las métricas MSE, MAE, SSIM y PSNR del método PredRNN.V2 sobre Moving MNIST-CIFAR y compararlas con las publicadas (MSE 57,27; MAE 252,29; SSIM 0,9419; PSNR 24,24).
- Investigación en predicción espacio-temporal: base para experimentos de ablación sobre arquitecturas recurrentes con memoria dual en secuencias sintéticas controladas.
- Docencia y demostraciones: ejemplo didáctico de forecasting de vídeo con entradas y salidas de forma fija, fácil de ejecutar en CPU.
- Pruebas de integración de formato safetensors: el autor verificó la conversión bit a bit y la carga estricta, por lo que sirve para testear toolchains de conversión de pesos.
- Comparación de métodos: referencia para contrastar PredRNN.V2 con otros métodos incluidos en OpenSTL (SimVP, ConvLSTM, etc.) sobre el mismo dataset.

## Benchmarks y rendimiento

Datos tomados de la documentación de OpenSTL, no re-medidos por el autor del espejo.

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 23,9M | 116,6G | 52 | 57,27 | 252,29 | 0,9419 | 24,24 |

No se han publicado resultados comparativos adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un batch de tamaño 1 (24,58M parámetros, ~98 MB de pesos, más activaciones de un clip de 10x3x64x64).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer y también ejecuta en CPU, como verificó el autor del espejo con un forward pass en CPU.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py` y OpenSTL v0.3.0; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 52 FPS según la documentación de OpenSTL; no se especifica el hardware de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PredRNN.V2 (este) | 24,58M | 10x3x64x64 | MSE 57,27; SSIM 0,9419 | Apache-2.0 | Hugging Face (espejo) |
| Otros métodos OpenSTL (SimVP, ConvLSTM, etc.) | no disponible en la información | misma tarea Moving MNIST-CIFAR | no disponible en la información | Apache-2.0 | GitHub OpenSTL |

No se dispone de datos comparativos detallados de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no es un modelo de propósito general ni un modelo de lenguaje; solo predice fotogramas de vídeo en un dominio sintético.
- Resolución y forma fijas: entrada y salida limitadas a 10 fotogramas de 3x64x64; no admite otras resoluciones ni longitudes sin reentrenamiento.
- Discrepancia de parámetros: la documentación de OpenSTL indica 23,9M pero el checkpoint tiene 24,58M; el autor del espejo lo advierte explícitamente.
- Espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; las métricas no fueron re-evaluadas.
- Datos de entrenamiento con términos propios: MNIST y CIFAR-10 pueden imponer restricciones adicionales al uso comercial.
- Riesgo de sobreajuste al dominio sintético: el rendimiento en vídeo real no está documentado.
- Sin soporte de texto, idiomas, tool calling ni agentes; no aplica la mayoría de caveats habituales de LLM.
- Crédito requerido: PredRNN.V2 es una reimplementación de un método de otro grupo; deben citarse tanto OpenSTL como el paper original de PredRNN.V2.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_cifar_predrnnv2_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST-CIFAR
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-cifar-weights
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
