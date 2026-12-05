# dronefreak/OpenSTL-mmnist_cifar_tau_one_ep200

## Resumen

OpenSTL-mmnist_cifar_tau_one_ep200 es un checkpoint de investigación del método TAU (Temporal Attention Unit) para predicción espacio-temporal de vídeo, entrenado sobre el benchmark sintético Moving MNIST-CIFAR. No es un modelo de lenguaje: es una red neuronal convolucional y de atención temporal que, dadas 10 fotogramas de entrada de 3×64×64 píxeles, predice los 10 fotogramas siguientes. Lo desarrolla el CAIRI AI Lab de la Westlake University en el marco del proyecto OpenSTL, publicado en el track Datasets and Benchmarks de NeurIPS 2023.

El repositorio es un espejo no oficial creado por el usuario dronefreak que convierte el checkpoint original `mmnist_cifar_tau_one_ep200.pth` a safetensors (conversión verificada bit a bit) y añade un `config.json` con los hiperparámetros registrados y un script de carga (`openstl_hub.py`). El modelo tiene 44,66 millones de parámetros y 16,0 GFLOPs por inferencia, y alcanza 275 FPS según la documentación de OpenSTL.

Su relevancia es acotada y experimental: sirve como referencia reproducible para comparar métodos de forecasting espacio-temporal en un dataset controlado, no como componente listo para producción. La licencia es Apache-2.0, pero el dataset de entrenamiento (derivado de MNIST y CIFAR-10) tiene sus propios términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAU (Temporal Attention Unit), red convolucional con módulo de atención temporal, framework OpenSTL |
| Parametros totales | 44.674.179 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas de 3×64×64 y salida de 10 fotogramas de 3×64×64 |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors y PyTorch fp32) |
| Idiomas soportados | no aplica (modelo de visión, no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (copia bit-idéntica del .pth original), PyTorch .pth, config.json |

## Arquitectura y entrenamiento

TAU es un método de predicción espacio-temporal presentado por el mismo grupo en CVPR 2023. Combina un extractor convolucional por fotograma con una unidad de atención temporal que agrega información entre pasos de tiempo, de modo que el modelo aprende dependencias a lo largo de la secuencia sin recurrencia explícita. La entrada y la salida tienen forma fija `10 × 3 × 64 × 64` (secuencias de 10 fotogramas de entrada y 10 de salida), y el coste computacional declarado es de 16,0 GFLOPs por inferencia.

El entrenamiento se realizó durante 200 épocas con un scheduler OneCycle sobre Moving MNIST-CIFAR, un dataset sintético generado por OpenSTL a partir de dígitos MNIST y de imágenes CIFAR-10 superpuestos en movimiento. No se documenta en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de ajuste fino con preferencias (RLHF/DPO); en este tipo de modelo de forecasting no aplican. La innovación destacable es la atención temporal aplicada a un dominio de vídeo sintético de bajo coste, pensada para aislar y comparar la capacidad de modelado temporal entre métodos.

## Capacidades

- Predicción de vídeo a corto plazo: genera 10 fotogramas futuros a partir de 10 fotogramas observados, con resolución fija de 64×64 y 3 canales.
- Forecasting espacio-temporal sobre secuencias sintéticas de dígitos y objetos en movimiento (Moving MNIST-CIFAR).
- Reconstrucción aproximada de trayectorias y movimiento de objetos simples en el dominio de entrenamiento.
- Inferencia determinista por lotes mediante `method._predict(x, y)` con `torch.no_grad()`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües ni procesamiento de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera del vídeo sintético.

## Casos de uso

- Reproducción de benchmarks académicos: sirve como referencia TAU sobre Moving MNIST-CIFAR para comparar nuevos métodos de predicción espacio-temporal con las mismas métricas (MSE, MAE, SSIM, PSNR) y el mismo protocolo de 10 a 10 fotogramas.
- Docencia e investigación en forecasting de vídeo: permite ilustrar cómo una unidad de atención temporal modela dependencias entre fotogramas en un entorno controlado y de bajo coste computacional.
- Validación de pipelines de carga: el `openstl_hub.py` y el `config.json` permiten verificar la reconstrucción estricta del modelo desde el log de entrenamiento, útil para testear integraciones con OpenSTL v0.3.0.
- Pruebas de conversión de formatos: al ser una copia bit-idéntica en safetensors, se puede usar para validar herramientas de conversión y carga estricta entre .pth y safetensors.
- Experimentos de ablation: al tener hiperparámetros registrados (200 épocas, OneCycle), se puede reentrenar con variaciones y comparar contra este checkpoint como línea base.
- Generación de datos sintéticos de vídeo para prototipos: dentro del dominio Moving MNIST-CIFAR, las predicciones pueden alimentar demos de visualización o tests de sistemas de seguimiento de objetos simples.

## Benchmarks y rendimiento

Resultados declarados en la model card, procedentes de la documentación de OpenSTL y no re-medidos en este repositorio:

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 44,7M | 16,0G | 275 | 48,17 | 177,35 | 0,9539 | 25,21 |

No se han publicado en la información disponible resultados comparativos adicionales frente a otros métodos de OpenSTL.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 44,66M de parámetros en fp32 el peso ocupa aproximadamente 0,18 GB, por lo que en la práctica cabe en cualquier GPU con 2 GB o más.
- GPU recomendadas: no requiere GPU de gama alta; funciona en CPU para inferencia puntual y en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) sin problema.
- Cabe en GPU consumer: sí, en todas las actuales; el cuello de botella es el tamaño del lote y la resolución, no el modelo.
- Opciones de despliegue: PyTorch nativo con el script `openstl_hub.py` del repositorio y OpenSTL v0.3.0; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 275 FPS declarados en la documentación de OpenSTL; la latencia concreta depende del hardware y no se especifica.

## Comparativa con modelos similares

| Modelo | Params | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL TAU (este) | 44,7M | 10×3×64×64 → 10×3×64×64 | MSE 48,17; SSIM 0,9539; 275 FPS | Apache-2.0 | Hugging Face (espejo no oficial) |
| Otros métodos OpenSTL (PredRNN, SimVP, etc.) | no disponible en la información | mismo protocolo 10→10 | no disponible en la información | Apache-2.0 (OpenSTL) | GitHub OpenSTL |
| Modelos genéricos de predicción de vídeo | no disponible | no disponible | no disponible | variable | variable |

No se dispone en la información proporcionada de cifras comparativas de otros métodos sobre el mismo benchmark, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente sobre Moving MNIST-CIFAR sintético; no generaliza a vídeo real, texto ni otras modalidades.
- Resolución y longitud fijas: entrada y salida de 10 fotogramas de 3×64×64; no admite otras formas sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones ni conversación.
- Riesgo de alucinación visual: como cualquier modelo generativo de vídeo, puede producir fotogramas plausibles pero incorrectos en escenarios fuera de distribución.
- Sesgos: hereda los posibles sesgos de los datasets MNIST y CIFAR-10 subyacentes, aunque el impacto práctico es limitado por el carácter sintético del benchmark.
- Licencia: los pesos son Apache-2.0, pero los datos de entrenamiento (MNIST y CIFAR-10) tienen sus propios términos que pueden restringir algunos usos.
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; las métricas no han sido re-evaluadas en este repositorio.
- Para producción real de forecasting de vídeo se requiere un modelo entrenado en el dominio objetivo; este checkpoint es una referencia de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_cifar_tau_one_ep200
- Repositorio benchmark del autor: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST-CIFAR
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos original: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-cifar-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
