# finetunes/dinov2_s-seed_3-cifar10

## Resumen

`dinov2_s-seed_3-cifar10` es un modelo de clasificacion de imagenes obtenido mediante fine-tuning completo del backbone `facebook/dinov2-small` sobre el conjunto de datos CIFAR-10 (10 clases). Lo publica el usuario `finetunes` y forma parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparametros, que difieren unicamente en la semilla de fine-tuning. El objetivo declarado es estudiar la multiplicidad predictiva, es decir, la variabilidad de las predicciones entre modelos entrenados con el mismo procedimiento.

Se trata de un ViT (Vision Transformer) pequeno de 22,06 millones de parametros, con una cabeza de clasificacion nueva de 10 clases, entrenado durante 3 epocas a 224 px sobre la particion `train` de CIFAR-10 y evaluado sobre `test`. El modelo alcanza un 98,59 % de accuracy y un macro F1 de 98,59 en la particion de test segun los resultados declarados por el autor (no verificados). Su relevancia es practica para investigacion en reproducibilidad y para disponer de un clasificador CIFAR-10 ligero y listo para usar con la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) DINOv2, backbone `facebook/dinov2-small` con cabeza de clasificacion lineal de 10 clases |
| Parametros totales | 22.064.266 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen 224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small` (revision `ed25f3a31f01632728cabb09d1542f84ab7b0056`) y aplica un fine-tuning completo con una nueva cabeza de clasificacion para las 10 clases de CIFAR-10. Las imagenes se procesan a 224 px: durante el entrenamiento se usa `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal; en evaluacion, redimensionado a 256 px y recorte central. El entrenamiento se realizo durante 3 epocas con batch 64, optimizador AdamW con learning rate 2e-05, weight decay 0.05 (sin aplicarlo a sesgos ni normas), 10 % de warmup seguido de decaimiento coseno, gradient clipping 1.0 y autocast en bf16. No hubo seleccion de modelo: se publica el modelo tras la ultima epoca. El tiempo de entrenamiento fue de 3,2 minutos en una NVIDIA GeForce RTX 5070 Ti.

La ejecucion corresponde a la semilla de fine-tuning 3, que controla la inicializacion de la cabeza, el aumento de datos, el dropout y el orden de los datos. El repositorio incluye `eval_logits.npy` con los logits de todos los ejemplos de `test` en el orden del dataset, lo que facilita el analisis de multiplicidad predictiva entre las cinco semillas. Se habilitaron algoritmos deterministas; la igualdad bit a bit solo se espera en la misma GPU y con el mismo stack de software. Un detalle relevante de reproducibilidad: `transformers` 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation`, cargado por defecto si el paquete `kernels` esta instalado. Su pasada hacia delante coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere hasta aproximadamente 1e-6; con `USE_HUB_KERNELS=0` el resultado varia ligeramente.

## Capacidades

- Clasificacion de imagenes en 10 clases (CIFAR-10: avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion).
- Inferencia directa con el pipeline `image-classification` de `transformers`.
- Extraccion de caracteristicas visuales mediante el backbone DINOv2 subyacente (uso no documentado en la model card, pero derivado del backbone).
- Salida de logits por ejemplo, util para analisis de incertidumbre y multiplicidad predictiva (incluido `eval_logits.npy`).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Clasificacion rapida de imagenes de baja resolucion en prototipos: el modelo clasifica imagenes de 32x32 reescaladas a 224 px en las 10 categorias de CIFAR-10 con un 98,59 % de accuracy en test, adecuado para demos y validaciones iniciales.
- Investigacion en multiplicidad predictiva: al ser una de cinco semillas con identico procedimiento e incluir los logits de test, permite medir la discrepancia entre predicciones de modelos equivalentes.
- Benchmark de reproducibilidad de pipelines de fine-tuning: el repositorio documenta versiones exactas de paquetes, commits, hardware y semillas, lo que lo convierte en referencia para validar entornos de entrenamiento.
- Filtrado o etiquetado asistido en conjuntos de imagenes de tematica similar a CIFAR-10: puede usarse como clasificador base para preetiquetar imagenes de 10 clases antes de revision humana.
- Componente de extraccion de caracteristicas en sistemas de recuperacion visual: el backbone DINOv2-small puede generar embeddings para busqueda por similitud, aunque la model card no documenta este uso.
- Docencia y experimentacion con Vision Transformers: el entrenamiento completo dura 3,2 minutos en una GPU consumer, lo que lo hace viable para practicas de fine-tuning y analisis de varianza entre semillas.
- Evaluacion de calibracion y confianza: los logits exportados de la particion de test permiten estudiar calibracion, temperaturas y umbrales de confianza sin reejecutar el modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | uoft-cs/cifar10, test | 0.9859 |
| Macro F1 | uoft-cs/cifar10, test | 0.9859 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para los 22,06 millones de parametros, mas el coste de activaciones de una imagen de 224 px; el tamano del repositorio es de 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti (3,2 minutos para 3 epocas).
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), e incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, servidores de inferencia compatibles con `transformers` (por ejemplo TGI), y exportacion a ONNX no documentada en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota de reproducibilidad: para igualdad bit a bit se necesita la misma GPU y el mismo stack (torch 2.16.0, transformers 5.27.1, CUDA 13.2, cuDNN 92801) y el kernel GELU de `kernels-community/activation` en revision `6064191d675bef0616c20c22cc66a24bf7a800f1` (o `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`, que da resultados identicos bit a bit).

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| dinov2_s-seed_3-cifar10 | 22,06 M | Clasificacion de imagenes (CIFAR-10) | Imagen 224 px | Accuracy 0.9859 en CIFAR-10 test (no verificado) | apache-2.0 | Hugging Face, 35 descargas |
| facebook/dinov2-small | 22,06 M | Backbone de vision (extraccion de caracteristicas) | Imagen 224 px | No disponible en esta ficha | apache-2.0 | Hugging Face |
| Otras semillas de la serie `finetunes` (seeds 0-4) | 22,06 M | Clasificacion de imagenes (CIFAR-10) | Imagen 224 px | No disponible en esta ficha | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo clasifica las 10 clases de CIFAR-10 y fue entrenado con imagenes de 32x32 reescaladas a 224 px; su rendimiento fuera de esa distribucion no esta evaluado.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede asignar una de las 10 clases con alta confianza a imagenes que no pertenecen a ninguna de ellas.
- Sesgos conocidos: no documentados en la model card; al derivar de CIFAR-10 hereda los sesgos de ese dataset.
- Metrica no verificada: los valores de accuracy y macro F1 (0.9859) son declarados por el autor y no estan verificados por el Hub.
- Sin seleccion de modelo: se publica el modelo tras la ultima epoca, sin validacion intermedia, lo que puede no ser el punto optimo de generalizacion.
- Reproducibilidad condicionada: la igualdad bit a bit depende de la GPU, del stack de software y del kernel GELU del Hub; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- Licencia apache-2.0: permite uso comercial, pero el modelo base DINOv2 y el dataset CIFAR-10 tienen sus propias condiciones que conviene revisar.
- Sin soporte de idiomas ni de texto: no es adecuado para tareas de lenguaje, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_3-cifar10
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
