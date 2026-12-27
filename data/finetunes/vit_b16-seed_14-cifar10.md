# finetunes/vit_b16-seed_14-cifar10

## Resumen

`vit_b16-seed_14-cifar10` es un ajuste fino completo de `google/vit-base-patch16-224-in21k` sobre el conjunto de datos CIFAR-10 (10 clases), publicado por el usuario `finetunes` en Hugging Face. Se trata de un Vision Transformer (ViT-B/16) de 85,8 millones de parametros con parches de 16x16 y entrada de 224 px, que sustituye la cabeza de clasificacion original por una nueva de 10 clases entrenada desde cero.

El modelo forma parte de una serie de 20 ejecuciones (semillas 0-19) que comparten backbone, datos e hiperparametros y difieren unicamente en la semilla de ajuste fino. El objetivo declarado es el estudio de la multiplicidad predictiva: analizar como pequenas variaciones en la inicializacion y el orden de los datos producen predicciones distintas en ejemplos concretos. El repositorio incluye ademas los logits de evaluacion (`eval_logits.npy`) y las embeddings de entrada de la capa lineal final (`eval_embeddings.npy`) para cada ejemplo del split de test, lo que facilita ese tipo de analisis.

Su relevancia es metodologica mas que de rendimiento bruto: ofrece un punto de referencia reproducible (codigo, configuracion y `uv.lock` incluidos, con semilla fijada en 14) para investigar calibracion, desacuerdo entre modelos y estabilidad de predicciones en vision por computador. El entrenamiento completo requirio 6,0 minutos en una NVIDIA GeForce RTX 5070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), transformer de codificador con parches de 16x16 |
| Parametros totales | 85.806.346 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen de 224x224 px) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible (tarea de clasificacion de imagenes, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ViT-B/16 estandar: divide la imagen de entrada de 224x224 px en parches de 16x16 (196 tokens), los proyecta a una dimension de 768 y los procesa con 12 capas de atencion multi-cabeza. Se partio del checkpoint `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`) y se realizo un ajuste fino completo con una cabeza de clasificacion nueva para 10 clases.

El entrenamiento uso el split `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) y evaluacion sobre `test`. Preprocesado: RandomResizedCrop con escala [0,5, 1,0] y flip horizontal en entrenamiento; redimensionado a 256 px y recorte central en evaluacion. Hiperparametros: 3 epocas, batch 64, AdamW con learning rate 3e-5, weight decay 0,05 (sin aplicar a sesgos ni capas de normalizacion), 10 % de warmup seguido de decaimiento coseno, gradient clipping de 1,0 y autocast en bf16. No hubo seleccion de modelo: se publica el resultado tras la ultima epoca.

La reproducibilidad esta documentada en detalle: semilla de ajuste fino 14 (inicializacion de cabeza, aumentos de datos, dropout y orden de datos), commit del repositorio `a7a435d982a734732e9a7c268fb509f26012785d`, algoritmos deterministas activados y versiones exactas de `torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, `scikit-learn` 1.10.0 y `numpy` 2.5.5. Se advierte de que `transformers` 5 sustituye la activacion GELU por el kernel del Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo forward coincide bit a bit con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta aproximadamente 1e-6; con `USE_HUB_KERNELS=0` la reproduccion bit a bit no se garantiza.

## Capacidades

- Clasificacion de imagenes en 10 clases de CIFAR-10: avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion.
- Extraccion de caracteristicas visuales: las embeddings de la entrada de la capa lineal final se publican en el repositorio, lo que permite reutilizar el backbone como extractor congelado.
- Inferencia via `transformers` con `pipeline("image-classification")`.
- Analisis de incertidumbre y multiplicidad predictiva mediante los logits por ejemplo disponibles en `eval_logits.npy`.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agentes ni soporte multilingue: es un modelo exclusivamente discriminativo de vision.
- No incluye modo de razonamiento ni capacidades de audio o video.

## Casos de uso

- Estudio de multiplicidad predictiva: entrenando y comparando las 20 semillas de la serie, se pueden identificar ejemplos de CIFAR-10 en los que modelos con identico backbone y datos discrepan en la etiqueta predicha, y cuantificar la proporcion de casos ambiguos.
- Calibracion y deteccion de incertidumbre: los logits por ejemplo del split de test permiten ajustar temperaturas, calcular entropia predictiva y evaluar metodos de conformal prediction sin necesidad de reejecutar la inferencia.
- Linea base reproducible para experimentos de vision: gracias a la semilla fijada, el commit y el `uv.lock`, sirve como referencia controlada frente a la que medir tecnicas de regularizacion, aumentos de datos o cambios de optimizador.
- Destilacion y aprendizaje por transferencia: las embeddings en float16 de la capa previa a la clasificacion se pueden usar para entrenar cabezas ligeras, clasificadores lineales o modelos de destilacion sobre CIFAR-10 u otros conjuntos de baja resolucion.
- Prototipado rapido de clasificadores de 10 clases en imagenes de baja resolucion: el ajuste completo cuesta 6 minutos en una GPU de consumo, por lo que el modelo es adecuado como punto de partida para conjuntos propios con estructura similar.
- Auditoria de sesgo y equidad entre semillas: al disponer de 20 ejecuciones equivalentes, se puede medir la varianza de la precision por clase (por ejemplo, gato frente a perro) y detectar clases especialmente inestables.
- Evaluacion de infraestructura de inferencia: con 85,8 millones de parametros y un repositorio de 0,3 GB, es un banco de pruebas barato para medir latencia y throughput de servidores de clasificacion de imagenes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| uoft-cs/cifar10 | test | Accuracy | 0,9851 |
| uoft-cs/cifar10 | test | Macro F1 | 0,9851 |

Ambas metricas coinciden en 0,9851, lo que indica un rendimiento equilibrado entre las 10 clases. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,4 GB de pesos (85,8 M de parametros x 4 bytes) mas activaciones; en bf16 o fp16, aproximadamente 0,35 GB de pesos mas activaciones.
- GPU recomendadas para entrenamiento: el autor uso una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, con un tiempo de 6,0 minutos para el ajuste fino completo de 3 epocas.
- Cabe holgadamente en GPU de consumo: cualquier tarjeta con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090, entre otras) es suficiente para inferencia.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, servidores compatibles con la API de inferencia del Hub (el modelo esta marcado como `endpoints_compatible`), y exportacion a ONNX u otros formatos mediante herramientas estandar de `transformers`, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota de reproducibilidad: la igualdad bit a bit solo se espera en el mismo modelo de GPU y con la misma pila de software; el kernel GELU del Hub debe coincidir en revision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_14-cifar10 | 85,8 M | Imagen 224x224 px | Accuracy 0,9851 (test, declarado) | Apache 2.0 | Hugging Face, `transformers` |
| google/vit-base-patch16-224-in21k | 86 M aprox. | Imagen 224x224 px | No ajustado a CIFAR-10 (clasificacion ImageNet-21k) | Apache 2.0 | Hugging Face |
| Otras semillas de la serie `finetunes/vit_b16-seed_*-cifar10` (0-19) | 85,8 M | Imagen 224x224 px | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

El modelo base `google/vit-base-patch16-224-in21k` no es directamente comparable en tarea, ya que su cabeza esta entrenada sobre ImageNet-21k y no sobre las 10 clases de CIFAR-10. Las restantes semillas de la serie comparten arquitectura, datos e hiperparametros y solo difieren en la semilla, por lo que la comparacion entre ellas mide variabilidad de entrenamiento y no capacidad.

## Limitaciones y advertencias

- Dominio muy restringido: solo reconoce las 10 clases de CIFAR-10 y fue entrenado con imagenes de 32x32 px reescaladas a 224 px, por lo que su comportamiento fuera de ese dominio no esta garantizado.
- Riesgo de alucinacion en sentido clasico inexistente (no genera texto), pero si riesgo de sobreconfianza: siempre asigna una de las 10 etiquetas, incluso ante imagenes que no pertenecen a ninguna clase.
- Las metricas declaradas (0,9851) no estan verificadas (`verified: false` en el `model-index`); proceden del autor y no de un tercero.
- La reproducion bit a bit depende del kernel GELU del Hub (`kernels-community/activation`, revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), del modelo de GPU y de la pila de software exacta; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- No hubo seleccion de modelo por validacion: se publica el checkpoint de la ultima epoca, lo que puede no ser optimo para el conjunto de test.
- El conjunto CIFAR-10 contiene imagenes de baja resolucion y etiquetas potencialmente ambiguas; los sesgos del dataset de origen se trasladan al modelo.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio esta orientado a investigacion sobre multiplicidad predictiva y no incluye garantia de idoneidad para produccion.
- No se documentan cuantizaciones ni despliegue fuera de `transformers`, por lo que el soporte en motores alternativos no esta avalado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_14-cifar10
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU utilizado: https://huggingface.co/kernels-community/activation
