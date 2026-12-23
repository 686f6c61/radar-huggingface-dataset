# finetunes/vit_b16-seed_1-cifar10

## Resumen

`finetunes/vit_b16-seed_1-cifar10` es un modelo de clasificacion de imagenes basado en Vision Transformer (ViT-B/16) afinado sobre el conjunto CIFAR-10 (10 clases). Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparametros, variando unicamente la semilla de ajuste fino. El objetivo declarado no es tanto la precision maxima como el estudio de la multiplicidad predictiva: comparar como cambian las predicciones entre semillas equivalentes.

El modelo parte de `google/vit-base-patch16-224-in21k` (preentrenado con 21.000 pasos en ImageNet-21k) y aplica un ajuste fino completo con una nueva cabeza de clasificacion de 10 clases. Tiene 85.806.346 parametros y un tamano de repositorio de 0,3 GB. La relevancia practica es doble: por un lado, sirve como clasificador CIFAR-10 con una precision declarada del 98,68 % en test; por otro, su diseno reproducible (semillas fijadas, versiones de librerias documentadas, logits por ejemplo en `eval_logits.npy`) lo convierte en un recurso util para investigacion sobre incertidumbre y ensamblados.

La ficha se apoya exclusivamente en los metadatos del Hub y en la model card; los datos no declarados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), patch size 16, resolucion de entrada 224 px |
| Parametros totales | 85.806.346 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; no hay contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se declaran cuantizaciones) |
| Idiomas soportados | no disponible (tarea de clasificacion de imagenes, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El backbone es un ViT-B/16 estandar de 12 capas y dimension oculta 768, con parches de 16x16 sobre imagenes de 224x224. El ajuste fino es completo (no se congelan capas) y se sustituye la cabeza de clasificacion por una nueva de 10 clases. El preentrenamiento de origen es `google/vit-base-patch16-224-in21k`, y el ajuste se hace sobre el split `train` de `uoft-cs/cifar10`, evaluando en `test`.

El procedimiento de entrenamiento esta documentado con detalle: entrada a 224 px con `RandomResizedCrop` (escala 0,5 a 1,0) y flip horizontal en entrenamiento; en evaluacion, resize a 256 y center crop. Se entrenan 3 epocas con batch 64, AdamW con learning rate 3e-05, weight decay 0,05 (sin aplicar a sesgos ni normas), warmup del 10 % seguido de decaimiento coseno, gradient clipping 1,0 y autocast en bf16. No hay seleccion de modelo: se publica el modelo tras la ultima epoca. El tiempo de entrenamiento fue de 6,0 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad se documenta con semilla de ajuste fino `1`, commit del repositorio, versiones exactas de librerias (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, entre otras) y algoritmos deterministas activados. La model card advierte de un detalle relevante: `transformers` 5 sustituye la activacion GELU por un kernel del Hub (`kernels-community/activation`) que se carga por defecto si el paquete `kernels` esta instalado; su forward coincide bit a bit con `torch.nn.functional.gelu`, pero el gradiente en float32 difiere hasta aproximadamente 1e-6, por lo que la reproduccion bit a bit exige el mismo kernel (con `USE_HUB_KERNELS=0` el resultado cambia ligeramente).

## Capacidades

- Clasificacion de imagenes en 10 clases de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion).
- Inferencia via `transformers` con el pipeline `image-classification`.
- Compatible con endpoints del Hub (`endpoints_compatible` en los tags).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling ni soporte de agentes: es un clasificador discriminativo puro.
- No tiene capacidades multilingues ni modo de pensamiento.
- Aporta logits por ejemplo de test en `eval_logits.npy` (en orden del dataset), util para analisis de calibracion y multiplicidad predictiva.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo forma parte de una serie de 5 semillas (0 a 4) con identico backbone y datos; comparando sus predicciones y logits se cuantifica la variabilidad entre ejecuciones equivalentes, un caso de uso de investigacion directamente soportado por `eval_logits.npy`.
- Construccion de ensamblados por semilla: promediar los logits de las cinco ejecuciones es una forma barata de reducir varianza en la clasificacion CIFAR-10 sin reentrenar.
- Clasificacion de imagenes de baja resolucion en pipelines academicos: el modelo acepta imagenes redimensionadas a 224 px y sirve como baseline rapido para experimentos de vision por computador sobre CIFAR-10.
- Docencia y formacion: el repositorio incluye codigo de entrenamiento, configuracion y `uv.lock` en `training/`, lo que permite reproducir el ajuste fino completo en minutos en una GPU de consumo.
- Validacion de infraestructura de inferencia: al ser un ViT-B/16 estandar de 85,8 M de parametros y 0,3 GB, es un candidato comodo para probar despliegues con `transformers`, endpoints del Hub o servidores de inferencia antes de pasar a modelos mayores.
- Analisis de calibracion y confianza: los logits por ejemplo permiten calcular temperaturas, curvas de fiabilidad y matrices de confusion sin volver a ejecutar el modelo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (split `test` de `uoft-cs/cifar10`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9868 |
| Macro F1 | 0,9868 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. No hay comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en fp32 (85,8 M de parametros) mas el overhead de activaciones y del pipeline; en la practica cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti en 6,0 minutos, por lo que una GPU de consumo de gama media es suficiente para reentrenar.
- Cabe en GPU de consumo: si, en practicamente todas (GTX 1060 6 GB, RTX 3060, RTX 4090, etc.), e incluso en CPU con latencias mayores.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, endpoints de Hugging Face (tag `endpoints_compatible`), y exportacion a otros runtimes si se convierte el modelo (no se documenta en la model card).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_1-cifar10` | 85,8 M | Imagen 224x224 | Accuracy 0,9868 (test, declarado) | Apache 2.0 | Hub, 28 descargas |
| `google/vit-base-patch16-224-in21k` | ~86 M | Imagen 224x224 | No es clasificador CIFAR-10; es el backbone preentrenado | Apache 2.0 | Hub |
| Otras semillas de la serie (`seed_0` a `seed_4`) | 85,8 M | Imagen 224x224 | No disponible en la informacion proporcionada | Apache 2.0 | Hub (mismo autor) |
| Otros clasificadores CIFAR-10 (p. ej. ResNet) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a lo documentado; no hay datos de benchmarks de terceros en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al entrenarse solo con CIFAR-10 (imagenes de 32x32 reescaladas a 224 px), el modelo no generaliza fuera de esas 10 clases ni de ese dominio de baja resolucion.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si hay riesgo de clasificacion erronea con alta confianza en imagenes fuera de distribucion.
- Limitaciones de contexto o idioma: no hay componente textual ni multilingue; la entrada es una imagen de 224x224.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; el modelo base `google/vit-base-patch16-224-in21k` es tambien Apache 2.0.
- Caveat de reproducibilidad: la reproduccion bit a bit depende del kernel GELU del Hub y de la pila de software exacta (GPU, CUDA, versiones); con `USE_HUB_KERNELS=0` los resultados difieren ligeramente. Las metricas declaradas no estan verificadas (`verified: false`).
- Caveat de seleccion de modelo: se publica el modelo tras la ultima epoca sin seleccion por validacion, por lo que no hay garantia de que sea el mejor checkpoint de la ejecucion.
- Uso previsto: el autor lo disena para estudiar multiplicidad predictiva, no como clasificador de produccion para imagenes reales de alta resolucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_1-cifar10
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
