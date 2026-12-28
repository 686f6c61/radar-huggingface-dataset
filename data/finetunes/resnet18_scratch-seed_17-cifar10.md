# finetunes/resnet18_scratch-seed_17-cifar10

## Resumen

`finetunes/resnet18_scratch-seed_17-cifar10` es un clasificador de imágenes basado en la arquitectura ResNet-18 de `microsoft/resnet-18`, entrenado desde cero (inicialización aleatoria, sin pesos preentrenados) sobre el conjunto de datos CIFAR-10, compuesto por 10 clases de imágenes de 32x32 píxeles reescaladas a 128 píxeles para el entrenamiento. Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones idénticas en arquitectura, datos e hiperparámetros que solo varían en la semilla de entrenamiento (semillas 0 a 19), concebida para estudiar la multiplicidad predictiva: hasta qué punto dos modelos con el mismo rendimiento medio discrepan en sus predicciones individuales.

Con 11.191.242 parámetros, una ventana de entrada de 128 píxeles y una licencia Apache 2.0, el modelo alcanza un 92,96 % de accuracy y un 92,95 % de macro F1 en la partición de test de CIFAR-10. Su relevancia no reside en superar el estado del arte, sino en la reproducibilidad: el repositorio incluye los logits (`eval_logits.npy`) y las embeddings de la penúltima capa (`eval_embeddings.npy` en float16) de cada ejemplo de test, lo que permite analizar calibración, incertidumbre y desacuerdos entre semillas sin volver a ejecutar la inferencia.

El entrenamiento completo dura 4,2 minutos en una NVIDIA GeForce RTX 5070 Ti con precisión bf16, lo que lo convierte en un caso de estudio práctico tanto para investigación en robustez y reproducibilidad como para pipelines de clasificación de imágenes de baja latencia donde el coste de reentrenamiento es despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con conexiones residuales, configuración de `microsoft/resnet-18`) |
| Parametros totales | 11.191.242 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen de 128x128 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no publica variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin capacidades de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

La columna vertebral es una ResNet-18 estándar: convoluciones 3x3 con normalización por lotes, conexiones residuales de identidad y una capa lineal final que proyecta las 512 características de la última capa a las 10 clases de CIFAR-10. Se inicializaron los pesos de forma aleatoria y se entrenó exclusivamente sobre la partición `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`), evaluando sobre `test`. Las imágenes se llevaron a 128 píxeles; el aumento de datos consistió en `RandomResizedCrop` con escala [0,35, 1,0] y volteo horizontal, y en evaluación se redimensionó a 146 y se aplicó un recorte central.

El entrenamiento empleó 30 épocas, tamaño de lote 128, AdamW con tasa de aprendizaje 0,001, decaimiento de peso 0,05 (sin aplicarlo a sesgos ni capas de normalización), un 10 % de calentamiento seguido de decaimiento coseno, recorte de gradiente 1,0 y autocast en bf16. No hubo selección de modelo por validación: el peso publicado es el resultado de la última época. La semilla 17 controla inicialización, aumento de datos, dropout y orden de los datos, y se habilitaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza con el mismo hardware y pila de software.

## Capacidades

- Clasificación de imágenes en 10 clases de CIFAR-10 (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco, camión).
- Inferencia directa mediante el pipeline `image-classification` de `transformers`.
- Suministro de logits por ejemplo de test en `eval_logits.npy`, en el orden del conjunto de datos, para análisis de calibración y umbrales.
- Suministro de embeddings de entrada de la última capa lineal en `eval_embeddings.npy` (float16) para análisis de representaciones, clustering o prototipado.
- Participación en un estudio controlado de multiplicidad predictiva: 20 semillas con idéntica configuración permiten comparar predicciones individuales y construir métricas de desacuerdo.
- Entrenamiento reproducible de extremo a extremo: código, configuración y `uv.lock` incluidos en `training/`.
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni audio.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de las 20 semillas sobre los mismos ejemplos de test permite medir cuántas predicciones cambian entre modelos empíricamente idénticos y construir conjuntos de "predicciones inciertas".
- Calibración de confianza: con los logits exportados se pueden ajustar umbrales y curvas de fiabilidad sin disponer de GPU, usando solo NumPy y scikit-learn.
- Línea base reproducible en investigación: cualquier laboratorio puede reentrenar en 4,2 minutos en una RTX 5070 Ti y verificar la accuracy de 0,9296 antes de probar cambios de hiperparámetros.
- Evaluación de vulnerabilidad adversarial: un clasificador pequeño entrenado desde cero sirve como sujeto barato para ataques de perturbación (FGSM, PGD) y estudio de robustez frente a cambios de semilla.
- Docencia y prácticas de visión por computador: el entrenamiento en minutos, la documentación de hiperparámetros y la inclusión de embeddings lo hacen adecuado para talleres donde se enseña el flujo completo en `transformers`.
- Clasificación de imágenes de baja latencia en dispositivos modestos: con 11 millones de parámetros y entrada de 128 píxeles, cabe en GPUs de consumo y CPU para escenarios de prototipado, siempre que las imágenes pertenezcan al dominio CIFAR-10.
- Análisis de representaciones: los vectores de 512 dimensiones permiten experimentos de transferencia lineal, búsqueda por similitud y detección de clases mal representadas antes de escalar a un fine-tuning mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por terceros), sobre la partición `test` de `uoft-cs/cifar10`:

| Conjunto y metrica | Valor |
|---|---|
| CIFAR-10 test, accuracy | 0,9296 |
| CIFAR-10 test, macro F1 | 0,9295 |

No se han publicado resultados de otros benchmarks en la información disponible. La model card no incluye comparativas con otros modelos ni desglose por clase.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: en torno a 45-90 MB para los 11,19 millones de parámetros más la activación, escalable según el tamaño del lote; en fp16/bf16 aproximadamente la mitad.
- GPU recomendada: cualquiera con soporte de CUDA, desde una GPU integrada o de gama de entrada; el autor entrenó con una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801).
- Cabe holgadamente en GPUs de consumo (RTX 3060, RTX 4090, RTX 5070 Ti) y en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` con el pipeline `image-classification`, servido mediante `Transformers.js` o endpoints compatibles del Hub (el repositorio está marcado como `endpoints_compatible`); el autor no publica pesos GGUF, por lo que `llama.cpp` y Ollama no son aplicables sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada; el único dato temporal es el entrenamiento completo en 4,2 minutos con 30 épocas y lote 128 sobre RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | CIFAR-10 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/resnet18_scratch-seed_17-cifar10 | 11,19 M | imagen 128x128 | accuracy 0,9296; macro F1 0,9295 | Apache 2.0 | Hub de Hugging Face |
| microsoft/resnet-18 | 11,18 M | imagen 224x224, preentrenado en ImageNet-1k | no disponible | MIT (repositorio oficial de Microsoft) | Hub de Hugging Face |
| Otras semillas de la serie finetunes (`seed_0` a `seed_19`) | 11,19 M | imagen 128x128 | métricas por semilla no disponibles en esta ficha | Apache 2.0 | Hub de Hugging Face |

El modelo de referencia natural es `microsoft/resnet-18` con pesos de ImageNet; los tres parámetros son comparables, pero las métricas de CIFAR-10 del preentrenado no se han publicado en la información disponible, por lo que no es posible concluir cuál rinde más en esta tarea concreta.

## Limitaciones y advertencias

- Especialización estrecha: el modelo solo resuelve las 10 clases de CIFAR-10 con imágenes de baja resolución; aplicado a fotografías fuera de dominio, sus salidas no tienen sentido.
- Sin selección de modelo: los pesos publicados corresponden a la última época, no al mejor punto validado, de modo que el rendimiento puede variar respecto a un entrenamiento con parada temprana.
- Reproducibilidad condicionada: la paridad bit a bit solo se garantiza en la misma GPU (RTX 5070 Ti) y con el mismo conjunto de versiones de paquetes (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, numpy 2.5.5, scikit-learn 1.10.0).
- Sesgos heredados de CIFAR-10: el conjunto contiene imágenes de baja resolución de 2008 con desequilibrios de representación conocidos por clase; el modelo los reproduce sin corrección adicional.
- Riesgo de sobreajuste al conjunto de evaluación no controlado por una partición de validación, ya que no se usó validación durante el entrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificación con las obligaciones habituales de atribución y aviso; no hay restricciones específicas adicionales documentadas.
- Ausencia de métricas fuera de CIFAR-10 y de análisis de calibración publicados: cualquier uso en producción requiere validación propia sobre el dominio objetivo.
- Los benchmarks de la model card están marcados como `verified: false`, es decir, son resultados autoinformados por el autor y no comprobados por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_17-cifar10
- Conjunto de datos CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Código de entrenamiento del autor: directorio `training/` dentro del repositorio del modelo (commit `a7a435d982a734732e9a7c268fb509f26012785d`)
- Paper de ResNet (Deep Residual Learning for Image Recognition): https://arxiv.org/abs/1512.03385
