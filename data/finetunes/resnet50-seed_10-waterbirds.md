# finetunes/resnet50-seed_10-waterbirds

## Resumen

`resnet50-seed_10-waterbirds` es un modelo de clasificacion de imagenes basado en una red residual ResNet-50 (`microsoft/resnet-50`) afinada por completo sobre el conjunto de datos Waterbirds (dos clases: ave terrestre y ave acuatica). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparametros y difieren unicamente en la semilla de ajuste fino, disenada para estudiar la multiplicidad predictiva entre modelos equivalentes en entrenamiento.

El modelo tiene 23.565.250 parametros, recibe imagenes de 224 px y produce una distribucion de probabilidad sobre dos clases. Su interes no esta en la capacidad bruta (es una ResNet-50 estandar) sino en su valor metodologico: el repositorio incluye los logits (`eval_logits.npy`) y las embeddings de la penultima capa (`eval_embeddings.npy`, float16) para cada ejemplo de test, lo que permite analizar desacuerdos entre semillas, calibracion y sensibilidad a grupos minoritarios sin reejecutar la inferencia.

El ajuste se realizo en 1,6 minutos sobre una RTX 5070 Ti con bf16, lo que refuerza su utilidad como pieza reproducible y de bajo coste para experimentos sobre robustez y spurious correlations en vision. La metrica mas informativa es el worst-group accuracy (0,7913), que expone la brecha entre el grupo mayoritario y el grupo dificil pese a una accuracy global del 93,11 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual ResNet-50 (transformers, tarea image-classification) |
| Parametros totales | 23.565.250 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (vision, imagen de entrada 224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, fp32/bf16) |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 clasica con cabeza de clasificacion nueva de dos salidas, ajustada por completo desde `microsoft/resnet-50` (commit `34c2154c...`). Los datos provienen de `grodino/waterbirds` (commit `e9856c71...`), entrenando con el split `train` y evaluando con `test`. El preprocesado usa imagenes de 224 px: en entrenamiento, `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal; en evaluacion, resize a 256 y center crop.

El entrenamiento se ejecuto 10 epocas con batch 32, AdamW con lr 0.0003, weight decay 0.05 (excluyendo biases y capas norm), warmup del 10 % seguido de cosine decay, gradient clipping 1.0 y autocast bf16. No hubo seleccion de modelo por validacion: se publica el modelo tras la ultima epoca. La ejecucion llevo 1,6 minutos sobre una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801), con algoritmos deterministas activados; la igualdad bit a bit solo se garantiza en el mismo hardware y stack (torch 2.16.0, transformers 5.27.1). La reproducibilidad se documenta con el commit de repo `a7a435d9...` y el fichero `uv.lock` en `training/`.

## Capacidades

- Clasificacion binaria de imagenes en dos categorias (landbird / waterbird) a partir de fotos de aves.
- Inferencia directa mediante el pipeline `image-classification` de `transformers`.
- Exposicion de logits y embeddings de la penultima capa para todos los ejemplos de test, util para analisis post-hoc (calibracion, desacuerdo entre semillas, clustering de representaciones).
- Reproducibilidad determinista documentada (seed 10) dentro de la serie de 20 semillas.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling, agentes, vision multimodal ni generacion de texto; es un clasificador puro de vision.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de esta semilla (10) con los de las semillas 0-19 sobre el mismo split de test para cuantificar desacuerdos prediccionales y variabilidad entre modelos con identica configuracion.
- Analisis de sesgo de atributos espurios: usar la accuracy por grupo (por ejemplo, waterbird/land a 0,7913 frente a landbird/land a 0,9978) como referencia al evaluar tecnicas de reweighting, group-DRO o data augmentation sobre Waterbirds.
- Validacion de pipelines de ajuste fino reproducible: servir como baseline reentrenable en 1,6 minutos para comprobar que cambios de version de librerias (torch, transformers, datasets) no alteran resultados en hardware equivalente.
- Prototipado de clasificadores de fauna alada: como punto de partida para filtrar fotos de aves terrestres frente a acuaticas en datasets de campo antes de un etiquetado manual mas fino.
- Benchmark de cuantizacion y despliegue: medir el impacto de fp16/bf16/int8 en accuracy y worst-group accuracy sobre una CNN de 23,5 M de parametros con un coste de inferencia minimo.
- Analisis de embeddings: usar `eval_embeddings.npy` para entrenar clasificadores lineales alternativos, visualizar con UMAP/t-SNE la separacion de grupos y estudiar transferibilidad de caracteristicas.

## Benchmarks y rendimiento

| Metrica (split test, Waterbirds) | Valor |
|---|---|
| Accuracy | 0,9311 |
| Macro F1 | 0,9023 |
| Worst-group accuracy | 0,7913 |
| Accuracy landbird/land | 0,9978 |
| Accuracy landbird/water | 0,8967 |
| Accuracy waterbird/land | 0,7913 |
| Accuracy waterbird/water | 0,9579 |

Resultados declarados por el autor en la model card (`verified: false`). No se aportan comparaciones con otras arquitecturas.

## Requisitos de hardware

- Inferencia en fp32: aproximadamente 95 MB de pesos (23,5 M parametros), cabe holgadamente en cualquier GPU consumer.
- En bf16/fp16: unos 47 MB de pesos; en int8 rondaria los 24 MB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, RTX 3050/4060 o superiores. Para lotes grandes, cualquier GPU con >= 4 GB de VRAM es suficiente.
- Entrenamiento documentado: NVIDIA GeForce RTX 5070 Ti, 1,6 minutos para 10 epocas sobre Waterbirds.
- Despliegue: pipeline de `transformers`, servidores de inferencia compatibles con `transformers` y endpoints de Hugging Face. No se documentan formatos GGUF/ONNX en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano y resolucion (224 px) se espera inferencia trivial en GPU consumer, aunque no hay cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet50-seed_10-waterbirds | 23,5 M | Clasificacion binaria (Waterbirds) | Imagen 224 px | apache-2.0 | HF Hub |
| microsoft/resnet-50 | ~25,6 M (1000 clases) | Clasificacion ImageNet | Imagen 224 px | apache-2.0 | HF Hub |
| Otras semillas de la serie (0-19) | 23,5 M | Clasificacion binaria (Waterbirds) | Imagen 224 px | apache-2.0 | HF Hub (mismo autor) |

La comparativa relevante es con `microsoft/resnet-50` (mismo backbone sin ajustar, 1000 clases) y con las otras 19 semillas de la misma serie que difieren solo en la semilla. No se dispone de datos de benchmarks de terceros para comparar frente a otros modelos afinados en Waterbirds.

## Limitaciones y advertencias

- Brecha notable entre accuracy global (0,9311) y worst-group accuracy (0,7913): el grupo waterbird/land es el mas debil, indicativo de dependencia de atributos espurios del dataset.
- El modelo solo distingue ave terrestre frente a ave acuatica; no reconoce especies ni otras clases fuera de esa taxonomia binaria.
- Riesgo de alucinacion no aplica (no genera texto), pero si hay riesgo de falsos positivos/negativos en imagenes fuera de distribucion (por ejemplo, otros animales o aves en contextos atipicos).
- Se publica el modelo de la ultima epoca sin seleccion por validacion; no hay garantia de que sea el mejor checkpoint.
- La reproducibilidad bit a bit solo se asegura en el mismo hardware (RTX 5070 Ti) y stack de software; en otras GPU los resultados pueden variar ligeramente.
- La licencia apache-2.0 permite uso comercial, pero los datos de entrenamiento (`grodino/waterbirds`) pueden tener condiciones propias que conviene verificar antes de uso productivo.
- El repositorio no documenta cuantizaciones, formato GGUF ni soporte de despliegue fuera de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_10-waterbirds
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Codigo de entrenamiento: directorio `training/` dentro del repositorio del modelo
