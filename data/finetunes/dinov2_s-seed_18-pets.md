# finetunes/dinov2_s-seed_18-pets

## Resumen

`dinov2_s-seed_18-pets` es un modelo de clasificacion de imagenes obtenido mediante fine-tuning completo de `facebook/dinov2-small` sobre el conjunto Oxford-IIIT Pet (`timm/oxford-iiit-pet`, 37 clases de razas de perros y gatos). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparametros, variando unicamente la semilla de entrenamiento.

El modelo tiene 22.085.029 parametros y una licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su relevancia no es tanto el rendimiento absoluto (93,32 % de accuracy en test) como su caracter reproducible y controlado: forma parte de un estudio de multiplicidad predictiva, donde se comparan las predicciones de modelos entrenados de forma identica salvo por la semilla.

Incluye artefactos auxiliares (`eval_logits.npy` y `eval_embeddings.npy`) con los logits y las representaciones de la ultima capa para todas las imagenes del split de test, lo que facilita analisis de desacuerdo entre ejecuciones sin necesidad de reejecutar la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) DINOv2-small con cabeza lineal de clasificacion nueva |
| Parametros totales | 22.085.029 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Backbone `facebook/dinov2-small` (revision `ed25f3a31f01632728cabb09d1542f84ab7b0056`) con fine-tuning completo y una nueva cabeza de clasificacion lineal para 37 clases. La entrada es de 224 px; en entrenamiento se aplica `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal, y en evaluacion resize a 256 px con center crop.

El entrenamiento usa el split `train` de `timm/oxford-iiit-pet` (revision `089695c834a7deb60505b7cc506672db1c31a6aa`) y evalua sobre `test`. Hiperparametros: 10 epocas, batch 32, AdamW con lr 2e-05, weight decay 0.05 (no aplicado a sesgos ni normas), 10 % de warmup seguido de decaimiento coseno, gradient clipping 1.0 y autocast bf16. No hay seleccion de modelo: se publica el modelo de la ultima epoca. El entrenamiento completo duro 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La semilla de fine-tuning (inicializacion de la cabeza, aumento de datos, dropout y orden de los datos) es 18. Se habilitaron algoritmos deterministas; la igualdad bit a bit solo es esperable en la misma GPU y stack de software. Nota tecnica del autor: `transformers` 5 sustituye la activacion GELU por el kernel del Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo forward coincide con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta aproximadamente 1e-6; con `USE_HUB_KERNELS=0` el resultado varia ligeramente.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de perro y gato (Oxford-IIIT Pet).
- Extraccion de representaciones: el modelo expone el embedding de entrada a la capa lineal final (publicado en `eval_embeddings.npy` para el split de test).
- Inferencia directa mediante el pipeline `image-classification` de `transformers`.
- Compatible con Hugging Face Inference Endpoints (`endpoints_compatible`).
- No soporta tool calling, agentes, generacion de texto, codigo, matematicas ni capacidades multimodales mas alla de la clasificacion de imagen.

## Casos de uso

- Clasificacion de razas en aplicaciones de adopcion o refugios: el modelo asigna una de 37 clases a una foto de mascota, util para etiquetado automatico de fichas de animales con un pipeline de una sola llamada.
- Estudio de multiplicidad predictiva: al existir 20 ejecuciones con semillas distintas, permite medir el desacuerdo entre modelos equivalentes usando los logits precalculados en `eval_logits.npy` sin reejecutar inferencia.
- Seleccion de modelos y calibracion de incertidumbre: los logits por ejemplo del split de test sirven para ajustar tecnicas de calibracion (temperature scaling, conformal prediction) sobre un caso controlado.
- Baseline de comparacion para fine-tuning en vision: sirve como referencia reproducible (config, `uv.lock` y codigo en `training/`) frente a nuevas tecnicas de ajuste o aumentos de datos.
- Demostracion docente de reproducibilidad: el repositorio documenta versiones exactas de librerias, commits y hardware, lo que lo convierte en un ejemplo practico de entrenamiento determinista.
- Prototipado de clasificadores de imagen de bajo coste: con 22 millones de parametros y 0,1 GB de repo, se puede desplegar en CPU o en GPU de consumo para validar una idea antes de escalar a un backbone mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Split | Valor |
|---|---|---|
| Accuracy | test | 0,9332 |
| Macro F1 | test | 0,9326 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 90-100 MB para los pesos (22,08 M de parametros) mas el overhead de activaciones y el pipeline de imagen.
- VRAM estimada en bf16/fp16: aproximadamente 50 MB de pesos. Cabe sobradamente en cualquier GPU de consumo, incluso en iGPU y CPU.
- GPU recomendadas: ninguna especifica; el entrenamiento se realizo en una RTX 5070 Ti, pero el modelo es lo bastante pequeno para ejecutarse en CPU.
- Cabe en GPU de consumo: si, en cualquier modelo (GTX 1060, RTX 3060, RTX 4090, etc.) y tambien en CPU.
- Opciones de despliegue: `transformers` (pipeline `image-classification`), Hugging Face Inference Endpoints, y exportacion a ONNX u otros formatos desde el propio `transformers` (no documentada en la model card).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota sobre el kernel GELU: si se instala el paquete `kernels`, `transformers` 5 carga el kernel del Hub por defecto; para reproducir exactamente los resultados bit a bit hay que usar la misma revision del kernel o fijar `USE_HUB_KERNELS=0` asumiendo pequenas diferencias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2_s-seed_18-pets (este) | 22,08 M | imagen 224 px | accuracy 0,9332 / macro F1 0,9326 (test, declarado) | Apache 2.0 | Hugging Face (0 descargas) |
| facebook/dinov2-small | 22,08 M | imagen 224 px | no disponible | Apache 2.0 | Hugging Face |
| Otras semillas de la serie `finetunes` (0-19) | 22,08 M | imagen 224 px | no disponible en esta ficha | Apache 2.0 | Hugging Face |

No hay datos publicados en la informacion disponible sobre el rendimiento de los modelos comparables en Oxford-IIIT Pet, por lo que no se puede establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Entrenado exclusivamente con 37 clases de razas de perro y gato de Oxford-IIIT Pet; no generaliza a otras categorias ni a especies fuera del dominio.
- Sin seleccion de modelo: se publica el checkpoint de la ultima epoca, no el mejor en validacion, lo que puede dejar margen de mejora.
- Riesgo de alucinacion: inherente a la clasificacion; el modelo siempre asigna una de las 37 clases aunque la imagen no corresponda a ninguna, sin mecanismo documentado de rechazo.
- Sesgos: no se documentan analisis de sesgo; el dataset de origen puede presentar desequilibrio entre razas y condiciones de captura.
- Reproducibilidad bit a bit limitada al mismo hardware y stack de software (se indica explicitamente en la model card).
- Rendimiento declarado pero no verificado (`verified: false` en el model-index): no hay validacion independiente de las metricas.
- Uso comercial permitido por la licencia Apache 2.0, sin clausulas restrictivas adicionales documentadas.
- El modelo no procesa texto ni mantiene contexto conversacional; cualquier caso de uso con lenguaje requiere otro componente.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_18-pets
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Codigo y configuracion de entrenamiento: carpeta `training/` del repositorio en Hugging Face
- Paper de DINOv2: no disponible en la informacion proporcionada
- Blog o demo: no disponibles en la informacion proporcionada
