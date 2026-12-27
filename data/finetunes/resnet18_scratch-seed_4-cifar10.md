# finetunes/resnet18_scratch-seed_4-cifar10

## Resumen

El modelo `finetunes/resnet18_scratch-seed_4-cifar10` es una red neuronal convolucional basada en la arquitectura ResNet-18 de `microsoft/resnet-18`, entrenada desde inicialización aleatoria (sin pesos preentrenados) sobre el conjunto de datos CIFAR-10, que consta de 10 clases de imágenes de 32x32 píxeles. Lo desarrolla el usuario `finetunes` y forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten arquitectura, datos e hiperparámetros, diferenciándose únicamente en la semilla de entrenamiento. Su propósito principal es el estudio de la multiplicidad predictiva, es decir, analizar cómo varían las predicciones entre modelos idénticos en configuración pero con inicializaciones distintas.

El modelo resuelve la tarea de clasificación de imágenes y está acompañado de artefactos de evaluación (`eval_logits.npy` y `eval_embeddings.npy`) que contienen los logits y las características de la última capa lineal para cada ejemplo del conjunto de test, lo que facilita el análisis de diversidad de predicciones. Con 11.191.242 parámetros y una licencia Apache 2.0, es relevante para investigadores que necesitan un punto de partida reproducible y ligero para experimentos sobre variabilidad de entrenamiento, calibración o ensembles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual, `microsoft/resnet-18`) |
| Parametros totales | 11.191.242 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de imagen 128x128 px) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de imagen; sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Se utiliza la arquitectura `microsoft/resnet-18` únicamente como configuración (config only), sin cargar pesos preentrenados. El entrenamiento se realizó desde cero sobre el conjunto `uoft-cs/cifar10` (10 clases), con entradas redimensionadas a 128 píxeles. El preprocesamiento incluye `RandomResizedCrop` con escala [0.35, 1.0] y volteo horizontal para entrenamiento, y redimensionado a 146 con recorte central para evaluación.

La configuración de entrenamiento comprise 30 épocas, tamaño de lote de 128, optimizador AdamW con tasa de aprendizaje 0.001 y decaimiento de peso 0.05 (excluyendo sesgos y capas de normalización), calentamiento del 10% seguido de decaimiento coseno, recorte de gradiente de 1.0 y autocast en bf16. No se aplicó selección de modelo: se publica el modelo tras la última época. El entrenamiento completo tomó 4.2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. La semilla de entrenamiento fue 4, y se activaron algoritmos deterministas, esperándose igualdad bit a bit solo en el mismo hardware y pila de software. El código completo, la configuración y el `uv.lock` están disponibles en el directorio `training/` del repositorio.

## Capacidades

- Clasificación de imágenes en 10 clases (CIFAR-10: avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco, camión).
- Generación de logits por clase y extracción de características de la penúltima capa (embeddings de 512 dimensiones, según la arquitectura ResNet-18).
- Evaluación reproducible mediante semilla fija y algoritmos deterministas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de pensamiento ni capacidades de visión más allá de la clasificación de imágenes.

## Casos de uso

- Estudio de multiplicidad predictiva: al ser una de 20 ejecuciones con semillas distintas, permite analizar cómo cambian las predicciones entre modelos idénticos en configuración, usando los logits y embeddings proporcionados para cuantificar la diversidad.
- Investigación en ensembles y calibración: los artefactos `eval_logits.npy` y `eval_embeddings.npy` facilitan la combinación de predicciones de múltiples semillas y el análisis de incertidumbre sin necesidad de reentrenar.
- Benchmarking reproducible de pipelines de entrenamiento: el modelo sirve como referencia para validar implementaciones de entrenamiento desde cero con hiperparámetros fijos y semillas controladas.
- Educación y prototipado en visión por computador: su tamaño reducido (11.2M parámetros) y entrenamiento rápido (4.2 min) lo hacen adecuado para demostraciones de clasificación de imágenes en entornos con recursos limitados.
- Clasificación de imágenes de bajo coste en producción: para tareas de categorización de imágenes de 10 clases con requisitos de latencia baja, el modelo puede desplegarse en CPU o GPU consumer.
- Análisis de sensibilidad a la inicialización: comparando este modelo con las otras 19 semillas se puede estudiar el impacto de la inicialización aleatoria en la precisión final (0.9281 en test).

## Benchmarks y rendimiento

| Metrica | Valor | Dataset | Split |
|---|---|---|---|
| Accuracy | 0.9281 | uoft-cs/cifar10 | test |
| Macro F1 | 0.9280 | uoft-cs/cifar10 | test |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 45 MB en fp32 (11.2M parámetros × 4 bytes), más overhead de activaciones; en fp16/bf16 around 22 MB.
- GPU recomendadas: cualquier GPU consumer, incluidas RTX 4090, RTX 5070 Ti (hardware de entrenamiento) o GPUs integradas; también funciona en CPU.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: `transformers` pipeline (`pipeline("image-classification", model=...)`), exportación a ONNX no documentada, y despliegue mediante servidores de inferencia compatibles con `transformers`.
- Latencia y throughput estimados: no disponibles; el entrenamiento completo de 30 épocas tomó 4.2 minutos en una RTX 5070 Ti, lo que sugiere inferencia extremadamente rápida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Accuracy en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/resnet18_scratch-seed_4-cifar10 | 11.19M | 128x128 px | 0.9281 | Apache 2.0 | Hugging Face |
| microsoft/resnet-18 (preentrenado en ImageNet) | 11.69M | 224x224 px | No disponible | Apache 2.0 | Hugging Face |
| Otras semillas de la serie finetunes/resnet18_scratch-seed_*-cifar10 | 11.19M | 128x128 px | No disponible (20 ejecuciones) | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento con otras arquitecturas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al entrenarse en CIFAR-10, hereda los sesgos de ese conjunto (clases desbalanceadas, imágenes de baja resolución).
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero el modelo puede clasificar incorrectamente imágenes fuera de las 10 clases de CIFAR-10.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto ni tiene ventana de contexto. La entrada está limitada a imágenes redimensionadas a 128x128 píxeles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y distribución con atribución y aviso de cambios. No se incluyen restricciones adicionales conocidas.
- Caveats para producción: el modelo se entrenó sin selección de modelo (se usa el estado tras la última época), sin validación intermedia; los resultados bit a bit solo se garantizan en el mismo hardware y software (RTX 5070 Ti, CUDA 13.2, etc.). No se han verificado los resultados de benchmarks (`verified: false`).
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido ampliamente validado por la comunidad.
- Tamaño del repositorio: 0.0 GB reportado, aunque contiene los pesos y archivos `.npy` de evaluación; el tamaño real puede ser mayor.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_4-cifar10
- Arquitectura base: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Repositorio de entrenamiento: directorio `training/` dentro del repositorio de Hugging Face (no se proporciona URL directa).
