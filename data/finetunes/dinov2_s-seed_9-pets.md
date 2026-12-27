# finetunes/dinov2_s-seed_9-pets

## Resumen

`dinov2_s-seed_9-pets` es un ajuste fino completo de `facebook/dinov2-small` (ViT de 22,1 millones de parametros preentrenado por Meta con el paradigma DINOv2 de aprendizaje autosupervisado) especializado en clasificacion de imagenes de mascotas, concretamente en las 37 razas del dataset Oxford-IIIT Pet. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparametros, variando unicamente la semilla de ajuste. El objetivo declarado es el estudio de la multiplicidad predictiva: medir cuanto varian las predicciones entre modelos equivalentes en entrenamiento.

El modelo es un clasificador de imagenes de 37 clases que procesa entradas de 224 px y alcanza un 93,19 % de exactitud y un 93,08 % de macro F1 en el split `test`. El repositorio incluye, ademas de los pesos, los logits de evaluacion (`eval_logits.npy`) y los embeddings previos a la capa lineal final (`eval_embeddings.npy`), lo que facilita analisis de calibracion, ensemble y desacuerdo entre semillas sin necesidad de reejecutar la inferencia.

Su relevancia es metodologica mas que de producto: sirve como referencia reproducible para investigar consistencia entre modelos y como ejemplo de ficha de ajuste fino bien documentada (commit del repo, versiones exactas de dependencias, kernel GELU utilizado y hardware). No es un modelo de proposito general sino un clasificador cerrado de razas de mascotas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) DINOv2-small con cabeza de clasificacion lineal nueva de 37 clases |
| Parametros totales | 22.085.029 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de 224 x 224 px) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors en precision de entrenamiento, bf16/fp32; cuantizaciones INT8/INT4 no documentadas) |
| Idiomas soportados | No disponible (tarea de vision; etiquetas de clase en ingles, 37 razas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`); artefactos adicionales `eval_logits.npy` y `eval_embeddings.npy` (float16) |

## Arquitectura y entrenamiento

El backbone es el Vision Transformer de `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`), entrenado originalmente por Meta con auto-destilacion autosupervisada sin etiquetas. Sobre el se ha realizado un ajuste fino completo (todos los parametros) y se ha anadido una nueva cabeza de clasificacion lineal con 37 salidas correspondientes a las clases de `timm/oxford-iiit-pet`. La entrada se redimensiona a 224 px; en entrenamiento se aplica `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal, y en evaluacion redimensionado a 256 px y recorte central.

El entrenamiento usa 10 epocas, tamanio de lote 32, AdamW con tasa de aprendizaje 2e-05, weight decay 0.05 (no aplicado a sesgos ni capas de normalizacion), 10 % de calentamiento seguido de decaimiento coseno, recorte de gradiente 1.0 y autocast bf16. Se entrena sobre el split `train` del dataset (commit `089695c834a7deb60505b7cc506672db1c31a6aa`) y se evalua en `test`. No hay seleccion de modelo: se publica el modelo tras la ultima epoca. El tiempo total de entrenamiento fue de 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti.

La reproducibilidad esta documentada con semilla de ajuste 9, commit del repositorio (`a7a435d982a734732e9a7c268fb509f26012785d`), versiones exactas de `torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, `numpy` 2.5.5 y `scikit-learn` 1.10.0. Un detalle tecnico relevante: `transformers` 5 sustituye la activacion GELU por un kernel del Hub (`kernels-community/activation`, revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo forward coincide bit a bit con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta aprox. 1e-6; con `USE_HUB_KERNELS=0` el resultado varia ligeramente. La revision `6064191d675bef0616c20c22cc66a24bf7a800f1` (empleada en las primeras semillas) produce resultados bit a bit identicos a la usada aqui. La igualdad bit a bit solo se garantiza en la misma GPU y pila de software.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de mascotas (perros y gatos) del dataset Oxford-IIIT Pet.
- Extraccion de embeddings de imagen: los pesos del backbone producen representaciones utiles antes de la cabeza lineal, exportadas en `eval_embeddings.npy` para el split de test.
- Aprendizaje de representaciones por similitud: al derivar de DINOv2, los embeddings son buenos para busqueda por similitud y clustering aunque el ajuste fino los ha especializado en la tarea de 37 clases.
- Inferencia directa con `pipeline("image-classification")` de `transformers` y compatibilidad con endpoints del Hub (`endpoints_compatible`).
- Analisis de multiplicidad predictiva: al formar parte de una serie de 20 semillas, permite comparar predicciones y logits entre modelos equivalentes.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, soporte de agentes ni vision generativa.

## Casos de uso

- Clasificacion automatizada de razas para aplicaciones de bienestar animal: dado un formulario fotografico/registro de una clinica o refugio, el modelo asigna una de las 37 razas con un 93 % de exactitud, lo que permite prellenar campos de raza de forma consistente.
- Organizacion y etiquetado de grandes volumenes de imagenes: procesar lotes de fotos de mascotas subidas por usuarios y agrupar por raza o aplicar filtros/facetas de busqueda; la inferencia es barata (22 M de parametros) y cabe en cualquier GPU consumer.
- Estudio de multiplicidad predictiva: comparar `eval_logits.npy` entre las 20 semillas para identificar ejemplos donde los modelos entrenados con datos e hiperparametros identicos discrepan, lo que ayuda a estimar la incertidumbre del pipeline de anotacion.
- Construccion de ensembles y calibracion: combinar las cabezas de varias semillas o usar los embeddings de test para entrenar modelos de calibracion (isotonic, temperatura) y reducir la sobreconfianza; la cercania entre 0,9319 de exactitud y 0,9308 de macro F1 indica un rendimiento equilibrado entre clases, aunque conviene verificar clases raras.
- Base para ajuste fino en dominios cercanos: al ser un ViT de 22 M de parametros y licencia Apache 2.0, sirve como punto de partida para clasificar otras taxonomias de animales o productos, sustituyendo la cabeza lineal.
- Verificacion de conformidad en pipelines de datos: usar el modelo como clasificador de control en una etapa de ingesta (p. ej., rechazar imagenes que no corresponden a la etiqueta declarada) combinando la prediccion con la etiqueta de entrada.
- Demostracion de reproducibilidad: el repositorio incluye configuracion, `uv.lock` y versiones exactas, por lo que es util como ejemplo de semilla fija y trazabilidad para equipos de investigacion que publican modelos pequenos.

## Benchmarks y rendimiento

Datos del `model-index` de la model card, evaluados en el split `test` del dataset `timm/oxford-iiit-pet`. Todos los valores son declarados por el autor y no estan verificados.

| Metrica | Valor | Dataset | Split | Verificado |
|---|---|---|---|---|
| Accuracy | 0,9319 | timm/oxford-iiit-pet | test | No |
| Macro F1 | 0,9308 | timm/oxford-iiit-pet | test | No |

No se han publicado resultados de benchmarks en la informacion disponible para otras tareas (p. ej. ImageNet, MMLU, HumanEval, GSM8K), lo que es coherente con la naturaleza de clasificador especifico del modelo.

## Requisitos de hardware

- VRAM estimada en inferencia: los pesos son de 22 M de parametros, por lo que el modelo ocupa aproximadamente 88 MB en fp32 y unos 44 MB en fp16/bf16; con overhead de activaciones y batching de 32 imagenes de 224 px, cabe comodamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer sirve. El propio autor utilizo una NVIDIA GeForce RTX 5070 Ti para el ajuste fino; una RTX 3060, RTX 4060 Ti o similares son mas que suficientes. Para despliegues en servidor no se requiere A100 ni H100.
- Cabe en GPU consumer, y tambien en CPU para lotes pequenos, aunque la latencia sera mayor que en GPU.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, exportacion a TorchScript/ONNX si se requiere, y endpoints del Hub (`endpoints_compatible`). No documentado para vLLM, TGI, Ollama ni llama.cpp (orientados a modelos generativos de texto).
- Latencia y throughput estimados: no documentados. Como referencia indirecta, el ajuste fino completo de 10 epocas en RTX 5070 Ti tardo 1,2 minutos, lo que sugiere que una pasada de inferencia sobre el split de test es del orden de segundos, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No hay tablas comparativas en la informacion disponible. Como referencia cualitativa del ecosistema de clasificacion de Oxford-IIIT Pet, estos son modelos de la misma categoria; las cifras de terceros no estan en la informacion proporcionada y no se deben tomar como verificadas:

| Modelo | Parametros | Contexto / entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dinov2_s-seed_9-pets` (este) | 22,09 M | 224 px | 93,19 % accuracy, 93,08 % macro F1 (test, no verificado) | Apache 2.0 | Hugging Face |
| `facebook/dinov2-small` | 22,09 M | 224 px | No disponible (backbone sin cabeza de pets) | Apache 2.0 | Hugging Face |
| Otras 19 semillas de la misma serie | 22,09 M | 224 px | No disponible | Apache 2.0 | Hugging Face (serie `finetunes`) |

## Limitaciones y advertencias

- Dominio muy estrecho: solo distingue 37 razas del conjunto Oxford-IIIT Pet. Cualquier imagen fuera de ese dominio se asignara a una de las 37 clases con una confianza que puede ser alta (comportamiento esperado en un clasificador cerrado).
- Sesgo de los datos de origen: Oxford-IIIT Pet es un dataset academico con distribucion de razas y condiciones de captura concretas; el rendimiento puede degradarse con iluminacion, angulo, fondo o resolucion distintos.
- Riesgo de sobreconfianza: no se documenta calibracion; los logits deben tratarse con cautela si se usan como probabilidades.
- Datos en precision bf16/fp32 no cuantizados: no se han publicado versiones INT8/INT4, por lo que no hay cifras verificadas de Exactitud tras cuantizacion.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes; no obstante, el modelo hereda el preentrenamiento de `facebook/dinov2-small`, cuya licencia es Apache 2.0, sin conflictos conocidos. Los datasets de origen (Oxford-IIIT Pet) tienen sus propias condiciones academicas si se reutilizan los datos, aunque no restringen los pesos.
- El modelo publicado es el de la ultima epoca, sin seleccion por validacion: no hay garantia de que sea el mejor checkpoint en terminos de generalizacion.
- Verificacion: los benchmarks estan marcados como no verificados por el Hub; no ha habido reproduccion independiente.
- Reproducibilidad bit a bit limitada: depende de la GPU y del kernel GELU del Hub; con `USE_HUB_KERNELS=0` los resultados pueden variar ligeramente.
- No apto para tareas de generacion, dialogo, agente ni analisis de texto.
- Aviso de uso: al ser una de 20 semillas de un experimento, su interes principal es de investigacion sobre variabilidad entre entrenamientos; para produccion conviene evaluar el ensemble o seleccionar la semilla con mejor rendimiento en un split externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_9-pets
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU del Hub (revision usada): https://huggingface.co/kernels-community/activation (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`, no registrada en la provenance)
- Repositorio de entrenamiento: directorio `training/` del propio repositorio del modelo (URL no disponible de forma directa en la informacion proporcionada)
- Paper DINOv2: no disponible en la informacion proporcionada
