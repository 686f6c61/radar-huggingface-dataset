# finetunes/resnet18_scratch-seed_15-pets

## Resumen

`resnet18_scratch-seed_15-pets` es un modelo de clasificacion de imagenes basado en la arquitectura ResNet-18 de Microsoft, entrenado desde cero (inicializacion aleatoria, sin pesos preentrenados) sobre el conjunto de datos Oxford-IIIT Pet en su variante de 37 clases disponible en `timm/oxford-iiit-pet`. Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones (semillas 0 a 19) que comparten arquitectura, datos e hiperparametros y difieren unicamente en la semilla de entrenamiento.

El objetivo declarado no es competir en precision con modelos preentrenados, sino servir como material reproducible para estudiar multiplicidad predictiva: dado que cada semilla produce un clasificador distinto con el mismo procedimiento, el repositorio incluye los logits de test (`eval_logits.npy`) y las embeddings de entrada a la capa lineal final (`eval_embeddings.npy`) para permitir analisis comparativos entre ejecuciones.

El modelo tiene 11.205.093 parametros, procesa entradas de 128 px y alcanza un 0,6220 de accuracy y un 0,6205 de macro F1 en el split de test. Su licencia Apache 2.0 y su formato en safetensors lo hacen directamente cargable con la libreria `transformers`. Es relevante ahora como pieza de un banco de pruebas controlado para investigacion sobre incertidumbre, calibracion y acuerdos entre modelos, mas que como clasificador listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual, config de `microsoft/resnet-18`) |
| Parametros totales | 11.205.093 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen de 128x128 px |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar via transformers/optimum) |
| Idiomas soportados | no disponible (tarea de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,0 GB segun metadatos del Hub) |

## Arquitectura y entrenamiento

Se trata de una ResNet-18 estandar: convoluciones residuales con bloques basicos, sin mecanismos de atencion ni componentes MoE. La configuracion se toma de `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`) pero sin cargar pesos preentrenados, de modo que el entrenamiento parte de inicializacion aleatoria. El conjunto `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`) se usa para clasificacion en 37 clases, con split `train` para entrenamiento y `test` para evaluacion.

El preprocesado emplea entradas de 128 px: en entrenamiento, `RandomResizedCrop` con escala [0,35, 1,0] y flip horizontal; en evaluacion, resize a 146 px y center crop. Se entrenaron 60 epocas con batch 64, optimizador AdamW con lr 0,001 y weight decay 0,05 (sin aplicar a sesgos ni normas), 10% de warmup seguido de cosine decay, gradient clipping de 1,0 y autocast bf16. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. El tiempo total de entrenamiento fue de 2,4 minutos.

La reproducibilidad esta explicitada: semilla de entrenamiento 15, commit del repo `a7a435d982a734732e9a7c268fb509f26012785d`, hardware NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, Python 3.13.18 sobre Linux. Se habilitaron algoritmos deterministas, con igualdad bit a bit esperada solo en el mismo modelo de GPU y stack de software. Las versiones de paquetes quedan fijadas en la model card (`transformers` 5.27.1, `torch` 2.16.0, `datasets` 5.2.0, entre otras) y el codigo completo y el `uv.lock` estan en `training/`.

## Capacidades

- Clasificacion de imagenes en 37 categorias de mascotas (razas de perro y gato y clases miscelaneas del dataset Oxford-IIIT Pet).
- Inferencia directa mediante `pipeline("image-classification")` de `transformers`.
- Exportacion de representaciones: el repositorio incluye embeddings (float16) de la entrada a la capa lineal final y logits por ejemplo de test.
- Analisis de multiplicidad predictiva: al ser una de 20 ejecuciones con solo la semilla cambiada, permite comparar decisiones, acuerdos y ensamblados entre clasificadores equivalentes.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes, capacidades multilingues ni modos thinking.
- No incorpora vision mas alla de la clasificacion de imagen fija a 128 px.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits y las predicciones de esta semilla frente a las otras 19 para medir cuantas muestras de test cambian de clase segun la semilla y construir metricas de desacuerdo.
- Calibracion y cuantificacion de incertidumbre: usar `eval_logits.npy` para ajustar temperatura o comparar calibracion entre ejecuciones con el mismo presupuesto de entrenamiento.
- Linea base de investigacion en from-scratch frente a preentrenado: servir como referencia controlada (11,2 M de parametros, 60 epocas, 2,4 min) para cuantificar la ganancia de usar pesos preentrenados en Oxford-IIIT Pet.
- Ensamblado de clasificadores por semilla: combinar las predicciones de las 20 ejecuciones (promedio de logits o votacion) y evaluar si la varianza entre semillas se traduce en mejora de accuracy o macro F1.
- Docencia y formacion en vision por computador: ejemplo reproducible de pipeline completo (datos, aumento, AdamW con warmup cosine, bf16) con codigo y lockfile publicados.
- Prototipado de clasificacion de mascotas en entornos de bajo recurso: modelo pequeno que se infiere en CPU o GPU consumer para demos y pruebas de integracion, aceptando su precision moderada (0,6220).
- Analisis de robustez y desplazamiento de dominio: evaluar como el clasificador from-scratch responde a cambios de resolucion, recortes o condiciones de captura distintas de las del split de test.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`) sobre el split `test` de `timm/oxford-iiit-pet`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,6220 |
| Macro F1 | 0,6205 |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de decenas de MB en fp32 (11,2 M de parametros equivalen a aproximadamente 45 MB de pesos) mas la memoria de activaciones para imagenes de 128 px, muy inferior a 1 GB.
- GPU recomendadas: cualquier GPU consumer reciente es suficiente; la model card documenta entrenamiento en NVIDIA GeForce RTX 5070 Ti. Para inferencia no se requiere GPU dedicada.
- Cabe en GPU consumer y en CPU sin dificultad; tambien es viable en dispositivos de borde.
- Opciones de despliegue: `transformers` (`pipeline`), `optimum`/ONNX Runtime, TorchScript o exportacion a otros runtimes de CNN; vLLM, llama.cpp, Ollama y TGI no aplican a una CNN de este tipo.
- Latencia y throughput estimados: no disponibles; el unico dato temporal publicado es 2,4 minutos de entrenamiento de 60 epocas en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_15-pets` | 11,2 M | 128 px | Accuracy 0,6220; macro F1 0,6205 (test) | Apache 2.0 | Hugging Face |
| `microsoft/resnet-18` (pesos ImageNet) | 11,7 M | 224 px | No disponible en la informacion proporcionada | Apache 2.0 (repo de Microsoft) | Hugging Face |
| Otras ejecuciones de la serie `seed 0-19` | 11,2 M | 128 px | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Alternativas CNN pequenas preentrenadas (ResNet-34, EfficientNet-B0) | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

La comparativa relevante es interna a la serie: 20 modelos identicos salvo por la semilla, disenados para medir la variabilidad de decisiones. No hay en la informacion proporcionada resultados de otros modelos sobre el mismo split que permitan una comparacion numerica directa.

## Limitaciones y advertencias

- Precision moderada: 0,6220 de accuracy y 0,6205 de macro F1 sobre 37 clases implican un margen de error considerable; no es un modelo apto para tareas donde el coste de un error de clasificacion sea alto.
- Entrenado desde cero y sin seleccion de modelo (se publica la ultima epoca), por lo que no hay garantia de convergencia optima ni de calibracion de probabilidades.
- Entrada fija a 128 px: la resolucion baja limita la discriminacion de razas visualmente parecidas.
- Sesgos: proceden del dataset Oxford-IIIT Pet (composicion de imagenes, condiciones de captura y distribucion de razas); no se documentan analisis de sesgo en la informacion disponible.
- Riesgo de alucinacion en sentido estricto no aplica (clasificacion), pero si de sobreconfianza en predicciones erroneas.
- Dominio cerrado de 37 clases: cualquier imagen fuera de esas categorias se forzara a una de ellas.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion y avisos; no se detallan restricciones adicionales en la model card.
- Reproducibilidad bit a bit solo garantizada en la misma GPU y stack de software; los logits y embeddings publicados corresponden a esa configuracion concreta.
- No hay idiomas ni capacidades de texto, de modo que no debe integrarse en flujos que requieran comprension textual.
- Los resultados de benchmark estan marcados como no verificados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_15-pets
- Repositorio de la arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Codigo, configuracion y `uv.lock` de entrenamiento: carpeta `training/` del repositorio del modelo
- Commit de la configuracion de arquitectura: `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`
- Commit del dataset: `089695c834a7deb60505b7cc506672db1c31a6aa`
- Commit del repositorio de entrenamiento: `a7a435d982a734732e9a7c268fb509f26012785d`
