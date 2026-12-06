# heykorshun/xlm-roberta-large-xnli-anli-mlx-int8

## Resumen

`heykorshun/xlm-roberta-large-xnli-anli-mlx-int8` es una version cuantizada a 8 bits del modelo `vicgalle/xlm-roberta-large-xnli-anli`, un XLM-RoBERTa-large ajustado para inferencia de lenguaje natural (NLI) en tres clases: implicacion, neutral y contradiccion. El autor del repositorio, heykorshun, no ha reentrenado el modelo: unicamente ha convertido los pesos fp32 originales a un formato MLX Swift con cuantizacion afina de 8 bits y tamano de grupo 64, reduciendo el peso de 2,2 GB a 0,63 GB.

La relevancia de esta ficha no esta en la arquitectura (un transformer encoder estandar de tipo BERT) sino en el empaquetado: pesos nativos para MLX Swift, pensados para ejecucion en Apple Silicon completamente en local, con una verificacion de que las salidas son identicas byte a byte a las del modelo fp32 en un benchmark multilingue. Es, por tanto, una pieza de infraestructura para pipelines de clasificacion zero-shot y NLI en dispositivos Apple, no un modelo generativo.

El modelo resuelve la tarea de determinar si una hipotesis se deduce de una premisa, la contradice o es independiente de ella, y se puede reutilizar como clasificador zero-shot etiquetando cada clase con una hipotesis textual. Su licencia MIT y su tamano contenido lo hacen adecuado para prototipado rapido y despliegue en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-large) con cabeza de clasificacion de secuencias (3 etiquetas) |
| Parametros totales | 157.997.827 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (depende del `config.json` heredado; XLM-RoBERTa-large soporta hasta 512 posiciones) |
| Tipos de cuantizacion | 8 bits afina (affine), tamano de grupo 64, aplicada a capas `Linear` y `Embedding` |
| Idiomas soportados | multilingue (heredado de XLM-RoBERTa-large; la model card no enumera lista concreta) |
| Licencia | MIT |
| Formato de pesos | MLX Swift safetensors (`model.safetensors`) + `quantization.json`; no compatible con Transformers |
| Tamano del repositorio | 0,6 GB (fp32 original aproximadamente 2,2 GB) |
| Pipeline | zero-shot-classification |
| Libreria | mlx |

## Arquitectura y entrenamiento

La arquitectura subyacente es XLM-RoBERTa-large, un transformer encoder de tipo BERT con atencion bidireccional, preentrenado de forma multilingue sobre datos de CommonCrawl y posteriormente ajustado por vicgalle para NLI con los conjuntos XNLI y ANLI. La cabeza de clasificacion produce tres logits correspondientes a implicacion, neutral y contradiccion, segun el orden definido en el `id2label` de `config.json`.

El trabajo de heykorshun no incluye entrenamiento adicional. El proceso documentado consiste en cargar los pesos fp32 con un `BertModel` de MLX Swift (nomenclatura de `MLXEmbedders`, tras su paso de `sanitize`), cuantizar en memoria con `MLXNN.quantize` en modo afino a 8 bits con grupo 64, y guardar los parametros cuantizados sin modificacion junto a un `quantization.json` que registra el esquema. Los ficheros de tokenizer no vienen del repositorio original (que no incluye `tokenizer.json`) sino de `BAAI/bge-reranker-v2-m3`, bajo licencia Apache-2.0, aprovechando que todos los modelos XLM-RoBERTa-large comparten el mismo vocabulario SentencePiece.

La verificacion reportada por el autor es una comparacion de resultados en un benchmark de enlazado de items con cuatro packs multilingues (ingles, checo y un conjunto de parlamentos multilingue), usando este modelo junto a un embedder y un reranker de la misma familia. Las salidas con los pesos de 8 bits fueron identicas byte a byte a las del fp32 original.

## Capacidades

- Inferencia de lenguaje natural en tres clases: implicacion, neutral y contradiccion, a partir de un par (premisa, hipotesis).
- Clasificacion zero-shot: cualquier etiqueta se puede convertir en hipotesis textual para obtener una puntuacion de pertenencia.
- Procesamiento multilingue heredado de XLM-RoBERTa-large, con vocabulario SentencePiece compartido.
- Ejecucion completamente en dispositivo sobre Apple Silicon mediante MLX Swift.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni agentes: es un encoder discriminativo.
- No dispone de modo thinking, vision ni audio.
- No es cargable con `transformers` ni `sentence-transformers`; requiere un loader MLX Swift.

## Casos de uso

- Deteccion de contradicciones en bases de conocimiento: dado un par de afirmaciones extraidas de documentos distintos, el modelo devuelve la clase de contradiccion para marcar inconsistencias antes de publicar contenido.
- Verificacion de respuestas en asistentes RAG: cada respuesta generada se contrasta contra los fragmentos recuperados como premisa y la afirmacion como hipotesis; un resultado de contradiccion dispara una regeneracion o un aviso.
- Clasificacion zero-shot de tickets de soporte: se definen etiquetas como "facturacion", "incidencia tecnica" o "cancelacion" y se convierten en hipotesis; el modelo puntua cada una sin necesidad de entrenamiento especifico.
- Moderacion y consistencia editorial: comparar un texto nuevo con una politica o guia previa para detectar afirmaciones que la contradicen.
- Enlazado de items en catalogos multilingues: el benchmark del autor ya usa el modelo en esta tarea junto a un embedder y un reranker, lo que valida el flujo completo en local.
- Filtrado previo en pipelines de datos: descartar pares de frases que no guardan relacion logica antes de pasarlos a un modelo mayor, reduciendo coste computacional.
- Aplicaciones de escritorio y moviles en Apple Silicon: al pesar 0,63 GB y ejecutarse con MLX Swift, cabe en un Mac o iPad sin conexion a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es cualitativa: salidas identicas byte a byte frente al modelo fp32 en un benchmark interno de enlazado de items con cuatro packs multilingues. No se proporcionan cifras de precision en XNLI, ANLI, MMLU ni HumanEval.

## Requisitos de hardware

- VRAM/ memoria unificada: aproximadamente 0,63 GB para los pesos en 8 bits, mas el overhead del runtime MLX Swift y del tokenizer; en la practica, menos de 1,5 GB en total.
- GPU compatibles: exclusivamente Apple Silicon (series M1, M2, M3, M4 y posteriores) mediante MLX Swift. No hay soporte para CUDA ni ROCm en este repositorio.
- Cabe en cualquier Mac con Apple Silicon, incluidos modelos con 8 GB de memoria unificada; tambien en iPad y iPhone recientes con suficiente memoria.
- Opciones de despliegue: MLX Swift con el `BertModel` de `MLXEmbedders`; hay que reconstruir el modulo desde `config.json`, llamar a `quantize(model:groupSize:bits:mode:)` con grupo 64, 8 bits y modo afino antes de cargar los pesos, y despues cargar `model.safetensors`.
- Para entornos no Apple, usar el repositorio original `vicgalle/xlm-roberta-large-xnli-anli` con Transformers, que ocupa aproximadamente 2,2 GB en fp32.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| heykorshun/xlm-roberta-large-xnli-anli-mlx-int8 | 158 M | no disponible | MLX Swift safetensors 8 bits | MIT | Solo Apple Silicon, 0,63 GB |
| vicgalle/xlm-roberta-large-xnli-anli | 158 M | no disponible | safetensors fp32 | MIT | Modelo original, compatible con Transformers, aproximadamente 2,2 GB |
| FacebookAI/xlm-roberta-large | 560 M | 512 | safetensors | MIT | Base multilingue sin ajuste de NLI; requiere fine-tuning para la tarea |
| joeddav/xlm-roberta-large-xnli | 560 M | 512 | safetensors | MIT | Ajuste de NLI zero-shot ampliamente usado con Transformers |

La comparacion con los dos ultimos es aproximada: no se dispone de resultados de benchmarks comunes en la informacion proporcionada para establecer diferencias de precision.

## Limitaciones y advertencias

- Los pesos no son cargables con `transformers` ni `sentence-transformers`; intentarlo producira errores. Hay que usar MLX Swift y aplicar la cuantizacion antes de cargar el fichero.
- La cuantizacion a 8 bits puede degradar la calibracion de los logits en dominios distintos al benchmark del autor, aunque la verificacion reportada indique equivalencia byte a byte en ese conjunto concreto.
- El modelo es un encoder de 158 M de parametros: no genera texto ni razona de forma multi-paso, por lo que no sirve como sustituto de un LLM.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos positivos en la clasificacion: pares con negaciones complejas, cuantificadores o ironia pueden recibir etiquetas incorrectas.
- La lista de idiomas no esta enumerada en la model card; el soporte multilingue se hereda de XLM-RoBERTa-large y su cobertura real por idioma no esta cuantificada.
- Los ficheros de tokenizer proceden de `BAAI/bge-reranker-v2-m3` (Apache-2.0), no del repositorio original; conviene conservar esa atribucion en redistribuciones.
- La fecha de creacion del repositorio (2026-09-24) y la de actualizacion (2026-10-10) figuran en los metadatos proporcionados; verificar su coherencia antes de citarlas en produccion.
- El repositorio tiene 74 descargas y ningun like, por lo que no existe validacion comunitaria amplia; conviene ejecutar una evaluacion propia antes de desplegarlo.
- La licencia MIT permite uso comercial, pero se debe mantener el aviso de copyright y la atribucion a los autores originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/heykorshun/xlm-roberta-large-xnli-anli-mlx-int8
- Modelo base: https://huggingface.co/vicgalle/xlm-roberta-large-xnli-anli
- Modelo preentrenado original: https://huggingface.co/FacebookAI/xlm-roberta-large
- Origen de los ficheros de tokenizer: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Libreria MLX: https://github.com/ml-explore/mlx
- MLX Swift: https://github.com/ml-explore/mlx-swift
