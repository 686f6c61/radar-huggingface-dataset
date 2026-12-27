# finetunes/vit_b16-seed_6-cifar10

## Resumen

`vit_b16-seed_6-cifar10` es un ajuste fino completo de `google/vit-base-patch16-224-in21k`, un Vision Transformer (ViT-B/16) de 85,8 millones de parámetros, sobre el conjunto de datos CIFAR-10 (10 clases) para clasificación de imágenes. Lo publica el usuario `finetunes` y forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparámetros que difieren únicamente en la semilla de ajuste, diseñadas para estudiar la multiplicidad predictiva (predictive multiplicity).

El modelo usa parches de 16x16 píxeles sobre entradas de 224 px, fue preentrenado en ImageNet-21k y ajustado durante 3 épocas con AdamW, lr 3e-05 y precisión bf16. En el split `test` de CIFAR-10 declara una precisión del 98,59 % y un macro F1 del 98,59 %.

Su relevancia no es la de un clasificador de producción de propósito general, sino la de un artefacto de investigación reproducible: incluye los logits (`eval_logits.npy`) y las embeddings de la última capa lineal (`eval_embeddings.npy`) de todos los ejemplos de test, además del código, la configuración, el `uv.lock` y las versiones exactas del entorno para reproducir el entrenamiento bit a bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), parches de 16x16, entrada de 224 px |
| Parametros totales | 85.806.346 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen fija a 224 px) |
| Tipos de cuantizacion | no disponible (no se documenta cuantización en la información disponible) |
| Idiomas soportados | no disponible (no aplica; tarea de clasificación de imágenes) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ViT-B/16 estándar de la familia `transformers`, inicializado desde `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`) y sometido a un ajuste fino completo con una nueva cabeza de clasificación de 10 clases. El preprocesado trabaja a 224 px: en entrenamiento aplica `RandomResizedCrop` con escala [0,5, 1,0] y flip horizontal; en evaluación hace resize a 256 y center crop.

El entrenamiento se realizó sobre el split `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) y se evaluó en `test`: 3 épocas, batch 64, AdamW con lr 3e-05, weight decay 0,05 (sin aplicar a sesgos ni capas de normalización), 10 % de warmup seguido de decaimiento coseno, clipping de gradiente 1,0 y autocast bf16. No hubo selección de modelo: se publica el estado tras la última época. El ajuste tardó 6,0 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

Una peculiaridad técnica relevante para la reproducibilidad: `transformers` 5 sustituye la activación GELU del modelo por el kernel del Hub `kernels-community/activation` cuando el paquete `kernels` está instalado, usando la revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`. Su forward coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere hasta aproximadamente 1e-6. Con `USE_HUB_KERNELS=0` el resultado varía ligeramente; la revisión `6064191d675bef0616c20c22cc66a24bf7a800f1` produce resultados idénticos bit a bit a la usada en esta ejecución. La semilla de ajuste (inicialización de la cabeza, aumentos, dropout y orden de datos) es `6`; el commit del repositorio es `a7a435d982a734732e9a7c268fb509f26012785d`.

## Capacidades

- Clasificación de imágenes en 10 clases, correspondientes a CIFAR-10: avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco y camión.
- Extracción de características: las embeddings de entrada de la última capa lineal están publicadas para cada ejemplo de test.
- Inferencia con el pipeline `image-classification` de `transformers`.
- Integración compatible con transformers y con los endpoints del Hub (`endpoints_compatible` en los tags).
- Sin capacidades de generación de texto, tool calling, agentes, visión generalista ni modo de razonamiento: el modelo devuelve logits sobre 10 clases fijas.
- No se documentan capacidades multilingües ni de otro tipo; la tarea no las requiere.

## Casos de uso

- Estudio de multiplicidad predictiva: es el uso declarado por el autor. Disponiendo de las 20 semillas de la misma configuración y de los logits de test de cada una, se pueden medir discrepancias de predicción, márgenes, varianza de la confianza y tasas de desacuerdo entre modelos equivalentes en rendimiento.
- Auditoría de incertidumbre y calibración: con `eval_logits.npy` en orden de dataset se pueden calcular métricas de calibración (ECE, Brier, NLL) y comparar entre semillas sin necesidad de reejecutar la inferencia.
- Línea base en investigación de reproducibilidad: el repositorio documenta commit, versiones de `torch`, `transformers`, `datasets`, `scikit-learn`, `numpy`, `accelerate` y `huggingface-hub`, además del `uv.lock`, lo que permite validar pipelines de entrenamiento deterministas y detectar regresiones por cambios de kernel o de librerías.
- Análisis de representaciones: las embeddings float16 de la última capa lineal permiten estudiar la geometría del espacio de características, la separación entre clases y el efecto de la semilla sobre las representaciones aprendidas.
- Selección de subconjuntos de datos o de modelos por consenso: los logits de 20 semillas permiten construir estrategias de agregación (voto mayoritario, ensembles de logits) y medir cuánto mejora el consenso frente a un único run.
- Prototipado de pipelines de clasificación de imágenes reducidas: con la API de `transformers` se puede cargar el modelo en pocas líneas para pruebas de integración de inferencia y validación formativa de datos; no obstante, su dominio es CIFAR-10 y no un clasificador genérico de producción.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados, `verified: false`):

| Dataset / Split | Metrica | Valor |
|---|---|---|
| uoft-cs/cifar10, test | Accuracy | 0,9859 |
| uoft-cs/cifar10, test | Macro F1 | 0,9859 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a una tarea de clasificación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 85,8 M de parámetros; en fp32 ocupa aproximadamente 0,34 GB solo de pesos y en bf16/fp16 unos 0,17 GB. Con activaciones y overhead de inferencia por lotes pequeños, el consumo realista se sitúa en el rango de 0,5 a 1,5 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en RTX 4090, A100, H100 y, en general, en GPU de consumo. El entrenamiento documentado se hizo en una RTX 5070 Ti con CUDA 13.2.
- Cabe en GPU de consumo sin problemas, incluidas tarjetas de gama media y gama de entrada con 4 GB o más; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: pipeline de `transformers`, `vLLM` no aplica (no es un modelo autoregresivo), `llama.cpp`/`Ollama` no aplican por no publicarse pesos GGUF; sí es compatible con endpoints de Hugging Face y con despliegue estándar de `transformers` (TorchScript/ONNX si se exporta, aunque no se documenta).
- Latencia y throughput: no disponibles. El único dato temporal publicado es la duración del ajuste (6,0 minutos en 3 épocas sobre RTX 5070 Ti con batch 64).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vit_b16-seed_6-cifar10` (este) | 85,8 M | Imagen 224x224 | Accuracy 0,9859 / macro F1 0,9859 en CIFAR-10 test (no verificado) | apache-2.0 | Hugging Face |
| `google/vit-base-patch16-224-in21k` (base) | 85,8 M (aprox.) | Imagen 224x224 | No disponible en esta ficha | apache-2.0 | Hugging Face |
| Otras semillas de la serie `finetunes/vit_b16-seed_*` | 85,8 M | Imagen 224x224 | No disponible individualmente | apache-2.0 | Hugging Face |
| Otros fines del mismo tamaño (ResNet-50, ConvNeXt-Tiny) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación cuantitativa con alternativas no puede completarse con la información proporcionada; los únicos puntos de comparación fiables son el modelo base y las otras 19 semillas de la misma serie, cuyo rendimiento individual no se detalla en esta ficha.

## Limitaciones y advertencias

- Dominio restringido: está ajustado exclusivamente a las 10 clases de CIFAR-10 a baja resolución; no debe usarse como clasificador de imágenes genérico ni sobre fotografías de alta resolución o fuera de esas categorías.
- Sesgos no evaluados: la información disponible no incluye análisis de sesgos ni de robustez ante corrupciones o cambios de distribución.
- Riesgo de sobreajuste al conjunto de test: al publicar métricas y logits de test de 20 semillas y no realizar selección de modelo, los resultados reflejan una única configuración fija; la precisión de 0,9859 no está verificada externamente (`verified: false`).
- Métricas sin validar: el `model-index` marca todas las métricas como no verificadas; proceden del propio autor.
- Reproducibilidad frágil: la igualdad bit a bit solo se espera en el mismo modelo de GPU y pila de software; con `USE_HUB_KERNELS=0` o revisiones distintas del kernel GELU los resultados cambian ligeramente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de `google/vit-base-patch16-224-in21k` y se entrenó con CIFAR-10 (`uoft-cs/cifar10`); conviene revisar las condiciones del modelo base y del dataset antes de un uso comercial.
- Uso previsto principal: investigación de multiplicidad predictiva. No se documentan evaluaciones de producción, monitorización, ni pruebas de estrés.
- Idiomas: no disponible; no aplica a una tarea de visión, pero conviene tenerlo presente si se espera algún comportamiento lingüístico en etiquetas o metadatos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_6-cifar10
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU usado: https://huggingface.co/kernels-community/activation
- Carpeta de entrenamiento del repositorio: https://huggingface.co/finetunes/vit_b16-seed_6-cifar10/tree/main/training
