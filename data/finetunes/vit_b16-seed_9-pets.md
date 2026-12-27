# finetunes/vit_b16-seed_9-pets

## Resumen

`vit_b16-seed_9-pets` es un ajuste fino completo de `google/vit-base-patch16-224-in21k`, un Vision Transformer base con parches de 16x16 y resolución de 224 px, entrenado sobre el conjunto `timm/oxford-iiit-pet` (37 razas de perros y gatos). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparámetros y difieren únicamente en la semilla de ajuste fino.

El propósito declarado del modelo no es tanto maximizar precisión sino servir de material para estudiar multiplicidad predictiva: al disponer de 20 modelos idénticos salvo por la semilla, se puede medir cuánto varían las predicciones entre ejecuciones. El repositorio incluye, además de los pesos, los logits de evaluación (`eval_logits.npy`) y las embeddings de la penúltima capa (`eval_embeddings.npy`) para cada ejemplo del split de test.

Con 85,8 millones de parámetros y un tamaño de repositorio de 0,3 GB, es un modelo ligero de clasificación de imágenes, con licencia Apache 2.0 y métricas declaradas en test de 0,9310 de accuracy y 0,9299 de macro F1.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), transformer de parches 16x16 con resolución de entrada de 224x224 |
| Parámetros totales | 85.827.109 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de 224x224 px) |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | No disponible (modelo de clasificación de imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Se parte de `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`) y se realiza un ajuste fino completo con una nueva cabeza de clasificación de 37 clases. Los datos provienen de `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), entrenando sobre el split `train` y evaluando sobre `test`. El preprocesado usa 224 px: en entrenamiento, `RandomResizedCrop` con escala [0,5, 1,0] y volteo horizontal; en evaluación, redimensionado a 256 px y recorte central.

El entrenamiento se ejecuta durante 10 épocas con tamaño de lote 32, optimizador AdamW con tasa de aprendizaje 3e-05, weight decay 0,05 (no aplicado a sesgos ni normas), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast en bf16. No hay selección de modelo: se publica el resultado de la última época. El tiempo de entrenamiento declarado es de 2,0 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

Una innovación relevante para la reproducibilidad es el registro detallado de la pila de software (transformers 5.27.1, torch 2.16.0, datasets 5.2.0, accelerate 1.16.0, scikit-learn 1.10.0, numpy 2.5.5, huggingface-hub 2.8.0, Python 3.13.18) y del commit del repositorio (`a7a435d982a734732e9a7c268fb509f26012785d`). Se señala una dependencia del kernel GELU de Hub (`kernels-community/activation`), que en float32 difiere de PyTorch en el gradiente hasta en 1e-6. Los algoritmos deterministas están activados, con la salvedad de que la igualdad bit a bit solo se espera en la misma GPU y el mismo stack software.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de perros y gatos (conjunto Oxford-IIIT Pet).
- Inferencia mediante la tubería `image-classification` de transformers, con salida de etiquetas y puntuaciones.
- Ejecución rápida en GPU de consumo para clasificación por lotes.
- Aunque la arquitectura ViT-B/16 permite extraer embeddings de la penúltima capa, el repositorio incluye dichas embeddings para el split de test con fines analíticos, no como cabecera de extracción documentada.
- No dispone de capacidades de generación de texto, tool calling, agentes, razonamiento multi-turno ni procesamiento multilingüe.
- El modelo está pensado para experimentación sobre multiplicidad predictiva, no como clasificador de propósito general.

## Casos de uso

- Clasificación de razas de mascotas en aplicaciones de catálogo o reconocimiento en fotos: la cabeza de 37 clases se puede usar tal cual para etiquetar fotos subidas por usuarios con una sola pasada.
- Estudio de multiplicidad predictiva: el conjunto completo de 20 semillas permite medir el desacuerdo entre predicciones de modelos idénticos salvo por la semilla, algo útil para evaluar riesgos de varianza en producción.
- Investigación sobre reproducibilidad en ajuste fino: el repositorio register versiones exactas, `uv.lock` y hardware, y sirve como caso práctico para validar pipelines deterministas.
- Generación de conjuntos etiquetados semi-automáticos: dado su coste computacional bajo, se puede pasar sobre grandes volúmenes de imágenes para filtrar candidatas antes de una revisión humana.
- Prototipado y docencia sobre Vision Transformers: el modelo entrena en dos minutos con un script mínimo, lo que permite mostrar ajuste fino completo de ViT-B/16 sin infraestructura elevada.
- Análisis de embeddings: las embeddings de la última capa lineal están disponibles para el split de test, lo que permite estudios de fronteras de decisión, agrupamiento o calibración de clasificadores.
- Base para comparativas de robustez: al existir 20 instancias con la misma configuración, se puede usar como control en experimentos sobre selección de modelo o variabilidad de hiperparámetros.

## Benchmarks y rendimiento

Resultados declarados por el autor (dataset `timm/oxford-iiit-pet`, split `test`, métricas sin verificar):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Image Classification | timm/oxford-iiit-pet (test) | Accuracy | 0,9310 |
| Image Classification | timm/oxford-iiit-pet (test) | Macro F1 | 0,9299 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 85,8 M de parámetros en fp32 caben holgadamente en cualquier GPU de 4-6 GB; con fp16/bf16 o int8, el peso ronda los 170-340 MB y basta con GPUs de 2-4 GB.
- GPU recomendadas: tarjetas de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores; la propia model card reporta una RTX 5070 Ti para el entrenamiento.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna, incluso integradas con aceleración gráfica suficiente.
- Opciones de despliegue: `transformers` con la tubería `image-classification`, extracción de características con `ViTModel`, y exportación a ONNX/TorchScript o servidores como TorchServe. No se documenta soporte de llama.cpp ni Ollama (no aplicables a un ViT).
- Latencia y throughput: no se reportan cifras; el entrenamiento de 10 épocas en 2 minutos en una RTX 5070 Ti sugiere tiempos de inferencia de milisegundos por imagen en GPU, sin datos confirmados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_9-pets` | 85,8 M | 224x224 px | 0,9310 accuracy, 0,9299 macro F1 en Oxford-IIIT Pet test | Apache 2.0 | Hugging Face |
| `google/vit-base-patch16-224-in21k` | 86,6 M | 224x224 px | No disponible en la información | Apache 2.0 | Hugging Face |
| Otras semillas de la serie `finetunes` (0-19) | 85,8 M | 224x224 px | No disponible en la información (se espera variación por semilla) | Apache 2.0 | Hugging Face |

No se han podido contrastar cifras de otros modelos comparables porque no aparecen en la información proporcionada; los únicos datos disponibles son los de esta ficha y la referencia al modelo base.

## Limitaciones y advertencias

- Es un modelo experimental destinado al estudio de multiplicidad predictiva; no está validado para uso productivo fuera del dominio de razas de mascotas de Oxford-IIIT Pet.
- El dominio es muy estrecho: solo distingue entre 37 clases de esa taxonomía. Las imágenes de otras especies, razas no listadas o condiciones de toma atípicas pueden producir etiquetas erróneas con alta confianza (riesgo de alucinación de clase).
- No hay selección de modelo por validación: se publica la última época, lo que en principio evita sesgos de selección pero no garantiza el mejor checkpoint posible.
- Los sesgos del dataset Oxford-IIIT Pet, en composición de razas y calidad fotográfica, se heredan en el modelo; no se documenta análisis de sesgos.
- No se ha evaluado el soporte multilingüe ni el comportamiento en dominios no caninos/felinos.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución, pero conviene revisar el acuerdo de la propia base `google/vit-base-patch16-224-in21k` si se encadenan redistribuciones.
- Reproducibilidad solo garantizada bit a bit en el mismo hardware y stack; con `USE_HUB_KERNELS=0` los resultados varían ligeramente por el kernel GELU.
- La model card no describe la calibración de las probabilidades de salida; en producción convendría validar la fiabilidad de las confidencias antes de automatizar decisiones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_9-pets
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU de Hub citado en la model card: https://huggingface.co/kernels-community/activation
- Código de entrenamiento y `uv.lock`: carpeta `training/` dentro del repositorio del modelo, según indica la model card.
