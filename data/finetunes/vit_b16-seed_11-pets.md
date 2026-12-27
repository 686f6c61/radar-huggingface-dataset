# finetunes/vit_b16-seed_11-pets

## Resumen

`vit_b16-seed_11-pets` es un modelo de clasificación de imágenes de 37 clases de mascotas, obtenido mediante ajuste fino completo del backbone `google/vit-base-patch16-224-in21k` sobre el conjunto de datos `timm/oxford-iiit-pet`. Lo publica el usuario `finetunes`, que mantiene 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparámetros, y que difieren únicamente en la semilla de ajuste fino.

El modelo forma parte de una serie pensada para estudiar la multiplicidad predictiva: qué tan distintas pueden ser las predicciones de redes que comparten arquitectura y datos de entrenamiento pero que fueron inicializadas con semillas distintas. En la partición de test, la ejecución con semilla 11 alcanza una precisión de 0,9300 y un F1 macro de 0,9289.

A nivel de arquitectura, es un Vision Transformer (ViT) estándar de tamaño base: 85,8 millones de parámetros, parches de 16x16 píxeles, resolución de entrada de 224x224 y una nueva cabeza lineal de clasificación de 37 clases. El repositorio incluye los tensores de logits y de embeddings de la capa previa a la clasificación de todo el test, lo que permite reproducir el análisis de la serie completa. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), parches de 16x16 |
| Parametros totales | 85.827.109 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no aplicable (clasificacion de imagenes; entrada 224x224 px) |
| Tipos de cuantizacion | no disponible en la informacion; pesos en safetensors (compatibles con cuantizacion generica a int8/int4) |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El backbone es `google/vit-base-patch16-224-in21k` (ViT-B/16, 12 capas, 85,8 millones de parámetros en el checkpoint final) y se le añadió una nueva cabeza lineal para las 37 clases de `timm/oxford-iiit-pet`. Se hizo ajuste fino completo (no se congela ninguna capa) durante 10 épocas, con tamaño de lote 32, optimizador AdamW con tasa de aprendizaje 3e-05, decaimiento de pesos de 0,05 (sin aplicarlo a sesgos ni normalizaciones), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast en bf16. No se realizó selección de modelo: se publica el checkpoint de la última época.

En el preprocesamiento se usó `RandomResizedCrop` con escala [0,5, 1,0] y volteo horizontal para entrenamiento, y redimensionado a 256 con recorte central para evaluación, todo a 224 px. El entrenamiento completo llevó 2,0 minutos sobre una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla de ajuste fino (inicialización de la cabeza, aumentos de datos, dropout y orden de datos) es 11.

Un detalle relevante de reproducibilidad: `transformers` 5 sustituye la activación GELU del modelo por el kernel de Hub `kernels-community/activation`, cargado por defecto si está instalado el paquete `kernels`. La pasada hacia adelante coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere hasta aproximadamente 1e-6; con `USE_HUB_KERNELS=0` los resultados varían ligeramente. La revisión del kernel usada es `ac1456bb...`, que da resultados idénticos a la `6064191d...` usada en las primeras semillas.

## Capacidades

- Clasificación de imágenes en 37 clases de mascotas (dataset Oxford-IIIT Pet) a resolución 224x224.
- Generación de logits y de embeddings de la capa previa a la cabeza lineal (el repo incluye `eval_logits.npy` y `eval_embeddings.npy` en float16 para todo el test).
- Integración directa con `transformers` (`pipeline("image-classification")`) y compatible con Endpoints (`endpoints_compatible`).
- Uso como miembro de una serie de 20 ejecuciones para análisis de multiplicidad predictiva.
- No dispone de capacidades de texto, tool calling, agentes, razonamiento multi-paso, visión multimodal generativa ni audio.
- No se declaran capacidades multilingües ni tarea de texto asociada.

## Casos de uso

- Clasificación de razas de mascotas en aplicaciones de consumo: servir el modelo con `transformers` en una API de inferencia para identificar raza de perro o gato a partir de una foto, dado el buen equilibrio de precisión y F1 macro (0,93 / 0,9289) en 37 clases.
- Moderación y clasificación en plataformas de adopción o refugios: etiquetar automáticamente fotos de animales para organizar catálogos y búsquedas por raza, reduciendo trabajo manual.
- Estudio de multiplicidad predictiva: usar este y los otros 19 checkpoints de la serie (misma arquitectura, datos e hiperparámetros, semilla distinta) para medir cuántas predicciones cambian entre modelos y qué ejemplos son inestables.
- Base para destilación o transferencia: emplear los embeddings de la capa previa a la clasificación (disponibles en float16 para todo el test) como características congeladas para entrenar clasificadores ligeros adicionales.
- Evaluación de incertidumbre: aprovechar la serie de 20 semillas para estimar entropía predictiva y detectar entradas ambiguas mediante consenso entre modelos de la misma arquitectura.
- Reproducción de resultados de investigación: seguir la receta determinista documentada (versiones exactas de librerías, commit del repo, hardware y kernel GELU) para reproducir bit a bit el entrenamiento y la evaluación en el mismo stack.
- Línea base optimizada para benchmarking de clasificadores: un ViT-B/16 con 10 épocas y 2 minutos de entrenamiento es una referencia útil para comparar métodos de ajuste fino más complejos sobre el mismo dataset.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index del archivo README; no verificados por el Hub):

| Tarea | Dataset | Particion | Metrica | Valor |
|---|---|---|---|---|
| Image Classification | timm/oxford-iiit-pet (pets) | test | Accuracy | 0,9300 |
| Image Classification | timm/oxford-iiit-pet (pets) | test | Macro F1 | 0,9289 |

No se han publicado resultados de benchmarks adicionales en la información disponible. Los resultados declarados no aparecen verificados por el Hub.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 0,35 GB en float32 (85,8 M de parámetros), unos 0,18 GB en float16/bf16 y por debajo de 0,1 GB en int8. Cabe con holgura en cualquier GPU de consumo actual, incluso con varios procesos en batching.
- GPU recomendadas: no se declaran mínimos; el entrenamiento original se hizo en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2) en 2,0 min. Cualquier GPU con soporte de bf16 o fp16 (desde una GTX 16xx en adelante) es suficiente para inferencia.
- Cabe en GPU de consumo, y también en CPU razonablemente para evaluaciones por lotes.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`; exportación a ONNX/TensorRT no documentada en la información disponible; el formato de pesos safetensors es compatible con frameworks estándar de inferencia.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_11-pets` | 85,8 M | 224x224 px, ViT-B/16 | Accuracy 0,9300; F1 macro 0,9289 (declarado) | apache-2.0 | Hugging Face Hub |
| `google/vit-base-patch16-224-in21k` | 85,8 M | 224x224 px, ViT-B/16 | Es el backbone preentrenado en ImageNet-21k; no se reporta su accuracy en Oxford-IIIT Pet en esta informacion | apache-2.0 | Hugging Face Hub |
| Otras ejecuciones de la serie `finetunes/vit_b16-seed_*` (semillas 0-19) | 85,8 M | 224x224 px, ViT-B/16 | no disponible en esta informacion | apache-2.0 | Hugging Face Hub |

No se dispone en la información proporcionada de otros comparables (ConvNeXt, ResNet-50, ViT-L/14) con resultados sobre `timm/oxford-iiit-pet`. La comparación con el backbone preentrenado sirve para situar la mejora del ajuste fino: se parte de un ViT-B/16 con pesos de ImageNet-21k y se obtiene 0,9300 de accuracy tras 10 épocas, sin selección de modelo.

## Limitaciones y advertencias

- Ámbito estrecho: solo clasifica 37 razas de mascotas del dataset Oxford-IIIT Pet; fuera de ese dominio las predicciones carecen de fiabilidad.
- Riesgo de alucinación de clase: al ser un clasificador de 37 clases, siempre devolverá una de ellas incluso ante entradas sin relación (personas, objetos, ruido); conviene aplicar umbrales de confianza o detección de out-of-distribution.
- No es un modelo de texto ni multimodal generativo: no soporta prompts, tool calling ni razonamiento multi-paso.
- Reproducibilidad sensible al entorno: la igualdad bit a bit solo se garantiza con el mismo modelo de GPU y el mismo stack de software (versiones de torch, transformers, CUDA, cuDNN y el kernel GELU de Hub); sin el kernel de Hub, los resultados varían ligeramente.
- Semilla única en este checkpoint: es uno de 20 modelos cuyo interés principal es el estudio de la variabilidad entre semillas; no debe interpretarse como un resultado agregado de la serie.
- Sin selección de modelo: se publica el checkpoint de la última época; no hay garantía de que sea el mejor estado en validación.
- Licencia Apache 2.0: permite uso comercial con atribución, sin restricciones adicionales declaradas.
- Resultados no verificados: las métricas 0,9300 y 0,9289 figuran en el model-index pero no están verificadas por el Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_11-pets
- Backbone base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel de activacion de Hub: https://huggingface.co/kernels-community/activation
- Codigo, config y `uv.lock` de entrenamiento: carpeta `training/` del repositorio del modelo
- Repositorio/commit: `a7a435d982a734732e9a7c268fb509f26012785d`
- No se proporcionan papers, blogs ni demos adicionales en la informacion disponible.
