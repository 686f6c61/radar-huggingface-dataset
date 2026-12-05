# dronefreak/OpenSTL-fmnist_tau_one_ep200

## Resumen

OpenSTL TAU es un checkpoint de predicción espacio-temporal (spatiotemporal forecasting) entrenado sobre el benchmark sintético Moving Fashion-MNIST, dentro del ecosistema OpenSTL desarrollado por el CAIRI AI Lab de la Westlake University. No es un modelo de lenguaje: es una red de predicción de vídeo que, dadas 10 fotogramas de entrada de 64x64 píxeles en escala de grises, genera los 10 fotogramas siguientes. El método TAU (Temporal Attention Unit) procede del mismo grupo de investigación y se publicó originalmente en CVPR 2023.

El checkpoint concreto (`fmnist_tau_one_ep200`) contiene 44,66 millones de parámetros, se entrenó durante 200 épocas con schedule OneCycle y se distribuye como espejo no oficial del peso original publicado en el release `mfmnist-weights` del repositorio OpenSTL. La relevancia de este artefacto es fundamentalmente de investigación y reproducibilidad: permite validar implementaciones de TAU y comparar resultados contra la tabla de referencia de OpenSTL sin reentrenar.

Al tratarse de un modelo de dominio muy acotado (vídeo sintético de 64x64, un solo canal), su utilidad práctica fuera del ámbito de benchmarking es limitada. El valor está en servir como baseline reproducible para experimentos de predicción espacio-temporal y como ejemplo de empaquetado en safetensors de pesos de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAU (Temporal Attention Unit), red convolucional con atención temporal |
| Parametros totales | 44.672.897 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 fotogramas de entrada y 10 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en fp32) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, .pth (PyTorch) |

## Arquitectura y entrenamiento

TAU es una arquitectura de predicción espacio-temporal que combina un extractor convolucional espacial con una unidad de atención temporal que modela las dependencias entre fotogramas. El modelo opera sobre tensores de forma `10 x 1 x 64 x 64` (tiempo, canales, alto, ancho) y produce una salida de la misma forma. Según la model card, el checkpoint consume 16,0 GFLOPs por inferencia y alcanza 283 FPS en el hardware de referencia del benchmark (no especificado en la información disponible).

El entrenamiento se realizó durante 200 épocas con schedule OneCycle sobre Moving Fashion-MNIST, un dataset sintético generado a partir de Fashion-MNIST (Xiao et al., 2017) en el que los dígitos se desplazan por el plano de la imagen. No se documenta en la información disponible el número exacto de tokens o muestras, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o ajuste por preferencias (no aplicables a este tipo de modelo). El checkpoint es un espejo no oficial verificado con carga estricta y forward pass en CPU con OpenSTL v0.3.0; las métricas no se reevaluaron.

## Capacidades

- Predicción de vídeo a corto plazo: genera 10 fotogramas futuros a partir de 10 fotogramas observados.
- Predicción espacio-temporal sobre imágenes en escala de grises de 64x64 píxeles.
- Modelado de movimiento y desplazamiento de objetos sintéticos (patrones tipo Fashion-MNIST en movimiento).
- Inferencia en CPU y GPU mediante PyTorch.
- Carga estricta verificada con OpenSTL v0.3.0 y conversión bit-exacta a safetensors.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera del vídeo sintético.

## Casos de uso

- Reproducción de benchmarks: sirve para validar la implementación de TAU en OpenSTL v0.3.0 y comparar métricas (MSE, MAE, SSIM, PSNR) contra la tabla de referencia publicada.
- Baseline en investigación de predicción espacio-temporal: punto de partida para comparar nuevas arquitecturas sobre Moving Fashion-MNIST con las mismas condiciones de entrenamiento (200 épocas, OneCycle).
- Docencia y divulgación: ejemplo compacto (44,7 M parámetros, 0,4 GB) para explicar predicción de vídeo y atención temporal sin requerir grandes recursos.
- Pruebas de pipelines de despliegue: al caber en cualquier GPU consumer e incluso en CPU, permite validar flujos de carga de safetensors, inferencia y monitorización antes de escalar a modelos mayores.
- Generación de datos sintéticos de movimiento: útil para aumentar datasets de trayectorias simples en experimentos controlados.
- Verificación de integridad de pesos: el repo incluye SHA-256 de cada archivo y una copia bit-exacta, lo que lo hace adecuado para auditar procesos de conversión de .pth a safetensors.
- Prototipado de sistemas de forecasting visual en dominios muy restringidos (imágenes pequeñas en escala de grises) donde no se requiere fidelidad fotográfica.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentación de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 44,7M | 16,0G | 283 | 24,24 | 96,72 | 0,8995 | 22,87 |

No se han publicado en la información disponible resultados comparativos con otros métodos sobre el mismo checkpoint.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para una sola muestra (44,7 M parámetros, ~179 MB de pesos, más activaciones de 10x1x64x64).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en RTX 4090, A100, H100 y también en GPUs integradas.
- Cabe holgadamente en GPU consumer (GTX 1650, RTX 3060, RTX 4090, etc.) y en CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 283 FPS según la documentación de OpenSTL (hardware de referencia no especificado); 16,0 GFLOPs por inferencia.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros checkpoints de OpenSTL sobre Moving Fashion-MNIST (por ejemplo, variantes ConvLSTM, PredRNN o SimVP) con los que comparar parámetros, contexto y rendimiento de forma directa. La comparativa detallada se considera no disponible.

## Limitaciones y advertencias

- Dominio extremadamente restringido: solo funciona con entradas de 10x1x64x64 en escala de grises; no generaliza a imágenes en color, resoluciones mayores ni secuencias de otra longitud sin reentrenamiento.
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; las métricas no se han reevaluado tras la conversión.
- Riesgo de sobreajuste al dataset sintético Moving Fashion-MNIST; el rendimiento en datos reales no está caracterizado.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código ni matemáticas.
- Sin datos sobre sesgos: no se documenta análisis de sesgos, aunque el dataset sintético hereda posibles sesgos de Fashion-MNIST.
- Licencia Apache-2.0 para el código y los pesos, pero los términos del dataset de entrenamiento (Fashion-MNIST) pueden imponer restricciones adicionales a ciertos usos.
- No apto para producción en aplicaciones de visión general; su uso previsto es investigación y benchmarking.
- Requiere la rama OpenSTLv0.3.0 y `timm<=0.6.11`; versiones posteriores pueden romper la carga estricta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-fmnist_tau_one_ep200
- Repositorio benchmark del mismo autor: https://huggingface.co/dronefreak/OpenSTL-MovingFMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mfmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
