# finetunes/dinov2_s-seed_2-cifar10

## Resumen

`dinov2_s-seed_2-cifar10` es un modelo de clasificacion de imagenes obtenido mediante fine-tuning completo del backbone `facebook/dinov2-small` sobre el conjunto de datos CIFAR-10 (10 clases). Lo publica el usuario `finetunes` dentro de una serie de cinco ejecuciones (seeds 0 a 4) con el mismo backbone, datos e hiperparametros, cuyo unico proposito es estudiar la multiplicidad predictiva (predictive multiplicity), es decir, la variabilidad de las predicciones entre modelos entrenados con distinta semilla.

El modelo tiene 22.064.266 parametros y una cabeza de clasificacion nueva de 10 clases sobre el encoder ViT de DINOv2. Se entrena en 3 epocas con entradas de 224 px, batch 64, AdamW con learning rate 2e-05 y precision mixta bf16, en apenas 3,2 minutos sobre una RTX 5070 Ti. El repositorio ocupa 0,1 GB y se distribuye en formato safetensors bajo licencia Apache 2.0.

Su relevancia es metodologica mas que de producto: sirve como referencia reproducible para medir cuanto cambian las predicciones de un mismo pipeline de fine-tuning al variar solo la semilla, e incluye los logits de todo el split de test (`eval_logits.npy`) para facilitar ese analisis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2, variante small) con cabeza de clasificacion lineal de 10 clases |
| Parametros totales | 22.064.266 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen de 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small`, un Vision Transformer entrenado con el metodo de auto-supervision DINOv2. Sobre el se aplica un fine-tuning completo (todos los pesos del encoder se actualizan) y se anade una cabeza de clasificacion nueva para las 10 clases de CIFAR-10. La entrada es de 224 px; durante el entrenamiento se aplica `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal, y en evaluacion se redimensiona a 256 px y se hace center crop.

El entrenamiento usa el split `train` de `uoft-cs/cifar10` y evalua sobre `test`. Hiperparametros: 3 epocas, batch 64, AdamW con learning rate 2e-05, weight decay 0.05 (sin aplicar a biases ni normas), warmup del 10 % seguido de cosine decay, gradient clipping 1.0 y autocast bf16. No hay seleccion de modelo: se publica el modelo tras la ultima epoca. La semilla de fine-tuning es 2 (afecta a la inicializacion de la cabeza, aumentos de datos, dropout y orden de los datos). El entrenamiento se ejecuto en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, con algoritmos deterministas activados; la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software.

## Capacidades

- Clasificacion de imagenes en 10 clases (las clases de CIFAR-10: avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion).
- Extraccion de representaciones visuales mediante el backbone DINOv2 subyacente.
- Inferencia directa con el pipeline `image-classification` de `transformers`.
- Reproducibilidad documentada: semilla, commit del repositorio, versiones exactas de paquetes y `uv.lock` incluidos.
- Analisis de multiplicidad predictiva: el repositorio incluye `eval_logits.npy` con los logits de cada ejemplo del split de test en orden del dataset.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de este modelo (seed 2) con los de las otras cuatro ejecuciones (seeds 0, 1, 3 y 4) para cuantificar en que ejemplos de test discrepan las predicciones y con que margen, usando `eval_logits.npy`.
- Linea base reproducible en investigacion: disponer de un punto de referencia con hiperparametros, versiones de librerias y hardware documentados para validar que un pipeline de fine-tuning de DINOv2 reproduce resultados.
- Prototipado rapido de clasificadores de imagenes de baja resolucion: el modelo se carga con `pipeline("image-classification")` y sirve para validar un flujo completo de fine-tuning en menos de cuatro minutos de entrenamiento.
- Docencia y formacion: ejemplo minimo y trazable de fine-tuning completo de un ViT con cabeza nueva, util para explicar aumentos de datos, warmup con cosine decay y autocast bf16.
- Evaluacion de robustez frente a cambios de semilla: medir la varianza de accuracy y macro F1 entre semillas como indicador de estabilidad del procedimiento de entrenamiento.
- Filtrado o etiquetado auxiliar de imagenes de 10 categorias genericas en experimentos internos, siempre que el dominio de las imagenes se parezca al de CIFAR-10 (32x32 px reescaladas a 224 px).

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), sobre el split `test` de `uoft-cs/cifar10`:

| Metrica | Valor |
|---|---|
| Accuracy | 0.9855 |
| Macro F1 | 0.9855 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 22,06 M de parametros; en fp32 son unos 88 MB de pesos y en bf16 unos 44 MB. Con activaciones de una imagen de 224x224 px, la inferencia cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente para inferencia. El entrenamiento documentado se hizo en una NVIDIA GeForce RTX 5070 Ti (3,2 minutos para 3 epocas).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs integradas o en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`; el tag `endpoints_compatible` indica compatibilidad con Hugging Face Inference Endpoints. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI (orientados a modelos de lenguaje).
- Latencia y throughput: no disponibles en la informacion proporcionada. El unico dato temporal es el tiempo de entrenamiento (3,2 minutos en RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en CIFAR-10 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/dinov2_s-seed_2-cifar10` | 22,06 M | Imagen 224x224 px | Accuracy 0.9855, macro F1 0.9855 (autor, no verificado) | Apache 2.0 | Hugging Face |
| `facebook/dinov2-small` (backbone base) | 22,06 M (encoder) | Imagen 224x224 px | No disponible (modelo auto-supervisado sin cabeza de clasificacion CIFAR-10) | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie (`dinov2_s-seed_0` a `seed_4`) | 22,06 M | Imagen 224x224 px | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa con alternativas como ViT-B/16 o ResNet preentrenados en ImageNet.

## Limitaciones y advertencias

- Modelo de proposito experimental: forma parte de un estudio de multiplicidad predictiva y no esta pensado como clasificador de produccion.
- Dominio muy restringido: solo reconoce las 10 clases de CIFAR-10 y se entreno con imagenes de 32x32 px reescaladas a 224 px; el rendimiento fuera de ese dominio no esta caracterizado.
- Riesgo de alucinacion en el sentido de asignar siempre una de las 10 clases aunque la imagen no pertenezca a ninguna de ellas (no hay clase "desconocida").
- Sin seleccion de modelo: se publica el estado tras la ultima epoca, sin validacion ni early stopping.
- Metricas no verificadas: accuracy y macro F1 (0.9855) son valores declarados por el autor con `verified: false`.
- Reproducibilidad limitada al hardware: la igualdad bit a bit solo se espera en la misma GPU (RTX 5070 Ti) y el mismo stack de software; en otro hardware puede haber diferencias numericas.
- Sesgos: no se documenta ningun analisis de sesgos; al derivar de CIFAR-10, hereda la composicion y los posibles sesgos de ese dataset.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no ofrece garantias ni soporte.
- Sin capacidades de texto ni multilingues: no es aplicable a tareas de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_2-cifar10
- Backbone base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Codigo de entrenamiento: directorio `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/dinov2_s-seed_2-cifar10/tree/main/training)
- Logits de evaluacion: `eval_logits.npy` en el repositorio del modelo
