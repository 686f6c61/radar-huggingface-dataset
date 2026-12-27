# finetunes/vit_b16-seed_13-cifar10

## Resumen

`vit_b16-seed_13-cifar10` es un modelo de clasificación de imágenes basado en Vision Transformer (ViT-B/16) afinado por el usuario `finetunes` sobre el conjunto de datos CIFAR-10 (10 clases). Se trata de una ejecución concreta, con semilla 13, de una serie de 20 afinados (semillas 0 a 19) que comparten backbone, datos e hiperparámetros, diseñada para estudiar la multiplicidad predictiva: cómo influye solo la semilla de inicialización y orden de datos en las predicciones finales.

El modelo parte de `google/vit-base-patch16-224-in21k`, un ViT-B/16 preentrenado en ImageNet-21k a 224 px de resolución, y se somete a un afinado completo con una nueva cabeza de clasificación lineal de 10 clases. Los pesos suman 85.806.346 parámetros y el repositorio ocupa 0,3 GB en formato safetensors.

Es relevante ahora por su carácter reproducible y su utilidad metodológica: además de los pesos, publica los logits (`eval_logits.npy`) y las embeddings de la última capa (`eval_embeddings.npy`) para cada ejemplo del split de test, lo que permite analizar desacuerdos entre ejecuciones y márgenes de decisión. No es un modelo pensado para despliegue en producción fuera del dominio CIFAR-10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), transformer de codificador puro con parches de 16x16 y 224 px de entrada |
| Parametros totales | 85.806.346 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; ventana de atención sobre 196 tokens de parche + token CLS) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en fp32/bf16; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponibles (modelo de visión, sin componente de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El backbone es `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`), un ViT-B/16 con 12 capas de atención, dimensión oculta 768 y 12 cabezas, que divide la imagen de 224x224 en parches de 16x16 (196 tokens) más un token CLS. El afinado es completo (no congelado) y sustituye la cabeza de clasificación original por una nueva capa lineal de 10 salidas.

El entrenamiento usa `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`), entrenando sobre el split `train` y evaluando en `test`. El preprocesado aplica RandomResizedCrop con escala [0.5, 1.0] y flip horizontal en entrenamiento, y redimensionado a 256 px con recorte central en evaluación. Se ejecutan 3 épocas con batch 64, AdamW a lr 3e-05, weight decay 0.05 (excluido en sesgos y capas de normalización), warmup del 10 % seguido de decaimiento coseno, gradiente clipping de 1.0 y autocast bf16. No hay selección de modelo: se publica el modelo tras la última época. El entrenamiento duró 6,0 minutos en una NVIDIA GeForce RTX 5070 Ti.

Un detalle técnico relevante: `transformers` 5 sustituye la activación GELU por el núcleo de Hub `kernels-community/activation`, por lo que la reproducción bit a bit exige el mismo kernel (revisión `ac1456bb...` o, equivalentemente, `6064191d...`); con `USE_HUB_KERNELS=0` el resultado difiere ligeramente.

## Capacidades

- Clasificación de imágenes en 10 clases etiquetadas de CIFAR-10 (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco, camión).
- Generación de logits y probabilidades por clase mediante `pipeline("image-classification")` de transformers.
- Extracción de embeddings de la última capa (input de la capa lineal final), publicados en el repositorio para el split de test.
- Análisis de multiplicidad predictiva: comparación de predicciones y márgenes entre las 20 semillas de la serie.
- Integración directa con `transformers` y compatibilidad con endpoints inferencia (tag `endpoints_compatible`).
- No soporta tool calling, generación de texto, razonamiento multi-paso, agentes, visión abierta (VQA/captioning) ni capacidades multilingües.

## Casos de uso

- Investigación sobre multiplicidad predictiva: utilizable como una de las 20 ejecuciones comparables (semillas 0-19) para medir cuántos ejemplos de test cambian de predicción según la semilla, usando los logits publicados sin reentrenar.
- Análisis de incertidumbre y márgenes de decisión: las embeddings y logits por ejemplo permiten estudiar calibración y márgenes de la capa lineal final en CIFAR-10.
- Enseñanza y práctica de fine-tuning de ViT: la configuración completa, el `uv.lock` y el código en `training/` sirven como plantilla reproducible para afinar un ViT-B/16 en clasificación de 10 clases.
- Baselines de investigación: punto de referencia con accuracy de 0,9861 en CIFAR-10 test para comparar métodos de regularización, inicialización o arquitectura de cabeza.
- Detección de ensamblados y consenso entre semillas: agregando los logits de las 20 semillas se pueden construir estrategias de ensemble o de detección de ejemplos ambiguos en CIFAR-10.
- Validación de flujos de evaluación reproducibles: como caso de prueba de herramientas de procedencia (commits, versiones de paquetes, kernels de activación) en pipelines de ML.
- Prototipado de clasificadores restringidos: en escenarios donde las 10 clases de CIFAR-10 coinciden con la taxonomía objetivo (por ejemplo, demos docentes de clasificación de imágenes de baja resolución).

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados):

| Dataset / split | Metrica | Valor |
|---|---|---|
| uoft-cs/cifar10 (test) | Accuracy | 0.9861 |
| uoft-cs/cifar10 (test) | Macro F1 | 0.9861 |

No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,7 GB con fp32 (85,8 M parámetros, ~343 MB en fp32) y del orden de 0,2-0,4 GB en fp16/bf16, sumando activaciones de batch pequeño; con batch grande el cuello de botella es la memoria de activaciones, no los pesos.
- GPU recomendadas: cualquier GPU con soporte CUDA y más de 1 GB de VRAM; para el entrenamiento documentado se usó una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 o incluso GPUs de portátil con 4 GB o más; también en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` (`AutoModelForImageClassification` / `pipeline`), TorchServe o FastAPI con PyTorch; el autor no documenta despliegue en vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de texto y no hay pesos GGUF publicados).
- Latencia y throughput: no disponibles; el autor solo reporta 6,0 minutos de entrenamiento completo (3 épocas) en RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Metrica relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_13-cifar10 | 85,8 M | 224 px, 196 tokens de parche | Accuracy CIFAR-10 test: 0,9861 | apache-2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | 85,8 M | 224 px, 196 tokens de parche | Preentrenamiento ImageNet-21k (no evaluado en CIFAR-10) | apache-2.0 | Hugging Face |
| Cualquier otra ejecución de la serie (semillas 0-19) | 85,8 M | 224 px | Accuracy CIFAR-10 test: no disponible en esta ficha | apache-2.0 | Hugging Face (repositorio del autor `finetunes`) |
| Otros clasificadores CIFAR-10 (ResNet, ConvNeXt afinados) | no disponible | no aplica | no disponible | no disponible | no disponible |

La comparación más directa es con el modelo base `google/vit-base-patch16-224-in21k` (misma arquitectura y número de parámetros, pero sin la cabeza de 10 clases) y con las otras 19 semillas de la serie, que comparten todo menos la semilla de afinado.

## Limitaciones y advertencias

- Dominio muy restringido: solo clasifica las 10 clases de CIFAR-10 (imágenes de 32x32 redimensionadas a 224 px); fuera de esa taxonomía y distribución las etiquetas carecen de sentido.
- Sesgos: heredados de ImageNet-21k y de CIFAR-10; posibles sesgos por clase y sensibilidad a la calidad y resolución de la imagen de entrada.
- Riesgo de alucinación: no aplica como en modelos generativos, pero sí hay riesgo de sobreconfianza (forzar una de las 10 clases en imágenes fuera de dominio con probabilidades altas).
- Reproducibilidad bit a bit condicionada: requiere el mismo GPU (RTX 5070 Ti), stack de software (CUDA 13.2, torch 2.16.0, transformers 5.27.1) y kernel GELU de Hub; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- Licencia apache-2.0: permite uso comercial sin restricciones adicionales documentadas; aun así, la calidad fuera de CIFAR-10 no está garantizada.
- Cero descargas y cero "likes" en el momento de la consulta: no existe evidencia de uso en producción ni validación independiente.
- No hay parámetros de generación, chat, agentes ni multilingüismo; cualquier aplicación conversacional o de recuperación de información queda fuera de su alcance.
- Los resultados del `model-index` están marcados con `verified: false`; conviene re-evaluar contra el split de test con el código de `training/` antes de usarlos en publicaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_13-cifar10
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel de activación usado: https://huggingface.co/kernels-community/activation
- Código de entrenamiento y `uv.lock`: carpeta `training/` dentro del repositorio del modelo
