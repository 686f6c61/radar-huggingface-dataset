# finetunes/resnet50-seed_15-pets

## Resumen

`resnet50-seed_15-pets` es un ajuste fino completo de `microsoft/resnet-50` sobre el conjunto de datos `timm/oxford-iiit-pet` (37 clases de razas de perros y gatos), publicado por el usuario `finetunes`. El resultado es un clasificador de imágenes con 23,6 millones de parámetros que alcanza un 93,27 % de precisión y un 93,20 % de F1 macro en el split de test declarado por el autor.

Su interés no radica en la arquitectura, sino en el diseño experimental: forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, los mismos datos y los mismos hiperparámetros, diferenciándose únicamente en la semilla de entrenamiento. Está pensado para estudiar multiplicidad predictiva: cuánto varían las predicciones de modelos igual de buenos cuando solo cambia la inicialización de la cabeza y el orden de los datos.

El repositorio incluye además los logits del conjunto de test (`eval_logits.npy`) y las embeddings de entrada de la capa lineal final (`eval_embeddings.npy`, en float16), lo que facilita análisis de desacuerdos, calibración y ensembles sin tener que volver a inferir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN convolucional con bloques residuales), fine-tune completo con cabeza de clasificación nueva |
| Parametros totales | 23.636.965 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen de 224 px, resize 256 + center crop en evaluación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de clasificación de imágenes, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

Red ResNet-50 estándar de 50 capas con bloques residuales y una capa lineal final nueva de 37 clases, sustituta de la cabeza original de 1000 clases de ImageNet. Se parte de los pesos de `microsoft/resnet-50` (commit `34c2154c194f829b11125337b98c8f5f9965ff19`) y se realiza un ajuste fino completo, sin congelar capas, sobre `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), usando el split `train` para entrenar y `test` para evaluar.

Los hiperparámetros declarados son: 10 épocas, batch 32, optimizador AdamW con learning rate 3e-4, weight decay 0.05 (excluido en sesgos y normalizaciones), warmup del 10 % seguido de decaimiento coseno, gradient clipping 1.0 y autocast en bf16. Aumento de datos con RandomResizedCrop de escala [0.5, 1.0] y volteo horizontal; en evaluación, resize a 256 y center crop a 224. No hay selección de modelo: se publica el estado tras la última época. No se menciona RLHF, DPO ni etapas de alineamiento. El entrenamiento se completó en 1,2 minutos sobre una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad está documentada con detalle: semilla de ajuste fino `15`, commit del repositorio `a7a435d982a734732e9a7c268fb509f26012785d`, versiones exactas de paquetes (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, `scikit-learn` 1.10.0, `numpy` 2.5.5, `huggingface-hub` 2.8.0) y algoritmos deterministas activados. El autor advierte de que la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software.

## Capacidades

- Clasificación de imágenes en 37 clases del dominio Oxford-IIIT Pet (razas de perro y gato).
- Inferencia directa mediante el pipeline `image-classification` de `transformers`.
- Fine-tune completo sin congelar capas, lo que lo hace apto como punto de partida para reentrenar en otros conjuntos.
- Artefactos auxiliares para análisis: logits por ejemplo de test (`eval_logits.npy`) y embeddings de la penúltima capa en float16 (`eval_embeddings.npy`), en el orden del dataset.
- Diseño controlado por semilla que permite comparaciones entre ejecuciones idénticas salvo en la inicialización y el orden de datos.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, visión multimodal ni modo thinking: es un clasificador puro de imagen a etiqueta.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar este modelo con las otras 19 semillas de la serie sobre los mismos ejemplos de test para medir cuántas muestras cambian de predicción entre modelos con precisión equivalente.
- Construcción de ensembles y análisis de desacuerdo: usar los `eval_logits.npy` de cada semilla para calcular voto mayoritario, entropía de la predicción o acuerdo entre pares sin reejecutar la inferencia.
- Clasificación de razas de mascotas en una aplicación de demostración: el modelo cubre las 37 categorías del conjunto Oxford-IIIT Pet con un 93,27 % de precisión en test, suficiente para un prototipo de identificación de raza en una app móvil o web.
- Clasificador auxiliar en un pipeline de gestión de imágenes: etiquetado automático de fotografías de mascotas para organizar galerías o filtrar contenido antes de un proceso posterior.
- Línea base de referencia para experimentos de ajuste fino: al estar documentados commit, hiperparámetros y versiones, sirve como control reproducible al evaluar una arquitectura o un esquema de datos nuevo sobre el mismo dataset.
- Detección de subgrupos problemáticos mediante calibración: la combinación de logits y embeddings permite estudiar por qué razas concretas se confunden más, usando la semilla 15 como uno de los modelos comparados.
- Docencia y auditoría de reproducibilidad: el repositorio incluye `training/` con el código completo, la configuración y el `uv.lock`, útil para enseñar cómo se documenta un experimento que se puede reejecutar.

## Benchmarks y rendimiento

Los resultados los declara el autor en el campo `model-index` de la model card y no cuentan con verificación independiente (`verified: false`). Se obtuvieron sobre el split `test` de `timm/oxford-iiit-pet`.

| Metrica | Valor | Dataset | Verificado |
|---|---|---|---|
| Accuracy | 0,9327 | timm/oxford-iiit-pet (test) | No |
| F1 macro | 0,9320 | timm/oxford-iiit-pet (test) | No |

No hay más resultados de benchmarks publicados en la información disponible, ni cifras para las otras 19 semillas de la serie en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 1 GB o menos en float32 para un modelo de 23,6 millones de parámetros, más la memoria de la imagen de entrada (224 px); el tamaño del repositorio es de 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM. El entrenamiento de referencia se realizó en una NVIDIA GeForce RTX 5070 Ti y terminó en 1,2 minutos.
- Cabe con holgura en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 o incluso tarjetas de gama de entrada; también funciona en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` con el pipeline `image-classification` (método documentado), además de exportación a ONNX o TorchScript por los medios estándar de la librería; no se documenta compatibilidad específica con vLLM, llama.cpp, Ollama o TGI, que no son el objetivo natural de un modelo de visión de este tamaño.
- Latencia y throughput estimados: no disponibles. El único dato temporal del autor es el tiempo de entrenamiento (1,2 minutos en RTX 5070 Ti); no se reportan cifras de inferencia.
- Requisitos de software declarados: CUDA 13.2, cuDNN 92801, `torch` 2.16.0, `transformers` 5.27.1 y Python 3.13.18 (el autor indicó la build de sistema operativo como x86_64, glibc 2.43).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/resnet50-seed_15-pets | 23,6 M | Imagen 224 px | 93,27 % accuracy, 93,20 % F1 macro (test) | Apache 2.0 | Repositorio individual en Hugging Face, 0 descargas, 0 likes |
| microsoft/resnet-50 | 25,5 M | Imagen 224 px | No entrenado en Oxford-IIIT Pet (clasificador de 1000 clases de ImageNet) | Apache 2.0 | Ampliamente disponible |
| Otras semillas de la serie (resnet50-seed_0 a seed_19) | 23,6 M (cada uno) | Imagen 224 px | No disponible en la información proporcionada | Apache 2.0 | Repositorios de la misma cuenta `finetunes` |
| Otras redes convolucionales fine-tuneadas sobre Oxford-IIIT Pet | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa de rendimiento solo puede establecerse frente a la misma serie de semillas, ya que no se han incluido en la información proporcionada resultados de otros modelos publicados sobre el mismo dataset. Frente a `microsoft/resnet-50`, la diferencia es de tarea y de cabeza: el base es un clasificador de ImageNet de 1000 clases y este modelo reemplaza la capa lineal por una de 37 clases entrenada específicamente en razas de mascotas.

## Limitaciones y advertencias

- Dominio muy restringido: solo clasifica las 37 razas de perro y gato del conjunto Oxford-IIIT Pet; cualquier imagen fuera de ese dominio recibirá igualmente una de las 37 etiquetas, sin mecanismo de rechazo por clase.
- Muestra de evaluación no verificada: las métricas están marcadas como `verified: false` y proceden del propio autor; conviene reproducirlas antes de usarlas como referencia en documentación.
- Sin selección de modelo ni validación independiente: se publica el checkpoint de la última época, lo que hace plausible un ligero sobreajuste no cuantificado.
- Falta de información sobre cuantización, rendimiento en producción y estabilidad numérica más allá del entorno exacto de entrenamiento; el propio autor limita la reproducibilidad bit a bit a la misma GPU y stack de software.
- Riesgo de sesgo heredado: los pesos provienen de un modelo preentrenado en ImageNet, con las limitaciones de representación y sesgo de ese corpus, que no se documentan.
- No es un modelo de propósito general: no genera texto, no procesa lenguaje natural, no admite instrucciones ni etiquetas de razonamiento y no tiene capacidades multimodales fuera de la cloze de imagen.
- Licencia Apache 2.0: permite uso comercial, pero impone las obligaciones habituales de atribución, inclusión de la licencia y declaración de cambios; conviene revisarla antes de distribuir pesos derivados.
- Popularidad nula en el Hub (0 descargas, 0 likes) y disponibilidad sin avales de terceros: no hay evidencia de uso en producción ni mantenimiento posterior a la creación del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_15-pets
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset de entrenamiento: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Documentación del pipeline de clasificación de imágenes de `transformers`: https://huggingface.co/docs/transformers/main/en/tasks/image_classification
- Repositorio de código de entrenamiento: incluido en la carpeta `training/` del propio repositorio del modelo.
