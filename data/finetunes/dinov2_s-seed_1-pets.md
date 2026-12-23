# finetunes/dinov2_s-seed_1-pets

## Resumen

`dinov2_s-seed_1-pets` es un modelo de clasificacion de imagenes obtenido mediante ajuste fino completo de `facebook/dinov2-small` sobre el conjunto de datos Oxford-IIIT Pet (`timm/oxford-iiit-pet`, 37 clases de razas de perro y gato). Lo publica el usuario `finetunes` y forma parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparametros, diferenciandose unicamente en la semilla de ajuste fino. El objetivo declarado es el estudio de multiplicidad predictiva: comparar como pequenos cambios de semilla alteran las predicciones del modelo.

El modelo cuenta con 22.085.029 parametros y un tamano de repositorio de aproximadamente 0,1 GB, con pesos en formato safetensors y compatibilidad con la libreria `transformers`. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas. Su relevancia es acotada: no es un modelo de proposito general, sino un artefacto experimental reproducible para investigacion sobre variabilidad de entrenamiento en clasificacion de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2, variante small) con cabeza de clasificacion nueva |
| Parametros totales | 22.085.029 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de vision con entrada de 224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small` (revision `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer auto-supervisado de DINOv2, y se le anade una nueva cabeza de clasificacion para 37 clases. El ajuste fino es completo (todos los pesos del backbone se actualizan) sobre el split `train` de `timm/oxford-iiit-pet` (revision `089695c834a7deb60505b7cc506672db1c31a6aa`), evaluandose en el split `test`.

El preprocesado usa entradas de 224 px: durante entrenamiento, `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal; en evaluacion, redimensionado a 256 px y recorte central. Se entrenaron 10 epocas con tamano de lote 32, optimizador AdamW con tasa de aprendizaje 2e-05, weight decay 0.05 (no aplicado a sesgos ni normas), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente 1.0 y autocast bf16. No se realizo seleccion de modelo: se publica el modelo tras la ultima epoca. El tiempo de entrenamiento fue de 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti.

La reproducibilidad es un rasgo destacado: se documentan semilla de ajuste fino (1), commit del repositorio, versiones exactas de paquetes (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, entre otros) y una advertencia sobre el kernel GELU de Hub (`kernels-community/activation`), cuya pasada hacia delante coincide bit a bit con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta aproximadamente 1e-6. Se incluye `eval_logits.npy` con los logits de cada ejemplo de test en orden del dataset.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de perro y gato (Oxford-IIIT Pet).
- Extraccion de caracteristicas visuales mediante el backbone DINOv2 subyacente.
- Inferencia mediante el pipeline `image-classification` de `transformers`.
- Reproducibilidad bit a bit en el mismo hardware y pila de software.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar las predicciones de este modelo (semilla 1) con las de las semillas 0, 2, 3 y 4 sobre el mismo conjunto de test para cuantificar la variabilidad inducida por la semilla de ajuste fino.
- Clasificacion de razas de mascotas en aplicaciones de demostracion: integrar el pipeline de `transformers` en una interfaz web para identificar la raza de un perro o gato a partir de una fotografia.
- Etiquetado asistido de imagenes de mascotas: usar el modelo para pre-anotar grandes colecciones de fotografias y reducir el trabajo manual de revision.
- Linea base en experimentos de comparacion de arquitecturas: emplear este ajuste fino como referencia reproducible frente a otros backbones o tecnicas de entrenamiento sobre Oxford-IIIT Pet.
- Extraccion de caracteristicas para busqueda visual: utilizar las representaciones del backbone DINOv2 para indexar imagenes de mascotas y recuperar ejemplos similares.
- Validacion de pipelines de entrenamiento: servir como caso de prueba para verificar que una infraestructura de ajuste fino reproduce exactamente los resultados documentados.
- Filtrado de contenido en galerias: clasificar imagenes subidas por usuarios para detectar o etiquetar fotografias de mascotas en plataformas de contenido.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `timm/oxford-iiit-pet` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9324 |
| Macro F1 | 0,9314 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 22 millones de parametros, mas el espacio de activaciones para imagenes de 224 px; en la practica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento documentado se realizo en una NVIDIA GeForce RTX 5070 Ti (1,2 minutos para 10 epocas).
- Cabe en GPU consumer: si, incluidas GTX 1060, RTX 3060, RTX 4090 y similares; tambien es viable en CPU para inferencia puntual.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, servidores de inferencia compatibles con `transformers` (por ejemplo TGI); no se documentan conversiones a GGUF ni a ONNX en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dinov2_s-seed_1-pets` | 22.085.029 | 224 px | Accuracy 0,9324; macro F1 0,9314 | apache-2.0 | Hugging Face |
| `facebook/dinov2-small` (base sin ajuste) | no disponible en la informacion | 224 px | no disponible | no disponible en la informacion | Hugging Face |
| Otras semillas de la serie `finetunes` (0, 2, 3, 4) | misma arquitectura | 224 px | no disponible en la informacion | apache-2.0 (segun la serie) | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en las 37 clases de Oxford-IIIT Pet; no generaliza a otras tareas de vision sin reentrenamiento.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza fuera de la distribucion de entrenamiento; no se documentan umbrales de confianza ni calibracion.
- Las metricas declaradas no estan verificadas (`verified: false` en el model-index).
- La reproducibilidad bit a bit depende del kernel GELU de Hub; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- No se realizo seleccion de modelo por validacion; se publica el estado tras la ultima epoca, lo que puede no ser optimo.
- No hay informacion sobre sesgos; el dataset de razas puede reflejar desequilibrios de representacion entre clases.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones de copyleft, pero conviene revisar las condiciones del dataset de origen.
- El modelo no procesa texto ni multiples idiomas; su uso en pipelines multimodales requeriria componentes adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_1-pets
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU de Hub: https://huggingface.co/kernels-community/activation
