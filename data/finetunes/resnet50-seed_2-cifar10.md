# finetunes/resnet50-seed_2-cifar10

## Resumen

`finetunes/resnet50-seed_2-cifar10` es un modelo de clasificación de imágenes basado en una red neuronal convolucional ResNet-50, obtenido mediante ajuste fino completo (*full fine-tune*) del checkpoint `microsoft/resnet-50` sobre el conjunto de datos CIFAR-10 (10 clases) y con una nueva cabeza de clasificación. Lo publica el usuario `finetunes` como parte de una serie de 5 ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros, diferenciándose únicamente en la semilla de ajuste fino, con el objetivo de estudiar la *multiplicidad predictiva* (predictive multiplicity).

El modelo tiene 23.581.642 parámetros y un tamaño de repositorio de 0,1 GB, lo que lo hace muy ligero para inferencia en GPU de consumo. Su relevancia es metodológica más que de estado del arte: al publicar los logits de evaluación (`eval_logits.npy`) y el código de entrenamiento completo, permite analizar la variabilidad de las predicciones entre semillas idénticas en arquitectura y datos, un aspecto poco explorado en modelos de visión por computador.

La arquitectura es una CNN ResNet-50 estándar con entrada de 224 px, entrenada 3 épocas sobre CIFAR-10 con precisión bf16 y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional) |
| Parametros totales | 23.581.642 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización estándar de transformers no documentada) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin componente textual) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ResNet-50 convolucional con backbone preentrenado `microsoft/resnet-50` (commit `34c2154c194f829b11125337b98c8f5f9965ff19`) y una nueva cabeza de clasificación de 10 clases. Se realizó un ajuste fino completo sobre el split `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) y se evaluó sobre el split `test`. La entrada es de 224 px; el preprocesamiento de entrenamiento usa `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal, y el de evaluación redimensiona a 256 y aplica center crop.

El entrenamiento se realizó durante 3 épocas con batch 64, optimizador AdamW con lr 0.0003 y weight decay 0.05 (no aplicado a sesgos ni normas), warmup del 10 % seguido de decaimiento coseno, gradient clipping de 1.0 y autocast en bf16. No hubo selección de modelo: se publica el modelo tras la última época. El tiempo de entrenamiento fue de 3,5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. La semilla de ajuste fino es 2, y se habilitaron algoritmos deterministas, esperándose igualdad bit a bit solo en el mismo modelo de GPU y pila de software.

## Capacidades

- Clasificación de imágenes en 10 clases (CIFAR-10: avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco, camión).
- Inferencia mediante `transformers` con el pipeline `image-classification`.
- Clasificación de una sola imagen por llamada (no se documenta procesamiento por lotes en la model card).
- No soporta tool calling ni function calling (es un modelo de visión).
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingües (no hay componente de texto).
- Sin modo de razonamiento (*thinking*) ni capacidades de audio.
- Reproducibilidad determinista documentada (semilla, commit, versiones de paquetes y hardware).

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo forma parte de una serie de 5 semillas con los logits de test publicados en `eval_logits.npy`; se usa para medir cuánto varían las predicciones entre ejecuciones idénticas en arquitectura y datos, útil en investigación sobre incertidumbre y robustez.
- Clasificación rápida de imágenes de baja resolución en prototipos: con 23,6 M de parámetros y 0,1 GB de pesos, se puede desplegar en una GPU de consumo para clasificar imágenes de 224 px en aplicaciones de demostración.
- Benchmark de pipelines de visión: sirve como referencia ligera para comparar frameworks de inferencia (transformers, ONNX Runtime, TensorRT) en tareas de clasificación de 10 clases.
- Docencia y experimentación reproducible: el repositorio incluye código de entrenamiento, configuración y `uv.lock`, lo que permite reproducir el ajuste fino en 3,5 minutos y estudiar el efecto de la semilla.
- Filtrado preliminar en pipelines de datos: puede usarse como clasificador rápido para etiquetar o descartar imágenes en conjuntos con clases similares a CIFAR-10 antes de un procesamiento más costoso.
- Validación de técnicas de aumentación de datos: al documentarse el preprocesamiento exacto (RandomResizedCrop, flip, resize/center crop), el modelo sirve para evaluar el impacto de distintas políticas de aumento en un backbone fijo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (split `test` de `uoft-cs/cifar10`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9675 |
| Macro F1 | 0.9675 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 23,6 M de parámetros en safetensors (0,1 GB de repositorio), la inferencia en fp32 requiere aproximadamente 0,1 GB de pesos más activaciones, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o superiores, y también en CPU para inferencia puntual.
- Opciones de despliegue: pipeline `image-classification` de `transformers`; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput estimados: no disponibles. El tiempo de entrenamiento documentado es de 3,5 minutos para 3 épocas en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet50-seed_2-cifar10` | 23,6 M | imagen 224 px | accuracy 0.9675 en CIFAR-10 test | apache-2.0 | Hugging Face |
| `microsoft/resnet-50` (base) | ~25,6 M (no confirmado en la información) | imagen 224 px | no disponible en la información | no disponible en la información | Hugging Face |
| Otras semillas de la serie (`finetunes/resnet50-seed_{0,1,3,4}-cifar10`) | 23,6 M | imagen 224 px | no disponible en la información | apache-2.0 (según la serie) | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre CIFAR-10, hereda los sesgos y la distribución de ese conjunto (imágenes de baja resolución, 10 clases fijas).
- Riesgo de alucinación: no aplica en el sentido textual, pero el modelo puede asignar una de las 10 clases con alta confianza a imágenes fuera de la distribución de CIFAR-10.
- Limitaciones de contexto o idioma: no hay componente textual; la entrada debe ser una imagen de 224 px y la salida se limita a las 10 clases de CIFAR-10.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribución.
- Caveats para producción: no hubo selección de modelo (se publica el modelo tras la última época), lo que puede no ser óptimo; la reproducibilidad bit a bit solo se garantiza en el mismo modelo de GPU y pila de software; los resultados de benchmarks no están verificados; el modelo está pensado para investigación sobre multiplicidad predictiva más que para despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_2-cifar10
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Código de entrenamiento: carpeta `training/` del repositorio del modelo (https://huggingface.co/finetunes/resnet50-seed_2-cifar10/tree/main/training)
