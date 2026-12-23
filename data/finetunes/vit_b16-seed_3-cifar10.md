# finetunes/vit_b16-seed_3-cifar10

## Resumen

vit_b16-seed_3-cifar10 es un modelo de clasificación de imágenes basado en la arquitectura Vision Transformer (ViT-B/16) y afinado sobre el conjunto de datos CIFAR-10 (10 clases). Lo publica el usuario finetunes dentro de una serie de cinco ejecuciones (semillas 0 a 4) idénticas en backbone, datos e hiperparámetros que solo difieren en la semilla de ajuste fino, pensadas para estudiar la multiplicidad predictiva (predictive multiplicity) en modelos de visión.

El modelo parte de google/vit-base-patch16-224-in21k y realiza un ajuste fino completo con una nueva cabeza de clasificación de 10 clases. Con 85,8 millones de parámetros, entrada de 224 px y un régimen de entrenamiento muy ligero (3 épocas, 6 minutos en una RTX 5070 Ti), alcanza un 98,58 % de accuracy y macro F1 en el split de test de CIFAR-10.

Su relevancia es metodológica y reproducible: la model card documenta versiones exactas de paquetes, commits del repositorio, hardware y semillas, y publica los logits de test (`eval_logits.npy`) para permitir análisis de desacuerdo entre ejecuciones. No es un modelo de propósito general, sino una referencia controlada para experimentos de reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), patch de 16x16, entrada 224x224 |
| Parametros totales | 85.806.346 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite las cuantizaciones estándar de transformers/PyTorch, no documentadas por el autor) |
| Idiomas soportados | No disponible (tarea de clasificación de imágenes, sin componente lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El backbone es `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`), un transformer de visión con parches de 16x16 y resolución de entrada de 224 px. El ajuste fino es completo, con una nueva cabeza de clasificación para las 10 clases de CIFAR-10 (`uoft-cs/cifar10`, commit `0b2714987fa478483af9968de7c934580d0bb9a2`), entrenando sobre `train` y evaluando sobre `test`.

El pipeline de datos usa RandomResizedCrop con escala [0.5, 1.0] y volteo horizontal en entrenamiento, y resize a 256 con center crop en evaluación. El entrenamiento dura 3 épocas con batch 64, AdamW con learning rate 3e-05, weight decay 0.05 (sin aplicar a biases ni normas), 10 % de warmup seguido de decaimiento coseno, gradient clipping 1.0 y autocast bf16. No hay selección de modelo: se publica el estado tras la última época. El tiempo total de entrenamiento fue de 6,0 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801).

La reproducibilidad es un eje explícito del proyecto. La semilla de ajuste fino es 3 (inicialización de cabeza, aumentos, dropout y orden de datos), se habilitaron algoritmos deterministas y se documentan versiones exactas de accelerate (1.16.0), datasets (5.2.0), huggingface-hub (2.8.0), numpy (2.5.5), scikit-learn (1.10.0), torch (2.16.0) y transformers (5.27.1). La model card advierte de que transformers 5 sustituye la activación GELU por el kernel del Hub `kernels-community/activation` (revisión `6064191d675bef0616c20c22cc66a24bf7a800f1`), cuyo forward coincide bit a bit con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta ~1e-6; para reproducción bit a bit hay que usar el mismo kernel (la revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` da resultados idénticos).

## Capacidades

- Clasificación de imágenes en 10 clases (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco, camión), con entrada RGB de 224x224 píxeles.
- Extracción de características visuales mediante el backbone ViT-B/16, reutilizable para otras tareas de visión si se sustituye la cabeza.
- Inferencia directa con la pipeline `image-classification` de transformers.
- Publicación de logits de test (`eval_logits.npy`) en orden del dataset, útil para análisis de calibración, desacuerdo y multiplicidad predictiva.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es un clasificador de imágenes puro.

## Casos de uso

- Estudio de multiplicidad predictiva: junto con las otras cuatro semillas (0–4) de la serie, permite medir cuánto varían las predicciones y los logits entre ejecuciones con idénticos datos e hiperparámetros, usando `eval_logits.npy` para calcular tasas de desacuerdo y márgenes de confianza.
- Línea base reproducible para investigación en visión: sirve como referencia controlada (versiones fijadas, semilla documentada, hardware declarado) al comparar técnicas de regularización, aumentos de datos o funciones de pérdida sobre CIFAR-10.
- Docencia y formación en ajuste fino de transformers: el coste de entrenamiento (6 minutos en una GPU de consumo) y la documentación completa de hiperparámetros lo hacen adecuado para prácticas de fine-tuning de ViT.
- Prototipado de clasificadores de imágenes de baja resolución en 10 categorías genéricas: con 98,58 % de accuracy en CIFAR-10, puede servir de punto de partida para demos internas de clasificación visual antes de adaptar el modelo a un dominio propio.
- Evaluación de pipelines de inferencia: al ser un modelo pequeño (0,3 GB de repo, 85,8 M de parámetros), es útil para validar despliegues con transformers, endpoints compatibles o exportaciones a otros runtimes antes de pasar a modelos mayores.
- Análisis de calibración y cuantización: comparar la accuracy y la distribución de logits del modelo en fp32/bf16 frente a versiones cuantizadas permite estudiar la degradación en un caso con métricas de referencia publicadas.
- Auditoría de reproducibilidad: el conjunto de commits, versiones de paquetes y revisiones de kernel documentado permite verificar bit a bit el pipeline en el mismo hardware y detectar derivas por cambios de dependencias.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split `test` de `uoft-cs/cifar10`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9858 |
| Macro F1 | 0.9858 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni métricas adicionales (por ejemplo, pérdida o matrices de confusión).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,35 GB en fp32 (85,8 M de parámetros) más el overhead de activaciones para batch pequeño; en bf16/fp16 baja a unos 0,17 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el entrenamiento documentado se hizo en una NVIDIA GeForce RTX 5070 Ti en 6,0 minutos.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline `image-classification` de transformers, endpoints compatibles (tag `endpoints_compatible`), exportación a ONNX u otros runtimes de PyTorch; no se documentan recetas específicas para vLLM, llama.cpp, Ollama o TGI (no aplicables o no disponibles para este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_3-cifar10 | 85,8 M | Imagen 224x224 | 98,58 % accuracy (test) | Apache 2.0 | Hugging Face (36 descargas) |
| google/vit-base-patch16-224-in21k | 86,6 M | Imagen 224x224 | No disponible (modelo base preentrenado en ImageNet-21k, no afinado en CIFAR-10) | Apache 2.0 | Hugging Face |
| Otras semillas de la serie (seed 0–4) | 85,8 M | Imagen 224x224 | No disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría (ViT afinados en CIFAR-10) en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en 10 clases genéricas de CIFAR-10 a baja resolución efectiva (imágenes de 32x32 reescaladas a 224 px); no es adecuado para clasificación de imágenes fuera de ese dominio sin reentrenamiento.
- Riesgo de alucinación en el sentido de asignar una de las 10 clases con alta confianza a imágenes que no pertenecen a ninguna de ellas; no hay clase "desconocido" ni mecanismo de rechazo.
- No se documentan sesgos específicos, pero hereda los del backbone preentrenado en ImageNet-21k y los del dataset CIFAR-10 (clases balanceadas pero de dominio muy acotado).
- Sin selección de modelo: se publica el estado tras la última época, por lo que no hay garantía de que sea el mejor checkpoint de la ejecución.
- Reproducción bit a bit solo garantizada en el mismo modelo de GPU y stack de software; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente por el kernel GELU.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el dataset tienen sus propias condiciones que conviene revisar.
- No apto para tareas de texto, razonamiento, código ni agentes; no tiene capacidades multilingües ni de tool calling.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_3-cifar10
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/vit_b16-seed_3-cifar10/tree/main/training)
