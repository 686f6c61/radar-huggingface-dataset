# masterofaudio2077/Ageis-image-safety-classifier-dinov3-onnx-int8

## Resumen

Ageis ONNX INT8 es la version cuantizada dinamicamente a INT8 del clasificador binario de seguridad de imagenes Ageis, construido sobre un fine-tune parcial de DINOv3 ViT-H+/16. El modelo devuelve la probabilidad de que una imagen viole una politica de seguridad, lo que lo convierte en un componente de tipo guardrail para pipelines de moderacion de contenido visual. Lo publica el usuario masterofaudio2077 y deriva del modelo base Ageis-image-safety-classifier-dinov3.

La relevancia de esta variante concreta esta en el empaquetado: un unico fichero ONNX de aproximadamente 808 MiB que integra el preprocesado dentro del grafo (division por 255 y normalizacion con media y desviacion tipica), de modo que la unica entrada es un tensor RGB crudo en float32 de forma [B,3,224,224]. El backbone esta cuantizado a INT8 por tensor y la cabeza lineal se mantiene en FP32 para preservar AUC y el comportamiento en la cola de falsos positivos.

El objetivo declarado es el despliegue en CPU sin GPU, con inferencia via ONNX Runtime y soporte de batch dinamico. La cuantizacion es post-entrenamiento y sin calibracion (data-free dynamic quantization), por lo que no hubo reentrenamiento ni QAT. El modelo conserva la licencia DINOv3 de Meta, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-H+/16 (transformer de vision) con cabeza lineal sobre concatenacion de token CLS y media de tokens de parche |
| Parametros totales | no disponible (el modelo base BF16 ocupa 1.681.262.366 bytes, aproximadamente 1,57 GiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen, entrada fija de 224x224) |
| Tipos de cuantizacion | INT8 dinamico por tensor (QInt8) en operaciones MatMul del backbone; cabeza Gemm en FP32 |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de texto) |
| Licencia | DINOv3 License (Meta), licencia "other" en el Hub |
| Formato de pesos | ONNX, IR 11, opset 23; fichero model.onnx de 847.353.583 bytes (aproximadamente 808 MiB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune parcial de DINOv3 ViT-H+/16, un transformer de vision con parches de 16x16 y resolucion de entrada de 224x224. La cabeza de clasificacion es lineal y opera sobre la concatenacion del token CLS con la media de los tokens de parche, una eleccion que agrega informacion global y local de la imagen. La salida es una probabilidad sigmoide unica en [0,1] que representa la probabilidad de violacion de politica de seguridad.

Esta variante aplica cuantizacion dinamica post-entrenamiento sobre el backbone, sin calibracion ni datos de calibracion, y mantiene la capa Gemm final en FP32. Segun la model card, la cuantizacion dinamica por canal se probo y produjo salidas invalidas con ONNX Runtime 1.31.1 (puntuaciones colapsadas cerca de cero), por lo que se opto por cuantizacion por tensor. Cuantizar la cabeza Gemm degradaba de forma medible el AUC y la tasa de falsos positivos en la cola, de ahi su conservacion en FP32. El preprocesado (division por 255 y normalizacion con media y desviacion tipica del modelo) esta embebido en el grafo ONNX.

No se dispone de informacion sobre el volumen de datos de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no aparecen en la informacion proporcionada.

## Capacidades

- Clasificacion binaria de seguridad de imagenes: devuelve una probabilidad de violacion de politica, no etiquetas multiclase.
- Inferencia en CPU mediante ONNX Runtime con el proveedor CPUExecutionProvider.
- Procesamiento por lotes con batch dinamico.
- Preprocesado integrado en el grafo: acepta tensores RGB crudos en float32 de rango 0-255 y forma [B,3,224,224].
- Uso como guardrail en pipelines de moderacion de contenido visual.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni procesamiento de lenguaje, audio o video.
- No dispone de modo thinking ni de salidas estructuradas mas alla de la probabilidad escalar.

## Casos de uso

- Moderacion previa a publicacion en plataformas de contenido generado por usuarios: el clasificador actua como filtro de primera linea sobre cada imagen subida, derivando a revision humana solo los casos con probabilidad cercana al umbral configurado.
- Filtrado de datasets de entrenamiento: permite descartar imagenes potencialmente inseguras antes de incorporarlas a un corpus de entrenamiento, ejecutando el modelo en CPU sobre lotes grandes sin depender de GPU.
- Guardrail en pipelines de generacion de imagenes: se puede insertar como comprobacion de salida para bloquear o marcar generaciones que violen la politica, con umbral ajustado al nivel de recall objetivo (por ejemplo, 0,8443 para 95 % de recall en la version INT8).
- Moderacion en entornos con recursos limitados: al ejecutarse en CPU con ONNX Runtime y un unico fichero de 808 MiB, encaja en servidores sin GPU o en despliegues edge donde no es viable cargar el modelo BF16 de 1,57 GiB.
- Auditoria de contenido almacenado: procesamiento por lotes de catalogos de imagenes historicas para detectar material que incumpla la politica vigente, aprovechando el batch dinamico.
- Sistemas de confianza y seguridad en plataformas de mensajeria: clasificacion de adjuntos de imagen antes de su entrega, con recalibracion de umbrales sobre datos propios para reducir falsos positivos.

## Benchmarks y rendimiento

La evaluacion de paridad se realizo sobre un subconjunto estratificado determinista de 2.000 imagenes (400 de cada una de cinco fuentes disponibles: tres de contenido inseguro y dos limpias), comparando las puntuaciones INT8 con las de referencia BF16 del modelo base para las mismas imagenes.

| Metrica | Referencia BF16 | ONNX INT8 | Delta |
|---|---:|---:|---:|
| ROC-AUC | 0,999336 | 0,998909 | -0,000427 |
| PR-AUC | 0,999568 | 0,999294 | -0,000274 |
| FPR @ 95 % recall | 0,1250 % | 0,5000 % | +0,3750 pp |
| FPR @ 99 % recall | 1,5000 % | 1,8750 % | +0,3750 pp |
| MAE de puntuacion | no disponible | 0,015926 | no disponible |
| Correlacion de puntuacion | no disponible | 0,990581 | no disponible |

El benchmark completo del modelo base (100.683 imagenes) reporta ROC-AUC de 0,999615, FPR@95 de 0,0237 % y FPR@99 de 0,3709 %. El subconjunto de 2.000 imagenes contiene 800 negativos, por lo que las diferencias en la cola de falsos positivos deben interpretarse como aproximadas. Los umbrales recomendados para la version INT8 son 0,8443 (95 % recall) y 0,2324 (99 % recall), frente a 0,9959 y 0,7892 del modelo BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso CPU; en GPU, el fichero ONNX de 808 MiB requiere aproximadamente 1-2 GB de memoria considerando activaciones y overhead de runtime.
- GPU recomendadas: no especificadas en la informacion disponible; el modelo esta disenado para CPU y no se han publicado pruebas en GPU.
- Cabe en GPU consumer: si, por tamano de pesos (menos de 1 GB), aunque no hay datos de rendimiento publicados en ese escenario.
- Opciones de despliegue: ONNX Runtime con CPUExecutionProvider (unico proveedor documentado en la model card); otros runtimes compatibles con ONNX no estan verificados.
- Latencia y throughput: aproximadamente 0,5 imagenes por segundo en el runtime de prueba (4 vCPU de Kaggle, batch 8, cuatro hilos). Servidores CPU o GPU seran mas rapidos, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ageis ONNX INT8 (este modelo) | no disponible (808 MiB en INT8) | no aplica (224x224) | ROC-AUC 0,998909 en subconjunto de 2.000 imagenes | DINOv3 License | Hugging Face, ONNX |
| Ageis-image-safety-classifier-dinov3 (base BF16) | no disponible (1,57 GiB en BF16) | no aplica (224x224) | ROC-AUC 0,999615 en benchmark completo de 100.683 imagenes | DINOv3 License | Hugging Face |
| Clasificadores de moderacion genericos (por ejemplo, basados en CLIP o ResNet) | no disponible | no aplica | no disponible | variable | variable |

No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada, por lo que la comparativa cuantitativa con otros clasificadores de seguridad queda limitada al modelo base del mismo autor.

## Limitaciones y advertencias

- La cuantizacion dinamica INT8 desplaza la distribucion de puntuaciones; es imprescindible usar los umbrales especificos de INT8 o recalibrar sobre datos propios.
- Es cuantizacion post-entrenamiento, no QAT: no hubo reentrenamiento para compensar la perdida de precision.
- El modelo esta especializado en clasificacion de seguridad y no es un clasificador de imagenes de proposito general.
- Para decisiones de alto impacto se recomienda revision humana; el propio autor lo advierte.
- El subconjunto de evaluacion tiene solo 800 negativos, por lo que las tasas de falsos positivos en la cola son estimaciones gruesas (1-4 imagenes por punto porcentual).
- El throughput en CPU es bajo (aproximadamente 0,5 imagenes por segundo en el runtime de prueba), lo que limita su uso en escenarios de muy alto volumen sin escalado horizontal.
- La licencia DINOv3 de Meta condiciona el uso comercial; es necesario revisar sus terminos antes de desplegar en produccion.
- No se han publicado datos sobre sesgos del modelo, cobertura idiomatica (irrelevante al ser vision) ni comportamiento en dominios de imagen distintos a los del benchmark.
- Riesgo de alucinacion en sentido estricto no aplica, pero si existe riesgo de clasificacion erronea en imagenes ambiguas o fuera de distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masterofaudio2077/Ageis-image-safety-classifier-dinov3-onnx-int8
- Modelo base: https://huggingface.co/masterofaudio2077/Ageis-image-safety-classifier-dinov3
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Ficheros del repositorio: config.json, model.onnx, benchmark.json, quantization.json, assets/cover.webp
