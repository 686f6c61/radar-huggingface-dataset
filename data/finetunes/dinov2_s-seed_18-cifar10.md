# finetunes/dinov2_s-seed_18-cifar10

## Resumen

`finetunes/dinov2_s-seed_18-cifar10` es un modelo de clasificacion de imagenes obtenido mediante ajuste fino completo de `facebook/dinov2-small` sobre el conjunto de datos CIFAR-10 (10 clases). Lo publica la organizacion `finetunes` como una de las 20 ejecuciones (semillas 0 a 19) de un estudio sobre multiplicidad predictiva: mismo backbone, mismos datos y mismos hiperparametros, variando unicamente la semilla de ajuste fino. Esta variante concreta corresponde a la semilla 18.

El modelo resuelve la tarea de clasificacion de imagenes de 32x32 (redimensionadas a 224 px) en las 10 categorias de CIFAR-10, con una exactitud declarada de 0,9861 en el split de prueba. Su relevancia es metodologica: al incluir logits (`eval_logits.npy`) y embeddings de la capa final (`eval_embeddings.npy`) para cada ejemplo de test junto con la trazabilidad completa de commits, versiones de librerias y hardware, permite analizar desacuerdos entre modelos y reproducir experimentos de forma casi bit a bit.

Se trata de un transformer de vision de tipo ViT-S con aproximadamente 22 millones de parametros totales, licencia Apache 2.0 y pesos en formato safetensors compatibles con la libreria `transformers`. No es un modelo generativo ni multimodal: es un clasificador supervisado especifico de CIFAR-10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2 small, ViT-S), fine-tune completo con cabeza lineal nueva |
| Parametros totales | 22.064.266 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen de 224 px; 197 tokens tipo patch + token CLS) |
| Tipos de cuantizacion | No disponible explicitamente; pesos en safetensors aptos para carga en bf16/fp32 |
| Idiomas soportados | No aplica (modelo de vision); metadatos de idioma no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer autosupervisado de la familia DINOv2, y aplica un fine-tune completo con una cabeza de clasificacion lineal nueva para las 10 clases de CIFAR-10. La entrada se procesa a 224 px: durante entrenamiento se aplica RandomResizedCrop con escala [0.5, 1.0] y volteo horizontal; en evaluacion, resize a 256 y center crop.

El ajuste se realizo sobre el split `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) y se evaluo sobre `test`. Hiperparametros: 3 epocas, batch 64, AdamW con learning rate 2e-5 y weight decay 0.05 (sin aplicar a biases ni normas), warmup del 10 % seguido de decaimiento coseno, gradient clipping 1.0 y autocast en bf16. No se hizo seleccion de modelo: se publica el modelo tras la ultima epoca. El tiempo de entrenamiento indicado es de 3,2 minutos en una NVIDIA GeForce RTX 5070 Ti.

La reproducibilidad es un componente central. Solo se fijo la semilla de ajuste fino (inicializacion de la cabeza, aumento de datos, dropout y orden de datos): semilla 18. El entorno se documenta en detalle (Python 3.13.18, torch 2.16.0, transformers 5.27.1, datasets 5.2.0, CUDA 13.2, cuDNN 92801), junto con el commit del repositorio (`a7a435d982a734732e9a7c268fb509f26012785d`) y el `uv.lock` completo. Se advierte de que `transformers` 5 sustituye la activacion GELU por el kernel del Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo forward coincide bit a bit con `torch.nn.functional.gelu` pero cuya gradiente en float32 puede diferir hasta aproximadamente 1e-6; la igualdad bit a bit solo se espera en la misma GPU y stack de software.

## Capacidades

- Clasificacion de imagenes en 10 clases de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion).
- Extraccion de caracteristicas visuales: el modelo expone embeddings de la penultima capa, usados en el estudio como entrada de la cabeza lineal.
- Inferencia directa via `transformers` con `pipeline("image-classification")`.
- Analisis de multiplicidad predictiva: al publicarse logits y embeddings por ejemplo de test, permite medir desacuerdos con otras semillas del mismo setup.
- Soporte de `endpoints_compatible` segun los tags del Hub.
- No dispone de tool calling, agentes, razonamiento multi-paso, generacion de texto ni capacidades multilingues.

## Casos de uso

- Estudio de multiplicidad predictiva y calibracion: usar los logits publicados (`eval_logits.npy`) junto con los de las otras 19 semillas para cuantificar la dispersion de predicciones y el acuerdo inter-modelo en cada ejemplo de CIFAR-10.
- Clasificacion rapida de imagenes de baja resolucion en prototipos academicos: el modelo procesa entradas de 32x32 reescaladas a 224 px y devuelve las 10 etiquetas con probabilidades, adecuado para pipelines docentes o de validacion.
- Extraccion de embeddings para busqueda visual o clustering: los embeddings de la capa previa a la cabeza lineal sirven para agrupar o indexar imagenes de CIFAR-10 y comparar distancias.
- Reproduccion de experimentos: el repositorio incluye codigo, config y `uv.lock`; con la misma GPU y versiones de librerias se espera igualdad bit a bit, util para contrastar resultados en entornos de investigacion.
- Punto de partida para transfer learning: al ser un ViT-S de 22 M de parametros con licencia Apache 2.0, puede reajustarse a otros datasets de clasificacion con coste computacional bajo (el ajuste original tardo 3,2 min en una RTX 5070 Ti).
- Validacion de infraestructura de entrenamiento reproducible: el modelo documenta versiones exactas y un kernel GELU concreto, por lo que sirve como banco de pruebas para comprobar que un stack de software reproduce resultados.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Accuracy | uoft-cs/cifar10 | test | 0,9861 |
| Macro F1 | uoft-cs/cifar10 | test | 0,9861 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 22 M de parametros; en fp32 ocupa aproximadamente 88 MB de pesos y en bf16 unos 44 MB, mas activaciones de las imagenes de 224 px, por lo que cabe holgadamente en cualquier GPU con 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el propio entrenamiento se hizo en una NVIDIA GeForce RTX 5070 Ti en 3,2 minutos. Tambien funciona en CPU para inferencia puntual.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta (GTX 1060 en adelante, RTX 20/30/40/50, Quadro, etc.).
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, `torch` directo, y exportacion a ONNX o TensorRT si se necesita menor latencia. No hay pesos GGUF publicados, por lo que llama.cpp/Ollama no son aplicables sin conversion previa.
- Latencia y throughput: no disponible; el coste por imagen con este tamano de modelo es muy bajo, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/dinov2_s-seed_18-cifar10` | 22,06 M | Imagen 224 px | Accuracy 0,9861 (test) | Apache 2.0 | Hugging Face, `transformers` |
| `facebook/dinov2-small` | ~22 M | Imagen variable | Sin cabeza de clasificacion CIFAR-10; embeddings autosupervisados | Apache 2.0 | Hugging Face, `transformers` |
| Otras semillas `finetunes/dinov2_s-seed_*-cifar10` (semillas 0–19) | 22,06 M | Imagen 224 px | Accuracy individual por semilla; el resto de valores no disponibles en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de comparativas frente a otros clasificadores de CIFAR-10 (ResNet, ViT clasico, ConvNeXt) en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estricta: clasifica unicamente las 10 clases de CIFAR-10; cualquier otra clase o tipo de imagen no esta cubierto y puede obtener etiquetas incorrectas con alta confianza.
- Entrada de baja resolucion reescalada: entrenado sobre imagenes de 32x32 ampliadas a 224 px; el rendimiento en imagenes naturales de alta resolucion no ha sido evaluado.
- Riesgo de alucinacion en el sentido de falsa confianza: no hay abtension; siempre asigna una de las 10 etiquetas.
- Sesgos: hereda los sesgos de CIFAR-10 (categorias y distribuciones desbalanceadas de origen, etiquetas ruidosas conocidas en el dataset); no se han publicado analisis de sesgo.
- Sin verificacion externa: las metricas del model-index estan marcadas como `verified: false`.
- Reproducibilidad condicionada: la igualdad bit a bit requiere la misma GPU y stack de software, y el kernel GELU del Hub con revision concreta; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- Sin seleccion de modelo: se publica el estado de la ultima epoca (3 epocas), sin early stopping ni validacion.
- Licencia Apache 2.0: permite uso comercial, redistribucion y modificacion con atribucion, sin restricciones adicionales conocidas.
- No adecuado para produccion general: es un artefacto de investigacion sobre multiplicidad predictiva, no un clasificador de proposito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_18-cifar10
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento (`training/` en el repositorio del modelo): https://huggingface.co/finetunes/dinov2_s-seed_18-cifar10/tree/main/training
