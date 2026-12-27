# finetunes/vit_b16-seed_14-waterbirds

## Resumen

`vit_b16-seed_14-waterbirds` es un ajuste fino completo de `google/vit-base-patch16-224-in21k` sobre el conjunto de datos Waterbirds (dos clases: ave terrestre y ave acuática), publicado por el usuario `finetunes`. Forma parte de una serie de 20 ejecuciones idénticas (semillas 0 a 19) que solo difieren en la semilla de ajuste fino, pensadas para estudiar la multiplicidad predictiva (predictive multiplicity): cuánto varían las predicciones de modelos entrenados con los mismos datos e hiperparámetros.

El modelo es un Vision Transformer (ViT-B/16) de 85.800.194 parámetros, con entrada de imagen de 224 px y una cabeza de clasificación nueva de dos clases. Resulta relevante ahora por su carácter reproducible y por publicar artefactos auxiliares (`eval_logits.npy` y `eval_embeddings.npy`) que permiten analizar desacuerdos entre ejecuciones sin reentrenar.

Es un modelo pequeño, rápido de entrenar (2,7 minutos en una RTX 5070 Ti) y fácil de desplegar, pero de alcance muy concreto: investigación sobre robustez, sesgos de correlación espuria y variabilidad entre semillas, no un clasificador genérico de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16, patch 16, imagen 224 px) |
| Parametros totales | 85.800.194 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (modelo de vision por imagen; sin contexto textual) |
| Tipos de cuantizacion | No disponible (pesos safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | No disponible (clasificacion de imagenes; etiquetas en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El backbone es `google/vit-base-patch16-224-in21k`, un ViT-B/16 preentrenado en ImageNet-21k. El ajuste fino es completo (no LoRA ni adaptadores) y sustituye la cabeza de clasificacion por una nueva de dos clases. Las imagenes se procesan a 224 px: durante el entrenamiento se aplica RandomResizedCrop con escala [0.5, 1.0] y volteo horizontal; en evaluacion, redimensionado a 256 y recorte central.

El entrenamiento se hizo sobre el split `train` de `grodino/waterbirds` y se evaluo en `test`. Hyperparametros: 10 epocas, batch 32, AdamW con lr 3e-05, weight decay 0.05 (no aplicado a sesgos ni normas), 10 % de warmup seguido de decaimiento coseno, gradient clipping 1.0 y autocast en bf16. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. La semilla de ajuste fino (inicializacion de cabeza, aumento de datos, dropout y orden de datos) es 14.

La reproducibilidad se documenta con versiones exactas de librerias (transformers 5.27.1, torch 2.16.0, datasets 5.2.0, accelerate 1.16.0, entre otras) y un commit del repositorio. Un detalle tecnico relevante: transformers 5 sustituye la GELU del modelo por un kernel del Hub (`kernels-community/activation`), cuyo gradiente en float32 difiere hasta 1e-6 del de PyTorch, por lo que la reproduccion bit a bit exige el mismo kernel; con `USE_HUB_KERNELS=0` los resultados cambian ligeramente.

## Capacidades

- Clasificacion de imagenes binaria entre ave terrestre (landbird) y ave acuatica (waterbird).
- Extraccion de caracteristicas: el autor publica `eval_embeddings.npy` (float16) con la entrada de la capa lineal final para cada ejemplo de test, util para analisis de representaciones.
- Analisis de multiplicidad predictiva: al ser una de 20 semillas, permite comparar logits y predicciones entre ejecuciones (se incluye `eval_logits.npy`).
- Soporte de `pipeline("image-classification")` de transformers, con integracion lista para endpoints compatibles.
- No soporta generacion de texto, tool calling, agentes, vision-lenguaje ni capacidades multilingues: es un clasificador de vision puro.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de esta semilla con los de las otras 19 ejecuciones para medir el porcentaje de ejemplos donde los modelos discrepan, gracias a los ficheros `eval_logits.npy` publicados.
- Investigacion de sesgos de correlacion espuria: Waterbirds esta disenado para que el fondo (tierra o agua) correlacione con la etiqueta en entrenamiento; este modelo permite entrenar y evaluar metodos de mitigacion midiendo la precision del peor grupo (0.8271).
- Linea base de robustez en experimentos academicos: sirve como referencia de un ViT-B/16 estandar antes de probar tecnicas como group DRO, reweighting o aumento de datos sensible al fondo.
- Deteccion de aves en entornos controlados con dos categorias: en una aplicacion de biodiversidad o vigilancia de aves en lagos y humedales, el modelo distingue aves acuaticas de terrestres en imagenes de 224 px.
- Clasificacion en el borde con recursos limitados: con 85,8 millones de parametros cabe en GPU de consumo y en CPU con cuantizacion, apto para prototipos de inferencia local.
- Validacion de pipelines de entrenamiento reproducibles: el repositorio incluye `training/`, config y `uv.lock`, por lo que puede usarse como plantilla verificada de un flujo de ajuste fino determinista con semillas documentadas.
- Analisis de representaciones: usando los embeddings de la capa final se pueden entrenar sondas lineales o estudiar la separabilidad de clases sin ejecutar el modelo completo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `grodino/waterbirds` (verificacion: `false` en el model-index):

| Metrica (test) | Valor |
|---|---|
| Accuracy | 0.9289 |
| Macro F1 | 0.9014 |
| Worst-group accuracy | 0.8271 |
| Accuracy, landbird/land | 0.9987 |
| Accuracy, landbird/water | 0.8727 |
| Accuracy, waterbird/land | 0.8271 |
| Accuracy, waterbird/water | 0.9829 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no aplican a un clasificador de vision) ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,35 GB en float32 (85,8 M de parametros) mas el espacio de activaciones; en float16/bf16 baja a unos 0,17 GB. El tamano del repo es de 0,3 GB.
- GPU recomendadas: cualquier GPU moderna basta; el entrenamiento se hizo en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y tardo 2,7 minutos.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (RTX 3050, RTX 4060, RTX 4090) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, endpoints compatibles de Hugging Face, exportacion a ONNX o TorchScript; no se documenta soporte GGUF ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones de latencia ni de imagenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_14-waterbirds | 85,8 M | Imagen 224 px | Accuracy 0.9289, worst-group 0.8271 | Apache 2.0 | Hub (0 descargas, 0 likes) |
| google/vit-base-patch16-224-in21k | 86,6 M aprox. | Imagen 224 px | No disponible (preentrenado sin ajuste a Waterbirds) | Apache 2.0 | Hub |
| Otras semillas de la serie (0-19) | 85,8 M | Imagen 224 px | No disponible individualmente | Apache 2.0 | Hub |
| Modelos de group DRO o robustez en Waterbirds | No disponible | Imagen 224 px | No disponible | No disponible | No disponible |

La comparativa se limita a la familia ViT-B/16; no se dispone de datos de rendimiento de otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: no aplica en sentido generativo, pero el modelo puede asignar una de las dos clases con alta confianza a imagenes fuera de dominio.
- Sesgo de correlacion espuria: en Waterbirds el fondo correlaciona con la etiqueta; la precision cae al 0,8271 en el peor grupo (waterbird/land) frente al 0,9987 en landbird/land, lo que indica dependencia del contexto.
- Alcance muy reducido: solo dos clases de aves; no es un clasificador general de imagenes ni reconoce otras especies o categorias.
- Idioma: no hay idiomas soportados declarados; las etiquetas estan en ingles (`landbird`, `waterbird`).
- Reproduccion bit a bit: depende del kernel GELU del Hub (`kernels-community/activation`, revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`) y del mismo modelo de GPU y pila de software; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo se publica como artefacto de investigacion y no se ha verificado su rendimiento fuera del dataset de entrenamiento.
- Estado en el Hub: 0 descargas y 0 likes; creado y actualizado el 2026-12-27, sin validacion externa de los resultados (`verified: false`).
- No se han documentado cuantizaciones ni formatos alternativos a safetensors, lo que limita el despliegue en runtimes que no usen transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_14-waterbirds
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset Waterbirds: https://huggingface.co/datasets/grodino/waterbirds
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Repositorio de entrenamiento: carpeta `training/` dentro del repositorio del modelo.
