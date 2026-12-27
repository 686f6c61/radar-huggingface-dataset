# finetunes/dinov2_s-seed_13-waterbirds

## Resumen

`finetunes/dinov2_s-seed_13-waterbirds` es un modelo de clasificacion de imagenes obtenido mediante ajuste fino completo de `facebook/dinov2-small` sobre el conjunto de datos `grodino/waterbirds`, con dos clases de salida (ave terrestre y ave acuatica). Lo publica la organizacion `finetunes` dentro de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparametros y difieren unicamente en la semilla de ajuste fino, con el objetivo de estudiar la multiplicidad predictiva.

El modelo cuenta con 22.058.114 parametros y se distribuye en formato safetensors bajo licencia Apache 2.0, compatible con la libreria `transformers` y con el pipeline `image-classification`. Su interes practico es doble: por un lado, sirve como clasificador binario sobre imagenes de aves con entrada de 224 px; por otro, al incluir los logits (`eval_logits.npy`) y las caracteristicas previas a la capa final (`eval_embeddings.npy`) de cada ejemplo de test, permite analizar el desacuerdo entre modelos equivalentes sin necesidad de volver a inferir.

Conviene señalar que no es un modelo de proposito general: la cabeza de clasificacion se ha entrenado exclusivamente para las dos clases de Waterbirds, y las etiquetas de idioma no estan declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2, variante small) con cabeza lineal de clasificacion nueva |
| Parametros totales | 22.058.114 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada de imagen de 224 px |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer entrenado con los objetivos de auto-supervision de DINOv2. Sobre el se ha realizado un ajuste fino completo (no LoRA ni adaptadores) y se ha anadido una cabeza de clasificacion lineal nueva con dos salidas.

El entrenamiento usa `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), dividido en `train` para entrenamiento y `test` para evaluacion. La entrada es de 224 px; en entrenamiento se aplica `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal, y en evaluacion redimensionado a 256 px seguido de recorte central. Hiperparametros: 10 epocas, lote de 32, AdamW con tasa de aprendizaje 2e-05, weight decay 0.05 (sin aplicarlo a sesgos ni capas de normalizacion), 10% de warmup y decaimiento coseno posterior, recorte de gradiente de 1.0 y autocast en bf16. No hay seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo llevo 1.5 minutos sobre una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801).

La reproducibilidad es un rasgo distintivo del repositorio: se documentan la semilla de ajuste fino (13), los commits del backbone, del dataset y del propio repo, el `uv.lock` y las versiones exactas de `torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, `scikit-learn` 1.10.0, `numpy` 2.5.5 y `huggingface-hub` 2.8.0. Se activaron algoritmos deterministas, de modo que la igualdad bit a bit solo cabe esperar con la misma GPU y el mismo stack de software. Un detalle relevante: `transformers` 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`); su pasada hacia delante coincide bit a bit con `torch.nn.functional.gelu`, pero el gradiente en float32 difiere hasta aproximadamente 1e-6. Para reproduccion bit a bit hay que usar el mismo kernel; con `USE_HUB_KERNELS=0` el resultado variara ligeramente.

## Capacidades

- Clasificacion de imagenes en dos clases (ave terrestre y ave acuatica) sobre el dominio de Waterbirds.
- Extraccion de caracteristicas: el repositorio incluye `eval_embeddings.npy` (float16) con la entrada de la ultima capa lineal para cada ejemplo de test.
- Analisis de multiplicidad predictiva: los logits de todos los ejemplos de test (`eval_logits.npy`, en orden del dataset) permiten comparar directamente las 20 ejecuciones de la serie.
- Inferencia directa con el pipeline `image-classification` de `transformers`.
- Compatibilidad con endpoints del Hub (`endpoints_compatible` en los tags).
- No soporta generacion de texto, razonamiento, codigo, tool calling ni agentes; no se documentan capacidades multilingues ni modo de razonamiento.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de `eval_logits.npy` de esta semilla con los de las otras 19 ejecuciones del mismo backbone y los mismos datos permite cuantificar en que ejemplos discrepan modelos con rendimiento agregado casi identico.
- Evaluacion de robustez en vision por computador: la metrica de worst-group accuracy (0.7087) y el desglose por grupo delatan el sesgo de correlacion espuria (ave acuatica sobre agua) propio de Waterbirds, util como caso de prueba en cursos o auditorias de modelos.
- Seleccion de umbral y analisis de errores: con los logits por ejemplo se pueden trazar curvas ROC o matrices de confusion por grupo sin ejecutar el modelo de nuevo.
- Prototipado rapido de clasificadores binarios de imagen: el ajuste completo tarda 1.5 minutos en una GPU de consumo, por lo que el mismo recetario sirve para obtener una linea base sobre cualquier dataset de dos clases antes de invertir en arquitecturas mayores.
- Docencia y experimentos reproducibles: el repositorio incluye codigo, configuracion y `uv.lock`, lo que permite reproducir el experimento extremo a extremo en un entorno controlado y verificar la sensibilidad a la semilla.
- Filtrado previo de imagenes en un pipeline de curación de datasets: como clasificador de dos clases sobre fotos de aves, puede usarse como etapa de etiquetado automatico de baja latencia (22 M de parametros) antes de una revision humana.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre la particion `test` de `grodino/waterbirds` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9256 |
| Macro F1 | 0.8922 |
| Worst-group accuracy | 0.7087 |
| Accuracy, landbird/land | 0.9987 |
| Accuracy, landbird/water | 0.9055 |
| Accuracy, waterbird/land | 0.7087 |
| Accuracy, waterbird/water | 0.9564 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar, ya que se trata de un clasificador de imagenes binario. Tampoco se aportan cifras de comparacion con otros modelos en el model-index.

## Requisitos de hardware

- Inferencia en precision completa: con 22,06 millones de parametros, el peso ronda los 88 MB en float32 y los 44 MB en float16/bf16; la VRAM adicional por lotes de imagenes de 224 px es pequena, por lo que cabe en practicamente cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM; no se requiere A100, H100 ni similar. El entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti en 1.5 minutos.
- Entrenamiento: la documentacion indica full fine-tune en 1.5 minutos con bf16 y lote 32 sobre RTX 5070 Ti, lo que situa el requisito real en una GPU de gama media-alta con soporte bf16.
- Despliegue: `transformers` con el pipeline `image-classification`; el modelo es `endpoints_compatible` en el Hub. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un clasificador de imagenes de este tipo).
- Latencia y throughput: no disponibles de forma explicita; el tamano del repo es de 0.1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Resultado en Waterbirds (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/dinov2_s-seed_13-waterbirds` | 22.058.114 | Imagen 224 px | Accuracy 0.9256; macro F1 0.8922; worst-group 0.7087 | apache-2.0 | Hugging Face Hub |
| `facebook/dinov2-small` | ~22 M (backbone) | Imagen 224 px | no disponible (es backbone sin cabeza) | apache-2.0 | Hugging Face Hub |
| Otras ejecuciones de la serie (semillas 0-19) | 22.058.114 | Imagen 224 px | no disponible en la informacion proporcionada para cada semilla | apache-2.0 | Hugging Face Hub |

No se dispone en la informacion proporcionada de resultados de otros clasificadores ajustados sobre Waterbirds (por ejemplo, variantes ResNet o ViT) para comparar metricas.

## Limitaciones y advertencias

- El modelo solo predice dos clases del dataset Waterbirds; no es un clasificador de especies ni de aves generico.
- Sesgo conocido: la accuracy del grupo `waterbird/land` (0.7087) frente a `landbird/land` (0.9987) muestra que el modelo se apoya en la correlacion espuria entre ave y fondo, valle caracteristico de Waterbirds. El peor grupo es justo el caso fuera de distribucion.
- Tendencia a la alucinacion de etiqueta: al ser siempre dos salidas, una imagen fuera de dominio recibira igualmente una de las dos clases, sin mecanismo de rechazo.
- No se declaran los idiomas soportados ni capacidades multilingues; las etiquetas de salida son las del dataset, cuyo idioma no se especifica.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias; los resultados de benchmarks estan marcados como no verificados.
- Reproduccion bit a bit: requiere misma GPU, mismo stack de versiones y el mismo kernel GELU del Hub; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- Al no existir seleccion de modelo por validacion, la calidad corresponde al estado tras 10 epocas sin control de sobreajuste.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-27: no hay evidencia de uso en produccion ni de validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_13-waterbirds
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
