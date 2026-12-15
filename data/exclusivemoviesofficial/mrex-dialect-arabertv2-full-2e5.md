# ExclusiveMoviesOfficial/mrex-dialect-arabertv2-full-2e5

## Resumen

`mrex-dialect-arabertv2-full-2e5` es un clasificador de dialectos del arabe construido sobre el backbone `aubmindlab/bert-base-arabertv2` de 135.197.189 parametros. Lo publica la organizacion `ExclusiveMoviesOfficial` bajo una licencia propietaria propia (`proprietary-exclusive-movies-ltd`) y su unica tarea es asignar un texto arabe a una de cinco clases: `msa`, `egypt`, `gulf`, `levant` y `magreb`. No genera texto, no responde preguntas, no sigue instrucciones y no tiene cabeza de modelado de lenguaje ni ajuste por instrucciones.

Se trata de un ajuste fino completo (todos los parametros entrenados) a tasa de aprendizaje 2e-5 durante 3 epocas sobre las etiquetas de dialecto de ArSarcasm-v2 filtradas a cinco clases, con una cabeza de clasificacion de 5 salidas. El checkpoint se selecciono sobre un split de desarrollo estratificado del 10 % (semilla 13) y el split de test se puntuo una sola vez.

Su relevancia es limitada pero concreta: es un artefacto pequeno (0,5 GB en el repositorio), reproducible (hashes SHA-256 de los splits, pin del backbone por fichero y script de entrenamiento incluidos) y util como pieza de preprocesado en pipelines de procesamiento de arabe, aunque sus metricas en clases raras son muy pobres y la licencia restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder) sobre `aubmindlab/bert-base-arabertv2`, con cabeza de clasificacion de 5 clases |
| Parametros totales | 135.197.189 (medidos construyendo el modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de la model card trunca a `max_length=64`; el backbone ArabBERTv2 usa posiciones de hasta 512 tokens) |
| Tipos de cuantizacion | no disponible (no se documenta cuantizacion; el entrenamiento se hizo en fp16 AMP) |
| Idiomas soportados | arabe (`ar`) |
| Licencia | Propietaria: `proprietary-exclusive-movies-ltd`; el backbone conserva Apache-2.0 |
| Formato de pesos | `checkpoint.pt` (state dict de PyTorch cargado con `strict=True`) y `backbone_pin.json`; no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un encoder BERT-base con 12 capas y una cabeza lineal de 5 logits, inicializado desde `aubmindlab/bert-base-arabertv2` en la revision `97522efce17efa33036ac619802d5cec238dcad9`, fijada por hash SHA-256 de cada fichero en `backbone_pin.json`. El ajuste fino es completo: los 135.197.189 parametros se actualizaron, con tasa de aprendizaje 2e-5, 3 epocas y 1059 pasos, en una Tesla T4 de Kaggle durante 156,1 segundos en fp16 AMP. No hay RLHF, DPO ni ajuste por instrucciones: es entrenamiento supervisado de clasificacion con entropia cruzada sobre etiquetas de dialecto.

Los datos provienen de ArSarcasm-v2, filtrando las filas de dialecto a las cinco etiquetas (`msa`, `egypt`, `gulf`, `levant`, `magreb`). Los splits son reproducibles y estan hasheados: fit con 11.294 filas (sha256 `c1c3d8905f43c747854bd781ab2cc51ac47b86571cc954c735738175aa249593`), dev con 1.254 filas (draw estratificado del 10 %, semilla 13, sha256 `ef0fd834e08cbaf0b8b5aa2ccaf42e67150c66edad3c439c26e10924efa3515a`) y test con 3.000 filas (sha256 `c2aec2d126d1840da7c623ba1b0333a782ded8885b2535c20f9ee098521c6df2`). El repositorio incluye el script `train_bert_dialect.py` que produjo el checkpoint, `metrics.json` con todas las cifras y precision/recall/F1 por clase, y `splits.json`.

## Capacidades

- Clasificacion de texto arabe en cinco grupos dialectales: `msa`, `egypt`, `gulf`, `levant` y `magreb`. Entrada: un texto. Salida: cinco logits.
- Deteccion de arabe estandar moderno (MSA) frente a dialectos regionales, con buen rendimiento en `msa` y `egypt`.
- Uso como componente de preprocesado en pipelines de NLP arabe (enrutado de textos por variante dialectal antes de pasar a otro modelo).
- No soporta generacion de texto, respuesta a preguntas, seguimiento de instrucciones ni juicio de cumplimiento normativo: no hay cabeza de modelado de lenguaje ni ajuste por instrucciones.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo de pensamiento.
- Capacidad multilingue limitada al arabe (`ar`); no se documenta soporte de otras lenguas.
- No tiene capacidades de vision ni audio.

## Casos de uso

- Enrutado previo de textos arabes en un pipeline de NLP: clasificar cada documento o comentario como MSA, egipcio, golfo, levantino o magrebi para dirigirlo al modelo o al lexico adecuado. Es adecuado porque la tarea es exactamente una clasificacion de 5 clases y el modelo es pequeno (0,5 GB).
- Analisis de redes sociales en arabe: etiquetar corpus de tuits o comentarios por dialecto para estudios sociolinguisticos o de distribucion geografica, aprovechando que el modelo se entreno sobre ArSarcasm-v2, un corpus de sarcasmo en redes.
- Filtrado de corpus de entrenamiento: separar texto en arabe estandar de texto dialectal antes de construir datasets de preentrenamiento o de ajuste fino, para controlar la mezcla dialectal.
- Moderacion y analisis de contenido regional: agregar la dimension dialectal a un sistema de monitorizacion de contenido, de modo que los informes distingan el registro linguistico de los mensajes.
- Normalizacion de datos para busqueda o recuperacion: usar la etiqueta de dialecto como metadato para seleccionar modelos de embedding o diccionarios especificos de variante.
- Investigacion reproducible en clasificacion dialectal: el artefacto incluye hashes de splits, pin del backbone y script de entrenamiento, por lo que sirve como linea base verificable para comparar otros clasificadores de dialecto arabe.
- Prototipado en entornos con recursos muy limitados: al ser un BERT-base de 135M de parametros, cabe en una GPU consumer y se puede ejecutar en CPU para inferencia por lotes.

## Benchmarks y rendimiento

Metricas publicadas en la model card, medidas sobre ArSarcasm-v2 filtrado a cinco clases:

| Split | Accuracy | Macro-F1 (5 clases) | Macro-F1 (3: msa/egypt/gulf) |
|---|---|---|---|
| dev antes de entrenar | 0,1874 | 0,086 | 0,1434 |
| dev despues (checkpoint elegido aqui) | 0,7935 | 0,5389 | 0,6749 |
| test antes de entrenar | 0,112 | 0,0683 | 0,1095 |
| test despues (puntuado una vez) | 0,7193 | 0,3438 | 0,4945 |

El split de test contiene 2.323 filas de `msa` frente a 47 de `levant` y 2 de `magreb`, por lo que el macro-F1 de 5 clases esta dominado por clases casi ausentes: el F1 de `magreb` es 0,0. El autor indica que la cifra representativa es el macro-F1 de 3 clases (0,4945) y advierte de que hay que juzgar por macro-F1 y no por accuracy. No se han publicado resultados de benchmarks en la informacion disponible para comparar con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5-0,6 GB en fp32 (135M de parametros) y aproximadamente 0,3 GB en fp16. El repositorio ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el entrenamiento se realizo en una Tesla T4 de Kaggle. A100, H100 o RTX 4090 son innecesarias para inferencia.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta (GTX 1050, RTX 2060, RTX 3050, RTX 4090) y tambien en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `AutoTokenizer` (flujo documentado en la model card); el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF.
- Latencia y throughput estimados: no disponible. El unico dato de tiempo es el entrenamiento: 156,1 segundos para 1059 pasos en una Tesla T4.
- Nota de carga: el checkpoint se distribuye como `checkpoint.pt` y debe cargarse con `strict=True` sobre el backbone fijado en `backbone_pin.json`; no es una carga directa de `from_pretrained` sobre los pesos del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mrex-dialect-arabertv2-full-2e5` | 135.197.189 | no disponible | Clasificacion de dialecto arabe (5 clases) | Propietaria (`proprietary-exclusive-movies-ltd`) | Hugging Face, 0 descargas, 0 likes |
| `aubmindlab/bert-base-arabertv2` | no disponible en la informacion | no disponible | Encoder de proposito general para arabe | Apache-2.0 | Hugging Face (backbone de este modelo) |
| Otros clasificadores de dialecto arabe | no disponible | no disponible | Clasificacion de dialecto | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Desequilibrio severo del dataset: el test tiene 2.323 filas de `msa`, 47 de `levant` y 2 de `magreb`. El F1 de `magreb` es 0,0 y el macro-F1 de 5 clases en test cae a 0,3438. El modelo no es fiable para clases raras.
- Riesgo alto de clasificar como `msa` o `egypt` textos de dialectos poco representados, dado el sesgo de frecuencia del conjunto de entrenamiento.
- No es un modelo generativo: no puede responder preguntas, seguir instrucciones, generar texto ni evaluar cumplimiento. Cualquier uso fuera de la clasificacion de 5 clases es un error de uso.
- Licencia propietaria `proprietary-exclusive-movies-ltd`: restringe el uso comercial y la redistribucion; hay que revisar los terminos antes de integrarlo en produccion. El backbone mantiene Apache-2.0, lo que no elimina las restricciones del artefacto ajustado.
- El modelo se publico porque Hugging Face rechazo la subida privada por limite de almacenamiento de la organizacion; no hay garantia de mantenimiento, soporte ni actualizaciones.
- Fecha de creacion indicada en el repositorio: 2026-12-15. El artefacto tiene 0 descargas y 0 likes, sin evidencia de uso en produccion.
- La carga requiere reproducir el pin del backbone (`backbone_pin.json`) y cargar `checkpoint.pt` con `strict=True`; si el backbone en esa revision no coincide, los numeros publicados no se reproducen.
- No se documenta cuantizacion ni formatos ligeros (GGUF, ONNX), lo que limita el despliegue en entornos sin PyTorch.
- Longitud de contexto no documentada; el ejemplo de uso trunca a 64 tokens, por lo que textos largos pueden perder informacion relevante para la clasificacion.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-dialect-arabertv2-full-2e5
- Backbone: https://huggingface.co/aubmindlab/bert-base-arabertv2 (revision `97522efce17efa33036ac619802d5cec238dcad9`)
- Kernel de prueba citado en la model card: `mrexai/mrex-dialect-artefact-proof` (Kaggle)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
