# finetunes/vit_b16-seed_3-cifar10

## Resumen

`vit_b16-seed_3-cifar10` es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-B/16) afinado sobre el conjunto de datos CIFAR-10 (10 clases). Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros, diferenciándose únicamente en la semilla de fine-tuning, con el objetivo declarado de estudiar la multiplicidad predictiva (predictive multiplicity).

El modelo parte de `google/vit-base-patch16-224-in21k`, un ViT-Base con parches de 16x16 y resolución de entrada de 224 píxeles, preentrenado en ImageNet-21k, y se somete a un fine-tune completo con una nueva cabeza de clasificación de 10 clases. Cuenta con 85.806.346 parámetros y un tamaño de repositorio de 0,3 GB.

Su relevancia es metodológica más que de producto: al publicar cinco modelos idénticos salvo por la semilla, junto con los logits de evaluación (`eval_logits.npy`) y el código de entrenamiento, permite analizar la variabilidad entre ejecuciones y la incertidumbre del modelo en tareas de clasificación de imágenes. No es un modelo de propósito general ni un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), backbone `google/vit-base-patch16-224-in21k` con cabeza de clasificación de 10 clases |
| Parametros totales | 85.806.346 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen de 224x224 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin capacidades de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer ViT-Base con tamaño de parche 16x16 y resolución de entrada de 224 píxeles, inicializado desde `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`). Se realiza un fine-tune completo y se sustituye la cabeza de clasificación por una nueva de 10 clases para CIFAR-10.

El entrenamiento usa el split `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) y evalúa sobre `test`. El preprocesado emplea imágenes de 224 píxeles con `RandomResizedCrop` de escala [0.5, 1.0] y flip horizontal en entrenamiento, y redimensionado a 256 con recorte central en evaluación. Se entrenan 3 épocas con batch de 64, AdamW con learning rate 3e-05, weight decay 0.05 (sin aplicar a biases ni normas), 10 % de warmup seguido de decaimiento coseno, clipping de gradiente de 1.0 y autocast en bf16. No hay selección de modelo: se publica el modelo de la última época. El tiempo de entrenamiento declarado es de 6,0 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801). La semilla de fine-tuning es 3, que controla la inicialización de la cabeza, la aumentación, el dropout y el orden de los datos.

## Capacidades

- Clasificación de imágenes en 10 clases de CIFAR-10 (avión, automóvil, ave, gato, ciervo, perro, rana, caballo, barco y camión).
- Inferencia directa mediante la pipeline `image-classification` de `transformers`.
- Salida de logits por clase, útil para análisis de incertidumbre y calibración.
- Reproducibilidad documentada: semilla, commit del repositorio, versiones de paquetes y hardware.
- Publicación de `eval_logits.npy` con los logits de cada ejemplo de test en orden del dataset.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni de capacidades de audio o vídeo.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los cinco modelos de la serie (semillas 0 a 4) sobre el mismo conjunto de test para medir cuánto varían las predicciones y los logits entre ejecuciones con idénticos datos e hiperparámetros.
- Análisis de calibración e incertidumbre: usar `eval_logits.npy` para calcular métricas de confianza (ECE, entropía predictiva) y estudiar el comportamiento del modelo en ejemplos ambiguos.
- Referencia reproducible en investigación: servir como baseline controlado en experimentos sobre variabilidad de fine-tuning en visión, gracias a la documentación completa de semilla, commits y versiones.
- Docencia y formación: ejemplo didáctico de fine-tuning de un ViT con `transformers` y `accelerate`, con código de entrenamiento incluido en el repositorio.
- Prototipado de clasificación de imágenes de baja resolución: para tareas con categorías análogas a CIFAR-10, el modelo ofrece una precisión alta en su dominio (0,9858 en test) y una huella de 0,3 GB fácil de desplegar.
- Validación de pipelines de evaluación: comprobar que un entorno de inferencia reproduce las métricas declaradas (accuracy y macro F1 de 0,9858) antes de integrar el modelo en un flujo mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | uoft-cs/cifar10, test | 0.9858 |
| Macro F1 | uoft-cs/cifar10, test | 0.9858 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,35 GB en fp32 (85,8 M de parámetros) más el overhead de activaciones; en bf16 o fp16, aproximadamente 0,2 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor entrenó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs de gama de entrada; también es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, exportación a ONNX, TorchScript o TensorRT; el repositorio es compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Latencia y throughput estimados: no disponible; el autor solo documenta un tiempo de entrenamiento de 6,0 minutos para 3 épocas con batch 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_3-cifar10` | 85,8 M | Imagen 224x224 | Accuracy 0.9858 (test, declarado) | apache-2.0 | Hugging Face |
| `google/vit-base-patch16-224-in21k` | 86,6 M | Imagen 224x224 | No afinado en CIFAR-10; no disponible | apache-2.0 | Hugging Face |
| Otros ViT-B/16 afinados en CIFAR-10 | ~85,8 M | Imagen 224x224 | No disponible | variable | Hugging Face |

No se dispone de datos comparativos verificados de otros modelos en la información proporcionada; la comparación con el backbone base es estructural (mismo tamaño y arquitectura), no de rendimiento.

## Limitaciones y advertencias

- Dominio muy restringido: solo clasifica las 10 clases de CIFAR-10; no es un clasificador general ni un modelo de lenguaje.
- Riesgo de alucinación en el sentido de predicciones confiadas pero erróneas: como todo clasificador, puede asignar alta probabilidad a clases incorrectas en imágenes fuera de distribución.
- Sesgos heredados del preentrenamiento en ImageNet-21k y de CIFAR-10; no se documenta análisis de sesgos.
- Limitaciones de contexto: la entrada es una imagen de 224x224 píxeles; no hay soporte de texto ni de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar las condiciones del dataset CIFAR-10 para usos derivados.
- Caveat de producción: el modelo se publica sin selección de modelo (última época) y con métricas no verificadas; antes de usarlo en producción conviene reproducir la evaluación en el entorno propio.
- La reproducibilidad bit a bit solo está garantizada en la misma GPU y stack de software (se indican versiones exactas de paquetes y commit).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_3-cifar10
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Código de entrenamiento: carpeta `training/` dentro del repositorio de Hugging Face
