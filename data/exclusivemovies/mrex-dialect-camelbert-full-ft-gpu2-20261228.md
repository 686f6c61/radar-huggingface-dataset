# ExclusiveMovies/mrex-dialect-camelbert-full-ft-gpu2-20261228

## Resumen

`mrex-dialect-camelbert-full-ft-gpu2-20261228` es un clasificador de dialectos arabes de 5 clases (msa, egypt, gulf, levant y magreb) desarrollado por EXCLUSIVE MOVIES LTD y publicado bajo la cuenta de Hugging Face `ExclusiveMovies`. Se obtiene mediante fine-tuning completo (todos los parametros entrenables) del checkpoint base `ExclusiveMoviesOfficial/mrex-dialect-camelbert-da-full-109m`, un BERT de arquitectura CAMeLBERT-DA con 109 millones de parametros.

El modelo es relevante no por su rendimiento, sino como evidencia documentada de un experimento fallido: el propio autor indica explicitamente que no alcanza el umbral de calidad fijado. Sobre una submuestra estratificada de 1.000 filas de ArSarcasm-v2 obtiene una precision de 0,5890 y un macro-F1 de 0,1686, por debajo de la linea base de mayoria (0,7740) y del modelo de referencia `mrex-camelbert-da-dialect-full` (0,7390 de precision y 0,3791 de macro-F1).

La relevancia practica es doble: por un lado, sirve como caso de estudio de desequilibrio de clases extremo (la clase `magreb` tiene una sola fila en la evaluacion) y de como el ajuste de pesos de clase no corrige el colapso de la cabeza de clasificacion; por otro, el autor descarta este checkpoint como base de fine-tuning y redirige el siguiente intento al modelo original `CAMeL-Lab/bert-base-arabic-camelbert-da`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (CAMeLBERT-DA), transformer encoder |
| Parametros totales | 109.085.189 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la evaluacion usa max_length 48) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | arabe (ar) |
| Licencia | proprietary-exclusive-movies-ltd (license: other) |
| Formato de pesos | safetensors (`model.safetensors`, 436.364.284 bytes, sha256 `3938be7d9cd957c9fef1ff73abfc2928b9b7fca932d2666d999d37bedef43aa8`) |

## Arquitectura y entrenamiento

Se trata de un BERT encoder de 109 millones de parametros derivado de `ExclusiveMoviesOfficial/mrex-dialect-camelbert-da-full-109m`, a su vez basado en `CAMeL-Lab/bert-base-arabic-camelbert-da`. El fine-tuning es completo: todos los parametros son entrenables, con una cabeza de clasificacion de 5 clases sobre la representacion del token de clasificacion. Con respecto al intento anterior, el unico cambio introducido fue limitar los pesos de clase a un maximo de 10,0 (en el intento 1 la clase `magreb` llegaba a 59,047), junto con una tasa de aprendizaje de 1e-5 y un 10 % de warmup. Se mantuvo la particion estratificada de desarrollo del 20 % con semilla 13 y el early stopping sobre macro-F1 de desarrollo.

El entrenamiento se ejecuto en una GPU Tesla T4 de Kaggle: 317,0 s de entrenamiento y 341,0 s totales, con un pico de memoria de GPU de 2.306,4 MB asignados y 2.664,0 MB reservados. El protocolo de evaluacion emplea `testing_data.csv` de ArSarcasm-v2 con una submuestra estratificada de 1.000 filas (semilla 13) y `max_length` 48. No se documentan datos sobre el corpus de preentrenamiento, el volumen de tokens ni el uso de tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Clasificacion de texto en arabe en 5 categorias dialectales: `msa`, `egypt`, `gulf`, `levant` y `magreb`.
- Inferencia de embeddings de texto mediante la arquitectura BERT subyacente (etiqueta `text-embeddings-inference`).
- Compatibilidad con la libreria `transformers` y con endpoints tipo inferencia de texto.
- En la practica, el modelo solo predice `msa` y `egypt`: la matriz de confusion tiene ceros en las columnas `gulf`, `levant` y `magreb`.
- Sin soporte documentado de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Analisis de sentimiento dialectal en redes sociales arabes: el modelo puede integrarse como capa previa de filtrado dialectal, aunque su colapso a dos clases limita su utilidad a distinguir `msa` de `egypt` y desaconseja su uso en produccion para las tres clases restantes.
- Documentacion de experimentos fallidos y trazabilidad de modelos: el checkpoint sirve como evidencia reproducible de un run concreto (pesos, hiperparametros, metricas y hash del safetensors), util en pipelines de auditoria interna de modelos.
- Investigacion sobre desequilibrio de clases: el caso ilustra el efecto de una clase con 1 sola fila en evaluacion (`magreb`) y de pesos de clase capados a 10,0, y sirve como referencia negativa en estudios de clasificacion dialectal.
- Generacion de caracteristicas para modelos downstream: al ser un BERT de 109 M de parametros, sus embeddings pueden extraerse por los desarrolladores autorizados por la licencia, siempre que el caso de uso no dependa de las clases `gulf`, `levant` o `magreb`.
- Evaluacion de infraestructura ligera: con un pico de 2.306,4 MB de VRAM en entrenamiento en una Tesla T4, permite calibrar requisitos de despliegue en equipos modestos.
- Banco de pruebas para pipelines de inferencia de texto: compatible con `transformers` y con flujos de inferencia de texto, sirve para validar integraciones de clasificacion antes de sustituir el checkpoint por uno con mejor rendimiento.

## Benchmarks y rendimiento

Resultados reportados por el autor en ArSarcasm-v2 (`testing_data.csv`, submuestra estratificada de 1.000 filas, semilla 13, `max_length` 48):

| Modelo / estado | Accuracy | Macro-F1 | Clases predichas |
|---|---|---|---|
| Linea base de mayoria | 0,7740 | no disponible | 1 |
| Estado antes del fine-tuning | 0,7740 | 0,1745 | 1 |
| Este checkpoint (recargado) | 0,5890 | 0,1686 | 2 |
| Mejor punto en desarrollo (paso 1200, epoca 2) | 0,6514 | 0,2077 | 2 |
| Intento 1 | 0,4650 | 0,1561 | 2 |
| Umbral de referencia (`mrex-camelbert-da-dialect-full`) | 0,7390 | 0,3791 | 4 |

F1 por clase en este checkpoint:

| Clase | F1 | Filas |
|---|---|---|
| msa | 0,7618 | 774 |
| egypt | 0,0813 | 102 |
| gulf | 0,0 | 107 |
| levant | 0,0 | 16 |
| magreb | 0,0 | 1 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan 436,4 MB (0,4 GB de repositorio), por lo que en precision completa se necesita aproximadamente 1 GB de VRAM con margen para activaciones a `max_length` 48.
- GPU recomendadas: Tesla T4, L4, A100 o H100 para servicios con concurrencia; cualquier GPU consumer reciente (RTX 3060, RTX 4090) es suficiente para inferencia de una sola peticion.
- Si cabe en GPU consumer: si, con holgura, dado el tamano de 109 M de parametros.
- Opciones de despliegue: `transformers`, `text-embeddings-inference`, endpoints compatibles; no hay versiones GGUF, Ollama ni ONNX publicadas en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El unico dato de recursos es el entrenamiento en Tesla T4 con 317,0 s de computo y pico de 2.306,4 MB asignados.

## Comparativa con modelos similares

| Modelo | Parametros | Clases | Contexto | Accuracy (ArSarcasm-v2) | Macro-F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Este modelo | 109.085.189 | 5 | no disponible | 0,5890 | 0,1686 | proprietary-exclusive-movies-ltd | publico en Hugging Face, licencia restrictiva |
| `mrex-camelbert-da-dialect-full` (referencia) | no disponible | 5 | no disponible | 0,7390 | 0,3791 | no disponible | no disponible |
| `ExclusiveMoviesOfficial/mrex-dialect-camelbert-da-full-109m` (base) | 109 M | 5 | no disponible | 0,7740 | 0,1745 | no disponible | publico en Hugging Face |
| `CAMeL-Lab/bert-base-arabic-camelbert-da` (encoder base) | no disponible | tarea de clasificacion añadida por el usuario | no disponible | no disponible | no disponible | no disponible | publico en Hugging Face |

## Limitaciones y advertencias

- Rendimiento por debajo de la linea base de mayoria: 0,5890 de accuracy frente a 0,7740, y macro-F1 de 0,1686 frente a 0,1745 del estado previo al fine-tuning. El autor reconoce que no alcanza el umbral.
- Colapso de la cabeza de clasificacion: solo predice `msa` y `egypt`; las clases `gulf`, `levant` y `magreb` tienen F1 de 0,0 y ceros en la matriz de confusion.
- Fuerte sesgo de desequilibrio: 774 de las 1.000 filas de evaluacion son `msa`, mientras que `magreb` cuenta con una sola fila, lo que hace inviable medir esa clase.
- Licencia propietaria (`proprietary-exclusive-movies-ltd`): no se especifican en la informacion disponible los terminos de uso comercial, redistribucion ni derivados; debe consultarse al titular antes de cualquier uso en produccion.
- El propio autor indica que este checkpoint no debe usarse como base de fine-tuning y que el siguiente run parte de `CAMeL-Lab/bert-base-arabic-camelbert-da`.
- Idioma unico: arabe, sin soporte documentado de otras lenguas.
- Longitud de contexto no especificada; la evaluacion se realizo con `max_length` 48, por lo que el comportamiento con textos largos no esta documentado.
- Riesgo de alucinacion no aplicable de forma directa al ser un clasificador, pero si existe riesgo de etiquetado erroneo sistematico al forzar todas las predicciones en dos clases.
- Popularidad nula en el Hub en el momento de la consulta (5 descargas, 0 likes), sin evidencia de uso en produccion.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/ExclusiveMovies/mrex-dialect-camelbert-full-ft-gpu2-20261228)
- [Checkpoint base: ExclusiveMoviesOfficial/mrex-dialect-camelbert-da-full-109m](https://huggingface.co/ExclusiveMoviesOfficial/mrex-dialect-camelbert-da-full-109m)
- [Encoder base: CAMeL-Lab/bert-base-arabic-camelbert-da](https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-da)
