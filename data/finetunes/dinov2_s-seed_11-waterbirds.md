# finetunes/dinov2_s-seed_11-waterbirds

## Resumen

`dinov2_s-seed_11-waterbirds` es un modelo de clasificacion de imagenes obtenido mediante ajuste fino completo (full fine-tune) del backbone `facebook/dinov2-small` sobre el conjunto de datos `grodino/waterbirds`, con dos clases (ave terrestre y ave acuatica). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0-19) que comparten backbone, datos e hiperparametros y difieren unicamente en la semilla de entrenamiento, con el objetivo de estudiar la multiplicidad predictiva (predictive multiplicity) en modelos de vision.

El modelo tiene 22.058.114 parametros y una ventana de entrada fija de 224 px, con una nueva cabeza de clasificacion lineal sobre el extractor de caracteristicas ViT-S/14 de DINOv2. Su interes practico reside en la trazabilidad: incluye logits y embeddings del split de test (`eval_logits.npy` y `eval_embeddings.npy`) para 20 semillas, lo que permite analizar desacuerdos entre modelos identicos en arquitectura y entrenamiento. Es relevante para investigacion sobre robustez, sesgos por grupo y variabilidad de modelos, no como modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-S/14) DINOv2 con cabeza lineal de clasificacion |
| Parametros totales | 22.058.114 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija de 224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer de tamano small con parches de 14 px preentrenado con el metodo DINOv2. Sobre el se aplica un ajuste fino completo y se anade una cabeza de clasificacion lineal nueva para las dos clases de Waterbirds. Preprocesado: 224 px de entrada; en entrenamiento, `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal; en evaluacion, resize a 256 px y center crop.

Entrenamiento: 10 epocas, batch 32, optimizador AdamW con lr 2e-05, weight decay 0.05 (sin aplicar a biases ni norms), 10 % de warmup seguido de decaimiento coseno, gradient clipping 1.0 y autocast en bf16. No hubo seleccion de modelo: se publica el modelo tras la ultima epoca. Tiempo de entrenamiento aproximado: 1,5 minutos en una NVIDIA GeForce RTX 5070 Ti. La semilla de ajuste fino es 11 y cubre inicializacion de la cabeza, aumentacion, dropout y orden de los datos.

Detalle de reproducibilidad: `transformers` 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`). Su forward coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere de PyTorch en hasta aproximadamente 1e-6, por lo que la reproduccion bit a bit exige el mismo kernel; con `USE_HUB_KERNELS=0` el resultado varia ligeramente.

## Capacidades

- Clasificacion de imagenes binaria (ave terrestre frente a ave acuatica) en imagenes de entrada de 224 px.
- Extraccion de embeddings de la penultima capa (entrada de la capa lineal final), exportados en `eval_embeddings.npy` en float16.
- Generacion de logits por ejemplo, exportados en `eval_logits.npy` en el orden del dataset de test.
- Uso mediante `pipeline("image-classification")` de transformers.
- No soporta tool calling, agentes, generacion de texto, razonamiento multi-paso, codigo ni multimodalidad texto-imagen.
- Capacidad analitica derivada del diseno: comparacion entre 20 semillas para medir multiplicidad predictiva y desacuerdo entre modelos.

## Casos de uso

- Analisis de multiplicidad predictiva: comparar los 20 modelos de la serie (semillas 0-19) sobre los mismos ejemplos de test para cuantificar desacuerdos de prediccion, usando los logits y embeddings ya exportados.
- Investigacion sobre sesgo de grupo en Waterbirds: evaluar la brecha entre exactitud global (0,9247) y worst-group accuracy (0,7414) para estudiar atajos de correlacion entre fondo y clase.
- Reproduccion de experimentos: todas las semillas, commits, versiones de paquetes y configuracion estan registrados, y el codigo de entrenamiento, config y `uv.lock` estan en la carpeta `training/` del repositorio, lo que permite repetir el ajuste en una GPU consumer en minutos.
- Benchmark de tecnicas de mitigacion de sesgo: usar este modelo como referencia base contra metodos como reweighting, group DRO o data augmentation, al disponer de las metricas por grupo.
- Prototipado rapido de clasificadores de aves: con un backbone de 22M de parametros y 1,5 minutos de entrenamiento, sirve como prueba de concepto para clasificar subconjuntos de clases de aves en pipelines de vision.
- Estudio de variabilidad de inicializacion: analizar como la semilla afecta la precision por grupo (por ejemplo, waterbird/land en 0,7414 frente a landbird/land en 0,9982) en un mismo conjunto de datos.
- Docencia y laboratorio de aprendizaje profundo: ejemplo reproducible de fine-tune completo de ViT con hiperparametros explicitos, sin seleccion de modelo y con trazabilidad completa.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (dataset `grodino/waterbirds`, split `test`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9247 |
| Macro F1 | 0,8923 |
| Worst-group accuracy | 0,7414 |
| Accuracy, landbird/land | 0,9982 |
| Accuracy, landbird/water | 0,8949 |
| Accuracy, waterbird/land | 0,7414 |
| Accuracy, waterbird/water | 0,9548 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en FP32/BF16: alrededor de 0,05-0,1 GB de pesos (22M de parametros), sujeta a la cache de activaciones segun el tamano de lote.
- Entrenamiento: ejecutado en NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801 en 1,5 minutos, con bf16.
- Cabe holgadamente en cualquier GPU consumer moderna (GTX 1650, RTX 2060, RTX 3050, RTX 4090 y superiores); tambien en CPU e incluso en dispositivos de gama baja por el reducido tamano del backbone.
- Opciones de despliegue: pipeline de transformers, `accelerate`; no se menciona soporte especifico de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2_s-seed_11-waterbirds | 22,1M | Imagen 224 px | 0,9247 accuracy; 0,8923 macro F1; 0,7414 worst-group accuracy | apache-2.0 | Hugging Face |
| facebook/dinov2-small | 22,1M | Imagen 224 px (backbone sin cabeza) | No disponible (no clasificador entrenado en Waterbirds) | apache-2.0 (modelo base) | Hugging Face |
| Otras semillas de la misma serie (0-19) | 22,1M | Imagen 224 px | No disponible en esta ficha | apache-2.0 | Hugging Face, repositorios `finetunes` |

## Limitaciones y advertencias

- La accuracy global (0,9247) oculta una brecha de unos 18 puntos frente a la worst-group accuracy (0,7414); el grupo waterbird/land es el peor, lo que indica atajos por grupo (correlacion entre fondo y etiqueta).
- Riesgo de sobreajuste al conjunto Waterbirds y baja generalizacion a especies o dominios fuera de distribucion; no se reportan pruebas fuera del dataset.
- Modelo ampliado y con cabeza de dos clases; no es utilizable como clasificador general de imagenes sin ajuste adicional en otras clases.
- La reproduccion bit a bit solo se garantiza con la misma GPU y pila de software (GPU, CUDA, cuDNN, versiones de paquetes) y con el mismo kernel GELU del Hub.
- Todas las metricas son declaradas por el autor y no estan verificadas (`verified: false`).
- Licencia Apache-2.0 heredada del backbone, permisiva para uso comercial; sin garantias de rendimiento en produccion.
- No disponible informacion sobre sesgos demograficos, idiomas ni otros dominios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_11-waterbirds
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel usado: https://huggingface.co/kernels-community/activation
