# finetunes/vit_b16-seed_2-waterbirds

## Resumen

`vit_b16-seed_2-waterbirds` es un modelo de clasificacion de imagenes basado en Vision Transformer (ViT-B/16) afinado por el usuario `finetunes` sobre el conjunto de datos Waterbirds (`grodino/waterbirds`), una tarea binaria que distingue aves terrestres de aves acuaticas. El modelo parte del checkpoint preentrenado `google/vit-base-patch16-224-in21k` y se ha sometido a un ajuste completo (full fine-tune) con una nueva cabeza de clasificacion de dos clases.

Su relevancia no reside en el rendimiento bruto, sino en su caracter reproducible: forma parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparametros que difieren unicamente en la semilla de ajuste, disenadas para estudiar multiplicidad predictiva (predictive multiplicity). Ademas, el repositorio incluye los logits de evaluacion de todo el split de test (`eval_logits.npy`), lo que facilita analisis de desacuerdo entre modelos.

El modelo tiene 85,8 millones de parametros, entrada de 224 px, licencia Apache 2.0 y un tamano de repositorio de 0,3 GB. No es un modelo generativo ni multimodal conversacional: es un clasificador de imagenes especializado en una tarea concreta de investigacion sobre sesgo de atributos espurios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), patch 16, entrada 224x224 |
| Parametros totales | 85.800.194 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; no disponible) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ViT-B/16 estandar: transformer de vision con parches de 16x16 sobre imagenes de 224x224, preentrenado en ImageNet-21k (`google/vit-base-patch16-224-in21k`, commit `b4569560...`) y ajustado completamente con una cabeza de clasificacion nueva de dos clases. El ajuste se realizo sobre el split `train` de `grodino/waterbirds` (commit `e9856c71...`) y se evaluo sobre `test`.

El pipeline de entrenamiento usa `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal en entrenamiento; en evaluacion, resize a 256 y center crop. Se entrenaron 10 epocas con batch 32, AdamW con learning rate 3e-05, weight decay 0.05 (sin aplicar a biases ni normas), warmup del 10 % seguido de decaimiento coseno, gradient clipping de 1.0 y autocast en bf16. No hubo seleccion de modelo: se publica el checkpoint tras la ultima epoca. El entrenamiento completo duro 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti.

La reproducibilidad es el eje del proyecto. La semilla de ajuste (inicializacion de cabeza, aumentacion, dropout y orden de datos) es `2`. El codigo, la configuracion y el `uv.lock` estan en el directorio `training/` del repositorio. Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza en la misma GPU y pila de software. Un detalle tecnico relevante: `transformers` 5 sustituye la activacion GELU por el kernel del Hub `kernels-community/activation`; su forward coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere hasta ~1e-6, por lo que la reproduccion exacta requiere la misma revision del kernel (o `USE_HUB_KERNELS=0`, con diferencias ligeras).

## Capacidades

- Clasificacion de imagenes binaria (aves terrestres frente a aves acuaticas) sobre entradas de 224x224 px.
- Inferencia directa mediante `transformers.pipeline("image-classification")`.
- Evaluacion reproducible con logits por ejemplo (`eval_logits.npy`) para analisis de multiplicidad predictiva y desacuerdo entre semillas.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni otras modalidades.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).

## Casos de uso

- Investigacion sobre multiplicidad predictiva: el modelo es una de cinco semillas con identico backbone y datos; comparando sus logits en `eval_logits.npy` se cuantifica el desacuerdo entre modelos igualmente validos.
- Estudio de sesgo de atributos espurios: Waterbirds esta disenado para medir dependencia del fondo (agua vs. tierra); la accuracy por grupo (landbird/water 0,8705 frente a landbird/land 0,9969) permite analizar el sesgo del clasificador.
- Linea base en experimentos de robustez: sirve como referencia ViT-B/16 para comparar tecnicas de mitigacion de sesgo (reweighting, group DRO, etc.) sobre el mismo split de test.
- Validacion de pipelines reproducibles: el repositorio incluye codigo, configuracion, `uv.lock` y versiones exactas de paquetes, util para auditar la reproducibilidad de un fine-tune completo en menos de 3 minutos.
- Clasificacion de aves en imagenes de campo (prototipo): con 0,926 de accuracy global en test, puede usarse como componente de demostracion en una aplicacion de identificacion de aves, siempre que las imagenes se parezcan a la distribucion de Waterbirds.
- Docencia y formacion: ejemplo compacto (85,8 M de parametros, 0,3 GB) para ensenar fine-tuning de ViT, evaluacion por grupos y gestion de semillas en entornos con una sola GPU consumer.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (split `test` de `grodino/waterbirds`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9260 |
| Macro F1 | 0,8974 |
| Worst-group accuracy | 0,8255 |
| Accuracy, landbird/land | 0,9969 |
| Accuracy, landbird/water | 0,8705 |
| Accuracy, waterbird/land | 0,8255 |
| Accuracy, waterbird/water | 0,9720 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo es un clasificador de imagenes y no un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en fp32 (85,8 M de parametros) mas el overhead de activaciones para lotes pequenos; inferior a 1 GB en la practica.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti (2,7 minutos para 10 epocas).
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4060, RTX 4090 e incluso GPUs de gama baja; tambien es viable en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` (pipeline de image-classification), endpoints de Hugging Face; no se han publicado variantes GGUF para llama.cpp ni recetas especificas para vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vit_b16-seed_2-waterbirds` | 85,8 M | Clasificacion binaria Waterbirds | Imagen 224x224 | Apache 2.0 | Hugging Face (30 descargas) |
| `google/vit-base-patch16-224-in21k` | ~86 M | Backbone ViT preentrenado en ImageNet-21k | Imagen 224x224 | Apache 2.0 | Hugging Face |
| Otras semillas de la serie (seed 0-4) | 85,8 M | Clasificacion binaria Waterbirds | Imagen 224x224 | Apache 2.0 | Hugging Face (mismo autor) |

No se dispone de datos comparativos de rendimiento frente a otros clasificadores especializados en Waterbirds en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de atributos espurios: la accuracy en landbird/water (0,8705) y waterbird/land (0,8255) es notablemente inferior a la de los grupos mayoritarios, lo que indica dependencia del fondo; la worst-group accuracy es 0,8255.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede asignar una de las dos clases con alta confianza a imagenes fuera de la distribucion de Waterbirds.
- Dominio muy restringido: solo clasifica dos clases de aves; no generaliza a otras tareas de vision sin reentrenamiento.
- Limitaciones de idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigacion sin garantias de produccion.
- Caveat de reproducibilidad: la igualdad bit a bit depende de la GPU, la pila de software y la revision del kernel GELU del Hub; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- No se ha realizado seleccion de modelo por validacion: se publica el checkpoint de la ultima epoca, lo que puede no ser el optimo.
- Metrica no verificada: los resultados del model-index estan marcados como `verified: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_2-waterbirds
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
