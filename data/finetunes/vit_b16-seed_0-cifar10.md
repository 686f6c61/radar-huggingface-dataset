# finetunes/vit_b16-seed_0-cifar10

## Resumen

`vit_b16-seed_0-cifar10` es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-B/16) afinado sobre el conjunto de datos CIFAR-10 (10 clases). Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros, diferenciándose únicamente en la semilla de ajuste fino. El objetivo declarado es el estudio de la multiplicidad predictiva (predictive multiplicity), es decir, analizar cómo distintas semillas de entrenamiento producen modelos con comportamiento distinto pese a compartir configuración.

El modelo parte de `google/vit-base-patch16-224-in21k`, un ViT-base preentrenado en ImageNet-21k, y se ajusta completamente con una nueva cabeza de clasificación de 10 salidas. Con 85,8 millones de parámetros y un repositorio de 0,3 GB, es un modelo pequeño y ligero, adecuado para experimentación reproducible y para tareas de clasificación de imágenes de baja resolución.

Su relevancia radica en su carácter reproducible: incluye el código de entrenamiento completo, el fichero `eval_logits.npy` con los logits de todo el conjunto de test y las versiones exactas de las dependencias, lo que permite reproducir y auditar los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16, patch 16, 224 px) |
| Parametros totales | 85.806.346 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tipo ViT-B/16: divide la imagen de entrada en parches de 16×16 píxeles, los proyecta linealmente y procesa la secuencia resultante con un encoder Transformer. Se parte del checkpoint `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`) y se realiza un ajuste fino completo con una nueva cabeza de clasificación para las 10 clases de CIFAR-10.

El entrenamiento usa `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`), entrenando sobre el split `train` y evaluando sobre `test`. Las imágenes se redimensionan a 224 px; en entrenamiento se aplica `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal, y en evaluación resize a 256 con center crop. Se entrenan 3 épocas con batch 64, optimizador AdamW con lr 3e-05, weight decay 0.05 (no aplicado a sesgos ni normas), warmup del 10 % seguido de decaimiento coseno, gradient clipping 1.0 y autocast bf16. No se realiza selección de modelo: se publica el modelo tras la última época. El tiempo de entrenamiento fue de 6,0 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La semilla de ajuste fino (inicialización de la cabeza, aumento de datos, dropout y orden de los datos) es `0`. Se habilitaron algoritmos deterministas, esperándose igualdad bit a bit solo en el mismo modelo de GPU y stack de software. El repositorio incluye el código de entrenamiento, configuración y `uv.lock` en el directorio `training/`, así como `eval_logits.npy` con los logits de cada ejemplo de test en el orden del dataset.

## Capacidades

- Clasificación de imágenes en 10 clases (CIFAR-10: avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco, camión).
- Inferencia directa mediante el pipeline `image-classification` de `transformers`.
- Ajuste fino completo del backbone ViT, no solo de la cabeza.
- Reproducibilidad determinista documentada (semilla, versiones de paquetes, hardware).
- Exportación de logits de test para análisis de multiplicidad predictiva.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües, al ser un modelo puramente de visión.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo forma parte de una serie de 5 semillas (0–4) que permiten comparar cómo varían las predicciones y la confianza entre ejecuciones idénticas salvo por la semilla, usando `eval_logits.npy` para analizar desacuerdos entre modelos.
- Clasificación de imágenes de baja resolución en pipelines de investigación: con 85,8 M de parámetros y 0,3 GB de pesos, se integra fácilmente en entornos de experimentación con recursos limitados.
- Línea base (baseline) para comparación de arquitecturas: sirve como referencia reproducible frente a otros backbones o estrategias de ajuste fino sobre CIFAR-10.
- Validación de pipelines de entrenamiento reproducible: al incluir código, configuración y `uv.lock`, permite verificar que un pipeline de ajuste fino produce resultados consistentes en el mismo hardware.
- Docencia y prototipado de visión por computador: ejemplo sencillo y bien documentado de ajuste fino completo de un ViT con `transformers` y `accelerate`.
- Auditoría de calibración y confianza: los logits exportados permiten estudiar la calibración del modelo y el comportamiento de la cabeza de clasificación en el conjunto de test.
- Evaluación de robustez ante aumentos de datos: la configuración de `RandomResizedCrop` y flip horizontal documentada permite reproducir y variar el esquema de aumento para analizar su impacto.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | uoft-cs/cifar10, test | 0.9861 |
| Macro F1 | uoft-cs/cifar10, test | 0.9861 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 85,8 M de parámetros en fp32 los pesos ocupan aproximadamente 0,34 GB, y en bf16/fp16 aproximadamente 0,17 GB, a lo que se suma la memoria de activaciones para imágenes de 224 px.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti (6,0 minutos para 3 épocas).
- Cabe en GPU de consumo: sí, en tarjetas consumer como RTX 3060, RTX 4070, RTX 4090 o RTX 5070 Ti.
- Opciones de despliegue: pipeline `image-classification` de `transformers`; el formato safetensors es compatible con `transformers`, y el modelo es compatible con endpoints del Hub (`endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CIFAR-10 test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_0-cifar10 | 85,8 M | no aplica (visión) | Accuracy 0.9861, macro F1 0.9861 | apache-2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | no disponible en la información | no aplica (visión) | no disponible | no disponible en la información | Hugging Face |
| Otras semillas de la serie (seeds 1–4) | 85,8 M (misma arquitectura) | no aplica (visión) | no disponible en la información | apache-2.0 (según la serie) | no disponible en la información |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al entrenarse sobre CIFAR-10, hereda las limitaciones y posibles sesgos de ese dataset (imágenes de baja resolución, 32×32 ampliadas a 224 px).
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar alta confianza a clases incorrectas en imágenes fuera de distribución.
- Limitaciones de contexto o idioma: es un modelo exclusivamente de visión, sin capacidades de lenguaje; no procesa texto ni mantiene contexto conversacional.
- Restricciones de licencia: licencia apache-2.0, que permite uso comercial con atribución y sin garantías; conviene revisar los términos del dataset CIFAR-10 para usos derivados.
- Caveats para producción: el modelo se entrenó solo 3 épocas sin selección de modelo (se publica el estado tras la última época); la reproducibilidad bit a bit solo está garantizada en el mismo modelo de GPU y stack de software; los resultados de benchmarks están declarados por el autor y marcados como no verificados; el número de descargas y likes es 0, lo que indica un modelo de investigación sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_0-cifar10
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
