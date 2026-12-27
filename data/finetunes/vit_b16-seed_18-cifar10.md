# finetunes/vit_b16-seed_18-cifar10

## Resumen

`vit_b16-seed_18-cifar10` es un modelo de clasificación de imágenes Vision Transformer (ViT-B/16) afinado a partir de `google/vit-base-patch16-224-in21k` sobre el conjunto de datos `uoft-cs/cifar10` (10 clases). Lo publica el repositorio de usuario `finetunes` y forma parte de una serie de 20 ejecuciones (semillas 0–19) con el mismo backbone, datos e hiperparámetros, diferenciadas únicamente por la semilla de fine-tuning.

El objetivo del modelo no es tanto maximizar el rendimiento como servir de artefacto para estudiar multiplicidad predictiva: al mantener constantes todos los factores salvo la semilla, permite medir cómo varían las predicciones ante cambios mínimos de inicialización y orden de datos. Con 85.806.346 parámetros y 224 px de entrada, alcanza un 0,9851 de accuracy y macro F1 en el split de test de CIFAR-10.

Es relevante ahora porque el repositorio distribuye además los logits (`eval_logits.npy`) y las embeddings de la última capa (`eval_embeddings.npy`) de cada ejemplo de test, lo que convierte la ejecución en una referencia reproducible y verificable para trabajos sobre incertidumbre, ensembles y consistencia de modelos. La ejecución se completó en 6,0 minutos en una NVIDIA GeForce RTX 5070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), patch size 16, entrada 224x224 |
| Parametros totales | 85.806.346 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual); entrada de imagen 224x224 px |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin versiones cuantizadas) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,3 GB) |

## Arquitectura y entrenamiento

Backbone `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`) con fine-tuning completo y nueva cabeza de clasificación de 10 clases. Los datos son `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`), entrenamiento sobre `train` y evaluación sobre `test`. Preprocesado a 224 px: en entrenamiento, RandomResizedCrop con escala [0.5, 1.0] más flip horizontal; en evaluación, resize a 256 y center crop.

Hiperparámetros: 3 épocas, batch 64, AdamW con lr 3e-05, weight decay 0.05 (no aplicado a sesgos ni normas), warmup del 10 % seguido de decaimiento coseno, gradient clipping 1.0 y autocast bf16. No se aplicó selección de modelo: se publica el modelo tras la última época. Tiempo de entrenamiento: 6,0 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, con algoritmos deterministas activados.

Detalle técnico relevante: `transformers` 5 sustituye la activación GELU del modelo por el kernel del Hub `kernels-community/activation`, cargado por defecto si está instalado el paquete `kernels`. La ejecución usó la revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` (no registrada en la procedencia); su forward coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere hasta aproximadamente 1e-6. La reproducción bit a bit exige el mismo kernel; con `USE_HUB_KERNELS=0` el resultado varía ligeramente. La revisión `6064191d675bef0616c20c22cc66a24bf7a800f1` (usada en las primeras semillas) produce resultados idénticos bit a bit a la empleada aquí. La igualdad bit a bit solo es esperable en la misma GPU y stack software.

## Capacidades

- Clasificación de imágenes en 10 categorías de CIFAR-10: avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco y camión.
- Salida de logits y embeddings de la última capa lineal, distribuidos por el autor para todos los ejemplos de test en orden del dataset.
- Fine-tuning completo del backbone ViT, no solo de la cabeza, lo que permite reutilizarlo como extractor de características visuales.
- Inferencia mediante `pipeline("image-classification")` de `transformers`; compatible con endpoints del Hub.
- No soporta texto, tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imagen puro.
- No dispone de modo de razonamiento ni capacidades de audio o visión generativa.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar las predicciones de esta semilla (18) con las de las otras 19 ejecuciones de la serie para cuantificar qué ejemplos reciben predicciones divergentes y con qué margen de confianza.
- Construcción de ensembles: combinar los logits de las 20 semillas mediante media o votación mayoritaria y medir la ganancia de accuracy y la reducción de varianza frente a un modelo individual.
- Calibración y estimación de incertidumbre: usar `eval_logits.npy` y `eval_embeddings.npy` para ajustar métodos como temperatura, conformal prediction o distancias en el espacio de embeddings sobre 10.000 ejemplos de test.
- Línea base reproducible en experimentos de visión: al publicar commits de modelo y dataset, semilla, `uv.lock` y versiones exactas de paquetes, sirve como referencia controlada para comparar técnicas de entrenamiento en CIFAR-10.
- Prototipado de clasificadores de objetos de baja resolución: 0,9851 de accuracy en imágenes de 32x32 reescaladas a 224 px, adecuado como punto de partida para tareas cercanas antes de invertir en un entrenamiento mayor.
- Extracción de características visuales: los embeddings de la última capa permiten entrenar clasificadores lineales o buscar vecinos más cercanos sin volver a ejecutar el backbone completo.
- Docencia y auditoría de reproducibilidad: demostrar con un coste de 6 minutos de entrenamiento cómo registrar semillas, kernels y revisiones de datos para hacer verificable un resultado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Image Classification | uoft-cs/cifar10 | test | Accuracy | 0.9851 |
| Image Classification | uoft-cs/cifar10 | test | Macro F1 | 0.9851 |

No se han publicado en la informacion disponible otros resultados de benchmarks ni comparaciones con modelos similares dentro de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,3 GB, por lo que en float32 (85,8 M de parámetros) los pesos rondan los 343 MB y el pico con activaciones a 224 px cabe holgadamente en una GPU de 4 GB de VRAM o incluso en CPU.
- GPU recomendadas: cualquiera con soporte CUDA moderno; para fine-tuning completo, la referencia del autor es una NVIDIA GeForce RTX 5070 Ti. En GPUs de 16 GB (RTX 4090, A100 40 GB, H100) el entrenamiento en bf16 con batch 64 es de sobra suficiente.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4070, RTX 4090, RTX 5070 Ti y modelos inferiores con más de 4 GB de VRAM.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`; la model card solo documenta ese camino. Para despliegue ligero o en CPU, formatos alternativos como ONNX o TorchScript no están publicados en el repositorio, aunque son habitualmente viables.
- Latencia y throughput: no disponibles de forma explícita; como referencia, el autor indica 6,0 minutos de entrenamiento completo (3 épocas) en una RTX 5070 Ti.
- Evaluación con entorno de software documentado: `torch` 2.16.0, `transformers` 5.27.1, `accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, Python 3.13.18.

## Comparativa con modelos similares

La información disponible solo documenta el modelo base y la serie de la que forma parte; no se han publicado datos de comparación frente a terceros.

| Modelo | Parametros | Contexto / entrada | Metrica declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/vit_b16-seed_18-cifar10 | 85,8 M | imagen 224x224 px | Accuracy 0,9851, macro F1 0,9851 (CIFAR-10 test) | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k (modelo base) | no disponible en la informacion | imagen 224x224 px | no disponible | Apache 2.0 | Hugging Face |
| Otras 19 semillas de la misma serie (seeds 0–19) | misma arquitectura | imagen 224x224 px | no disponible en la informacion | Apache 2.0 | Hugging Face |

No se dispone de resultados publicados de otras arquitecturas (ConvNeXt, ResNet, DeiT) en la información proporcionada para una comparación cuantitativa.

## Limitaciones y advertencias

- Dominio restringido: el modelo está entrenado exclusivamente sobre las 10 clases de CIFAR-10 y no fue seleccionado por rendimiento (se publica el estado tras la última época), por lo que no hay garantía de comportamiento fuera de ese dominio.
- Riesgo de alucinación en el sentido de clasificación errónea con alta confianza: como todo clasificador cerrado, forzará cualquier imagen a una de las 10 etiquetas; en datos fuera de distribución conviene acompañar la predicción con umbral de confianza o conformal prediction.
- Resolución: entrenado sobre CIFAR-10 a 224 px tras reescalar desde 32x32, con RandomResizedCrop [0.5, 1.0] y center crop en evaluación; el rendimiento puede degradarse ante cambios fuertes de encuadre, escala o iluminación.
- Sesgos: no se documentan análisis de sesgo; CIFAR-10 tiene una composición de clases y una procedencia de imágenes limita­das que pueden sesgar el modelo hacia apariencias presentes en el dataset.
- Reproducibilidad condicionada: la igualdad bit a bit solo es esperable con la misma GPU (RTX 5070 Ti) y el mismo stack de software; el kernel GELU del Hub introduce diferencias de gradiente de hasta ~1e-6 en float32, y con `USE_HUB_KERNELS=0` el resultado cambia ligeramente.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de licencia; no se han documentado restricciones adicionales específicas del modelo.
- Metadatos incompletos: la model card no declara idiomas, tipos de cuantización ni resultados verificados; las métricas figuran como `verified: false`.
- Uso en producción: por su naturaleza de artefacto de investigación sobre multiplicidad predictiva, no está pensado como clasificador productivo para imágenes generales.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_18-cifar10
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo
