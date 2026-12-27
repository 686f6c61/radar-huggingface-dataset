# finetunes/vit_b16-seed_12-waterbirds

## Resumen

`vit_b16-seed_12-waterbirds` es un modelo de clasificacion de imagenes basado en Vision Transformer (ViT-B/16) afinado sobre el conjunto de datos Waterbirds, desarrollado por el usuario `finetunes`. Clasifica imagenes en dos clases (ave terrestre o ave acuatica) partiendo de `google/vit-base-patch16-224-in21k`, un ViT-base preentrenado en ImageNet-21k con parches de 16x16 y resolucion de 224 pixeles.

Forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparametros, variando unicamente la semilla de ajuste fino. El objetivo es estudiar la multiplicidad predictiva: medir cuanta variacion existe entre modelos entrenados con los mismos datos pero distinta inicializacion y orden de datos.

Su relevancia radica en su caracter reproducible: incluye logits y embeddings para todo el conjunto de test (`eval_logits.npy`, `eval_embeddings.npy`), codigo de entrenamiento completo y versiones fijadas de todas las dependencias, lo que permite analisis comparativos entre semillas con precision bit a bit sobre el mismo hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), transformer encoder de 12 capas |
| Parametros totales | 85.800.194 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada fija de 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 0.3 GB) |

## Arquitectura y entrenamiento

La arquitectura es un ViT-base: imagen de entrada de 224x224 px dividida en parches de 16x16 (196 tokens), proyeccion lineal a dimension 768, 12 capas de encoder con atencion multi-cabeza de 12 cabezas y MLP de dimension 3072, con activacion GELU. Se parte de los pesos de `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`) y se realiza un ajuste fino completo con una nueva cabeza de clasificacion de 2 clases.

El entrenamiento usa el dataset `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), particion `train` para entrenar y `test` para evaluar. Preprocesado: RandomResizedCrop con escala [0.5, 1.0] y flip horizontal en entrenamiento; resize a 256 y center crop en evaluacion. Hiperparametros: 10 epocas, batch 32, AdamW con learning rate 3e-05, weight decay 0.05 (no aplicado a bias ni normas), warmup del 10 % seguido de cosine decay, clipping de gradiente a 1.0 y autocast bf16. No hay seleccion de modelo: se publica el resultado de la ultima epoca. El entrenamiento completo duro 2.7 minutos en una NVIDIA GeForce RTX 5070 Ti.

Como detalle tecnico relevante, `transformers` 5 sustituye la GELU del modelo por el kernel del Hub `kernels-community/activation`. Su forward coincide bit a bit con `torch.nn.functional.gelu`, pero el gradiente en float32 difiere hasta aproximadamente 1e-6; la reproduccion exacta requiere la misma revision del kernel (`ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`). Se habilitaron algoritmos deterministas y solo cabe esperar igualdad bit a bit en el mismo modelo de GPU y stack de software.

## Capacidades

- Clasificacion de imagenes en dos clases: ave terrestre (`landbird`) y ave acuatica (`waterbird`).
- Extraccion de representaciones: la capa lineal final expone embeddings de 768 dimensiones (publicados en float16 para el split de test).
- Inferencia con la libreria `transformers` mediante el pipeline `image-classification` y compatibilidad con endpoints.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision generativa ni audio.
- Sin capacidades multilingues: la salida son etiquetas de clase.

## Casos de uso

- Investigacion sobre multiplicidad predictiva: la serie de 20 semillas permite cuantificar el desacuerdo entre modelos identicos en arquitectura y datos, comparando logits y embeddings precalculados sin reentrenar.
- Auditoria de robustez ante atajos: Waterbirds evalua si el modelo depende del fondo (agua o tierra) en lugar del ave; la peor exactitud por grupo (0.7928) es la metrica clave para detectar ese comportamiento.
- Linea base reproducible en experimentos de vision: sirve como referencia con versiones fijadas de dependencias y codigo de entrenamiento incluido para validar pipelines propios.
- Clasificacion de aves en catalogos fotograficos: el modelo puede etiquetar imagenes de aves como terrestres o acuaticas con una precision global del 92,04 % en el split de test.
- Estudio de sensibilidad a la semilla en ajuste fino: con un coste de entrenamiento de 2.7 minutos por ejecucion, es viable repetir el experimento con otros hiperparametros o datasets.
- Analisis de calibracion y umbrales: los logits por ejemplo permiten ajustar umbrales de decision o calcular metricas derivadas sin volver a pasar las imagenes por el modelo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (split `test` de `grodino/waterbirds`, no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9204 |
| Macro F1 | 0.8895 |
| Worst-group accuracy | 0.7928 |
| Accuracy, landbird/land | 0.9978 |
| Accuracy, landbird/water | 0.8643 |
| Accuracy, waterbird/land | 0.7928 |
| Accuracy, waterbird/water | 0.9735 |

La diferencia entre la exactitud global (0.9204) y la peor exactitud por grupo (0.7928) indica que el modelo acierta mucho mejor cuando el fondo correlaciona con la clase que cuando no lo hace. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0.35 GB para los 85.8 M de parametros, mas activaciones; en bf16 o fp16 ronda los 0.2 GB.
- Cabe sin problemas en cualquier GPU de consumo, incluidas las mas modestas; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti con bf16.
- Opciones de despliegue: pipeline de `transformers`, endpoints compatibles del Hub, exportacion a ONNX u otros runtimes de inferencia visual; no dispone de versiones GGUF publicadas.
- Latencia y throughput estimados: no disponible. El tiempo de entrenamiento (2.7 min para 10 epocas en una RTX 5070 Ti) da una idea del coste computacional, pero no se reportan mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_12-waterbirds | 85.8 M | 224x224 px | Accuracy 0.9204, worst-group 0.7928 en Waterbirds test | Apache 2.0 | HF |
| google/vit-base-patch16-224-in21k | 86.6 M | 224x224 px | Preentrenado en ImageNet-21k; sin evaluacion en Waterbirds | Apache 2.0 | HF |
| Resto de semillas de la serie `finetunes/vit_b16-seed_*-waterbirds` | 85.8 M | 224x224 px | Mismo protocolo, semilla distinta; valores concretos no disponibles en esta ficha | Apache 2.0 | HF |

No se dispone de datos de otros modelos comparables en la misma tarea con licencia y disponibilidad confirmadas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de fondo: la peor exactitud por grupo es 0.7928 frente a 0.9204 global; el modelo falla mas en aves acuaticas sobre fondo terrestre (0.7928) y en aves terrestres sobre fondo acuatico (0.8643), lo que sugiere dependencia del contexto visual.
- Riesgo de alucinacion en sentido amplio: al ser un clasificador de dos clases, siempre devuelve una de las dos etiquetas, incluso ante imagenes que no son aves.
- Clasificacion binaria limitada a aves; no reconoce especies ni otras categorias.
- No se ha realizado seleccion de modelo: se publica la ultima epoca, sin garantia de que sea la mejor del entrenamiento.
- Reproduccion bit a bit solo garantizada en la misma GPU y stack de software; el uso de `USE_HUB_KERNELS=0` provoca diferencias pequenas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigacion sobre multiplicidad predictiva y su utilidad en produccion real limitada a tareas de clasificacion de aves o demostraciones.
- Sin verificacion independiente de las metricas declaradas (marcadas como `verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_12-waterbirds
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel de activacion: https://huggingface.co/kernels-community/activation
- Paper original de ViT (referencia del backbone, no enlazado en la ficha): no disponible en la informacion proporcionada
