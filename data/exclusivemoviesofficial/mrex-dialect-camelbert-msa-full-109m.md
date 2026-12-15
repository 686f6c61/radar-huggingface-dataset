# ExclusiveMoviesOfficial/mrex-dialect-camelbert-msa-full-109m

## Resumen

`mrex-dialect-camelbert-msa-full-109m` es un clasificador de dialectos de arabe de cinco clases (msa, egypt, gulf, levant, magreb) desarrollado por ExclusiveMoviesOfficial. No es un modelo generativo: es un fine-tune completo de `CAMeL-Lab/bert-base-arabic-camelbert-msa` con una cabeza de clasificacion de secuencias, sin cabeza de modelado de lenguaje ni ajuste por instrucciones. Su unica funcion es recibir un texto en arabe y devolver cinco logits correspondientes a las cinco etiquetas dialectales.

El modelo existe como sustituto de una fila anterior (`mrex-dialect-asafaya-full-111m`) cuyo backbone no declaraba licencia; este usa un backbone con licencia identificable a cambio de una perdida medible de 0,018 en macro-F1. Se entreno sobre las etiquetas dialectales de ArSarcasm-v2 con 11294 filas de entrenamiento, 1254 de desarrollo y 3000 de test, semilla 13, y alcanza un macro-F1(5) de 0,3050 en test y un macro-F1(3) de 0,4875 en el subconjunto msa/egypt/gulf.

Es relevante ahora porque documenta de forma inusualmente transparente sus cifras, sus splits reproducibles (con hashes sha256) y el compromiso entre licencia y rendimiento. La licencia es propietaria (`proprietary-exclusive-movies-ltd`), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (BertForSequenceClassification), backbone `CAMeL-Lab/bert-base-arabic-camelbert-msa` |
| Parametros totales | 109.085.189 (medidos construyendo el modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de carga trunca a `max_length=64` |
| Tipos de cuantizacion | no disponible (pesos en `checkpoint.pt`, fp16 durante entrenamiento con AMP) |
| Idiomas soportados | arabe (`ar`) |
| Licencia | `proprietary-exclusive-movies-ltd` (campo `license: other`) |
| Formato de pesos | `checkpoint.pt` (state dict de PyTorch, cargado con `strict=True`); no hay safetensors ni GGUF publicados |

Otros datos de la ficha del repositorio: tamano del repo 0,4 GB, libreria `transformers`, tags `mrex`, `arabic`, `dialect`, `classification`, `endpoints_compatible`. Revision del backbone fijada: `277069fd3645fedb22b746caf38d111aadee0241`, con sha256 por fichero en `backbone_pin.json`.

## Arquitectura y entrenamiento

El modelo es un encoder BERT de ~109 M de parametros (clase de tamano de `bert-base-arabic`) al que se le anade una cabeza de clasificacion de 5 clases. El fine-tune es completo: todos los parametros se entrenan, con learning rate 2e-5 durante 3 epochs (1059 pasos), en una Tesla T4 de Kaggle durante 151,5 s en fp16 con AMP. No hay RLHF, DPO ni ajuste por instrucciones; no existe cabeza de generacion de texto.

Los datos provienen de las filas dialectales de ArSarcasm-v2 filtradas a cinco etiquetas, con un split de desarrollo estratificado del 10% con semilla 13. Los splits son reproducibles y se publican sus hashes: fit 11294 filas (`c1c3d8905f43c747854bd781ab2cc51ac47b86571cc954c735738175aa249593`), dev 1254 filas (`ef0fd834e08cbaf0b8b5aa2ccaf42e67150c66edad3c439c26e10924efa3515a`) y test 3000 filas (`c2aec2d126d1840da7c623ba1b0333a782ded8885b2535c20f9ee098521c6df2`). El checkpoint se eligio con el split de desarrollo y el de test se puntuo una sola vez, sin usarse para seleccionar nada.

## Capacidades

- Clasificacion de texto en arabe en una de cinco etiquetas: `msa`, `egypt`, `gulf`, `levant`, `magreb`.
- Salida de cinco logits por texto; la etiqueta se obtiene con `argmax` y las probabilidades con `softmax`.
- Sin generacion de texto, sin respuesta a preguntas, sin seguimiento de instrucciones y sin juicio de cumplimiento normativo.
- Sin soporte de tool calling ni de function calling.
- Sin capacidades de agente ni de razonamiento multi-paso.
- Sin capacidades de vision, audio ni modo de pensamiento.
- Multilingue: no; solo arabe.
- El tokenizador se obtiene del backbone fijado por revision, no del propio repositorio del artefacto.

## Casos de uso

- Enrutado de atencion al cliente por dialecto: clasificar el primer mensaje de un usuario arabe para asignarlo a un agente o a un flujo con vocabulario y tono adecuados (egipcio, golfo, levantino o magrebi), aprovechando la salida de cinco logits para aplicar un umbral de confianza antes de enrutar.
- Analisis de opinion por region: etiquetar corpus de redes sociales y reseñas en arabe por dialecto antes de agregar sentimiento, de modo que los modelos de sentimiento posteriores se apliquen sobre subconjuntos homogeneos.
- Filtrado y limpieza de datasets: separar filas en arabe estandar moderno (msa) de las dialectales en pipelines de curacion de datos, usando el clasificador como etapa de preprocesado con umbral sobre la probabilidad de `msa`.
- Segmentacion de conversaciones multi-turno: etiquetar cada turno de un chat para detectar cambios de dialecto o mezcla de registros y decidir si se normaliza a msa antes de pasarlo a otro sistema.
- Deteccion de idioma-registro en busqueda y recuperacion: enriquecer indices con la etiqueta dialectal para permitir filtros por variante en un motor de busqueda sobre contenido arabe.
- Investigacion sociolinguistica: medir la distribucion de dialectos en un corpus concreto con un modelo de 109 M de parametros que corre en CPU, reproducible gracias a los hashes de split publicados.
- Control de calidad de anotaciones: usar el clasificador como segunda opinion sobre etiquetas dialectales existentes y revisar manualmente los casos con baja confianza o discrepancia.

## Benchmarks y rendimiento

Cifras publicadas en la model card, medidas sobre los splits de ArSarcasm-v2 descritos:

| Split | Accuracy | macro-F1 (5 clases) | macro-F1 (3: msa/egypt/gulf) |
|---|---|---|---|
| dev antes de entrenar | 0,3485 | 0,1813 | 0,2566 |
| dev despues (checkpoint elegido aqui) | 0,8006 | 0,513 | 0,6995 |
| test antes de entrenar | 0,2717 | 0,1289 | 0,1961 |
| test despues (puntuado una vez) | 0,7367 | 0,305 | 0,4875 |

Comparacion declarada por el autor con la fila 18 (`mrex-dialect-asafaya-full-111m`, backbone `asafaya/bert-base-arabic`, 110.621.189 parametros, sin licencia declarada): mismo split, misma semilla, mismos epochs y mismo learning rate; 0,3050 de macro-F1(5) frente a 0,3230, es decir, 0,018 de coste por usar un backbone con licencia identificable.

El autor advierte que el macro-F1(5) esta lastrado por el desbalance del test: 2323 filas de msa frente a 47 de levant y 2 de magreb, con F1 de 0,0 en magreb. Recomienda juzgar por macro-F1 y no por accuracy.

Prueba de carga publicada: sobre una frase fija en egipcio, el modelo devuelve `egypt [0.071, 0.9221, 0.0025, 0.0033, 0.001]` en un host de CPU de 1 GB con cache vacia, usando exactamente el snippet de la model card y `strict=True` sin errores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 109 M de parametros en fp32 el modelo ocupa del orden de 0,4 GB de pesos, y en fp16 aproximadamente la mitad. El repositorio ocupa 0,4 GB.
- GPU recomendadas: no hay recomendacion del autor. El entrenamiento se hizo en una Tesla T4; para inferencia basta cualquier GPU con al menos ~1 GB de VRAM libre, y el modelo corre en CPU (validado en un host de 1 GB de RAM).
- Cabe en GPU de consumo: si, en cualquier GPU consumer con al menos ~1 GB de VRAM disponible; tambien en CPU.
- Opciones de despliegue: `transformers` (`AutoModelForSequenceClassification` con `num_labels=5` e `ignore_mismatched_sizes=True`), carga manual del state dict desde `checkpoint.pt`. No hay pesos GGUF ni safetensors publicados, por lo que no hay ruta directa a llama.cpp u Ollama. El tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles. Unica referencia: 151,5 s para 1059 pasos de entrenamiento en T4, que no es una medida de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (test macro-F1(5)) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mrex-dialect-camelbert-msa-full-109m` (este) | 109.085.189 | no disponible | 0,3050 | `proprietary-exclusive-movies-ltd` | publico en HF, 0 descargas, 0 likes |
| `mrex-dialect-asafaya-full-111m` (fila 18) | 110.621.189 | no disponible | 0,3230 | backbone sin licencia declarada | referenciado en la model card |
| `CAMeL-Lab/bert-base-arabic-camelbert-msa` | clase bert-base (~110 M) | no disponible | no aplica (es backbone, no clasificador) | no disponible en la informacion proporcionada | publico en HF, usado como backbone |

No se dispone de datos de otros clasificadores de dialecto arabe en la informacion proporcionada.

## Limitaciones y advertencias

- El macro-F1(5) en test es bajo (0,305) y esta dominado por el desbalance de clases: magreb tiene F1 0,0 con solo 2 ejemplos en test y levant 47. El modelo no es fiable para clases raras.
- La accuracy (0,7367 en test) es enganosa; el autor recomienda explicita y exclusivamente macro-F1.
- No genera texto, no responde preguntas, no sigue instrucciones y no evalua cumplimiento normativo: usarlo para esas tareas es un error de uso.
- Licencia propietaria `proprietary-exclusive-movies-ltd` (`license: other`): el uso comercial esta sujeto a los terminos del propietario, que no se detallan en la informacion proporcionada. Revisar antes de cualquier despliegue en produccion.
- Solo arabe; no hay soporte multilingue.
- El modelo se publico porque Hugging Face rechazo la subida privada por limite de almacenamiento de la organizacion; no hay garantia de mantenimiento ni de soporte.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si el de sobreconfianza: el ejemplo publicado muestra una probabilidad de 0,9221 en egypt, por lo que conviene aplicar umbrales y revision humana en clases poco representadas.
- La carga depende de fijar el backbone a la revision exacta `277069fd3645fedb22b746caf38d111aadee0241`; si el backbone cambia, los numeros no son reproducibles. Verificar `backbone_pin.json` antes de confiar en cualquier metrica.
- Sesgos conocidos: no disponibles de forma explicita; el desbalance de ArSarcasm-v2 implica sesgo hacia msa y egipto.
- No hay pesos en safetensors ni GGUF, lo que complica el despliegue en runtimes distintos de PyTorch/transformers.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-dialect-camelbert-msa-full-109m
- Backbone: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-msa (revision `277069fd3645fedb22b746caf38d111aadee0241`)
- Backbone de la fila 18 sustituida: https://huggingface.co/asafaya/bert-base-arabic
- Ficheros del repositorio citados en la model card: `checkpoint.pt`, `backbone_pin.json`, `metrics.json`, `train_bert_dialect.py`
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios adicionales ni demos.
