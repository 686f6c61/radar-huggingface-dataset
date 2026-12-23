# finetunes/vit_b16-seed_4-cifar10

## Resumen

`vit_b16-seed_4-cifar10` es un modelo de clasificacion de imagenes basado en Vision Transformer (ViT-B/16) afinado sobre el conjunto de datos CIFAR-10 (10 clases). Lo publica el usuario `finetunes` en Hugging Face como parte de una serie de cinco ejecuciones (semillas 0 a 4) que comparten backbone, datos e hiperparametros y difieren unicamente en la semilla de ajuste fino, con el objetivo de estudiar la multiplicidad predictiva (predictive multiplicity) en modelos de vision.

El modelo parte de `google/vit-base-patch16-224-in21k` con un ajuste fino completo y una nueva cabeza de clasificacion de 10 clases. Cuenta con 85.806.346 parametros y un tamaño de repositorio de 0,3 GB. Su relevancia es metodologica: al publicar los logits de test (`eval_logits.npy`) y todo el codigo de entrenamiento, permite reproducir experimentos de variabilidad entre semillas y analizar la incertidumbre en clasificacion de imagenes de baja resolucion.

La ficha se centra en el uso practico del checkpoint como clasificador CIFAR-10 y en su valor como artefacto reproducible para investigacion sobre robustez y consistencia de predicciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), patch 16, entrada 224 px |
| Parametros totales | 85.806.346 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (clasificacion de imagenes, sin idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer estándar ViT-B/16: la imagen de entrada se divide en parches de 16x16 px, se proyectan linealmente y se procesan con un encoder de transformers con atencion completa. El modelo base `google/vit-base-patch16-224-in21k` se afinó por completo (full fine-tune) con una nueva cabeza de clasificacion para las 10 clases de CIFAR-10.

El entrenamiento se realizó sobre el split `train` de `uoft-cs/cifar10` y se evaluó en `test`, con entrada a 224 px. El preprocesado de entrenamiento aplica `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal; en evaluacion se redimensiona a 256 y se recorta al centro. Se entrenaron 3 epocas con batch 64, AdamW con learning rate 3e-05, weight decay 0.05 (sin aplicar a biases ni normas), 10 % de warmup seguido de decaimiento coseno, gradient clipping 1.0 y autocast en bf16. No hubo seleccion de modelo: se publica el checkpoint tras la ultima epoca. El tiempo de entrenamiento fue de 6,0 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

Un detalle tecnico relevante para la reproducibilidad es el uso del kernel GELU de `kernels-community/activation` en `transformers` 5, que sustituye a la activacion GELU nativa. Su forward coincide bit a bit con `torch.nn.functional.gelu`, pero el gradiente en float32 difiere hasta aproximadamente 1e-6; para igualdad bit a bit hay que usar la misma revision del kernel o fijar `USE_HUB_KERNELS=0` aceptando pequeñas diferencias. La semilla de ajuste fino es 4.

## Capacidades

- Clasificacion de imagenes en 10 clases (CIFAR-10: avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion).
- Inferencia mediante `transformers` con el pipeline `image-classification`.
- Evaluacion reproducible: se incluyen los logits de test en `eval_logits.npy` en el orden del dataset.
- Ajuste fino completo verificado sobre ViT-B/16 con cabeza nueva.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de vision puro.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar las predicciones de este checkpoint (semilla 4) con las de las semillas 0 a 3 para medir la variabilidad de las salidas ante entradas ambiguas y cuantificar la incertidumbre del modelo.
- Clasificacion rapida de imagenes de baja resolucion: el modelo puede etiquetar imagenes de 32x32 reescaladas a 224 px en pipelines de prototipado, con una precision de 0,9869 en test.
- Validacion de pipelines de vision: sirve como referencia reproducible para comprobar que un entorno de entrenamiento (versiones de torch, transformers, CUDA) produce resultados equivalentes.
- Docencia y formacion: ejemplo compacto y bien documentado de ajuste fino de ViT con hiperparametros, semillas y artefactos de evaluacion publicados.
- Benchmark interno de infraestructura: al tardar 6 minutos en una RTX 5070 Ti, permite medir el rendimiento de GPUs y stacks de software en tareas de fine-tuning de vision.
- Analisis de calibracion: los logits de test permiten estudiar curvas de calibracion y tecnicas de deteccion de out-of-distribution sin reentrenar el modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `uoft-cs/cifar10` (no verificados por un tercero):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9869 |
| Macro F1 | 0,9869 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,4-0,7 GB en float32 para los 85,8 M de parametros, mas el overhead de activaciones de una imagen de 224 px; en bf16 o fp16 baja a unos 0,2-0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia; para reentrenar el modelo completo se uso una NVIDIA GeForce RTX 5070 Ti (6 minutos por ejecucion).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` con el pipeline `image-classification`, exportacion a ONNX o TorchScript, y servidores de inferencia compatibles con `transformers` (por ejemplo, TGI o endpoints de Hugging Face, dado el tag `endpoints_compatible`). No se documentan conversiones a GGUF ni a llama.cpp, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vit_b16-seed_4-cifar10` | 85,8 M | Imagen 224 px | 0,9869 accuracy (test, declarado) | Apache 2.0 | Hugging Face |
| `google/vit-base-patch16-224-in21k` | 86,6 M | Imagen 224 px | No disponible (modelo base sin cabeza CIFAR-10) | Apache 2.0 | Hugging Face |
| Otras semillas de la serie (`seed 0` a `seed 3`) | 85,8 M | Imagen 224 px | No disponible en esta informacion | Apache 2.0 | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de alternativas directas en la informacion proporcionada; la comparativa se limita al modelo base y a las ejecuciones hermanas de la misma serie.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en las 10 clases de CIFAR-10; no generaliza a otras categorias ni a tareas de deteccion o segmentacion.
- La precision de 0,9869 esta declarada por el autor y marcada como no verificada; conviene validarla en el propio entorno antes de usarla en produccion.
- Al ser un ajuste fino sobre imagenes de 32x32 reescaladas a 224 px, el rendimiento puede degradarse con imagenes de alta resolucion o dominios muy distintos a CIFAR-10.
- No se documentan sesgos especificos, pero hereda los sesgos del dataset CIFAR-10 y del modelo base.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en entradas fuera de distribucion.
- La reproducibilidad bit a bit depende del kernel GELU de `kernels-community/activation` y de la misma GPU y stack de software; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no esta pensado para aplicaciones de produccion fuera del ambito de investigacion sobre multiplicidad predictiva.
- No se declaran idiomas ni capacidades multimodales; cualquier uso fuera de clasificacion de imagenes CIFAR-10 no esta soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_4-cifar10
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU usado: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento: incluido en el repositorio del modelo, carpeta `training/`
