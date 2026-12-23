# finetunes/vit_b16-seed_0-pets

## Resumen

`vit_b16-seed_0-pets` es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-B/16) afinado sobre el conjunto de datos Oxford-IIIT Pet, que contiene 37 razas de perros y gatos. Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros, diferenciándose únicamente en la semilla de afinado. El objetivo declarado es el estudio de la multiplicidad predictiva: analizar cómo varían las predicciones de un mismo modelo ante cambios mínimos en el proceso de entrenamiento.

El modelo parte de `google/vit-base-patch16-224-in21k`, un ViT preentrenado en ImageNet-21k con parches de 16x16 y resolución de entrada de 224 píxeles. Se ha realizado un ajuste completo (full fine-tune) con una nueva cabeza de clasificación de 37 clases, alcanzando un 92,94 % de accuracy y un 92,79 % de macro F1 en el split de test. Su relevancia es principalmente metodológica: proporciona un artefacto reproducible (con seeds, commits, versiones de librerías y logits de test incluidos) para investigar la variabilidad entre ejecuciones de entrenamiento en visión por computador.

Con 85,8 millones de parámetros y un tamaño de repositorio de 0,3 GB, es un modelo ligero y fácil de desplegar, aunque su ámbito de aplicación está restringido a la clasificación de razas de mascotas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), parches de 16x16, entrada 224x224 |
| Parametros totales | 85.827.109 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tipo base: 12 capas de transformer, dimensión oculta de 768 y 12 cabezas de atención, con parches de 16x16 sobre imágenes de 224x224 píxeles. Se ha realizado un ajuste completo del backbone preentrenado `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`) sustituyendo la cabeza de clasificación por una nueva de 37 clases. El conjunto de datos es `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), entrenado en el split `train` y evaluado en `test`.

El entrenamiento duró 2,0 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. Se usaron 10 épocas, batch de 32, optimizador AdamW con learning rate 3e-05, weight decay 0,05 (sin aplicar a biases ni normas), warmup del 10 % seguido de decaimiento coseno, gradient clipping de 1,0 y autocast en bf16. La aumentación de datos consistió en RandomResizedCrop con escala [0,5, 1,0] y flip horizontal; en evaluación, resize a 256 y center crop. No hubo selección de modelo: se publica el modelo tras la última época. La semilla de afinado (inicialización de la cabeza, aumentación, dropout y orden de datos) es 0. El repositorio incluye `eval_logits.npy` con los logits de todos los ejemplos de test en orden del dataset, y el código completo de entrenamiento, configuración y `uv.lock` en el directorio `training/`.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de perros y gatos del dataset Oxford-IIIT Pet.
- Inferencia mediante la pipeline `image-classification` de la librería transformers.
- Entrada de imagen de 224x224 píxeles (con resize a 256 y center crop en evaluación).
- Reproducibilidad bit a bit documentada (seeds, commits, versiones de paquetes y hardware), con la salvedad del kernel GELU de Hub.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de pensamiento, visión generativa, audio ni otras modalidades.

## Casos de uso

- Clasificación automática de razas de mascotas en aplicaciones de consumo: el modelo puede etiquetar fotos de perros y gatos en 37 razas con un 92,94 % de accuracy, integrándose en una pipeline de transformers con una sola llamada.
- Estudio de multiplicidad predictiva: al existir cinco ejecuciones con seeds 0 a 4, los investigadores pueden comparar los logits de test para medir la variabilidad de las predicciones entre modelos idénticos salvo por la semilla.
- Evaluación de robustez y reproducibilidad en investigación: el repositorio incluye seeds, commits, versiones de librerías y `eval_logits.npy`, lo que permite reproducir el experimento y auditar diferencias numéricas.
- Prototipado rápido de pipelines de visión: con 85,8 millones de parámetros y 0,3 GB de repo, el modelo se carga y ejecuta en una GPU de consumo en segundos, adecuado para validar flujos de clasificación antes de escalar.
- Docencia y formación en visión por computador: el modelo sirve como ejemplo completo de fine-tuning de un ViT con receta reproducible (aumentación, optimizador, scheduler y evaluación documentados).
- Benchmark interno de clasificación de mascotas: puede usarse como línea base en proyectos que necesiten clasificar razas de perros y gatos y comparar contra otros backbones afinados en el mismo dataset.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Dataset | Split |
|---|---|---|---|
| Accuracy | 0,9294 | timm/oxford-iiit-pet | test |
| Macro F1 | 0,9279 | timm/oxford-iiit-pet | test |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 85,8 millones de parámetros; en fp32 ocupa aproximadamente 0,34 GB de pesos, y en bf16/fp16 alrededor de 0,17 GB. Con activaciones y overhead de inferencia, cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna sirve; el autor entrenó en una NVIDIA GeForce RTX 5070 Ti. Para inferencia son suficientes GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, e incluso CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo actual y también en CPU.
- Opciones de despliegue: pipeline `image-classification` de transformers; también es compatible con endpoints (tag `endpoints_compatible`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles. El entrenamiento completo (10 épocas, batch 32) tardó 2,0 minutos en una RTX 5070 Ti, lo que da una idea del coste computacional reducido.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base `google/vit-base-patch16-224-in21k` comparte arquitectura y número de parámetros (85,8 millones), pero está preentrenado en ImageNet-21k y no afinado en Oxford-IIIT Pet. Las otras cuatro ejecuciones de la serie (seeds 1 a 4) del mismo autor son directamente comparables en arquitectura, datos e hiperparámetros, diferenciándose solo en la semilla.

| Modelo | Parametros | Contexto | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_0-pets | 85,8 M | no aplica | 92,94 % accuracy / 92,79 % macro F1 | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | 85,8 M | no aplica | no disponible (preentrenado, sin afinado en pets) | Apache 2.0 | Hugging Face |
| Otras seeds de la serie (1-4) | 85,8 M | no aplica | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Ámbito restringido: el modelo solo clasifica las 37 clases de razas de perros y gatos del dataset Oxford-IIIT Pet; no es un clasificador general de imágenes.
- Sesgos del dataset: hereda los sesgos y la distribución de Oxford-IIIT Pet, con posibles desequilibrios entre razas y condiciones de imagen limitadas a las del conjunto de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede asignar una de las 37 clases con alta confianza a imágenes que no correspondan a ninguna de ellas (falsos positivos fuera de dominio).
- Limitaciones de contexto o idioma: no aplica; es un modelo de visión sin capacidades lingüísticas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia.
- Caveat de reproducibilidad: la reproducción bit a bit requiere el mismo kernel GELU de Hub (`kernels-community/activation`, revisión `6064191d675bef0616c20c22cc66a24bf7a800f1`); con `USE_HUB_KERNELS=0` los resultados difieren ligeramente. La igualdad bit a bit solo se espera en la misma GPU y stack de software.
- Selección de modelo: se publica el modelo tras la última época sin selección por validación, lo que puede no ser el punto óptimo de generalización.
- Uso previsto: el modelo está diseñado para estudiar multiplicidad predictiva; no se documenta su uso en producción más allá de la clasificación de mascotas.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_0-pets
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU de Hub: https://huggingface.co/kernels-community/activation
