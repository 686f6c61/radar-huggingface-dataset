# finetunes/vit_b16-seed_5-waterbirds

## Resumen

`finetunes/vit_b16-seed_5-waterbirds` es un modelo de clasificacion de imagenes derivado de `google/vit-base-patch16-224-in21k` mediante un ajuste fino completo sobre el conjunto de datos Waterbirds (dos clases: ave terrestre y ave acuatica). El modelo lo publica el usuario `finetunes` y forma parte de una serie de 20 ejecuciones con semillas 0 a 19 que comparten backbone, datos e hiperparametros y solo difieren en la semilla de ajuste fino. El objetivo de la serie es estudiar la multiplicidad predictiva (predictive multiplicity), es decir, la variacion de predicciones entre modelos tecnicamente equivalentes.

La arquitectura es un Vision Transformer base con parches de 16x16 a 224x224 píxeles (ViT-B/16), con 85.800.194 parametros y una nueva cabeza de clasificacion lineal de dos clases. Con 93,68 % de accuracy y 91,04 % de macro F1 en el split de test, es relevante no por su rendimiento bruto, sino como artefacto reproducible de investigacion: el repositorio incluye los logits de test (`eval_logits.npy`), las embeddings de la ultima capa (`eval_embeddings.npy`) y el codigo de entrenamiento, lo que permite analizar acuerdos, desacuerdos y sensibilidad a la semilla sin reentrenar.

El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors, y su tamaña de repositorio es de 0,3 GB. Su valor principal esta en la trazabilidad: commit de backbone y dataset, versiones de paquetes, GPU empleada y tiempo de entrenamiento (2,7 minutos en una RTX 5070 Ti) estan documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), parches de 16x16, entrada 224x224 |
| Parametros totales | 85.800.194 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagenes; entrada fija de 224x224 píxeles) |
| Tipos de cuantizacion | No disponible (el repositorio solo distribuye pesos en safetensors sin cuantizaciones oficiales) |
| Idiomas soportados | No disponible (el modelo no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ViT-B/16 estandar con 12 capas de transformer y 85,8 millones de parametros, inicializado desde `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`). El ajuste fino es completo y se sustituye la cabeza de clasificacion original por una nueva lineal de dos clases. Se usa como base el conjunto `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), entrenando sobre el split `train` y evaluando sobre `test`.

El pipeline de entrenamiento emplea entradas de 224 píxeles con `RandomResizedCrop` de escala [0.5, 1.0] y flip horizontal durante entrenamiento, y redimensionado a 256 con recorte central en evaluacion. Se entrena durante 10 epocas con batch 32, AdamW con learning rate 3e-05, weight decay 0.05 (sin aplicarlo a sesgos ni normalizaciones), 10 % de warmup seguido de decaimiento coseno, clipping de gradiente de 1.0 y autocast en bf16. No hay seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo tarda 2,7 minutos.

Un detalle tecnico relevante es la dependencia del kernel GELU: `transformers` 5 sustituye la activacion GELU por el kernel de Hub `kernels-community/activation` cuando el paquete `kernels` esta instalado. Esa revision reproduce bit a bit `torch.nn.functional.gelu` en float32 en el forward, pero el gradiente difiere hasta aproximadamente 1e-6; para reproducibilidad bit a bit hay que fijar el mismo kernel o usar `USE_HUB_KERNELS=0`, con la advertencia de que los resultados diferiran ligeramente. La semilla de ajuste fino (inicializacion de la cabeza, aumento de datos, dropout y orden de datos) es 5.

## Capacidades

- Clasificacion binaria de imagenes de aves en las clases "landbird" (ave terrestre) y "waterbird" (ave acuatica).
- Extraccion de embeddings de la ultima capa mediante `eval_embeddings.npy` o ejecutando el backbone sin la cabeza de clasificacion.
- Analisis de multiplicidad predictiva: al disponer de logits por ejemplo y de 19 ejecuciones hermanas (semillas 0-19), permite medir consistencia entre modelos.
- Inferencia directa con `pipeline("image-classification", ...)` de transformers.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de test de esta semilla con los de las otras 19 ejecuciones para cuantificar cuantas imagenes cambian de etiqueta entre modelos con identico entrenamiento, algo que solo es posible porque el repositorio publica `eval_logits.npy` con todos los ejemplos en orden.
- Analisis de robustez de subgrupos: la model card reporta accuracy por grupo (landbird/land 0.9987, landbird/water 0.9024, waterbird/land 0.7913, waterbird/water 0.9860); el modelo sirve como baseline para investigar sesgos de correlacion espuria entre fondo y etiqueta en Waterbirds.
- Reproduccion de experimentos: con el commit del backbone, el commit del dataset, las versiones exactas de `torch`, `transformers`, `accelerate` y `datasets` y el `uv.lock` incluido, es una referencia para validar pipelines de ajuste fino deterministas en cuentas nuevas.
- Clasificacion de imagenes en prototipos: integrar el modelo en un servicio pequeño con `transformers` para separar aves terrestres de acuaticas en conjuntos de fotografia con la misma distribucion que Waterbirds.
- Enseñanza y depuracion de Vision Transformers: por su tamano (85,8 M de parametros), su entrenamiento en 2,7 minutos en una GPU de consumo y la documentacion exhaustiva, es un ejemplo util para explicar el ajuste fino de ViT en clases practicas.
- Extraccion de features para agrupamiento o recuperacion visual: las embeddings de la ultima capa permiten entrenar clasificadores lineales alternativos o analizar la geometria del espacio de representacion sin volver a pasar las imagenes por el backbone.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de `grodino/waterbirds` (metricas no verificadas, `verified: false`):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9368 |
| Macro F1 | 0,9104 |
| Worst-group accuracy | 0,7913 |
| Accuracy, landbird/land | 0,9987 |
| Accuracy, landbird/water | 0,9024 |
| Accuracy, waterbird/land | 0,7913 |
| Accuracy, waterbird/water | 0,9860 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,3 GB; los pesos en safetensors son de aproximadamente 85,8 M de parametros, lo que equivale a unos 0,34 GB en fp32 y unos 0,17 GB en fp16/bf16. Con overhead de activaciones a 224x224, es esperable un consumo por debajo de 1 GB en fp32 y menor en fp16.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el propio autor entrenó y evaluo en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801). Tambien cabe en CPU para inferencia puntual.
- Cabe en GPU consumer: si, en cualquier GPU con 2 GB o mas de VRAM; incluso en modelos integrados o CPU con latencia mayor.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, servidores compatibles con `endpoints_compatible`, exportacion a ONNX disponible en el ecosistema transformers aunque no se distribuye en el repo; no se incluye GGUF oficial.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; como referencia, el ajuste fino completo de 10 epocas tardo 2,7 minutos en una RTX 5070 Ti, lo que indica inferencia del orden de milisegundos por imagen en esa GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_5-waterbirds` | 85,8 M | 224x224 | Accuracy 0,9368; macro F1 0,9104; worst-group 0,7913 | Apache 2.0 | Hugging Face (0 descargas) |
| `google/vit-base-patch16-224-in21k` | 86 M aprox. (dato del backbone, no confirmado en la informacion) | 224x224 | No disponible en la informacion | Apache 2.0 (segun model card del base, no verificada aqui) | Hugging Face |
| Otras semillas de la serie `finetunes/vit_b16-seed_*-waterbirds` | 85,8 M | 224x224 | No disponible en la informacion (mismo entrenamiento, distinta semilla) | Apache 2.0 | Hugging Face |

Dado que la serie de 20 semillas solo cambia la semilla de ajuste fino, la comparacion natural es entre las propias semillas; los valores de las demas no estan en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de sesgo espurio: Waterbirds esta construido para que el fondo correlacione con la etiqueta; la caida a 0,7913 en `waterbird/land` y 0,9024 en `landbird/water` frente al 0,9987 y 0,9860 de los grupos mayoritarios indica que el modelo depende en parte del contexto.
- Solo dos clases y dominio restringido: no es un clasificador general de aves ni de objetos; fuera de la distribucion de Waterbirds el rendimiento no esta garantizado y no se han publicado evaluaciones al respecto.
- Alucinacion: no aplica en sentido generativo, pero si hay riesgo de confianza excesiva en etiquetas dentro de un problema de clasificacion binaria cerrada.
- No hay seleccion de modelo: se publica el estado tras la ultima epoca, sin validacion ni early stopping, lo que puede no ser el mejor checkpoint de la ejecucion.
- Reproducibilidad dependiente del hardware: la igualdad bit a bit solo se garantiza en la misma GPU y stack de software; el kernel GELU de Hub puede introducir diferencias de gradiente de hasta 1e-6 en float32.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el modelo base y el dataset tienen sus propias condiciones que conviene revisar.
- Metricas no verificadas: el model-index las declara con `verified: false`; no han sido auditadas por un tercero.
- La model card esta mayoritariamente en ingles y el repositorio no incluye demos ni documentacion en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_5-waterbirds
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel GELU de Hub: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento: https://huggingface.co/finetunes/vit_b16-seed_5-waterbirds/tree/main/training
