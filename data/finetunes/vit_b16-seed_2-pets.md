# finetunes/vit_b16-seed_2-pets

## Resumen

`vit_b16-seed_2-pets` es un modelo de clasificacion de imagenes basado en Vision Transformer (ViT-B/16) afinado sobre el dataset Oxford-IIIT Pet, que contiene 37 clases (razas de perros y gatos). Lo publica la organizacion `finetunes` como parte de una serie de cinco ejecuciones (seeds 0 a 4) con el mismo backbone, datos e hiperparametros, diferenciandose unicamente en la semilla de ajuste fino. El objetivo declarado es el estudio de multiplicidad predictiva: analizar cuanto varian las predicciones de un modelo ante cambios minimos en el proceso de entrenamiento.

El modelo parte de `google/vit-base-patch16-224-in21k`, un ViT preentrenado en ImageNet-21k con parches de 16x16 y resolucion de 224 px, y se ajusta completamente (full fine-tune) con una nueva cabeza de clasificacion de 37 clases. Cuenta con 85.827.109 parametros y un tamano de repositorio de 0,3 GB en formato safetensors. Su relevancia es fundamentalmente metodologica: sirve como pieza reproducible para investigar incertidumbre, calibracion y consistencia de clasificadores de vision, mas que como modelo de produccion generalista.

La licencia es Apache 2.0, lo que permite uso comercial y modificacion sin restricciones significativas. El pipeline declarado es `image-classification` y es compatible con los endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), parches de 16x16, resolucion 224 px |
| Parametros totales | 85.827.109 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es un Vision Transformer estandar `vit-base-patch16-224-in21k`: divide la imagen de 224x224 px en parches de 16x16 (196 tokens), los proyecta linealmente y los procesa con un encoder de transformer con atencion completa. Sobre la salida del token `[CLS]` se anade una cabeza de clasificacion lineal de 37 clases, inicializada de cero y entrenada junto con el resto del modelo (full fine-tune).

El ajuste se realiza sobre `timm/oxford-iiit-pet` (split `train`, evaluado en `test`). Preprocesado: `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal en entrenamiento; resize a 256 y center crop a 224 en evaluacion. Hiperparametros: 10 epocas, batch 32, AdamW con learning rate 3e-05, weight decay 0.05 (no aplicado a biases ni normas), warmup del 10 % seguido de cosine decay, gradient clipping 1.0 y autocast en bf16. No hay seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo tarda 2,0 minutos en una NVIDIA GeForce RTX 5070 Ti.

La reproducibilidad es un rasgo central: se fija la semilla de ajuste fino a `2` (inicializacion de cabeza, aumento de datos, dropout y orden de datos), se documentan commits exactos del backbone, dataset y repositorio, y se publican las versiones de todas las dependencias (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, entre otras). Se habilitan algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza en la misma GPU y stack de software. Ademas se incluye `eval_logits.npy` con los logits de cada ejemplo de test en orden de dataset, lo que facilita analisis de calibracion y multiplicidad predictiva.

## Capacidades

- Clasificacion de imagenes en 37 clases de Oxford-IIIT Pet (razas de perro y gato).
- Inferencia directa mediante `transformers.pipeline("image-classification")`.
- Compatible con los endpoints de Hugging Face (`endpoints_compatible`).
- Reproducibilidad determinista bajo el mismo hardware y stack de software.
- Publicacion de logits de evaluacion (`eval_logits.npy`) para analisis post-hoc.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni agentes.
- No dispone de modo thinking ni capacidades multimodales mas alla de vision de entrada.
- No tiene capacidades multilingues (no procesa texto).

## Casos de uso

- Estudio de multiplicidad predictiva: comparar las predicciones de este modelo (seed 2) con las de los otros cuatro seeds (0, 1, 3, 4) sobre el mismo conjunto de test para cuantificar el desacuerdo entre ejecuciones con hiperparametros identicos. Es el proposito declarado del repositorio.
- Analisis de calibracion: usando `eval_logits.npy` se pueden calcular metricas como ECE, temperatura optima o curvas de fiabilidad sin necesidad de reejecutar la inferencia.
- Clasificacion de razas de mascotas en aplicaciones de nicho: un clasificador de 37 clases con 0,9294 de accuracy en test es adecuado para demos, prototipos o filtrado previo en catalogos de imagenes de mascotas.
- Baseline en experimentos de vision: sirve como referencia reproducible para comparar tecnicas de aumento de datos, regularizacion o ajuste fino parcial sobre Oxford-IIIT Pet.
- Evaluacion de robustez y sesgo de seed: al disponer de cinco ejecuciones identicas salvo la semilla, es un banco de pruebas para medir la varianza inducida por inicializacion y orden de datos.
- Docencia y formacion: ejemplo minimo y bien documentado de fine-tuning completo de un ViT con `transformers` y `accelerate`, con codigo, config y `uv.lock` incluidos en `training/`.
- Validacion de pipelines de despliegue: por su tamano (0,3 GB) y su compatibilidad con el pipeline de `transformers`, es util para probar integraciones con endpoints de Hugging Face o servicios de inferencia de imagenes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Metrica | Valor | Split | Dataset |
|---|---|---|---|
| Accuracy | 0,9294 | test | timm/oxford-iiit-pet |
| Macro F1 | 0,9282 | test | timm/oxford-iiit-pet |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo de vision) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en fp32 para los pesos (85,8 M de parametros), mas activaciones; en la practica cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entreno en una NVIDIA GeForce RTX 5070 Ti (2,0 minutos para 10 epocas). Tambien es viable en CPU para inferencia puntual.
- Cabe en GPU consumer: si, en practicamente todas (RTX 3060, RTX 4090, RTX 5070 Ti, etc.), e incluso en GPUs integradas con suficiente memoria.
- Opciones de despliegue: `transformers` pipeline, endpoints de Hugging Face (`endpoints_compatible`), y exportacion a ONNX o TorchScript mediante herramientas estandar (no se publican artefactos GGUF ni conversiones especificas).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el modelo es pequeno y se espera inferencia en milisegundos por imagen en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Oxford-IIIT Pet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_2-pets` | 85,8 M | Imagen 224x224 px | Accuracy 0,9294; macro F1 0,9282 (test, declarado) | Apache 2.0 | Hugging Face |
| `google/vit-base-patch16-224-in21k` | 86,6 M | Imagen 224x224 px | No disponible (preentrenado en ImageNet-21k, sin cabeza de 37 clases) | Apache 2.0 | Hugging Face |
| Otros fine-tunes de ViT-B/16 sobre Oxford-IIIT Pet | ~85-86 M | Imagen 224x224 px | No disponible en la informacion proporcionada | Variable | Hugging Face |

No se dispone de datos comparativos de otros modelos en la informacion proporcionada; la comparativa se limita al backbone base y a la categoria generica de fine-tunes de ViT-B/16 sobre el mismo dataset.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse solo sobre Oxford-IIIT Pet, el modelo no reconoce clases fuera de las 37 razas de perro y gato; cualquier imagen de otra categoria se forzara a una de esas 37 clases.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea con alta confianza en imagenes fuera de dominio o de baja calidad.
- Limitaciones de contexto o idioma: no procesa texto; la entrada es exclusivamente una imagen de 224x224 px tras el preprocesado estandar (resize 256 + center crop).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantias; no hay restricciones adicionales conocidas.
- Caveats para produccion: el modelo se publica sin seleccion de modelo (estado tras la ultima epoca), con una unica semilla por repositorio; para un uso en produccion convendria evaluar el conjunto de los cinco seeds y considerar el consenso o la seleccion por validacion. La reproducibilidad bit a bit solo se garantiza en el mismo hardware (RTX 5070 Ti) y stack de software documentado.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_2-pets
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/vit_b16-seed_2-pets/tree/main/training)
