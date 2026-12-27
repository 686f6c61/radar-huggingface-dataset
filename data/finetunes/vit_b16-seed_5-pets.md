# finetunes/vit_b16-seed_5-pets

## Resumen

`vit_b16-seed_5-pets` es un modelo de clasificacion de imagenes basado en Vision Transformer ViT-B/16, obtenido mediante un ajuste fino completo de `google/vit-base-patch16-224-in21k` sobre el dataset `timm/oxford-iiit-pet`, que contiene 37 razas de mascotas (perros y gatos). Lo publica el autor `finetunes` bajo licencia Apache 2.0 y con el pipeline `image-classification` de transformers.

El modelo tiene 85.827.109 parametros (sin parametros activos, al no ser MoE) y procesa imagenes de 224x224 pixeles divididas en parches de 16x16. Su relevancia no reside en superar el estado del arte en clasificacion de mascotas, sino en su proposito metodologico: es una de las 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparametros que solo difieren en la semilla de ajuste fino, disenadas para estudiar multiplicidad predictiva.

El repositorio incluye, ademas de los pesos, los logits de todas las muestras del split de test (`eval_logits.npy`) y las embeddings de entrada a la capa lineal final (`eval_embeddings.npy`, en float16), lo que facilita analisis de desacuerdo entre semillas y reproducibilidad experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), transformer encoder con parches de 16x16 |
| Parametros totales | 85.827.109 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada de imagen de 224x224 px |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/vit-base-patch16-224-in21k` (revision `b4569560a39a0f1af58e3ddaf17facf20ab919b0`) y aplica un ajuste fino completo con una nueva cabeza de clasificacion para 37 clases. Las imagenes se redimensionan a 224 px; durante el entrenamiento se aplica RandomResizedCrop con escala [0.5, 1.0] y flip horizontal, y en evaluacion se redimensiona a 256 y se recorta por el centro.

El entrenamiento usa el split `train` de `timm/oxford-iiit-pet` (revision `089695c834a7deb60505b7cc506672db1c31a6aa`) y evalua en `test`. Hiperparametros: 10 epocas, batch 32, AdamW con learning rate 3e-05, weight decay 0.05 (sin aplicar a biases y normas), 10% de warmup seguido de decaimiento coseno, gradient clipping 1.0 y autocast en bf16. No se aplica seleccion de modelo: se publica el checkpoint tras la ultima epoca. La semilla de ajuste fino (inicializacion de la cabeza, aumentacion, dropout y orden de datos) es 5. El entrenamiento completo tardo 2,0 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La ejecucion fue determinista, con Python 3.13.18, torch 2.16.0, transformers 5.27.1, accelerate 1.16.0, datasets 5.2.0, huggingface-hub 2.8.0, numpy 2.5.5 y scikit-learn 1.10.0. Nota tecnica importante: transformers 5 sustituye la activacion GELU por el kernel del Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), que coincide bit a bit con `torch.nn.functional.gelu` en forward pero difiere en gradiente hasta aproximadamente 1e-6 en float32; la reproduccion bit a bit requiere el mismo kernel (`USE_HUB_KERNELS=0` produce diferencias ligeras). El codigo completo, config y `uv.lock` estan en el directorio `training/` del repositorio.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de mascotas (perros y gatos) del dataset Oxford-IIIT Pet.
- Extraccion de features de imagen: las embeddings de la capa previa a la cabeza lineal estan disponibles para el split de test, y el backbone ViT-B/16 preentrenado en ImageNet-21k puede servir como extractor general.
- Inferencia directa mediante el pipeline `image-classification` de transformers.
- Estudio de multiplicidad predictiva: al ser una de 20 semillas comparables, permite medir desacuerdo entre modelos con el mismo procedimiento.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues por tratarse de un clasificador de vision.
- No dispone de modo de razonamiento ni de procesamiento de audio o video.

## Casos de uso

- Estudio academico de multiplicidad predictiva: el modelo se usa junto a las otras 19 semillas para comparar predicciones sobre el mismo split de test y cuantificar la fraccion de ejemplos con desacuerdo entre modelos, gracias a que los logits de test estan incluidos en el repositorio.
- Linea base reproducible de clasificacion de mascotas: sirve como referencia para comparar nuevas tecnicas de ajuste fino o regularizacion sobre Oxford-IIIT Pet con un protocolo completamente especificado (semilla, hiperparametros y versiones de librerias).
- Prototipado de aplicaciones de identificacion de razas en un entorno domestico: la precision de 0,9313 en test indica que el modelo distingue razas de perro y gato con fiabilidad suficiente para demos y pruebas de concepto.
- Analisis de calibracion y confianza: los logits almacenados por ejemplo permiten calcular entropia, temperatura o margenes sin necesidad de reejecutar inferencia, util para integrar umbrales de rechazo en un pipeline.
- Transferencia a tareas relacionadas por congelacion del backbone: las embeddings de ViT-B/16 preentrenado en ImageNet-21k pueden alimentar clasificadores lineales para nuevos datasets de animales o de mascotas con pocas imagenes etiquetadas.
- Docencia y validacion de pipelines deterministas: al documentar semillas, commits y versiones exactas, el modelo sirve como ejemplo practico de reproducibilidad en experimentos de vision con PyTorch y CUDA.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` sobre el split `test` de `timm/oxford-iiit-pet` (no verificados externamente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Image Classification | timm/oxford-iiit-pet (test) | Accuracy | 0,9313 |
| Image Classification | timm/oxford-iiit-pet (test) | Macro F1 | 0,9301 |

No se han publicado en la informacion disponible resultados adicionales de benchmarks ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa unos 0,3 GB en safetensors; en fp32 los 85,8 millones de parametros ocupan aproximadamente 0,34 GB, mas activaciones de tamano moderado para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en lotes pequenos; el modelo se entreno en una NVIDIA GeForce RTX 5070 Ti.
- Cabe holgadamente en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 o incluso en iGPU con suficiente memoria compartida para inferencia unitaria.
- Opciones de despliegue: pipeline `image-classification` de transformers, `timm` para el backbone, y servidores compatibles con endpoints (el tag `endpoints_compatible` esta presente en el Hub). Exportacion a ONNX u otras opciones no estan documentadas en la informacion disponible.
- Latencia y throughput: no disponibles. Como referencia indirecta, el ajuste fino completo de 10 epocas tardo 2,0 minutos en una RTX 5070 Ti, lo que indica un coste de computo muy bajo para inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea y dataset | Accuracy test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_5-pets (este) | 85,8 M | Clasificacion 37 razas de mascotas, Oxford-IIIT Pet | 0,9313 | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | 85,8 M | Backbone preentrenado en ImageNet-21k, sin cabeza de mascotas | no disponible (requiere ajuste) | Apache 2.0 | Hugging Face |
| Otras semillas de la serie finetunes (seed 0-19) | 85,8 M | Mismo protocolo y dataset, distinta semilla | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de resultados de otros modelos comparables sobre este dataset, por lo que no se incluyen cifras adicionales.

## Limitaciones y advertencias

- El modelo solo reconoce 37 clases de razas de perro y gato presentes en Oxford-IIIT Pet; no es un clasificador general de objetos ni detecta especies distintas.
- Riesgo de alucinacion en sentido clasico bajo, pero puede asignar una raza con alta confianza a imagenes fuera de dominio (personas, otros animales, imagenes muy degradadas); conviene aplicar umbrales de confianza.
- Sesgos conocidos: el dataset Oxford-IIIT Pet tiene una distribucion concreta de razas, condiciones de iluminacion y encuadre; el rendimiento puede degradarse en imagenes con iluminacion adversa, oclusiones o razas poco representadas.
- No se han reportado evaluaciones por clase, matrices de confusion ni analisis de sesgos en la informacion disponible.
- Reproduccion bit a bit: aunque se activaron algoritmos deterministas, la igualdad bit a bit solo se espera en la misma GPU y pila de software; ademas, el kernel GELU del Hub introducido en transformers 5 puede variar los gradientes y resultados frente a ejecuciones con `USE_HUB_KERNELS=0`.
- Licencia Apache 2.0: permite uso comercial y modificacion sin restricciones relevantes, con atribucion y aviso de licencia; no obstante, el dataset subyacente (Oxford-IIIT Pet) tiene sus propios terminos que conviene revisar antes de uso comercial de los datos originales.
- El checkpoint publicado corresponde a la ultima epoca sin seleccion de modelo; no se ha realizado un ajuste fino de hiperparametros ni validacion cruzada, por lo que la cifra de test refleja un protocolo unico y no optimizado.
- El autor no ha verificado externamente los resultados de benchmarks (`verified: false`).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_5-pets
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset Oxford-IIIT Pet en Hugging Face: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Codigo y config de entrenamiento: directorio `training/` dentro del repositorio del modelo (no se proporciona URL directa en la informacion disponible)
