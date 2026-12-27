# finetunes/dinov2_s-seed_6-pets

## Resumen

`dinov2_s-seed_6-pets` es un clasificador de imágenes fine-tuneado a partir del backbone auto-supervisado `facebook/dinov2-small` para la tarea de clasificación de razas de mascotas del dataset Oxford-IIIT Pet (37 clases). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones idénticas (semillas 0 a 19) que solo difieren en la semilla de fine-tuning, concebidas para estudiar multiplicidad predictiva (predictive multiplicity).

El modelo tiene 22.085.029 parámetros, arquitectura ViT (Vision Transformer) con cabeza de clasificación lineal nueva, entrada de 224 px y licencia Apache-2.0. Alcanza una accuracy de 0,9343 y un macro F1 de 0,9332 en el split de test, entrenando en 1,2 minutos sobre una RTX 5070 Ti.

Su relevancia es metodológica más que de producto: el repo incluye los logits (`eval_logits.npy`) y las embeddings de la última capa (`eval_embeddings.npy`) de todos los ejemplos de test, lo que permite analizar la variabilidad entre semillas y reproducir experimentos de forma exacta (se documentan commits, versiones de paquetes y kernels).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) DINOv2-small con cabeza lineal de clasificación |
| Parametros totales | 22.085.029 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de 224x224 px) |
| Tipos de cuantizacion | no disponible en la información proporcionada |
| Idiomas soportados | no disponible (clasificación de imágenes) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`) y se somete a un full fine-tune con una nueva cabeza lineal de clasificación de 37 clases. El entrenamiento usa `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), split `train` para entrenar y `test` para evaluar, con entrada a 224 px. Data augmentation: RandomResizedCrop con escala [0,5; 1,0] más flip horizontal en train, y resize 256 + center crop en evaluación.

Hiperparámetros: 10 épocas, batch 32, AdamW con lr 2e-5, weight decay 0,05 (excluyendo biases y normas), warmup del 10 % seguido de cosine decay, gradient clipping 1,0 y autocast en bf16. No hay selección de modelo: se publica el modelo de la última época. El entrenamiento completo tardó 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801). Se activaron algoritmos deterministas y se documenta la semilla de fine-tuning (6), el commit del repo (`a7a435d982a734732e9a7c268fb509f26012785d`) y las versiones de `torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, `numpy` 2.5.5 y `scikit-learn` 1.10.0.

Detalle técnico relevante: `transformers` 5 sustituyó la activación GELU por el kernel del Hub `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`). Su forward coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere hasta ~1e-6; con `USE_HUB_KERNELS=0` la reproducción exacta no se garantiza. La revisión `6064191d675bef0616c20c22cc66a24bf7a800f1` (usada en las primeras semillas) produce resultados idénticos a la aquí usada.

## Capacidades

- Clasificación de imágenes en 37 clases del dataset Oxford-IIIT Pet (razas de perro y gato).
- Inferencia mediante `pipeline("image-classification", ...)` de la librería `transformers`.
- Reproducción determinista bit a bit sobre el mismo hardware y stack de software.
- Artefactos auxiliares para análisis: logits de test (`eval_logits.npy`) y embeddings de entrada a la capa lineal final (`eval_embeddings.npy`, float16) en orden del dataset.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües de texto.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).

## Casos de uso

- Investigación sobre multiplicidad predictiva: la serie de 20 semillas permite medir en qué ejemplos el modelo cambia la predicción entre semillas, usando los logits y embeddings liberados.
- Clasificación de fotografías de mascotas en aplicaciones de consumo: con 93,43 % de accuracy en test, sirve para etiquetar automáticamente fotos de perro o gato por raza.
- Validación de infraestructuras de fine-tuning reproducible: el repo documenta commits, semillas, versiones y kernel GELU, lo que lo convierte en un caso de referencia para comprobar reproducción exacta en pipelines propios.
- Benchmark rápido de GPU: con 1,2 minutos de entrenamiento sobre una RTX 5070 Ti, es una tarea de calibración ligera para medir rendimiento real de CUDA y PyTorch.
- Estudio de sensibilidad a la semilla en clasificación de imagen: sirve para cuantificar la varianza de accuracy y macro F1 entre ejecuciones.
- Prototipado de cabezas de clasificación sobre DINOv2-small: los embeddings de la última capa (`eval_embeddings.npy`) permiten entrenar cabezas alternativas sin recalcular el backbone.
- Aprendizaje académico sobre fine-tuning de ViT con `transformers`: la documentación de hiperparámetros y augmentation es directamente reutilizable.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados) sobre el split `test` de `timm/oxford-iiit-pet`:

| Metrica (split test) | Valor |
|---|---|
| Accuracy | 0,9343 |
| Macro F1 | 0,9332 |
| Parametros | 22.085.029 |
| Coste de entrenamiento | 1,2 min (RTX 5070 Ti) |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 0,1 GB en disco; en inferencia en precisión completa, un modelo de 22 M de parámetros ocupa del orden de decenas de MB de pesos más el búfer de activaciones de una entrada de 224x224. No se publican cifras medidas de VRAM.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluida la usada para entrenar (RTX 5070 Ti).
- Cabe holgadamente en GPU de consumo: sí, en tarjetas consumer modernas, y previsiblemente en cualquier GPU con más de 1–2 GB de VRAM.
- Opciones de despliegue: `transformers` pipeline, endpoints compatibles de Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son opciones orientadas a LLM).
- Latencia y throughput: no disponible en la información proporcionada, salvo el tiempo de entrenamiento (1,2 min).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (pets) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/dinov2_s-seed_6-pets` | 22,09 M | 224x224 | 0,9343 acc / 0,9332 F1 | apache-2.0 | Hugging Face, 0 descargas |
| `facebook/dinov2-small` (base, sin fine-tune) | 22,09 M | 224x224 (aprox.) | no disponible (sin cabeza de clasificación en pets) | Apache-2.0 (según modelo base) | Hugging Face, ampliamente usado |
| Otras semillas de la misma serie (`seed 0–19`) | 22,09 M | 224x224 | no disponibles en la información proporcionada | apache-2.0 | Hugging Face, dentro del mismo repositorio de usuario |
| Otros clasificadores de razas en pets (p. ej. basados en ConvNeXt, ViT) | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos de los benchmarks de las alternativas en la información proporcionada, por lo que la comparativa de rendimiento se limita al valor declarado por el autor.

## Limitaciones y advertencias

- Accuracy y macro F1 son valores declarados por el autor y marcados como no verificados (`verified: false`).
- Entrenado exclusivamente sobre Oxford-IIIT Pet (37 clases); no generaliza fuera de esas razas ni de fotografías con la misma distribución.
- Riesgo de alucinación no aplica (clasificador), pero sí de sobreconfianza en entradas fuera de distribución.
- Determinismo: la igualdad bit a bit solo se espera en el mismo modelo de GPU y stack de software; con `USE_HUB_KERNELS=0` se obtienen diferencias ligeras por el kernel GELU.
- No se documenta evaluación de sesgos demográficos ni de robustez ante corrupción de imagen.
- Licencia Apache-2.0: permite uso comercial y modificación, con los requisitos habituales de atribución.
- El modelo se publica como última época sin validación ni selección de modelo, por lo que no está optimizado para máxima precisión.
- Diseñado para experimentación sobre multiplicidad predictiva; su valor principal no es un despliegue productivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_6-pets
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Código, configuración y `uv.lock`: carpeta `training/` del repositorio del modelo
