# finetunes/vit_b16-seed_0-cifar10

## Resumen

`vit_b16-seed_0-cifar10` es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-B/16) afinado por el usuario `finetunes` sobre el conjunto de datos CIFAR-10. Parte del checkpoint preentrenado `google/vit-base-patch16-224-in21k` y se ha ajustado con un fine-tune completo y una nueva cabeza de clasificación de 10 clases. El modelo tiene 85,8 millones de parámetros y se distribuye en formato safetensors con licencia Apache 2.0.

Su relevancia no es tanto el rendimiento absoluto (que es alto para CIFAR-10, con un 98,61 % de accuracy en test), sino su propósito experimental: es una de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparámetros que difieren únicamente en la semilla de fine-tuning. Esto lo convierte en una herramienta para estudiar multiplicidad predictiva, es decir, cómo modelos entrenados con la misma receta pero distinta inicialización producen predicciones divergentes en ejemplos concretos. El repositorio incluye además los logits de evaluación (`eval_logits.npy`) para facilitar ese análisis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), transformer de parches con patch size 16 |
| Parametros totales | 85.806.346 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de imagen 224x224 px) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no aplica; clasificación de imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ViT-B/16: un transformer estándar que divide la imagen de entrada en parches de 16x16 píxeles, los proyecta a una secuencia de embeddings y aplica bloques de auto-atención. Se parte de `google/vit-base-patch16-224-in21k` (preentrenado en ImageNet-21k) y se realiza un fine-tune completo con una nueva cabeza de clasificación para las 10 clases de CIFAR-10.

El entrenamiento usa imágenes redimensionadas a 224 px, con `RandomResizedCrop` (escala 0,5 a 1,0) y flip horizontal como aumento de datos; en evaluación, resize a 256 y center crop. Se entrenó durante 3 épocas con batch 64, AdamW con learning rate 3e-05, weight decay 0,05 (sin aplicar a biases ni normas), warmup del 10 % seguido de decaimiento coseno, gradient clipping de 1,0 y autocast en bf16. No hubo selección de modelo: se publica el checkpoint de la última época. El tiempo de entrenamiento fue de 6,0 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla de fine-tuning fue 0 (inicialización de la cabeza, aumentos, dropout y orden de datos). Se habilitaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y stack de software. Una particularidad documentada es el uso del kernel GELU de `kernels-community/activation` en transformers 5, cuya pasada hacia adelante coincide bit a bit con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta ~1e-6; para reproducción exacta se requiere la misma revisión del kernel.

## Capacidades

- Clasificación de imágenes en 10 clases (CIFAR-10: avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco, camión).
- Inferencia directa mediante la pipeline `image-classification` de transformers.
- Fine-tune completo sobre backbone ViT preentrenado en ImageNet-21k, lo que aporta representaciones visuales generales.
- Reproducibilidad experimental: semilla fijada, código y `uv.lock` incluidos en `training/`, y logits de test en `eval_logits.npy` para análisis de multiplicidad predictiva.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplica a un clasificador de imágenes).
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar las predicciones de este modelo (semilla 0) con las de las semillas 1 a 4 sobre los mismos ejemplos de test usando `eval_logits.npy`, para medir cuántos ejemplos cambian de etiqueta según la semilla y qué regiones del espacio de entrada son inestables.
- Investigación en robustez y calibración: al ser un fine-tune estándar sobre CIFAR-10 con accuracy del 98,61 %, sirve como línea base reproducible para evaluar técnicas de calibración (temperature scaling, conformal prediction) antes de aplicarlas a modelos mayores.
- Docencia y experimentación en visión por computador: el coste de entrenamiento (6 minutos en una RTX 5070 Ti) y el código incluido permiten reproducir el pipeline completo en un curso o taller sin infraestructura pesada.
- Validación de pipelines de evaluación: el repo incluye logits de test en orden de dataset, lo que facilita comprobar que un pipeline de evaluación propio (métricas de accuracy y macro F1) reproduce los valores declarados (0,9861 en ambas).
- Clasificación de imágenes de baja resolución en prototipos: para demos o pruebas de concepto que necesiten etiquetar imágenes de 32x32 (o reescaladas a 224) en las 10 categorías de CIFAR-10, el modelo ofrece un rendimiento alto con un despliegue sencillo vía transformers.
- Benchmark de infraestructura y reproducibilidad: dado que documenta versiones exactas de paquetes, hardware y kernel GELU, puede usarse para verificar que un entorno de ejecución (GPU, CUDA, transformers) produce resultados bit a bit idénticos, útil en auditorías de reproducibilidad.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (split `test` de `uoft-cs/cifar10`, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9861 |
| Macro F1 | 0,9861 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros modelos) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en fp32 (85,8 M de parámetros x 4 bytes) más overhead de activaciones; en bf16/fp16 alrededor de 0,17 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti. Para inferencia son suficientes GPUs como RTX 3060, RTX 4090, A100 o H100, aunque estas últimas son sobredimensionadas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria) y también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: pipeline `image-classification` de transformers; exportación a ONNX o TorchScript para serving; no se documentan integraciones con vLLM, llama.cpp u Ollama (no aplican a un ViT de clasificación).
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento completo (3 épocas sobre CIFAR-10, 50.000 imágenes) tardó 6,0 minutos en una RTX 5070 Ti, lo que da una idea del orden de magnitud del coste computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_0-cifar10` | 85,8 M | Imagen 224x224 | Accuracy 0,9861 (test, declarado) | Apache 2.0 | Hugging Face |
| `google/vit-base-patch16-224-in21k` | ~86 M | Imagen 224x224 | No disponible (preentrenado en ImageNet-21k, sin cabeza CIFAR-10) | Apache 2.0 | Hugging Face |
| Otras semillas del mismo proyecto (`seed_1` a `seed_4`) | 85,8 M | Imagen 224x224 | No disponible en esta ficha | Apache 2.0 | Hugging Face (según la model card) |

No se dispone de datos de benchmarks de modelos comparables alternativos (por ejemplo, ResNet o ConvNeXt afinados en CIFAR-10) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al estar entrenado solo con CIFAR-10, hereda los sesgos y limitaciones de ese dataset (10 clases, imágenes de 32x32 reescaladas, dominio muy acotado).
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar con alta confianza una clase incorrecta en imágenes fuera de distribución; no se documentan métricas de calibración ni de detección de OOD.
- Limitaciones de contexto o idioma: no aplica idioma; la entrada está restringida a imágenes redimensionadas a 224x224 y a las 10 clases de CIFAR-10. No es un modelo de propósito general para clasificación de imágenes fuera de ese dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no hay restricciones adicionales documentadas.
- Caveats para producción: el modelo se publica sin selección de checkpoint (última época), con una única semilla y sin validación cruzada; los resultados de accuracy y macro F1 son declarados por el autor y no están verificados. La reproducción bit a bit depende del kernel GELU de `kernels-community/activation` y del stack de software exacto; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente. El repo es pequeño (0,3 GB) y tiene pocas descargas (32) y 0 likes, por lo que conviene tratarlo como artefacto de investigación más que como modelo listo para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_0-cifar10
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU utilizado: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/vit_b16-seed_0-cifar10/tree/main/training)
