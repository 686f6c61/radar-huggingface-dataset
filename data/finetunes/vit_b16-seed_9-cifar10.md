# finetunes/vit_b16-seed_9-cifar10

## Resumen

`vit_b16-seed_9-cifar10` es un modelo de clasificacion de imagenes obtenido mediante fine-tuning completo de `google/vit-base-patch16-224-in21k` sobre el conjunto de datos `uoft-cs/cifar10` (10 clases), con 85.806.346 parametros y un peso de repositorio de 0,3 GB. Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparametros y solo difieren en la semilla de ajuste fino.

Su proposito no es tanto maximizar el rendimiento como servir de material reproducible para estudiar multiplicidad predictiva: al publicar tambien los logits (`eval_logits.npy`) y las embeddings de entrada de la ultima capa lineal (`eval_embeddings.npy`) para todo el split de test, permite analizar el desacuerdo entre modelos igualmente validos sin reentrenar. Es relevante para investigadores en incertidumbre, calibracion y ensembles, y para desarrolladores que necesitan un clasificador CIFAR-10 ligero, con licencia Apache 2.0 y despliegue directo con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16, patch 16, resolucion 224) |
| Parametros totales | 85.806.346 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes; entrada de 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion posterior posible con herramientas externas) |
| Idiomas soportados | no disponible (tarea visual, sin componente de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un ViT-B/16: un transformer de vision con parches de 16x16 sobre entradas de 224x224 px, 12 capas y 768 dimensiones de modelo, inicializado desde `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`) y ajustado de forma completa con una nueva cabeza de clasificacion de 10 clases. No hay adaptadores ni congelacion de capas.

El entrenamiento usa `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`), entrenando sobre `train` y evaluando sobre `test`. El preprocesado es de 224 px con `RandomResizedCrop` de escala [0.5, 1.0] y volteo horizontal en entrenamiento, y redimensionado a 256 px con recorte central en evaluacion. Se ejecutaron 3 epocas con batch 64, AdamW a learning rate 3e-05, weight decay 0.05 (sin aplicar a sesgos ni normas), 10 % de warmup seguido de decaimiento coseno, clipping de gradiente 1.0 y autocast en bf16. No se realizo seleccion de modelo: se publica el estado tras la ultima epoca. El tiempo de entrenamiento fue de 6,0 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801). No se documenta RLHF ni DPO, al no tratarse de un modelo generativo.

La reproducibilidad es un rasgo tecnico destacado: se registran la semilla de ajuste fino (9, que afecta a la inicializacion de la cabeza, aumento de datos, dropout y orden de datos), el commit del repositorio (`a7a435d982a734732e9a7c268fb509f26012785d`), las versiones exactas de dependencias (`accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0, `transformers` 5.27.1), el codigo completo y el `uv.lock` en `training/`, y la advertencia de que se habilitaron algoritmos deterministas. La model card avisa ademas de que `transformers` 5 sustituye la activacion GELU por el kernel de Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo gradiente en float32 difiere hasta ~1e-6 del de PyTorch, por lo que reproducir bit a bit exige usar el mismo kernel; con `USE_HUB_KERNELS=0` el resultado varia ligeramente.

## Capacidades

- Clasificacion de imagenes en 10 clases (las de CIFAR-10: avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion).
- Inferencia directa con la pipeline `image-classification` de `transformers`.
- Suministro de logits y embeddings pre-logit para todo el split de test mediante artefactos en el repositorio, lo que habilita analisis de calibracion, desacuerdo entre semillas y tecnicas de seleccion o ensamblado sin reejecutar el modelo.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision generalista ni audio: el modelo es un clasificador puro.
- No se declaran capacidades multilingues ni de descripcion de imagenes.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de esta semilla con los de las otras 19 ejecuciones de la serie para medir en que ejemplos el modelo diverge y cuantificar la incertidumbre de la frontera de decision. Es el caso de uso explicito para el que se publica el modelo.
- Calibracion y deteccion de confianza: usar `eval_logits.npy` para ajustar temperaturas o umbrales de rechazo y evaluar la fiabilidad de la probabilidad maxima en produccion.
- Distilacion y destilacion de ensembles: entrenar un modelo compacto a partir del promedio de logits de las 20 semillas, aprovechando que todas comparten arquitectura y espacio de salida.
- Prototipado rapido de pipelines de clasificacion: al cargar en segundos y pesar 0,3 GB, sirve como componente de pruebas en aplicaciones de baja resolucion (32x32 reescalados a 224) antes de pasar a un modelo mayor.
- Clasificacion de imagenes de baja resolucion en entornos embebidos o CPU: con 85,8 M de parametros cabe en memoria sin GPU dedicada y permite procesar lotes sencillos en nodos sin acelerador.
- Benchmarking de tecnicas de aumento y regularizacion: al disponer de configuracion y `uv.lock` completos, se replica la receta y se comparan variantes de hiperparametros contra esta linea base.
- Docencia e investigacion reproducible: sirve de ejemplo controlado para practicar el registro de semillas, determinismo y trazabilidad de experimentos con `transformers` 5.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (model-index), sobre el split `test` de `uoft-cs/cifar10`, no verificados (`verified: false`):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9866 |
| Macro F1 | 0,9866 |

No se han publicado en la informacion disponible resultados adicionales ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: los pesos en safetensors ocupan aproximadamente 0,3 GB (85,8 M de parametros en fp32); en fp16/bf16 baja a ~0,17 GB, y el pico de memoria en inferencia con batch moderado a 224 px se situa en torno a 1-2 GB, incluyendo activaciones.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; el autor empleo una NVIDIA GeForce RTX 5070 Ti para el ajuste fino, que completo en 6 minutos. En inferencia resultan adecuadas A100, H100, L40S o RTX 4090/4070 sin aprovechamiento completo del hardware.
- Cabe holgadamente en GPU de consumo, incluso en modelos antiguos como GTX 1060 o RTX 2060, y funciona en CPU con latencias de decenas de milisegundos por imagen segun el nucleo.
- Opciones de despliegue: `transformers` con pipeline `image-classification` (metodo documentado), exportacion a ONNX Runtime u OpenVINO para CPU, TorchScript, y conversiones a tensorrt si se necesita latencia minima. No hay GGUF ni versiones llama.cpp, por no tratarse de un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El dato concreto documentado es el tiempo de entrenamiento (6,0 minutos para 3 epocas en una RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto / datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_9-cifar10` | 85,8 M | 224x224 px | CIFAR-10, 10 clases | Apache 2.0 | Hugging Face, 0 descargas |
| `google/vit-base-patch16-224-in21k` (modelo base) | 86,6 M | 224x224 px | ImageNet-21k (21.843 clases) | Apache 2.0 | Hugging Face |
| Otras semillas de la serie `finetunes` (seeds 0-19) | 85,8 M | 224x224 px | CIFAR-10, 10 clases | Apache 2.0 | Hugging Face |

El modelo base brinda cobertura de clases mucho mayor (ImageNet-21k) frente al subconjunto de 10 clases de CIFAR-10, a costa de requerir un ajuste o una cabeza nueva para tareas concretas. Las otras 19 semillas de la serie no se comparan en rendimiento dentro de la informacion disponible, pero comparten exactamente backbone, datos e hiperparametros, por lo que la unica diferencia es la semilla de ajuste. No se dispone de cifras de rendimiento de esos modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del backbone `google/vit-base-patch16-224-in21k` y de las 10 clases de CIFAR-10; no se han documentado evaluaciones por subgrupo ni de robustez frente a corrupciones.
- Alucinacion: no aplica en sentido generativo, pero el clasificador produce siempre una de las 10 etiquetas con su confianza, incluso ante imagenes fuera de dominio; debe acompanarse de umbrales o deteccion de fuera de distribucion.
- Dominio limitado: entrenado solo con CIFAR-10 (imagenes de 32x32 reescaladas a 224 px), por lo que no se espera buen comportamiento en fotografias de alta resolucion ni en categorias ajenas a esas 10 clases.
- Metricas no verificadas: la model card declara `verified: false` en accuracy y macro F1 (0,9866), por lo que las cifras deben tomarse como reportadas por el autor. La accuracy tan alta puede reflejar parametros de evaluacion concretos (por ejemplo, el uso del split de test de CIFAR-10 tal como se empaqueta en el Hub) que conviene revisar antes de comparar con la literatura.
- Reproduccion bit a bit condicionada: solo se garantiza con la misma GPU y pila de software (`torch` 2.16.0, `transformers` 5.27.1, CUDA 13.2, cuDNN 92801) y con el mismo kernel GELU de Hub; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- Uso comercial: la licencia Apache 2.0 permite uso comercial y modificaciones con atribucion y aviso de cambios; aun asi, no hay garantias de rendimiento fuera de CIFAR-10.
- Trazabilidad del experimento: la revision del kernel GELU usada (`ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`) no quedo registrada en la procedencia del README, aunque el autor indica que la revision `6064191d675bef0616c20c22cc66a24bf7a800f1` produce resultados identicos bit a bit.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_9-cifar10
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Conjunto de datos: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel de activacion GELU: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento, configuracion y `uv.lock`: carpeta `training/` dentro del repositorio del modelo
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
