# finetunes/vit_b16-seed_18-pets

## Resumen

`finetunes/vit_b16-seed_18-pets` es un modelo de clasificacion de imagenes basado en la arquitectura Vision Transformer (ViT-B/16), obtenido mediante ajuste fino completo de `google/vit-base-patch16-224-in21k` sobre el conjunto `timm/oxford-iiit-pet`, que distingue 37 razas de perros y gatos. Lo publica la organizacion `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparametros, que solo difieren en la semilla de ajuste fino.

Con 85.827.109 parametros y entradas de 224 px, el modelo alcanza 0,9313 de accuracy y 0,9301 de macro F1 declarados en el split de test. Su interes no es tanto obtener el mejor clasificador de mascotas como servir de material reproducible para estudiar multiplicidad predictiva (predictive multiplicity): la variabilidad de predicciones entre modelos entrenados identicamente salvo por la semilla. El repositorio incluye los logits del conjunto de test y las embeddings de entrada de la capa lineal final para facilitar ese analisis.

La ficha recoge una ficha tecnica de un modelo pequeno de vision, con licencia Apache 2.0, pesos en safetensors y una ejecucion de entrenamiento que el autor cifra en 2,0 minutos sobre una NVIDIA GeForce RTX 5070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), patch size 16, entrada 224x224, con cabeza de clasificacion lineal nueva de 37 clases |
| Parametros totales | 85.827.109 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada 224 px) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; pesos en safetensors) |
| Idiomas soportados | no disponible (tarea de vision; sin etiquetas de idioma en el Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; repo de 0,3 GB) |

## Arquitectura y entrenamiento

El backbone es un ViT-B/16 estandar de `google/vit-base-patch16-224-in21k`, ajustado de forma completa con una nueva cabeza de clasificacion para 37 clases. El preprocesamiento es de 224 px: durante el entrenamiento se aplica RandomResizedCrop con escala [0,5, 1,0] y volteo horizontal; en evaluacion, redimensionado a 256 y center crop. El autor no documenta preentrenamiento adicional, RLHF/DPO ni innovaciones arquitectonicas propias; la innovacion del conjunto de modelos reside en la reproducibilidad experimental.

El ajuste fino usa 10 epocas, batch 32, AdamW con learning rate 3e-05, weight decay 0,05 (no aplicado a sesgos ni capas de normalizacion), 10 % de warmup seguido de decaimiento coseno y gradiente clipping de 1,0, todo con autocast en bf16. No hay seleccion de modelo: se publica el estado tras la ultima epoca. La ejecucion completa duro 2,0 minutos en una RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, entorno Python 3.13.18. La semilla de ajuste fino (inicializacion de la cabeza, aumento de datos, dropout y orden de los datos) es 18.

Un detalle tecnico relevante: `transformers` 5 sustituye la activacion GELU por el kernel del Hub `kernels-community/activation`, que se carga por defecto si `kernels` esta instalado. Su forward coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere en hasta ~1e-6; reproducir exactamente requiere el mismo kernel, y con `USE_HUB_KERNELS=0` el resultado cambia ligeramente. El repositorio incluye el codigo, la configuracion y el `uv.lock` en `training/`; la igualdad bit a bit solo cabe esperar en la misma GPU y stack de software.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de perros y gatos (conjunto Oxford-IIIT Pet).
- Inferencia directa mediante `pipeline("image-classification")` de transformers.
- Compatible con endpoints del Hub (`endpoints_compatible`).
- Aporte de artefactos de investigacion: `eval_logits.npy` (logits de cada ejemplo de test en orden del dataset) y `eval_embeddings.npy` (float16, entrada de la capa lineal final para los mismos ejemplos).
- Integracion en la serie de 20 semillas para analisis de multiplicidad predictiva, acuerdo entre modelos y calibracion.
- Participa de las capacidades del backbone ViT preentrenado en ImageNet-21k, pero no se documentan tareas distintas de la clasificacion de mascotas.
- No se documenta tool calling, agentes, razonamiento multietapa ni capacidades multilingues.

## Casos de uso

- Clasificacion automatica de fotos de mascotas en aplicaciones de gestion de galerias: el modelo etiqueta imagenes entre 37 razas, util para organizar lotes por raza o para moderacion de contenido en plataformas de adopcion.
- Investigacion sobre multiplicidad predictiva: entrenar o comparar las 20 variantes de la serie con los mismos datos y analizar cuantos ejemplos cambian de prediccion entre semillas, usando los logits y embeddings publicados.
- Estudio de calibracion y seleccion de modelos: los logits de test permiten calcular temperatura, confianza y curvas de fiabilidad sin necesidad de reejecutar el modelo.
- Linea base en bancos de comparacion de clasificadores de imagenes pequenos: sirve como referencia reproducible (semilla 18) para medir mejoras de tecnicas de data augmentation, regularizacion o cabezas de clasificacion.
- Prototipado rapido de clasificadores de dominio especifico: al ser un fine-tune completo que entrena en minutos, el flujo de `training/` y el `uv.lock` son reutilizables para experimentos con otros conjuntos de 37 clases o mas.
- Demostracion docente de reproducibilidad en aprendizaje profundo: documenta semilla, versiones exactas, kernel de GELU y guarda de logits para ilustrar condiciones de reproducibilidad bit a bit.
- Servicio de inferencia ligero en CPU o GPU pequena: con 85,8 M de parametros y repo de 0,3 GB, cabe en entornos de baja capacidad para clasificacion en lote.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (split `test` de `timm/oxford-iiit-pet`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9313 |
| Macro F1 | 0,9301 |

No se han publicado resultados de benchmarks adicionales (ELO, MMLU, HumanEval u otros) ni comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 85,8 M de parametros (~343 MB en fp32, ~172 MB en bf16/fp16) mas activaciones y logits para 37 clases, la inferencia cabe holgadamente en GPU de consumo.
- GPU de entrenamiento documentada: NVIDIA GeForce RTX 5070 Ti, CUDA 13.2, cuDNN 92801, entorno Python 3.13.18; el ajuste fino completo de 2,0 minutos se ejecuto en esa GPU.
- Cabe en GPU de consumo: si, la ejecucion de referencia es precisamente una GPU de consumo.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, endpoints del Hub (`endpoints_compatible`); no se documentan variantes GGUF, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible; el autor solo reporta el tiempo de entrenamiento (2,0 min) y no mide inferencia.
- La reproduccion bit a bit exige la misma GPU y el mismo stack de software; con `USE_HUB_KERNELS=0` aparece una diferencia ligera por el kernel de GELU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_18-pets` | 85.827.109 | 224 px | accuracy 0,9313; macro F1 0,9301 (declarado) | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| `google/vit-base-patch16-224-in21k` | no disponible en la informacion | 224 px | no disponible (es el backbone preentrenado, no ajustado en pets) | no disponible en la informacion | backbone de referencia en el Hub |
| Resto de la serie `finetunes/vit_b16-seed_*-pets` (semillas 0–19) | mismo backbone y configuracion | 224 px | solo se documenta la semilla 18 en la informacion | apache-2.0 | misma organizacion; resultados por semilla no disponibles aqui |

No hay datos de otros clasificadores comparables en la informacion proporcionada; no se ofrecen cifras no publicadas.

## Limitaciones y advertencias

- Sesgos: el conjunto Oxford-IIIT Pet es una coleccion de fotografias de mascotas de dos especies; el modelo no esta entrenado para detectar si una imagen contiene un animal, solo para asignar una de las 37 razas. Puede fallar con razas parecidas, poses atipicas o mala iluminacion.
- Alucinacion: como clasificador siempre emite una de las 37 etiquetas; cualquier imagen fuera de dominio recibira una raza con alguna confianza, sin rechazo explicito. Conviene calibrar o anadir umbral.
- Contexto e idioma: no aplica lenguaje natural; no hay soporte de texto, audio ni otras modalidades. No se documentan idiomas.
- Reproducibilidad: las cifras declaradas no estan verificadas (`verified: false` en el model-index) y la distincion bit a bit depende del kernel de GELU y del stack de software; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- Licencia: Apache 2.0; se permite uso comercial, pero conviene revisar las licencias del dataset (`timm/oxford-iiit-pet`) y del backbone `google/vit-base-patch16-224-in21k`, cuyas condiciones no se detallan en la informacion.
- Advertencias de produccion: solo se publica el modelo tras la ultima epoca, sin seleccion por validacion; el uso de la serie de 20 semillas esta pensado para investigacion, no para despliegues con requisitos de rendimiento maximo.
- Conviene comprobar el nombre de la organización y el resto de semillas antes de reutilizar los resultados: el modelo tiene 0 descargas y 0 likes, por lo que aun no existe validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_18-pets
- Backbone: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel de GELU usado: https://huggingface.co/kernels-community/activation
- Repositorio de entrenamiento: directorio `training/` dentro del repo del modelo
