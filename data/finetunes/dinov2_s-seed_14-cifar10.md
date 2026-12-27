# finetunes/dinov2_s-seed_14-cifar10

## Resumen

`dinov2_s-seed_14-cifar10` es un ajuste fino completo (*full fine-tune*) del backbone de visión `facebook/dinov2-small` sobre el conjunto de datos `uoft-cs/cifar10`, con una nueva cabeza de clasificación lineal para 10 clases. Lo publica la organización `finetunes` dentro de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparámetros, pensada para estudiar **multiplicidad predictiva** (predictive multiplicity): cuánto varían las predicciones entre modelos entrenados con distinta semilla.

El modelo cuenta con 22.064.266 parámetros totales y un tamaño de repositorio de 0,1 GB en formato `safetensors`, cargable directamente con la librería `transformers` mediante el pipeline `image-classification`. La entrada estándar es de 224 px, con redimensionado a 256 y recorte central en evaluación.

Su relevancia es metodológica más que de producto: no busca superar el estado del arte en CIFAR-10, sino servir como artefacto reproducible (con logits y embeddings de test exportados en `eval_logits.npy` y `eval_embeddings.npy`) para analizar incertidumbre, desacuerdo entre modelos y robustez de la clasificación. El entrenamiento completo dura apenas 3,2 minutos en una GPU de consumo (RTX 5070 Ti), lo que facilita reproducir la serie completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) de tipo DINOv2, backbone `facebook/dinov2-small` con cabeza lineal de clasificación |
| Parametros totales | 22.064.266 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de imagen a 224 px) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (no aplica: clasificación de imágenes, sin componente de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small` (revisión `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer autosupervisado que se ajusta por completo, con una nueva cabeza de clasificación lineal para las 10 clases de CIFAR-10. El preprocesado usa imágenes de 224 px: en entrenamiento, `RandomResizedCrop` con escala [0,5, 1,0] y *flip* horizontal; en evaluación, redimensionado a 256 y recorte central.

El entrenamiento se realizó sobre el split `train` de `uoft-cs/cifar10` (revisión `0b2714987fa478483af9968de7c934580d0bb9a2`) y se evaluó en `test`. Hiperparámetros: 3 épocas, lote de 64, AdamW con lr 2e-05, *weight decay* 0,05 (no aplicado a sesgos ni normalizaciones), 10 % de *warmup* seguido de decaimiento coseno, recorte de gradiente 1,0 y autocast en bf16. No hubo selección de modelo: se publica el estado tras la última época. El tiempo total de entrenamiento fue de 3,2 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801).

La reproducibilidad es un objetivo explícito del proyecto. La semilla de ajuste fino (inicialización de la cabeza, aumento de datos, *dropout* y orden de los datos) es 14, y el commit del repositorio es `a7a435d982a734732e9a7c268fb509f26012785d`. El autor advierte de un detalle técnico: `transformers` 5 sustituye la activación GELU del modelo por el kernel del Hub `kernels-community/activation` (revisión `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuya pasada hacia delante coincide bit a bit con `torch.nn.functional.gelu`, pero cuyo gradiente en float32 difiere hasta ~1e-6. Con `USE_HUB_KERNELS=0` el resultado varía ligeramente; la revisión `6064191d675bef0616c20c22cc66a24bf7a800f1` (usada en las primeras semillas) produce resultados idénticos bit a bit. La igualdad bit a bit solo cabe esperarla en la misma GPU y pila de software. El código completo de entrenamiento, la configuración y el `uv.lock` están en el directorio `training/` del repositorio.

## Capacidades

- Clasificación de imágenes en 10 clases (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco, camión) propias de CIFAR-10.
- Extracción de características: el modelo expone el vector de la última capa oculta, ya que el autor publica `eval_embeddings.npy` (float16) con la entrada de la capa lineal final para cada ejemplo de test.
- Inferencia directa mediante el pipeline `image-classification` de `transformers`.
- Diseño experimental para estudiar multiplicidad predictiva: los logits completos del split de test están en `eval_logits.npy`, en el orden del conjunto de datos.
- No soporta generación de texto, código, matemáticas, tool calling, agentes, razonamiento multiturno ni capacidades multimodales o de audio.

## Casos de uso

- Investigación sobre multiplicidad predictiva: el caso de uso principal. La serie de 20 semillas permite medir el desacuerdo entre modelos de la misma familia con los mismos datos e hiperparámetros; bastan `eval_logits.npy` de cada semilla para calcular métricas de consenso, varianza de confianza y subconjuntos ambiguos.
- Calibración y estimación de incertidumbre: los logits de test permiten aplicar temperature scaling, conformal prediction o ensembles de las 20 semillas y evaluar su cobertura real frente a la precisión individual declarada (0,9862).
- Docencia y formación en aprendizaje profundo: el ajuste completo en 3,2 minutos con una configuración y un `uv.lock` versionados lo convierte en un laboratorio reproducible para enseñar fine-tuning de ViT, semillas y determinismo de kernels.
- Validación de herramientas de extracción de características: los embeddings float16 del split de test sirven para probar clasificadores lineales alternativos, proyecciones o técnicas de análisis de representaciones sin reejecutar el modelo.
- Referencia para pipelines de visión en producción de bajo coste: un clasificador de 10 clases con 22 M de parámetros y 0,1 GB de repositorio cabe en entornos muy limitados y sirve como línea base rápida en un pipeline de clasificación de imágenes de baja resolución.
- Comprobación de reproducibilidad de infraestructura: el modelo y su documento de procedencia (versiones exactas de `torch`, `transformers`, `accelerate`, CUDA y cuDNN) permiten auditar si una plataforma de entrenamiento reproduce resultados bit a bit.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (métricas no verificadas, `verified: false`):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Accuracy | `uoft-cs/cifar10` | test | 0,9862 |
| Macro F1 | `uoft-cs/cifar10` | test | 0,9862 |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval o similares no aplican a un clasificador de imagen; no hay datos frente a otros backbones ni frente a otros clasificadores de CIFAR-10).

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida, aproximadamente 0,1 GB en float32 para los 22 M de parámetros, más el coste de activaciones por lotes de imágenes a 224 px, que domina el consumo.
- GPU recomendadas: el autor entrenó en NVIDIA GeForce RTX 5070 Ti; para inferencia basta cualquier GPU moderna con bf16/fp16. No se documentan cifras para A100/H100 por ser sobredimensionadas para este modelo.
- Cabe sobradamente en GPU de consumo: RTX 4090, RTX 5070 Ti, RTX 3090, RTX 4060 o incluso GPUs integradas con asignación de memoria suficiente; también es viable en CPU.
- Opciones de despliegue: `transformers` (pipeline `image-classification`), `torch` nativo y cualquier servidor compatible con `safetensors`; no se documentan instrucciones para vLLM, llama.cpp ni Ollama (no aplican de forma estándar a un clasificador ViT).
- Latencia y throughput: no disponibles. Como referencia indirecta, el ajuste fino completo de 3 épocas sobre CIFAR-10 con lote 64 tardó 3,2 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Rendimiento CIFAR-10 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `dinov2_s-seed_14-cifar10` | 22.064.266 | Clasificación de imagen (10 clases) | Imagen 224 px | Accuracy 0,9862; macro F1 0,9862 | apache-2.0 | Hugging Face |
| `facebook/dinov2-small` (base) | No disponible en la información | Extracción de características | Imagen 224 px | No disponible (modelo base sin cabeza de clasificación) | No disponible en la información | Hugging Face |
| Otras 19 semillas de la misma serie (`finetunes`) | 22.064.266 (idéntico por diseño) | Clasificación de imagen | Imagen 224 px | No disponible en la información | apache-2.0 | Hugging Face |

No hay datos en la información proporcionada para comparar con otros clasificadores de CIFAR-10 ni con otros backbones de la familia DINOv2.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en las 10 clases de CIFAR-10 y en imágenes de baja resolución reescaladas a 224 px; no generaliza a otro dominio sin reentrenamiento.
- Riesgo de alucinación entendido como sobreconfianza o clasificación forzada: con 10 clases cerradas, cualquier imagen fuera de esos dominios se asignará a una de las 10 etiquetas sin mecanismo de rechazo.
- Sesgos del conjunto CIFAR-10 (composición de clases, procedencia de las imágenes) se heredan en las predicciones; no hay documentación de análisis de sesgo.
- No hay selección de modelo: se publica el estado tras la última época, sin validación intermedia, lo que impide saber si el punto elegido es el óptimo ni qué dispersión habría con otra semilla.
- La reproducibilidad bit a bit depende del kernel GELU del Hub y de la GPU y pila de software exactas; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente (gradiente distinto en float32, hasta ~1e-6).
- Las métricas del `model-index` están marcadas como no verificadas; no figuran métricas de validación ni intervalos de confianza.
- Licencia apache-2.0: uso comercial permitido con las obligaciones habituales de atribución y aviso de licencia; no hay restricciones adicionales documentadas.
- Ausencia de guía sobre cuantización, exportación a ONNX/TensorRT o integración en servidores de producción; solo se documentan los scripts de entrenamiento en `training/`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_14-cifar10
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Código de entrenamiento, configuración y `uv.lock`: directorio `training/` del repositorio anterior (no se ha podido verificar una URL directa independiente en la información disponible)
