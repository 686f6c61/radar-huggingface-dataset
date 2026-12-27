# finetunes/dinov2_s-seed_9-cifar10

## Resumen

`dinov2_s-seed_9-cifar10` es un modelo de clasificacion de imagenes publicado por la organizacion `finetunes` el 27 de diciembre de 2026. Consiste en un ajuste fino completo (*full fine-tune*) del backbone de vision `facebook/dinov2-small` sobre el conjunto de datos CIFAR-10 (10 clases, imagenes de 32x32 ampliadas a 224 px), con una nueva cabeza de clasificacion lineal. El resultado es un clasificador especifico para CIFAR-10 con una precision del 98,41 % en el split de test.

El modelo no busca ser un generalista de vision, sino un artefacto experimental reproducible: es una de las 20 ejecuciones (semillas 0-19) con el mismo backbone, datos e hiperparametros que solo se diferencian en la semilla de ajuste fino, disenadas para estudiar *predictive multiplicity* (la variacion de predicciones entre modelos entrenados con datos identicos). Junto con los pesos se publican `eval_logits.npy` (logits de cada ejemplo de test en orden de dataset) y `eval_embeddings.npy` (representacion de entrada de la capa lineal final en float16).

Su relevancia es metodologica: al fijar todas las variables salvo la semilla y liberar los logits por ejemplo, permite analizar desacuerdos entre modelos, calibrar estimaciones de incertidumbre o auditar la reproducibilidad de un pipeline de fine-tuning con un coste de entrenamiento de 3,2 minutos en una RTX 5070 Ti. Con 22,06 millones de parametros y un repositorio de 0,1 GB, es un modelo ligero, rapido de evaluar y bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (DINOv2, self-supervised) con cabeza de clasificacion lineal |
| Parametros totales | 22.064.266 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen a 224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/INT4 publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El backbone es DINOv2-small de Facebook (Vision Transformer preentrenado de forma auto-supervisada con destilacion de conocimiento de DINOv2-large), fijado al commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`. Sobre ese backbone se anaden 10 clases de salida (CIFAR-10). No se detalla el numero de capas, dimension de embedding ni cabezas de atencion en la informacion proporcionada; corresponden a los del modelo base `facebook/dinov2-small`.

El ajuste fino es completo, no con adaptadores. Se entreno sobre el split `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) y se evaluo en `test`. Preprocesamiento: entrada a 224 px, con `RandomResizedCrop` de escala [0.5, 1.0] y volteo horizontal durante entrenamiento, y redimensionado a 256 con recorte central en evaluacion. Hiperparametros: 3 epocas, batch 64, AdamW con learning rate 2e-05 y weight decay 0.05 (excluido en biases y normas), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente a 1.0 y autocast en bf16. No hubo seleccion de modelo por validacion: se publica el modelo tras la ultima epoca. El entrenamiento duro 3,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. No se empleo RLHF ni DPO (no aplica a clasificacion). Detalle relevante para reproduccion: `transformers` 5 carga el kernel de Hub `kernels-community/activation` para la activacion GELU; la revision usada (`ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`) coincide bit a bit con `torch.nn.functional.gelu` en forward, pero su gradiente en float32 difiere hasta ~1e-6, por lo que con `USE_HUB_KERNELS=0` el resultado varia ligeramente. Los glorot bit a bit solo se garantizan en la misma GPU y stack de software.

## Capacidades

- Clasificacion de imagenes en 10 categorias de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion).
- Inferencia via `pipeline("image-classification")` de transformers con `AutoModel`/`AutoImageProcessor`.
- Salida de logits y embeddings de la ultima capa lineal publicados para los 10.000 ejemplos de test (`eval_logits.npy`, `eval_embeddings.npy` en float16), lo que habilita analisis de multiplicidad predictiva y calibracion.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso, capacidades de audio, *thinking mode* ni soporte multilingue (es un clasificador de vision especifico).

## Casos de uso

- Estudio de multiplicidad predictiva: entrenar o comparar las 20 semillas y medir, a partir de los logits publicados, la fraccion de ejemplos de test sobre los que dos modelos de la misma familia discrepan, la varianza segua por ejemplo y la cobertura de intervalos de prediccion a partir de ensembles.
- Auditoria de reproducibilidad de pipelines de fine-tuning: usar este repositorio como referencia para verificar que el propio pipeline produce los mismos pesos y logits, incluido el detalle del kernel GELU y las versiones fijadas en `uv.lock`.
- Clasificacion rapida de bajo coste en entornos controlados: etiquetar imagenes de 32x32 (o comprimidas) con un modelo de 22 M de parametros que ocupa ~0,1 GB, apto para prototipado en CPU o GPU consumer.
- Punto de partida para transfer learning en tareas de 10 clases similares: reemplazar la cabeza lineal y ajustar con un coste de minutos por ejecucion, usando el backbone DINOv2-small congelado o parcialmente descongelado.
- Benchnmark interno de pipelines ML: comparar throughput y precision entre librerias (transformers, ONNX Runtime, TensorRT) usando CIFAR-10 test como carga de trabajo estandar y los logits publicados como verdad de referencia.
- Educacion e investigacion en vision computacional: material docente reproducible para mostrar como la eleccion de semilla cambia la frontera de decision sin cambiar datos ni hiperparametros.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica (split test) | Valor |
|---|---|
| Accuracy | 0,9841 |
| Macro F1 | 0,9841 |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K, que ademas no aplican a un clasificador de vision) ni comparativas con otros modelos en la informacion disponible. La model card no reporta accuracy de validacion, curvas de aprendizaje ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: ~44 MB en fp32 (22,06 M de parametros) o ~22 MB en bf16/fp16/INT8; con activaciones y batches pequenos el pico real es del orden de cientos de MB a menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4060/4070, RTX 5070 Ti) o incluso CPU es suficiente para evaluacion por lotes; para 10.000 imagenes de test en una RTX 5070 Ti el modelo completo converge en minutos. No se publican medidas de latencia por imagen.
- Cabida en GPU consumer: si, con amplio margen; tambien en entornos sin GPU mediante inferencia en CPU.
- Opciones de despliegue: `transformers` (pipeline), `accelerate`/`torch.compile`, exportacion a ONNX y ejecucion con ONNX Runtime, TorchScript, TensorRT o `optimum`. No hay variantes GGUF para llama.cpp ni soporte en Ollama, por lo que no es una opcion por defecto en esos runners.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. El coste de entrenamiento documentado (3,2 minutos, 3 epocas, batch 64) da una idea del orden de magnitud para ciclos de reentrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| `finetunes/dinov2_s-seed_9-cifar10` | 22,06 M | 224 px | CIFAR-10 (10 clases) | apache-2.0 | Una de 20 semillas, reproducibilidad documentada |
| `facebook/dinov2-small` | ~22 M | 224 px (pacho 14) | Backbone sin cabeza | apache-2.0 | Necesita cabeza propia; no clasifica CIFAR-10 de serie |
| Resto de semillas `finetunes/dinov2_s-seed_*-cifar10` | 22,06 M | 224 px | CIFAR-10 | apache-2.0 | Mismo esquema, solo cambia la semilla |
| Clasificadores CIFAR-10 clasicos (ResNet-18, ConvNeXt-tiny) | 11-28 M | 32-224 px | CIFAR-10 | MIT / BSD / CC | Precisión tipica en CIFAR-10 del 95-99 % segun arquitectura; sin logits por ejemplo publicados |

Las alternativas equivalentes de la misma organizacion se diferencian unicamente por la semilla; no se han aportado tablas comparativas de precision frente a arquitecturas CNN o ViT de referencia, por lo que no se incluyen valores numericos de terceros.

## Limitaciones y advertencias

- Modelo especifico de CIFAR-10: no es un clasificador genaralista; fuera de esas 10 categorias y del regimen de imagenes similar (baja resolucion ampliada a 224 px) no cabe esperar rendimiento util.
- Las metricas del 98,41 % estan declaradas por el autor y no han sido verificadas; el propio `model-index` marca `verified: false`.
- Sin validacion ni seleccion de modelo: se publica la ultima epoca, por lo que no hay garantia de que sea el mejor punto de la curva de entrenamiento.
- Riesgo de alucinacion en el sentido de falsos positivos confiados: la cabeza lineal siempre asigna una de las 10 clases, incluso ante imagenes fuera de distribucion (OOD) o corruptas; se recomienda post-procesado tipo umbral de confianza o analisis de embeddings.
- Sesgos heredados del backbone DINOv2-small y de la composicion de CIFAR-10 (datos de baja resolucion, recopilados en contextos academicos); no se han publicado analisis de sesgos por grupo.
- Ausencia de datos de idiomas e internacionalizacion: la salida son etiquetas de clase en ingles.
- Licencia Apache 2.0: uso comercial permitido con atribucion y conservacion del aviso de licencia; al derivar de DINOv2 conviene revisar la licencia del modelo base.
- Reproduccion bit a bit no garantizada: depende de la GPU exacta, la revision del kernel GELU y las versiones de `torch`/`transformers`; con `USE_HUB_KERNELS=0` se producen diferencias minimas.
- No hay pesos cuantizados ni formato GGUF; el despliegue se limita a stacks que cargan safetensors o a exportaciones propias.
- `transformers` y `torch` en versiones muy recientes (main): la migracion a entornos con versiones anteriores puede requerir ajustar dependencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_9-cifar10
- Backbone base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU usado: https://huggingface.co/kernels-community/activation
- Documentacion de DINOv2 (paper y blog de Meta AI): no disponible como enlace en la informacion proporcionada
- Repositorio de codigo de entrenamiento: carpeta `training/` dentro del propio repositorio de Hugging Face
