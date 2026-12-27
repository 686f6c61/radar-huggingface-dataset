# finetunes/vit_b16-seed_8-waterbirds

## Resumen

`vit_b16-seed_8-waterbirds` es un modelo de clasificacion de imagenes basado en Vision Transformer ViT-Base/16 (parche de 16x16, resolucion 224 px), obtenido mediante ajuste fino completo de `google/vit-base-patch16-224-in21k` sobre el dataset Waterbirds (`grodino/waterbirds`), con dos clases (ave terrestre y ave acuatica). Lo publica el usuario `finetunes` bajo licencia Apache 2.0, con 85,8 millones de parametros y un repositorio de 0,3 GB en formato safetensors.

El modelo no busca ser un clasificador de aves de proposito general, sino una pieza de un estudio de multiplicidad predictiva: forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, los mismos datos y los mismos hiperparametros, que difieren unicamente en la semilla de ajuste fino. Esta ejecucion concreta usa la semilla 8. La relevancia es metodologica: permite medir la variabilidad entre modelos equivalentes en un problema con correlaciones espurias conocidas (fondo y especie), y el repositorio incluye los logits de test y las embeddings de la ultima capa para facilitar ese analisis sin reentrenar.

En la particion de test declara una exactitud global de 0,9251, un macro F1 de 0,8927 y una exactitud en el peor grupo de 0,7259, lo que refleja el clasico sesgo de fondo de Waterbirds: acierta el 99,91 % en ave terrestre sobre fondo terrestre, pero solo el 72,59 % en ave acuatica sobre fondo terrestre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16x16, entrada 224x224) |
| Parametros totales | 85.800.194 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada fija de 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (tarea de clasificacion de imagenes, sin componentes de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); el repo incluye ademas `eval_logits.npy` y `eval_embeddings.npy` (float16) |

## Arquitectura y entrenamiento

Backbone ViT-Base/16 preentrenado en ImageNet-21k (`google/vit-base-patch16-224-in21k`, revision `b4569560a39a0f1af58e3ddaf17facf20ab919b0`), con ajuste fino completo y una nueva cabeza de clasificacion lineal de dos clases. Entrada de 224 px; en entrenamiento se aplica RandomResizedCrop con escala [0,5, 1,0] y volteo horizontal, y en evaluacion redimensionado a 256 px con recorte central. El ajuste se realiza sobre la particion `train` de `grodino/waterbirds` (revision `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) y se evalua en `test`.

Hiperparametros: 10 epocas, batch 32, AdamW con tasa de aprendizaje 3e-05, weight decay 0,05 (excluido en sesgos y capas de normalizacion), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente a 1,0 y autocast en bf16. No hay seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo tarda 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti. La semilla de ajuste fino (inicializacion de la cabeza, aumento de datos, dropout y orden de datos) es 8. No se documenta uso de RLHF/DPO ni tecnicas de decodificacion especulativa, por ser un modelo discriminativo.

Un detalle de reproducibilidad relevante: `transformers` 5 sustituye la activacion GELU por el kernel del Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo pase hacia delante coincide bit a bit con `torch.nn.functional.gelu`, pero cuyo gradiente difiere hasta aproximadamente 1e-6 en float32. La igualdad bit a bit solo se garantiza con el mismo hardware y pila de software (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, entre otros documentados); con `USE_HUB_KERNELS=0` los resultados varian ligeramente.

## Capacidades

- Clasificacion de imagenes en dos clases (ave terrestre frente a ave acuatica) a partir de imagenes RGB de 224 px.
- Extraccion de caracteristicas visuales: la salida de la ultima capa lineal y las embeddings intermedias son utilizables para analisis de representaciones (el repo publica las embeddings de test).
- Inferencia mediante `transformers` con el pipeline `image-classification`.
- Suministra logits por ejemplo en la particion de test, utiles para estudiar desacuerdo entre modelos (multiplicidad predictiva).
- No soporta generacion de texto, codigo, matematicas, dialogo, tool calling, agentes ni capacidades multilingues.
- No incluye modo de razonamiento ni entradas multimodales distintas de la imagen.

## Casos de uso

- Estudio de multiplicidad predictiva: la serie de 20 semillas permite cuantificar con que frecuencia dos modelos identicos en arquitectura y datos discrepan en la prediccion de una misma imagen, usando los logits publicados en `eval_logits.npy` sin reentrenar.
- Analisis de robustez ante sesgo de correlacion espuria: el propio dataset y las metricas por grupo permiten evaluar hasta que punto el clasificador se apoya en el fondo (agua frente a tierra) en lugar del objeto.
- Linea base en investigacion sobre reentrenamiento: al ser una ejecucion con semilla fija y pila de software documentada, sirve como referencia reproducible para comparar metodos de mitigacion de sesgo en Waterbirds.
- Filtrado o etiquetado de lotes de imagenes de aves en pipelines de investigacion: con 85,8 M de parametros y 2,7 minutos de entrenamiento en una GPU de consumo, es viable clasificar conjuntos de imagenes a escala media con dos categorias ecologicas.
- Prototipado docente de ajuste fino de ViT: sus hiperparametros, tiempos y versiones exactas de librerias proporcionan una receta completa para ensenar ajuste fino supervisado de modelos de vision.
- Extraccion de embeddings para agrupamiento o deteccion de outliers: las embeddings de la penultima capa pueden alimentar analisis de similitud entre ejemplares de test.
- Validacion de infraestructura reproducible: el repositorio documenta commit, versiones, hardware y kernel empleados, y sirve para comprobar que un entorno propio reproduce los resultados declarados.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre la particion `test` de `grodino/waterbirds` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy (test) | 0,9251 |
| Macro F1 (test) | 0,8927 |
| Worst-group accuracy | 0,7259 |
| Accuracy, landbird/land | 0,9991 |
| Accuracy, landbird/water | 0,8953 |
| Accuracy, waterbird/land | 0,7259 |
| Accuracy, waterbird/water | 0,9688 |

No se han publicado resultados de comparacion con otros modelos en la informacion disponible. La brecha entre la exactitud global (0,9251) y la del peor grupo (0,7259) es la senal principal del rendimiento: el error se concentra en aves acuaticas sobre fondo terrestre.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,35 GB de pesos mas activaciones; en fp16 o bf16, alrededor de 0,2 GB.
- Entrenamiento completo documentado: 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti con bf16, batch 32 y 10 epocas.
- Cabe holgadamente en cualquier GPU de consumo con al menos 2-4 GB de VRAM; tambien es viable en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (pipeline `image-classification`), Hugging Face Inference Endpoints (el modelo aparece marcado como compatible con endpoints) y servidores de inferencia que soporten modelos de vision de `transformers`. No se documentan integraciones con llama.cpp u Ollama, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto o entrada | Rendimiento en Waterbirds (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_8-waterbirds` | 85,8 M | 224x224 px | Accuracy 0,9251; macro F1 0,8927; worst-group 0,7259 | Apache 2.0 | Hugging Face |
| `finetunes/vit_b16-seed_*` (otras semillas de la misma serie) | 85,8 M | 224x224 px | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| `google/vit-base-patch16-224-in21k` (base sin ajustar) | 85,8 M | 224x224 px | no disponible (modelo preentrenado en ImageNet-21k, sin cabeza de 2 clases) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros clasificadores ajustados sobre Waterbirds en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de fondo documentado: la exactitud en el grupo `waterbird/land` (0,7259) es 27 puntos porcentuales inferior a la del grupo `landbird/land` (0,9991), lo que indica dependencia del contexto y no solo del objeto.
- Modelo de dos clases especifico de Waterbirds; no generaliza a otras taxonomias ni a clasificacion abierta de especies sin ajuste adicional.
- Sin seleccion de modelo: se publica el estado de la ultima epoca, por lo que no hay garantia de que sea el mejor punto de la trayectoria de entrenamiento.
- Las metricas estan marcadas como no verificadas en el model-index; deben tratarse como declaraciones del autor.
- Reproduccion bit a bit limitada al mismo modelo de GPU y a la misma pila de software; el cambio de kernel GELU del Hub introduce diferencias de gradiente de hasta 1e-6 en float32.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero no exime de evaluar el sesgo del modelo en el caso de uso concreto.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si existe el riesgo de predicciones seguras y erroneas en imagenes fuera de la distribucion de entrenamiento (fondos atipicos, aves no presentes en el dataset).
- El modelo es una pieza de investigacion sobre variabilidad entre semillas y no se ha validado en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_8-waterbirds
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel de activacion: https://huggingface.co/kernels-community/activation
