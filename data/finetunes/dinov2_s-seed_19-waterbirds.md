# finetunes/dinov2_s-seed_19-waterbirds

## Resumen

`dinov2_s-seed_19-waterbirds` es un modelo de clasificacion de imagenes obtenido mediante un fine-tune completo de `facebook/dinov2-small` (un Vision Transformer de 22.058.114 parametros) sobre el conjunto de datos `grodino/waterbirds`, con dos clases. Lo publica el usuario `finetunes` y forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparametros y difieren unicamente en la semilla de entrenamiento, con el objetivo de estudiar multiplicidad predictiva.

El modelo no es un sistema generativo ni un asistente generalista: es un clasificador binario especializado en distinguir aves terrestres de aves acuaticas, con una ventana de entrada fija de 224 px y sin capacidad de procesar texto. Su interes practico esta en su papel como objeto de estudio metodologico (reproducibilidad, consistencia entre semillas, robustez por grupos) y como punto de partida para pipelines de clasificacion de fauna con herramientas del ecosistema Transformers.

Es relevante ahora porque la model card documenta de forma exhaustiva la trazabilidad del entrenamiento (commits del backbone y del dataset, versiones de paquetes, hardware, semilla, kernel GELU empleado) y publica artefactos auxiliares como `eval_logits.npy` y `eval_embeddings.npy`, lo que permite auditar directamente el comportamiento del modelo y las diferencias entre ejecuciones sin necesidad de reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-S/14, familia DINOv2), `dinov2_s`; extractor de caracteristicas con cabeza de clasificacion lineal añadida |
| Parametros totales | 22.058.114 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija de 224 px (resize 256 + center crop en evaluacion) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors en precision original; el repo ocupa 0,1 GB) |
| Idiomas soportados | no disponible (modelo solo de imagen) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales de las especificaciones:

| Parametro | Valor |
|---|---|
| Pipeline | image-classification |
| Numero de clases | 2 (landbird, waterbird) |
| Libreria | transformers |
| Dataset de entrenamiento | `grodino/waterbirds` (split `train`) |
| Dataset de evaluacion | `grodino/waterbirds` (split `test`) |
| Modelo base | `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`) |
| Semilla de fine-tune | 19 |
| Artefactos auxiliares | `eval_logits.npy`, `eval_embeddings.npy` (float16) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un Vision Transformer de la familia DINOv2 en su variante small (`dinov2_s`), preentrenada por el propio metodo DINOv2 (autosupervision) y adaptada aqui con un fine-tune completo y una nueva cabeza de clasificacion lineal para dos clases. No se emplea congelacion de capas: todos los pesos del backbone se actualizan. Dado que el modelo no maneja texto, no hay tokenizador, ni ventana de contexto, ni mecanismos de decodificacion especulativa.

El entrenamiento se realizo sobre el split `train` de `grodino/waterbirds` durante 10 epocas, con batch de 32, optimizador AdamW a tasa de aprendizaje 2e-05, weight decay 0.05 (no aplicado a sesgos ni normalizaciones), warmup del 10 % seguido de decaimiento coseno, recorte de gradientes a 1.0 y autocast en bf16. El preprocesado usa imagenes de 224 px con `RandomResizedCrop` en rango de escala [0.5, 1.0] y flip horizontal para el entrenamiento, y resize a 256 con center crop para la evaluacion. No hubo seleccion de modelo por validacion: se publica el estado resultante de la ultima epoca. El entrenamiento completo duro 1,5 minutos sobre una NVIDIA GeForce RTX 5070 Ti.

Un detalle tecnico relevante es que `transformers` 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation` cuando el paquete `kernels` esta instalado (revision usada: `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`). La pasada forward es identica bit a bit a `torch.nn.functional.gelu`, pero en float32 el gradiente puede diferir hasta aproximadamente 1e-6; con `USE_HUB_KERNELS=0` los resultados no son identicos. La reproducibilidad bit a bit solo se garantiza con el mismo modelo de GPU y el mismo stack de software. Todo el codigo, la configuracion y el archivo `uv.lock` estan en `training/`, y las versiones registradas incluyen transformers 5.27.1, torch 2.16.0, datasets 5.2.0 y accelerate 1.16.0.

## Capacidades

- Clasificacion de imagenes en dos categorias (ave terrestre / ave acuatica) sobre imagenes de aves de 224 px.
- Extraccion de representaciones: la salida de la ultima capa densa antes de la cabeza lineal se distribuye como `eval_embeddings.npy` (float16) y los logits por ejemplo como `eval_logits.npy`, lo que permite reutilizar el backbone como extractor de caracteristicas para analisis y comparaciones entre semillas.
- Integracion directa con el pipeline `image-classification` de Transformers, sin logica adicional.
- No soporta tool calling ni function calling.
- No soporta uso como agente ni razonamiento en multiples pasos.
- No es multilingue ni procesa texto: no tiene capacidades linguísticas.
- No tiene modo de razonamiento ni etiquetas think; tampoco vision generativa, audio ni video.
- Capacidad destacada del artefacto: reproducibilidad documentada (semilla, commits, versiones) y pertenencia a una cohorte de 20 semillas pensada para medir multiplicidad predictiva.

## Casos de uso

- Estudio de multiplicidad predictiva: comparando los logits y embeddings de las 20 semillas se puede cuantificar en que ejemplos concretos las ejecuciones discrepan, lo que permite construir metricas de incertidumbre y analizar que subgrupos concentran la variabilidad.
- Auditoria de robustez por subgrupos: la model card reporta exactitud desagregada por grupo (landbird/land, landbird/water, waterbird/land, waterbird/water), de modo que el modelo sirve como caso de referencia para pipelines que deben vigilar el peor grupo y no solo la media.
- Baseline para tecnicas de mitigacion de sesgo de correlacion: WaterBirds esta diseñado para exponer atajos espurios (fondo tierra/agua); este checkpoint sirve como linea base frente a metodos como group DRO o reweighting.
- Clasificacion de fauna en entornos controlados: con imagenes de aves capturadas a resolucion suficiente y sin contaminacion de dominio, el modelo clasifica con exactitud de 0,9277 en el test del dataset, lo que lo hace util como modulo de triaje en un pipeline de catalogacion.
- Filtrado rapido en pipelines de anotacion: los embeddings exportados permiten agrupar imagenes similares o aplicar clasificadores ligeros sobre las representaciones sin volver a pasar por el backbone.
- Verificacion de reproducibilidad de experimentos: el checkpoint funciona como test de que un stack concreto de Transformers y CUDA reproduce bit a bit un entrenamiento de fine-tune corto (1,5 minutos), util para validar entornos de investigacion.
- Docencia y pruebas de infraestructura: por su tamano (0,1 GB en el repo) y su tiempo de entrenamiento minimo, es adecuado para ejercicios de fine-tune end-to-end, despliegue de endpoints de clasificacion y ejecucion en GPU de consumo.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en el model-index y en la model card (no verificados por terceros), sobre el split `test` de `grodino/waterbirds`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9277 |
| Macro F1 | 0,8965 |
| Worst-group accuracy | 0,7461 |
| Accuracy, landbird/land | 0,9991 |
| Accuracy, landbird/water | 0,8980 |
| Accuracy, waterbird/land | 0,7461 |
| Accuracy, waterbird/water | 0,9626 |

La brecha entre accuracy global (0,9277) y worst-group accuracy (0,7461) refleja el comportamiento clasico en WaterBirds: el subgrupo `waterbird/land` es el mas dificil y el que arrastra la robustez global. No se han publicado resultados de benchmarks sobre otras tareas (MMLU, HumanEval, GSM8K y similares no aplican a este modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: entorno a 0,5-1 GB en float32 y menos de 0,5 GB en float16/bf16 para batch pequeño, dado que el modelo tiene 22 millones de parametros y el repo completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100. El propio fine-tune se ejecuto en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y modelos equivalentes lo ejecutan con margen amplio; tambien es viable en CPU para inferencia en lote con latencia moderada.
- Opciones de despliegue: pipeline `image-classification` de Transformers, libreria `transformers` con backend PyTorch, despliegue como endpoint gestionado (el repo esta marcado como `endpoints_compatible`), y exportacion a otros formatos del ecosistema si se necesita. No se documentan configuraciones especificas para vLLM, TGI o llama.cpp, que estan orientados a modelos de lenguaje y no son el camino natural para este clasificador.
- Latencia y throughput estimados: no disponible; la model card solo indica que el fine-tune completo de 10 epocas llevo 1,5 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en WaterBirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dinov2_s-seed_19-waterbirds` | 22.058.114 | Imagen 224 px, 2 clases | Accuracy 0,9277; macro F1 0,8965; worst-group 0,7461 | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| `facebook/dinov2-small` | 22.058.114 | Imagen 224 px | No disponible como clasificador de WaterBirds (es el backbone preentrenado sin cabeza) | apache-2.0 | Ampliamente usado, muchas descargas |
| Otras semillas de la misma cohorte (`dinov2_s-seed_0` a `seed_18`, `seed_19`) | 22.058.114 | Imagen 224 px, 2 clases | No disponible en la informacion proporcionada; la model card indica que solo difieren en la semilla | apache-2.0 | Publicadas por el mismo autor |
| Otros fine-tunes de clasificacion de aves sobre WaterBirds | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa significativa no es de rendimiento frente a otros modelos, sino de variabilidad dentro de la propia cohorte: el interes de esta ejecucion concreta esta en compararla con las 19 restantes usando los logits publicados. No se dispone de datos de benchmarks verificados de terceros para ningun modelo de la tabla.

## Limitaciones y advertencias

- Sesgo de correlacion: la model card muestra accurateces de 0,9991 en `landbird/land` frente a 0,7461 en `waterbird/land`, lo que evidencia la dependencia de caracteristicas espurias del fondo; el modelo no es fiable de forma uniforme entre grupos.
- Alucinacion: no aplica en el sentido generativo, pero si en el sentido de confianza calibrada: no se han publicado curvas de calibracion, y los logits exportados deberian analizarse antes de usarlos para umbrales en produccion.
- Dominio limitado: clasifica solo dos clases de aves con imagenes de 224 px; fuera de ese dominio (otras especies, otras resoluciones, imagenes no naturales) no hay ninguna garantia de comportamiento.
- Idiomas: no aplica; el modelo no procesa texto y no tiene capacidades multilingues.
- Metricas no verificadas: todos los valores de benchmark proceden del model-index del autor con `verified: false`; no han sido reproducidos por terceros.
- Reproducibilidad condicionada: la igualdad bit a bit solo se espera con el mismo modelo de GPU (RTX 5070 Ti), la misma pila de software y el mismo kernel GELU (`kernels-community/activation` en revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`); con `USE_HUB_KERNELS=0` los resultados cambian ligeramente.
- Sin seleccion de modelo: se publica el estado de la ultima epoca, sin validacion ni early stopping, por lo que no hay garantia de que sea el mejor checkpoint de la ejecucion.
- Licencia: apache-2.0, permisiva para uso comercial, pero el modelo derivado hereda la consideracion de los datos de entrenamiento (`grodino/waterbirds`); conviene revisar las condiciones del dataset antes de un uso comercial.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se creo el 2026-12-27; es un artefacto de investigacion, no un modelo validado en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_19-waterbirds
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/dinov2_s-seed_19-waterbirds/tree/main/training)
- Archivos de logits y embeddings: `eval_logits.npy` y `eval_embeddings.npy` en el repositorio del modelo
