# finetunes/vit_b16-seed_8-pets

## Resumen

`finetunes/vit_b16-seed_8-pets` es un modelo de clasificacion de imagenes basado en Vision Transformer (ViT-B/16), obtenido mediante ajuste fino completo de `google/vit-base-patch16-224-in21k` sobre el conjunto de datos Oxford-IIIT Pet (`timm/oxford-iiit-pet`), que contiene 37 clases de razas de perros y gatos. El autor es la organizacion `finetunes`, y el modelo forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparametros, diferenciandose unicamente en la semilla de ajuste fino.

El proposito del modelo no es la maxima precision en la tarea, sino servir como material de estudio de multiplicidad predictiva: al mantener fijas todas las condiciones salvo la semilla, permite analizar cuanto varian las predicciones y la frontera de decision entre ejecuciones teoricamente equivalentes. Para ello el repositorio incluye `eval_logits.npy` (logits de todos los ejemplos de test en orden de dataset) y `eval_embeddings.npy` (en float16, la entrada de la capa lineal final para esos mismos ejemplos).

El modelo cuenta con 85.827.109 parametros, procesa entradas de 224 px y se publica bajo licencia Apache 2.0 en formato `safetensors`, listo para su uso con la libreria `transformers` en tareas de clasificacion de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), parches de 16x16, entrada de 224 px |
| Parametros totales | 85.827.109 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; 196 tokens de parche + token CLS para 224 px) |
| Tipos de cuantizacion | no disponible (pesos publicados en `safetensors`; no se documenta cuantizacion especifica) |
| Idiomas soportados | no disponible (modelo de vision; las etiquetas de clase son de razas de animales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (via transformers) |

## Arquitectura y entrenamiento

El backbone es `google/vit-base-patch16-224-in21k` en la revision `b4569560a39a0f1af58e3ddaf17facf20ab919b0`, un Vision Transformer estandar con parches de 16x16 (196 tokens para imagenes de 224 px) y una cabeza de clasificacion nueva para las 37 clases del dataset. El ajuste es completo (no LoRA ni congelacion parcial).

El entrenamiento se realizo sobre la particion `train` de `timm/oxford-iiit-pet` (revision `089695c834a7deb60505b7cc506672db1c31a6aa`) y se evaluo en `test`. Preprocesado: entrada a 224 px con `RandomResizedCrop` de escala [0.5, 1.0] y volteo horizontal en entrenamiento; en evaluacion, resize a 256 y center crop. Hiperparametros: 10 epocas, lote de 32, AdamW con lr 3e-05, weight decay 0.05 (no aplicado a sesgos ni capas de normalizacion), 10% de warmup seguido de decaimiento coseno, gradient clipping a 1.0 y autocast bf16. No se aplico seleccion de modelo: se publica el checkpoint de la ultima epoca. El tiempo de entrenamiento fue de 2,0 minutos sobre una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801).

La semilla de ajuste fino (inicializacion de cabeza, aumentos, dropout y orden de datos) es `8`. El autor documenta una particularidad de reproducibilidad: `transformers` 5 sustituye la activacion GELU del modelo por el kernel de Hub `kernels-community/activation`, que se carga por defecto si el paquete `kernels` esta instalado. Su forward pass coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere hasta en ~1e-6 respecto a PyTorch; con `USE_HUB_KERNELS=0` los resultados varian ligeramente. La revision `6064191d675bef0616c20c22cc66a24bf7a800f1` produce resultados identicos bit a bit respecto a la usada en esta ejecucion (`ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`, no registrada en la procedencia). Se activaron algoritmos deterministas; la igualdad bit a bit solo es esperable en la misma GPU y stack de software.

## Capacidades

- Clasificacion de imagenes entre 37 clases de razas de perros y gatos (Oxford-IIIT Pet).
- Extraccion de representaciones: el autor publica `eval_embeddings.npy` (float16) con la entrada de la capa lineal final, util para analisis de embeddings y estudio de multiplicidad predictiva.
- Inferencia directa mediante `pipeline("image-classification")` de `transformers`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generacion de texto, codigo ni matematicas: es un clasificador discriminativo de vision.
- No hay capacidad multilingue ni modo de pensamiento: las salidas son indices y puntuaciones de las 37 etiquetas de clase.
- Emite logits por ejemplo (publicados para el split de test), lo que permite analisis de calibracion y de decisiones alternativas de umbral.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar las predicciones de esta semilla (8) con las otras 19 ejecuciones de la misma serie usando `eval_logits.npy` para medir desacuerdos, margenes y puntos de conflicto en la frontera de decision.
- Investigacion sobre reproducibilidad en vision: al documentarse commit de repo, versiones de paquetes y kernel GELU, sirve de caso controlado para estudiar como pequeñas diferencias numericas afectan al resultado final.
- Clasificacion de imagenes de mascotas en aplicaciones de prototipado: el modelo distingue 37 razas con 0,9297 de accuracy en test, adecuado para demos y validaciones rapidas de un servicio de clasificacion.
- Generacion de embeddings para analisis: usando `eval_embeddings.npy` o extrayendo la salida de la capa previa a la cabeza, se pueden agrupar imagenes, detectar duplicados o construir un clasificador alternativo sobre las representaciones.
- Baseline de ajuste fino para nuevos datasets de animales: la receta (10 epocas, lr 3e-05, bf16, ~2 minutos en una RTX 5070 Ti) constituye una referencia economica para replicar el pipeline en otros conjuntos.
- Analisis de calibracion y seleccion de umbrales: al disponer de logits por ejemplo, se pueden ajustar estrategias de abstencion o de ensamblado con las 20 semillas de la serie.
- Componente en pipelines de etiquetado semi-automatico: clasificar imagenes de mascotas con una precision en torno al 93% en test y revision humana de los casos de baja confianza.

## Benchmarks y rendimiento

Resultados declarados por el autor en `model-index` (no verificados por un tercero), sobre el split `test` de `timm/oxford-iiit-pet`:

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Image Classification | timm/oxford-iiit-pet (test) | Accuracy | 0,9297 |
| Image Classification | timm/oxford-iiit-pet (test) | Macro F1 | 0,9282 |

No se publican en la informacion disponible resultados frente a otros modelos comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: con 85,8 M de parametros en float32, los pesos ocupan aproximadamente 0,34 GB; las activaciones para un lote pequeño a 224 px añaden unos pocos cientos de MB, por lo que la inferencia cabe con holgura en tarjetas de 4 GB o menos.
- GPU recomendadas: cualquier GPU con soporte CUDA; el ajuste fino documentado se ejecuto en una NVIDIA GeForce RTX 5070 Ti, con un tiempo de 2,0 minutos para las 10 epocas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (por ejemplo, serie RTX 30/40/50) e incluso en CPU para lotes pequeños, dado el tamaño del modelo.
- Opciones de despliegue: `transformers` mediante `pipeline("image-classification")`; al ser un ViT estandar en formato safetensors, tambien es compatible con bibliotecas de inferencia habituales como ONNX Runtime o TensorRT tras exportacion, aunque el autor no documenta conversiones a GGUF ni despliegue en vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada (solo se indica el tiempo de entrenamiento, no mediciones de inferencia).

## Comparativa con modelos similares

No se proporcionan en la informacion disponible resultados de terceros para una comparativa numerica fiable. La referencia directa es el backbone preentrenado del que deriva:

| Modelo | Parametros | Contexto/entrada | Metrica en Oxford-IIIT Pet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_8-pets` | 85.827.109 | Imagen 224 px (196 parches + CLS) | Accuracy 0,9297; Macro F1 0,9282 (test, autor) | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| `google/vit-base-patch16-224-in21k` | 85.827.109 (mismo backbone) | Imagen 224 px | No disponible (preentrenado en ImageNet-21k, sin fine-tune a pets) | Apache 2.0 | Hugging Face |
| Otras semillas de la serie (`seed 0` a `seed 19`) | 85.827.109 | Imagen 224 px | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (mismo repositorio de autoria) |
| Otros modelos de clasificacion de mascotas (por ejemplo, cabezas ViT de la libreria timm) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: solo clasifica las 37 clases de Oxford-IIIT Pet; fuera de razas de perros y gatos la salida no es fiable y no existe clase "desconocido".
- Riesgo de alucinacion de etiqueta: siempre asignara una de las 37 clases, incluso ante imagenes que no sean mascotas, por lo que conviene añadir umbrales de confianza o una clase de rechazo.
- Sesgos de dataset: el rendimiento depende de la distribucion de Oxford-IIIT Pet (fotos de mascotas con condiciones concretas); puede degradarse con dominios distintos (iluminacion, angulo, razas poco representadas, imagenes generadas).
- Reproducibilidad condicionada: la igualdad bit a bit solo se espera en la misma GPU y stack de software; el kernel GELU de Hub y `USE_HUB_KERNELS=0` introducen diferencias numericas (~1e-6 en gradientes en float32).
- No se aplico seleccion de modelo: se publica la ultima epoca, sin garantia de que sea el mejor checkpoint.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion; conviene revisar tambien las condiciones del dataset Oxford-IIIT Pet para el reentrenamiento o la redistribucion de datos.
- Advertencia de gobernanza del dato: los resultados del `model-index` estan marcados como `verified: false`; son cifras declaradas por el autor.
- Uso de produccion: con 0 descargas y 0 likes en el momento de la consulta, el modelo debe tratarse como experimental y no validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_8-pets
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel de activacion usado por `transformers` 5: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento, config y `uv.lock`: carpeta `training/` dentro del repositorio del modelo.
