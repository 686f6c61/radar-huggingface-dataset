# finetunes/vit_b16-seed_3-pets

## Resumen

`vit_b16-seed_3-pets` es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-B/16) afinado por el usuario `finetunes` sobre el conjunto de datos Oxford-IIIT Pet (`timm/oxford-iiit-pet`), que contiene 37 razas de perros y gatos. Parte del checkpoint preentrenado `google/vit-base-patch16-224-in21k` y aplica un ajuste fino completo con una nueva cabeza de clasificación de 37 clases.

El modelo forma parte de una serie de 5 ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros, diferenciándose únicamente en la semilla de ajuste fino. Su propósito declarado es el estudio de multiplicidad predictiva: analizar cómo varían las predicciones entre modelos entrenados con idéntica configuración pero distinta inicialización. Incluye el archivo `eval_logits.npy` con los logits de cada ejemplo del split de test en orden del dataset, lo que facilita ese análisis.

Con 85,8 millones de parámetros y un tamaño de repositorio de 0,3 GB, es un modelo ligero y de uso directo mediante la librería `transformers`, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16) |
| Parametros totales | 85.827.109 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen de 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin componente textual) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Vision Transformer en su variante base con parches de 16x16 (`vit-base-patch16-224-in21k`), preentrenada por Google en ImageNet-21k y afinada posteriormente por `finetunes` sobre el dataset `timm/oxford-iiit-pet` (37 clases). El ajuste fino es completo, reemplazando la cabeza de clasificación original por una nueva de 37 clases.

El entrenamiento se realizó durante 10 épocas con batch de 32, optimizador AdamW con tasa de aprendizaje 3e-05, weight decay de 0,05 (sin aplicar a sesgos ni capas de normalización), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast en bf16. La entrada es de 224 px; en entrenamiento se aplica RandomResizedCrop con escala [0.5, 1.0] y flip horizontal, y en evaluación resize a 256 con center crop. No hubo selección de modelo: se publica el resultado tras la última época. El tiempo de entrenamiento fue de 2,0 minutos en una NVIDIA GeForce RTX 5070 Ti. La semilla de ajuste fino empleada es 3, y se habilitaron algoritmos deterministas, esperándose igualdad bit a bit solo con la misma GPU y pila de software.

## Capacidades

- Clasificación de imágenes en 37 clases correspondientes a razas de perros y gatos del dataset Oxford-IIIT Pet.
- Inferencia directa mediante la pipeline `image-classification` de `transformers`.
- Salida de logits por ejemplo (archivo `eval_logits.npy` incluido) para análisis de multiplicidad predictiva.
- Reproducibilidad documentada: semilla fija, versiones de paquetes y commit del repositorio.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Clasificación de razas de mascotas en aplicaciones de identificación de animales: el modelo puede etiquetar una imagen de perro o gato en una de las 37 razas del dataset con una precisión del 93,32 % en test, adecuado para demos o prototipos de clasificación.
- Estudio de multiplicidad predictiva: al existir 5 ejecuciones con distinta semilla y los logits de test guardados, se puede medir la varianza de predicciones entre modelos idénticos en configuración, útil en investigación sobre incertidumbre y robustez.
- Validación de pipelines de entrenamiento reproducibles: sirve como referencia para comparar configuraciones de ajuste fino de ViT-B/16 en clasificación de imágenes.
- Filtrado o etiquetado automático en conjuntos de imágenes de mascotas: integrable en scripts de preprocesado que requieran categorizar imágenes por raza antes de un análisis posterior.
- Benchmark interno de modelos de visión: al ser ligero (0,3 GB) y de inferencia rápida, puede emplearse como línea base en comparativas de modelos de clasificación de imágenes.
- Docencia y experimentación con `transformers`: ejemplo mínimo de ajuste fino completo de un ViT con nueva cabeza y pipeline de inferencia en pocas líneas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de `timm/oxford-iiit-pet`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9332 |
| Macro F1 | 0,9321 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 85,8 millones de parámetros en safetensors y tamaño de repositorio de 0,3 GB, la inferencia en fp32 requiere aproximadamente 0,35 GB de pesos, más overhead de activaciones.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: sí, por su tamaño reducido (0,3 GB de pesos), es apto para GPUs de consumo como la RTX 5070 Ti empleada en entrenamiento.
- Opciones de despliegue: pipeline `image-classification` de `transformers`; el autor no documenta otras opciones (vLLM, llama.cpp, Ollama, TGI) para este modelo de visión.
- Latencia y throughput estimados: no disponible; el tiempo de entrenamiento fue de 2,0 minutos en RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_3-pets | 85.827.109 | Imagen 224x224 px | Accuracy 0,9332; macro F1 0,9321 en pets (test) | apache-2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | no disponible en la información | Imagen 224x224 px | no disponible | no disponible en la información | Hugging Face |
| Otras ejecuciones de la serie (semillas 0, 1, 2, 4) | no disponible en la información | Imagen 224x224 px | no disponible en la información | apache-2.0 (según la serie) | no disponible en la información |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el modelo está entrenado únicamente con las 37 clases de razas de Oxford-IIIT Pet, por lo que no reconocerá otras categorías de imagen.
- Riesgo de alucinación: no aplica en sentido generativo, pero el modelo siempre asignará una de las 37 clases aunque la imagen no corresponda a ninguna raza canina o felina.
- Limitaciones de contexto o idioma: no aplica; es un clasificador de imágenes sin componente textual. La entrada esperada es de 224 px (resize a 256 y center crop en evaluación).
- Restricciones de licencia: Apache 2.0, permite uso comercial con las condiciones de la licencia; no se indican restricciones adicionales en la información disponible.
- Caveats para producción: no hubo selección de modelo (se publica el resultado de la última época); la reproducibilidad bit a bit solo está garantizada en la misma GPU y pila de software; el modelo está pensado para estudio de multiplicidad predictiva, no como clasificador generalista de imágenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_3-pets
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Código de entrenamiento: directorio `training/` del repositorio del modelo
