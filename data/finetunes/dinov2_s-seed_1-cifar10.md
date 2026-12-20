# finetunes/dinov2_s-seed_1-cifar10

## Resumen

`dinov2_s-seed_1-cifar10` es un modelo de clasificación de imágenes obtenido mediante ajuste fino completo del backbone `facebook/dinov2-small` sobre el conjunto de datos CIFAR-10 (10 clases, imágenes de 32x32 píxeles reescaladas a 224 px). Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros, diferenciándose únicamente en la semilla de ajuste fino. El propósito declarado es el estudio de multiplicidad predictiva, es decir, analizar cómo varían las predicciones entre modelos entrenados con idénticas condiciones salvo la semilla.

El modelo cuenta con 22.064.266 parámetros totales, un tamaño de repositorio de 0,1 GB y se distribuye en formato safetensors bajo licencia Apache 2.0. Su relevancia es metodológica más que de producto: sirve como artefacto reproducible para investigar la estabilidad de las predicciones en clasificación de imágenes, no como un modelo de propósito general. La model card reporta una precisión y un macro F1 de 0,9865 en el split de test de CIFAR-10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2 small, backbone con cabeza de clasificación nueva) |
| Parametros totales | 22.064.266 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`) y realiza un ajuste fino completo del backbone junto con una cabeza de clasificación nueva para las 10 clases de CIFAR-10. La entrada se procesa a 224 px; durante el entrenamiento se aplica `RandomResizedCrop` con escala [0,5, 1,0] y volteo horizontal, y en evaluación se redimensiona a 256 px con recorte central.

El entrenamiento se ejecutó durante 3 épocas con tamaño de lote 64, optimizador AdamW con tasa de aprendizaje 2e-05, decaimiento de peso 0,05 (sin aplicar a sesgos ni capas de normalización), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast en bf16. No se realizó selección de modelo: se publica el modelo resultante tras la última época. El tiempo de entrenamiento fue de 3,2 minutos en una NVIDIA GeForce RTX 5070 Ti. La ejecución corresponde a la semilla de ajuste fino 1 y se enmarca en una serie de cinco ejecuciones (semillas 0 a 4) destinadas a estudiar multiplicidad predictiva. El repositorio incluye el código de entrenamiento, la configuración y el archivo `uv.lock` en la carpeta `training/`, con algoritmos deterministas activados; la igualdad bit a bit solo se garantiza con el mismo modelo de GPU y pila de software.

## Capacidades

- Clasificación de imágenes en 10 clases de CIFAR-10 (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco, camión).
- Extracción de representaciones visuales mediante el backbone DINOv2 small subyacente.
- Inferencia mediante la librería `transformers` con el pipeline `image-classification`.
- Evaluación reproducible: el repositorio incluye `eval_logits.npy` con los logits de todas las muestras de test en el orden del conjunto de datos.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni soporte multilingüe.
- No dispone de modo de razonamiento ni capacidades de audio o vídeo.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar las predicciones de este modelo (semilla 1) con las de las otras cuatro ejecuciones (semillas 0, 2, 3 y 4) sobre el mismo conjunto de test permite cuantificar la variabilidad de las predicciones entre modelos idénticos salvo por la semilla, un análisis habitual en investigaciones sobre incertidumbre y robustez.
- Análisis de calibración y confianza: al disponer de `eval_logits.npy` con los logits de test en orden de conjunto de datos, se pueden calcular métricas de calibración (ECE, Brier) y comparar la distribución de confianzas entre semillas.
- Punto de partida para transferencia a otros conjuntos de imágenes de baja resolución: al ser un ajuste fino de DINOv2 small, puede servir como inicialización para tareas de clasificación con dominios similares, aunque su rendimiento fuera de CIFAR-10 no está evaluado.
- Docencia y experimentación reproducible: el repositorio incluye código, configuración, `uv.lock` y versiones exactas de paquetes, lo que facilita reproducir el entrenamiento en entornos controlados y usarlo como ejemplo de buenas prácticas de reproducibilidad.
- Benchmark de referencia en pipelines de visión: puede integrarse en un pipeline de `transformers` para validar que el entorno de inferencia (versiones de torch, transformers, CUDA) reproduce los resultados declarados en la model card.
- Auditoría de sesgos y errores por clase: el macro F1 y la precisión por clase sobre CIFAR-10 permiten estudiar qué clases concentran los errores y cómo varían entre semillas, útil para investigaciones sobre estabilidad de clasificadores.

## Benchmarks y rendimiento

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Accuracy | uoft-cs/cifar10 | test | 0,9865 |
| Macro F1 | uoft-cs/cifar10 | test | 0,9865 |

Los valores proceden del `model-index` de la model card y están marcados como no verificados (`verified: false`). No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 22 millones de parámetros en fp32 el peso ocupa aproximadamente 88 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: pipeline de `transformers` (librería declarada), y en general cualquier runtime que cargue safetensors; no se documentan opciones específicas como vLLM, llama.cpp u Ollama (no aplicables a un modelo de clasificación de imágenes de este tamaño).
- Latencia y throughput estimados: no disponibles; el único dato temporal es el tiempo de entrenamiento (3,2 minutos para 3 épocas en una RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2_s-seed_1-cifar10 | 22.064.266 | Imagen 224 px | Accuracy 0,9865 (test) | Apache 2.0 | Hugging Face |
| facebook/dinov2-small | no disponible en la información | Imagen 224 px | No evaluado en CIFAR-10 en la información disponible | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie (semillas 0, 2, 3, 4) | 22.064.266 (misma arquitectura) | Imagen 224 px | No disponible en la información | Apache 2.0 | Hugging Face (serie del mismo autor) |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que la comparativa se limita al backbone base y a las ejecuciones hermanas de la serie.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en las 10 clases de CIFAR-10; no es un clasificador de propósito general y su rendimiento fuera de ese dominio no está evaluado.
- Las métricas declaradas (accuracy y macro F1 de 0,9865) están marcadas como no verificadas en el `model-index`; conviene reproducirlas antes de usarlas como referencia.
- No se realizó selección de modelo: se publica el estado tras la última época, lo que puede no ser óptimo en términos de generalización.
- La reproducibilidad bit a bit solo se garantiza con el mismo modelo de GPU y la misma pila de software documentada (RTX 5070 Ti, CUDA 13.2, torch 2.16.0, transformers 5.27.1, etc.).
- El modelo forma parte de un estudio de multiplicidad predictiva; su valor principal es metodológico y no debe interpretarse como un producto listo para producción.
- No hay información sobre sesgos, riesgo de alucinación (no aplica a clasificación) ni comportamiento multilingüe (no aplica).
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece ninguna garantía sobre el rendimiento en dominios distintos de CIFAR-10.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_1-cifar10
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Conjunto de datos: https://huggingface.co/datasets/uoft-cs/cifar10
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/dinov2_s-seed_1-cifar10/tree/main/training)
