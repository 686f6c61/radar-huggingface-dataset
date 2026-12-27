# finetunes/resnet18_scratch-seed_3-cifar10

## Resumen

`finetunes/resnet18_scratch-seed_3-cifar10` es un modelo de clasificación de imágenes basado en la arquitectura ResNet-18 (`microsoft/resnet-18`) entrenado desde cero (inicialización aleatoria, sin pesos preentrenados) sobre el conjunto de datos CIFAR-10, con 10 clases y entradas de 128 píxeles. Lo publica el usuario `finetunes` y forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten arquitectura, datos e hiperparámetros y difieren únicamente en la semilla de entrenamiento.

El propósito declarado no es el rendimiento máximo en CIFAR-10, sino el estudio de la multiplicidad predictiva: al disponer de 20 modelos idénticos salvo por la semilla, se pueden analizar discrepancias de predicción entre modelos con la misma precisión agregada. Para ello el repositorio incluye los logits (`eval_logits.npy`) y las embeddings de la capa lineal final (`eval_embeddings.npy`, float16) de todos los ejemplos del split de test, en el orden del dataset.

El modelo tiene 11.191.242 parámetros, se distribuye en formato safetensors compatible con la librería `transformers` y se publica bajo licencia Apache-2.0. Su relevancia es acotada pero clara: es un artefacto reproducible y ligero (4,2 minutos de entrenamiento en una RTX 5070 Ti) útil como línea base de clasificación de imágenes y como material para investigación sobre variabilidad entre semillas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual; config de `microsoft/resnet-18` @ `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`) |
| Parámetros totales | 11.191.242 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen de 128x128 px) |
| Tipos de cuantización | no disponible (no se documentan cuantizaciones; pesos en safetensors) |
| Idiomas soportados | no disponible (tarea de clasificación de imágenes, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

ResNet-18 es una red neuronal convolucional residual con bloques de dos capas y conexiones de identidad, originalmente diseñada para clasificación de imágenes. En esta ejecución se instancia únicamente la configuración de `microsoft/resnet-18`, sin cargar pesos preentrenados, y se entrena desde cero para 10 clases sobre CIFAR-10. La entrada se redimensiona a 128 píxeles.

El entrenamiento usa el split `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) y evalúa en `test`. El preprocesamiento de entrenamiento aplica `RandomResizedCrop` con escala [0.35, 1.0] y volteo horizontal; en evaluación se redimensiona a 146 y se aplica un recorte central. Se entrenaron 30 épocas con batch de 128, optimizador AdamW con learning rate 0.001, weight decay 0.05 (excluido en sesgos y capas de normalización), warmup del 10 % seguido de decaimiento coseno, clipping de gradiente de 1.0 y autocast en bf16. No hubo selección de modelo: se publica el estado tras la última época. El entrenamiento completo tardó 4,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad está documentada con detalle: semilla de entrenamiento 3 (inicialización de pesos, aumentos de datos, dropout y orden de datos), commit del repositorio `a7a435d982a734732e9a7c268fb509f26012785d`, versiones de paquetes (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, entre otras) y código completo en el directorio `training/` del repositorio. Se activaron algoritmos deterministas; la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software.

## Capacidades

- Clasificación de imágenes en 10 clases de CIFAR-10 (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco y camión).
- Inferencia mediante `pipeline("image-classification")` de `transformers`, con salida de etiquetas y puntuaciones por clase.
- Exposición de logits y embeddings de la penúltima capa para todos los ejemplos de test, lo que permite análisis de calibración, incertidumbre y multiplicidad predictiva.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto ni capacidades multilingües: es un clasificador de visión puro.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Estudio de multiplicidad predictiva: comparando los logits de las 20 semillas sobre el mismo conjunto de test se pueden medir tasas de desacuerdo, casos límite y regiones donde modelos con igual precisión discrepan, usando `eval_logits.npy` directamente.
- Línea base de clasificación de imágenes: sirve como referencia desde cero para comparar con modelos preentrenados o con variantes de aumento de datos en pipelines de experimentación.
- Análisis de calibración y confianza: con los logits de test se pueden calcular métricas como ECE o temperatura óptima y estudiar el comportamiento del clasificador en imágenes ambiguas.
- Prototipado docente y de validación de infraestructura: el entrenamiento de 4,2 minutos y el tamaño de 11 millones de parámetros lo hacen adecuado para pruebas de extremo a extremo de pipelines de `transformers`/`accelerate` con autocast en bf16.
- Inferencia en dispositivos con recursos limitados: al ser una CNN compacta de 11,2 M de parámetros, puede ejecutarse en CPU o en GPU de gama de entrada para clasificación de imágenes de baja resolución en demos o entornos embebidos.
- Extracción de características para tareas de transferencia a pequeña escala: las embeddings de la capa final (`eval_embeddings.npy`) permiten entrenar clasificadores lineales o estudiar la separabilidad del espacio de representaciones aprendido desde cero.
- Auditoría de reproducibilidad: dado el detalle de semillas, versiones y commit, el repositorio sirve para verificar que un mismo entorno produce resultados equivalentes en clasificación de imágenes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (split `test` de `uoft-cs/cifar10`, no verificados):

| Dataset | Métrica | Valor |
|---|---|---|
| cifar10 (test) | Accuracy | 0,9279 |
| cifar10 (test) | Macro F1 | 0,9277 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos ni métricas adicionales (por ejemplo, por clase o pérdida).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; 11,2 M de parámetros equivalen a unos 45 MB en fp32, 22 MB en fp16/bf16 y del orden de 11 MB en int8 (estimación por tamaño de parámetros, no publicada por el autor).
- GPU recomendadas: cualquier GPU con soporte CUDA, incluida una RTX 5070 Ti como la usada en el entrenamiento (4,2 minutos de entrenamiento); para inferencia basta una GPU de gama de entrada.
- Cabe holgadamente en GPU de consumo (por ejemplo, RTX 3060, RTX 4060 o superiores) y también en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`; exportación a ONNX o TorchScript no está documentada en el repositorio. No consta soporte GGUF ni despliegue en vLLM, llama.cpp, Ollama o TGI, al tratarse de un modelo de visión de clasificación.
- Latencia y throughput: no disponibles. El único dato de temporal es el tiempo total de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_3-cifar10` | 11,19 M | 128x128 px | Accuracy 0,9279, macro F1 0,9277 (autor, no verificado) | Apache-2.0 | Hugging Face |
| `microsoft/resnet-18` | 11,7 M (arquitectura estándar; no confirmado en la información disponible) | No disponible | No disponible (pesos preentrenados en ImageNet, no en CIFAR-10) | Apache-2.0 (según el repositorio de origen; no confirmado en la información disponible) | Hugging Face |
| Otras semillas de la misma serie (seeds 0–19) | 11,19 M | 128x128 px | No disponible en la información suministrada para las otras semillas | Apache-2.0 | Hugging Face (mismo autor) |

Los modelos comparables de la misma categoría (otras CNN ligeras entrenadas desde cero para CIFAR-10) no están disponibles como datos en la información proporcionada, por lo que no se ofrece comparativa numérica adicional.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para las 10 clases de CIFAR-10 con imágenes de 128 píxeles; no generalizará a otras categorías ni a imágenes fuera de la distribución del dataset.
- Al entrenarse desde cero con 30 épocas y sin selección de modelo, pueden existir sesgos hacia clases sobrerrepresentadas o más fáciles; el autor no documenta análisis por clase.
- Riesgo de alucinación en el sentido habitual no aplica (no genera texto), pero puede asignar con alta confianza etiquetas erróneas en imágenes fuera de distribución.
- No hay datos de idioma porque no procesa texto.
- La licencia Apache-2.0 permite uso comercial; conviene mantener las atribuciones del autor.
- Los resultados de precisión y F1 declarados no están verificados (`verified: false`).
- La reproducibilidad bit a bit solo está garantizada con la misma GPU (RTX 5070 Ti) y el mismo stack de software (torch 2.16.0, transformers 5.27.1, CUDA 13.2).
- Es un artefacto de investigación sobre multiplicidad predictiva; no se documenta ninguna validación para uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_3-cifar10
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Código de entrenamiento: directorio `training/` del repositorio (commit `a7a435d982a734732e9a7c268fb509f26012785d`)
