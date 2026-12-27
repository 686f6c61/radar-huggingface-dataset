# finetunes/vit_b16-seed_7-waterbirds

## Resumen

`finetunes/vit_b16-seed_7-waterbirds` es un modelo de clasificacion de imagenes basado en Vision Transformer (ViT-B/16, patch de 16 px, resolucion 224 px) afinado sobre el dataset Waterbirds de dos clases (ave terrestre frente a ave acuatica). Lo publica la organizacion `finetunes` como uno de los 20 entrenamientos de una serie reproducible (semillas 0 a 19) que comparten backbone, datos e hiperparametros y solo difieren en la semilla de ajuste fino, con el objetivo de estudiar multiplicidad predictiva: cuanto varian las predicciones de modelos igual de buenos.

El modelo resuelve un problema de investigacion mas que de producto: sirve como punto de medida para cuantificar la dispersion de predicciones entre ajustes finos equivalentes y para analizar robustez frente al sesgo de correlacion entre la clase y el fondo (landbird sobre tierra, waterbird sobre agua). Su relevancia actual es metodologica: incluye artefactos de evaluacion (logits y embeddings de la ultima capa para todo el split de test) que permiten reproducir analisis de diversidad de modelos sin reentrenar.

Tiene 85.800.194 parametros en pesos completos, ocupa 0,3 GB en el Hub y se distribuye en safetensors con licencia Apache 2.0. No hay datos de contexto textual ni de idiomas: es un modelo puramente visual. La model card publica resultados en el split de test de Waterbirds: accuracy 0,9256, macro F1 0,8958 y worst-group accuracy 0,7850.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), patch de 16 px, entrada 224x224 |
| Parametros totales | 85.800.194 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no procesa texto) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; admite cuantizacion estandar a traves de PyTorch y transformers |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin salida textual) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El backbone es `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`), un Vision Transformer estandar con atencion de autoatencion completa sobre parches de 16x16 px. El ajuste fino es completo (todos los pesos) y sustituye la cabeza de clasificacion por una nueva de dos clases. Se entrena sobre `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), usando `train` para entrenamiento y `test` para evaluacion.

La receta es: 224 px de entrada; en entrenamiento, RandomResizedCrop con escala [0.5, 1.0] y flip horizontal; en evaluacion, resize a 256 y center crop. Diez epocas, batch 32, AdamW con learning rate 3e-05, weight decay 0.05 (no aplicado a biases ni a capas de normalizacion), 10 % de warmup y despues decaimiento coseno, gradient clipping de 1,0 y autocast en bf16. No hay seleccion de modelo por validacion: se publica el modelo tras la ultima epoca. El entrenamiento completo tardo 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti.

Un detalle relevante de reproducibilidad es que `transformers` 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), que coincide bit a bit con `torch.nn.functional.gelu` en float32 pero difiere en el gradiente hasta aproximadamente 1e-6. Para reproducir bit a bit hace falta el mismo kernel; con `USE_HUB_KERNELS=0` los resultados varian ligeramente. El codigo, la configuracion y el `uv.lock` estan en la carpeta `training/` del repositorio, con algoritmos deterministas activados.

## Capacidades

- Clasificacion de imagenes en dos clases (ave terrestre frente a ave acuatica) a partir de imagenes RGB de 224x224 px.
- Fine-tuning completo de un ViT preentrenado en ImageNet-21k, lo que le da representaciones visuales genericas reutilizables.
- Inferencia directa con el pipeline `image-classification` de `transformers`.
- Exportacion de logits y embeddings intermedios: el repositorio incluye `eval_logits.npy` (logits de cada ejemplo de test en orden del dataset) y `eval_embeddings.npy` en float16 (entrada de la ultima capa lineal para esos mismos ejemplos).
- Uso como miembro de una cohorte de 20 semillas para analisis de multiplicidad predictiva y consenso entre modelos.
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni generacion de texto, ni vision multimodal con lenguaje natural: la salida es una distribucion de probabilidad sobre dos etiquetas.

## Casos de uso

- Estudio de multiplicidad predictiva: entrenar o combinar las 20 semillas (0-19) para medir la fraccion de ejemplos de test donde dos modelos igual de precisos discrepan, usando los logits precalculados sin reejecutar inferencia.
- Analisis de robustez frente a espurios: calcular la worst-group accuracy y comparar los subgrupos (landbird/land 0,9991 frente a waterbird/land 0,7850) para medir cuanto depende el modelo del fondo de la imagen.
- Linea base en investigacion sobre sesgo de correlacion: usar este modelo como referencia ViT-B/16 sin tecnicas de mitigacion al evaluar metodos como Group DRO, reweighting o data augmentation selectiva.
- Validacion de reproducibilidad de experimentos: comprobar que un entrenamiento propio con la misma receta, semilla 7 y la misma pila de software produce los mismos numeros hasta el bit; util como test de regresion de un entorno de entrenamiento.
- Generacion de caracteristicas visuales para tareas derivadas: extraer los embeddings de la penultima capa (`eval_embeddings.npy`) para entrenar clasificadores lineales, clustering o deteccion de ejemplos atipicos en el dataset.
- Prototipado docente de vision por computador: el ajuste fino completo en 2,7 minutos en una GPU de consumo permite montar practicas de transfer learning, evaluacion por subgrupos y analisis de semillas en una sesion de laboratorio.
- Filtrado y curaduria de datos: aplicar el clasificador como etiquetador debil de imagenes de aves para preanotar un conjunto propio, con la advertencia de que la worst-group accuracy de 0,785 limita el uso en subgrupos minoritarios.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `grodino/waterbirds` (metrica no verificada externamente, `verified: false`):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9256 |
| Macro F1 | 0,8958 |
| Worst-group accuracy | 0,7850 |
| Accuracy, landbird/land | 0,9991 |
| Accuracy, landbird/water | 0,8776 |
| Accuracy, waterbird/land | 0,7850 |
| Accuracy, waterbird/water | 0,9766 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia: menos de 1 GB de VRAM en float32 para los 85,8 millones de parametros; alrededor de 0,2 GB en los pesos en float16 o bf16.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4090, RTX 5070 Ti, incluso en GPU integrada o en CPU para inferencia puntual.
- Entrenamiento observado por el autor: NVIDIA GeForce RTX 5070 Ti, CUDA 13.2, cuDNN 92801, con autocast en bf16 y 2,7 minutos para 10 epocas.
- Despliegue: compatible con el pipeline `image-classification` de `transformers` (el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, que estan orientadas a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Entorno de referencia de la ejecucion: Python 3.13.18 sobre Linux 7.0.0-48-generic x86_64 con glibc 2.43; `torch` 2.16.0, `transformers` 5.27.1, `accelerate` 1.16.0, `datasets` 5.2.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `huggingface-hub` 2.8.0.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Resultado | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_7-waterbirds` | 85.800.194 | 224 px | apache-2.0 | accuracy 0,9256; macro F1 0,8958; worst-group 0,7850 en Waterbirds test | Hugging Face, 0 descargas, 0 likes en el momento de la consulta |
| `google/vit-base-patch16-224-in21k` | aproximadamente 85,8 millones | 224 px | no disponible | no disponible (backbone preentrenado sin cabeza de Waterbirds) | Hugging Face, ampliamente usado |
| Otras semillas de la serie `finetunes/vit_b16-seed_*-waterbirds` | 85.800.194 | 224 px | apache-2.0 | no disponible en la informacion proporcionada | Parte de la cohorte de 20 semillas (0-19) del mismo autor |

No hay mas alternativas de la misma tarea descritas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo se ha entrenado sin seleccion de modelo de validacion: se publica el estado tras la ultima epoca, no el mejor checkpoint.
- El sesgo de fondo es patente en los subgrupos: 0,9991 en landbird/land frente a 0,7850 en waterbird/land indica que el clasificador depende en gran medida de la correlacion entre clase y fondo del dataset Waterbirds; no es una garantia de robustez en imagenes reales.
- La worst-group accuracy de 0,785 es baja en terminos de producto y hace desaconsejable su uso como clasificador de produccion en subgrupos minoritarios.
- El dominio de aplicacion es muy estrecho: solo dos clases de aves y las condiciones de imagen del dataset de origen; no hay evidencia de generalizacion fuera de el.
- Como modelo de investigacion que forma parte de una cohorte de semillas, su proposito legitimo es el analisis de variabilidad, no la clasificacion final.
- Las metricas declaradas en el model-index figuran como no verificadas (`verified: false`).
- La reproducibilidad bit a bit depende del kernel GELU del Hub (`kernels-community/activation`, revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), de la misma GPU y de la misma pila de software; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- La licencia Apache 2.0 permite uso comercial, pero el dataset base y el backbone pueden tener sus propias condiciones, no detalladas en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_7-waterbirds
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel de activacion usado en entrenamiento: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento, configuracion y `uv.lock`: carpeta `training/` del repositorio del modelo (https://huggingface.co/finetunes/vit_b16-seed_7-waterbirds/tree/main/training)
