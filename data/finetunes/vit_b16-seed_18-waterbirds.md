# finetunes/vit_b16-seed_18-waterbirds

## Resumen

`vit_b16-seed_18-waterbirds` es un modelo de clasificacion de imagenes basado en la arquitectura Vision Transformer ViT-B/16, obtenido mediante ajuste fino completo del checkpoint `google/vit-base-patch16-224-in21k` sobre el dataset `grodino/waterbirds` (dos clases: ave terrestre y ave acuatica). Lo publica el autor `finetunes` dentro de una familia de 20 ejecuciones identicas en datos e hiperparametros que solo difieren en la semilla de ajuste fino (semilla 18), pensada para estudiar multiplicidad predictiva.

El modelo tiene 85.800.194 parametros, entrada de 224x224 px con parches de 16x16, y una cabeza de clasificacion lineal nueva de dos salidas. En la particion `test` declara una exactitud de 0,9275, un F1 macro de 0,8995 y una exactitud del peor grupo de 0,8224, lo que lo convierte en una referencia reproducible util para medir variabilidad entre semillas y robustez frente a correlaciones de sesgo en Waterbirds.

Su relevancia es metodologica mas que de producto: el repositorio incluye los logits y las embeddings de la ultima capa para todos los ejemplos de test, lo que permite reproducir los analisis de desacuerdo entre ejecuciones sin reentrenar. La licencia es Apache 2.0 y los pesos estan en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), parches de 16x16, entrada 224x224 px, cabeza de clasificacion lineal de 2 clases |
| Parametros totales | 85.800.194 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 224x224 px (imagen fija) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors sin variantes cuantizadas en el repo) |
| Idiomas soportados | no disponible (tarea de clasificacion de imagenes; no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`; tamano del repo 0,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`) y realiza ajuste fino completo con una cabeza de clasificacion nueva. La entrada se redimensiona a 224 px; en entrenamiento se aplica `RandomResizedCrop` con escala [0,5, 1,0] y volteo horizontal, y en evaluacion redimensionado a 256 px con recorte central. El ajuste fino usa 10 epocas, lote de 32, AdamW con lr 3e-05, decaimiento de peso 0,05 (sin aplicarlo a sesgos ni normas), 10 por ciento de calentamiento seguido de decaimiento coseno, recorte de gradiente 1,0 y autocast en bf16.

Los datos provienen de `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), entrenando en `train` y evaluando en `test`. No se aplica seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento duro 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, en Python 3.13.18 sobre Linux, con `transformers` 5.27.1, `torch` 2.16.0, `accelerate` 1.16.0, `datasets` 5.2.0, `numpy` 2.5.5 y `scikit-learn` 1.10.0.

Un detalle tecnico relevante para la reproducibilidad: `transformers` 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`). La pasada hacia delante coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere hasta aproximadamente 1e-6. La reproduccion bit a bit exige el mismo kernel; con `USE_HUB_KERNELS=0` los resultados varian ligeramente. Se activaron algoritmos deterministas, y la igualdad bit a bit solo cabe esperar en la misma GPU y pila de software.

## Capacidades

- Clasificacion de imagenes en dos clases (ave terrestre frente a ave acuatica) sobre el dominio de Waterbirds.
- Extraccion de embeddings: la salida de la ultima capa lineal por ejemplo se distribuye en `eval_embeddings.npy` (float16) para todos los ejemplos de test.
- Analisis de multiplicidad predictiva: al existir 20 semillas con la misma configuracion, permite comparar desacuerdo en predicciones y logits entre ejecuciones.
- Evaluacion por grupos: el modelo discrimina el rendimiento en los cuatro subgrupos de Waterbirds (ave terrestre sobre tierra, ave terrestre sobre agua, ave acuatica sobre tierra, ave acuatica sobre agua).
- Inferencia estandar via `pipeline("image-classification")` de `transformers`, con compatibilidad de endpoints declarada en las etiquetas del Hub.
- No soporta tool calling, agentes, razonamiento multi-paso, vision abierta (captioning o VQA), audio ni procesamiento de texto: es un clasificador de imagen fijo de dos clases.

## Casos de uso

- Estudio de multiplicidad predictiva: entrenando o comparando las 20 semillas de la misma familia se puede cuantificar cuanto varia la prediccion de un ejemplo concreto entre ejecuciones equivalentes, usando `eval_logits.npy` y `eval_embeddings.npy` para calcular matrices de desacuerdo sin volver a inferir.
- Linea base reproducible para investigacion sobre sesgos de correlacion en vision: Waterbirds esta disenado para exponer atajos de fondo; este checkpoint sirve como referencia con semilla y entorno documentados para comparar metodos de mitigacion de atajos (por ejemplo, tecnicas de reequilibrado o regularizacion de grupos).
- Monitorizacion de robustez por subgrupos en pipelines academicos: su peor exactitud de grupo (0,8224) permite fijar un umbral de referencia y detectar cuando un cambio de datos o de preprocesado degrada a costa de subgrupos minoritarios.
- Prototipos de clasificacion binaria de fauna aviar en pruebas de concepto: con 85,8 millones de parametros y menos de 3 minutos de entrenamiento en una GPU consumer, el coste de experimentacion por semilla es muy bajo para validar rapidamente una tuberia de datos.
- Validacion de determinismo y trazabilidad de experimentos: el repo documenta commits de modelo base, dataset y kernel, versiones exactas de paquetes y `uv.lock`, lo que facilita auditar una cadena de entrenamiento completa en un entorno reproducible.
- Pruebas de infraestructura de inferencia: un clasificador pequeno y de arquitectura estandar (ViT-B/16, safetensors, pipeline de `transformers`) sirve para verificar despliegues en endpoints compatibles, batch inference y comparaciones de versiones de `transformers` (por ejemplo, el cambio de comportamiento de GELU en la version 5).
- Analisis de identidad/respuesta de modelos: al compartir solo el separador final lineal una cabeza nueva por semilla, permite estudiar la correlacion entre inicializacion del cabezal, orden de datos y signature predictiva final.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (metadatos `model-index`, particion `test` de `grodino/waterbirds`, sin verificacion independiente):

| Metrica (test) | Valor |
|---|---|
| Accuracy | 0,9275 |
| Macro F1 | 0,8995 |
| Worst-group accuracy | 0,8224 |
| Accuracy, landbird/land | 0,9965 |
| Accuracy, landbird/water | 0,8732 |
| Accuracy, waterbird/land | 0,8224 |
| Accuracy, waterbird/water | 0,9813 |

No se han publicado en la informacion disponible otros resultados de benchmarks (MLU, HumanEval, GSM8K u otros) ni comparativas oficiales frente a modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,34 GB solo por pesos (85,8 millones de parametros), mas activaciones y sobrecarga del framework; en bf16/fp16 baja a unos 0,17 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en lote pequeno; para entrenamiento documentado se uso una NVIDIA GeForce RTX 5070 Ti (CPU y GPU consumer son suficientes).
- Cabe en GPU consumer: si, en modelos como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con mas de 2-4 GB asignables; en CPU es viable para lotes pequenos.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`; por ser un modelo soportado por `transformers`, es convertible y exportable a alternativas como ONNX o TensorRT, aunque el autor no publica artefactos de conversion; en vLLM, TGI, llama.cpp u Ollama no hay soporte declarado en la informacion disponible.
- Latencia y throughput estimados: no disponible; el unico tiempo publicado es el de entrenamiento (2,7 minutos para 10 epocas en una RTX 5070 Ti).
- Otros requisitos: entorno documentado como `transformers` 5.27.1, `torch` 2.16.0, `accelerate` 1.16.0; si se necesita reproduccion bit a bit, misma GPU y version del kernel GELU del Hub (`kernels-community/activation`, revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_18-waterbirds` | 85.800.194 | imagen 224x224 px, 2 clases | Accuracy 0,9275, macro F1 0,8995, worst-group 0,8224 (test Waterbirds) | Apache 2.0 | Hub, 0 descargas, 0 likes |
| `google/vit-base-patch16-224-in21k` (modelo base) | ~86 M | imagen 224x224 px, 1000 clases de ImageNet-21k | No disponible en la informacion proporcionada (no entrenado para Waterbirds) | Apache 2.0 | Hub, ampliamente usado |
| Otras semillas de la misma familia (`finetunes/*-waterbirds`, semillas 0-19) | 85.800.194 cada una | imagen 224x224 px, 2 clases | No disponible individualmente; el autor solo publica las metricas de esta semilla | Apache 2.0 | Hub |
| Clasificadores clasicos entrenados sobre Waterbirds (como ResNet-50 con ajuste fino) | no disponible | imagen | no disponible | no disponible | no disponible |

La comparacion directa con modelos de la misma tarea queda limitada por la ausencia de datos publicados en la informacion proporcionada; la referencia natural es el checkpoint base de Google y el resto de semillas de la propia familia.

## Limitaciones y advertencias

- Tarea muy restringida: solo clasifica dos clases dentro de la distribucion de Waterbirds; no es un detector general de aves ni soporta clases fuera de ese dominio.
- Sesgo de correlacion de Waterbirds: el rendimiento cae de 0,9965 en `landbird/land` a 0,8224 en `waterbird/land`, lo que indica dependencia considerable del fondo o del contexto en determinados grupos; la peor exactitud de grupo es el numero que conviene usar para evaluar robustez.
- Sin seleccion de modelo: se publica el estado tras la ultima epoca, lo que puede no ser el mejor punto de la curva de validacion.
- Variabilidad entre semillas: al formar parte de una familia de 20 ejecuciones con la misma configuracion, las predicciones individuales pueden diferir entre semillas; las metricas declaradas corresponden solo a la semilla 18.
- Metrificas no verificadas: las cifras de `model-index` estan marcadas con `verified: false` y provienen del propio autor.
- Reproduccion bit a bit condicionada: solo se garantiza en la misma GPU (RTX 5070 Ti) y con la misma pila de software; el kernel GELU del Hub (`kernels-community/activation`) introduce diferencias de gradiente de hasta ~1e-6 en float32 respecto a PyTorch, y con `USE_HUB_KERNELS=0` los resultados varian.
- Licencia Apache 2.0: permite uso comercial, pero no consta ninguna validacion en dominios ajenos al dataset, por lo que su aplicacion productiva fuera de investigacion no esta respaldada por pruebas.
- Riesgo de alucinacion en sentido estricto bajo: al ser un clasificador de imagen no genera texto; el riesgo equivalente es la sobreconfianza en ejemplos fuera de distribucion o con fondos poco frecuentes.
- Datos de idioma no disponibles: no procesa texto, por lo que no aplica soporte multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_18-waterbirds
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Codigo y configuracion de entrenamiento: carpeta `training/` del propio repositorio del modelo (incluye `uv.lock`)
- Paper y otros enlaces: no disponibles en la informacion proporcionada
