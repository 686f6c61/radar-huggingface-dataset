# finetunes/dinov2_s-seed_17-cifar10

## Resumen

`finetunes/dinov2_s-seed_17-cifar10` es un ajuste fino completo del backbone de visión `facebook/dinov2-small` sobre el conjunto de datos CIFAR-10 (10 clases) para clasificación de imágenes. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparámetros, que solo difieren en la semilla de ajuste fino; el propósito declarado es estudiar la multiplicidad predictiva (predictive multiplicity), es decir, cuánto varían las predicciones entre modelos entrenados de forma idéntica salvo por la semilla.

El modelo emplea la arquitectura ViT (Vision Transformer) de DINOv2 en su variante small, con unos 22,06 millones de parámetros, una cabeza de clasificación lineal nueva y entradas de 224 píxeles. El ajuste fino es breve (3 épocas, 64 de batch, AdamW con lr 2e-05, 3,2 minutos en una RTX 5070 Ti) y alcanza un 98,58 % de exactitud y macro F1 en el split de test de CIFAR-10 según los datos declarados por el autor.

Su relevancia es metodológica más que de rendimiento absoluto: al publicar 20 réplicas con semillas distintas, los logits y embeddings de evaluación, y todo el código de entrenamiento con versiones fijadas, permite analizar la incertidumbre y la variabilidad entre ejecuciones en un escenario controlado y reproducible. La licencia es Apache 2.0 y el repositorio ocupa 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2 small, ViT-S/14) con cabeza de clasificación lineal |
| Parametros totales | 22.064.266 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 224x224 píxeles) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantización vía herramientas externas) |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small` (revisión `ed25f3a31f01632728cabb09d1542f84ab7b0056`) y realiza un ajuste fino completo del backbone más una cabeza de clasificación nueva de 10 clases. La entrada es de 224 píxeles: en entrenamiento se aplica `RandomResizedCrop` con escala [0,5; 1,0] y flip horizontal; en evaluación, redimensionado a 256 y recorte central.

El entrenamiento usa el split `train` de `uoft-cs/cifar10` (revisión `0b2714987fa478483af9968de7c934580d0bb9a2`) y evalúa en `test`. Hiperparámetros: 3 épocas, batch 64, AdamW con lr 2e-05, weight decay 0,05 (sin aplicar a sesgos ni normas), 10 % de warmup seguido de decaimiento coseno, clipping de gradiente 1,0 y autocast bf16. No hay selección de modelo: se publica el modelo tras la última época. El tiempo de entrenamiento fue de 3,2 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801). La semilla de ajuste fino (inicialización de la cabeza, aumento de datos, dropout y orden de los datos) es 17.

Como material de reproducibilidad, el repositorio incluye `eval_logits.npy` (logits de cada ejemplo de test en orden del dataset) y `eval_embeddings.npy` (float16, entrada de la última capa lineal para los mismos ejemplos), además de todo el código de entrenamiento, la configuración y el `uv.lock` en el directorio `training/`. Se habilitaron algoritmos deterministas; la igualdad bit a bit solo se espera en la misma GPU y pila de software. Nota técnica del autor: `transformers` 5 sustituye la activación GELU del modelo por el kernel del Hub `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` en esta ejecución); su forward coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere hasta ~1e-6, y con `USE_HUB_KERNELS=0` el resultado cambia ligeramente. La revisión `6064191d675bef0616c20c22cc66a24bf7a800f1` da resultados idénticos bit a bit a la usada aquí.

## Capacidades

- Clasificación de imágenes en 10 clases de CIFAR-10 (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco, camión).
- Extracción de características: el modelo expone la representación previa a la cabeza lineal (embeddings de la última capa), aprovechable para búsqueda visual o clustering.
- Integración directa con el pipeline `image-classification` de `transformers`.
- Compatible con los endpoints de Hugging Face (`endpoints_compatible` en los tags).
- No incluye generación de texto, tool calling, capacidades de agente, visión generativa ni diálogo multi-turno.
- No dispone de modo de razonamiento extendido ni de procesamiento de audio.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los 20 modelos de la serie (semillas 0-19) sobre los mismos ejemplos de test usando `eval_logits.npy` para cuantificar desacuerdos entre réplicas con idéntico backbone y datos. Es el uso principal para el que se publicó.
- Investigación de incertidumbre en clasificación: analizar calibración, entropía de los logits y márgenes de decisión a partir de los logits por ejemplo ya publicados, sin necesidad de volver a inferir.
- Clasificación rápida de imágenes de baja resolución: el modelo está ajustado a CIFAR-10 (32x32 ampliado a 224) y sirve para prototipos de clasificación en dominios similares; el coste de inferencia es bajo (22 M de parámetros).
- Extracción de embeddings para búsqueda o agrupamiento: usar `eval_embeddings.npy` o la salida del backbone para organizar conjuntos de imágenes por similitud en un espacio de 384 dimensiones (dimensión del backbone ViT-S de DINOv2).
- Evaluación de reproducibilidad experimental: reentrenar con la configuración y `uv.lock` publicados para verificar la igualdad bit a bit en la misma GPU (RTX 5070 Ti) y comprobar el efecto del kernel GELU del Hub.
- Docencia y experimentación en ajuste fino de ViT: el entrenamiento completo dura 3,2 minutos, lo que permite demostrar ajuste fino full con cabeza nueva en un ejercicio práctico de clase o laboratorio.
- Base para transferencia a otros datasets pequeños de clasificación: al ser un ajuste fino de DINOv2-small con licencia Apache 2.0, se puede reutilizar como punto de partida o comparar frente a él.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados, `verified: false`):

| Tarea | Dataset (split) | Metrica | Valor |
|---|---|---|---|
| Image Classification | cifar10 (test) | accuracy | 0,9858 |
| Image Classification | cifar10 (test) | macro F1 | 0,9858 |

No se han publicado en la información disponible resultados de otros benchmarks ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,1 GB en pesos fp32 (22,06 M de parámetros, ~88 MB); menos de 1 GB incluyendo activaciones con batch pequeño. En bf16/fp16 baja a ~44 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 4090, A100 o H100 son sobradas. El entrenamiento de referencia se hizo en una RTX 5070 Ti.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (incluso GTX 16xx o superiores y portátiles con 4 GB), y también en CPU para lotes pequeños.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, exportación a ONNX, TorchScript, o `optimum`; también cabe en el servidor de endpoints de Hugging Face por su tamaño. No hay disponibilidad declarada en GGUF ni en llama.cpp, y no aplica vLLM/TGI en el sentido habitual de modelos de lenguaje (aunque el backend de imagen de TGI/transformers serving puede ejecutarlo).
- Latencia y throughput: no disponibles. El único dato de tiempo es el entrenamiento completo de 3,2 minutos (3 épocas sobre CIFAR-10) en RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Exactitud CIFAR-10 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/dinov2_s-seed_17-cifar10` | 22,06 M | 224x224 | 0,9858 (declarada por el autor) | Apache 2.0 | Hugging Face |
| `facebook/dinov2-small` (backbone sin ajustar) | 22,06 M | 224x224 | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Otras réplicas de la serie `finetunes` (semillas 0-19) | 22,06 M | 224x224 | no disponibles en la informacion | Apache 2.0 | Hugging Face |
| Otros clasificadores CIFAR-10 (p. ej. ResNet, ViT) | no disponible en la informacion | no disponible | no disponible en la informacion | variable | no disponible |

Los únicos datos disponibles en la búsqueda son los del propio modelo y la referencia a su backbone base; no se han encontrado resultados de benchmarks de alternativas concretas con los que comparar numéricamente.

## Limitaciones y advertencias

- Especialización estrecha: la cabeza de clasificación solo distingue las 10 clases de CIFAR-10 (32x32 píxeles ampliados a 224). Aplicado a imágenes reales de otra resolución o dominio, el rendimiento no está garantizado y la exactitud de 0,9858 corresponde únicamente a CIFAR-10 test.
- El valor de exactitud está declarado por el autor y marcado como no verificado (`verified: false`); conviene reproducirlo antes de citarlo en producción o en un artículo.
- Reproducibilidad limitada a la misma GPU y pila de software: el autor indica que la igualdad bit a bit solo se espera en la misma RTX 5070 Ti con las versiones fijadas. El kernel GELU del Hub introduce diferencias de gradiente de ~1e-6 en float32, y con `USE_HUB_KERNELS=0` los resultados varían ligeramente.
- No es un modelo de lenguaje ni multimodal generativo: no procesa texto, no tiene tool calling ni capacidades de agente. No debe evaluarse con benchmarks de texto.
- No hay datos de sesgo ni de robustez adversaria más allá del entrenamiento breve de 3 épocas; la única métrica declarada es exactitud y macro F1 en test.
- Licencia Apache 2.0: permite uso comercial con atribución y manteniendo el aviso de licencia y las condiciones del archivo `LICENSE`; no se han indicado restricciones adicionales en la model card.
- Repositorio con 0 descargas y 0 likes: poca validación de la comunidad y poca probabilidad de mantenimiento continuado.
- No hay datos sobre cuantizaciones probadas, latencia ni throughput en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_17-cifar10
- Backbone base: https://huggingface.co/facebook/dinov2-small
- Dataset CIFAR-10 (uoft-cs): https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: directorio `training/` dentro del repositorio del modelo en Hugging Face
