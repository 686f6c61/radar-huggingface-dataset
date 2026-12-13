# ayoub-alla/byt5-small-darija-arabizi

## Resumen

byt5-small-darija-arabizi es un modelo de traduccion automatica especializado en la transliteracion de dariya marroqui (ary) escrita en alfabeto arabe a arabizi estandarizado, es decir, la representacion en caracteres latinos con digitos numericos que se usa habitualmente en chats y redes sociales. Lo desarrolla el usuario ayoub-alla y se publica bajo licencia Apache 2.0 en Hugging Face.

El modelo parte de google/byt5-small, un encoder-decoder Transformer de 299.637.760 parametros que opera directamente sobre bytes UTF-8 en lugar de tokens BPE, lo que le permite capturar patrones de vocalizacion y caracteres arabes con grano fino. La version publicada es la v0, correspondiente al checkpoint-500, con una perdida de validacion de 0,5816 en fp32.

Su relevancia practica esta en el preprocesado de corpus de dariya y en pipelines de PLN para redes sociales y chat: convierte texto arabe informal en una forma latina consistente que preserva vocales cortas (por ejemplo, `so2al`, `kteb`), algo que los transliteradores genericos no resuelven bien. No es un modelo de traduccion semantica entre idiomas, sino un conversor de escritura dentro del mismo idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder byte-level (ByT5) |
| Parametros totales | 299.637.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el autor recomienda fragmentos de hasta 160 caracteres y `max_length=384` en entrada |
| Tipos de cuantizacion | no disponible; el autor indica ejecutar en fp32 (`fp16=False`) en GPU T4 |
| Idiomas soportados | dariya marroqui (ary) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Se trata de un fine-tuning de google/byt5-small, un encoder-decoder Transformer que tokeniza a nivel de byte UTF-8. Esta eleccion es relevante para el arabe y el arabizi porque evita la perdida de informacion que introducen los vocabularios BPE subword, y permite modelar directamente caracteres arabes y digitos latinos sin un vocabulario especifico. El modelo tiene 299.637.760 parametros y el repositorio ocupa 1,2 GB.

El entrenamiento se realizo sobre texto filtrado del dataset OiQ/daa-pairs y sobre las columnas de texto (sin audio) del dataset con acceso restringido atlasia/DODa-audio-dataset. La version v0 corresponde al checkpoint-500, con `val_loss = 0,5816` en fp32. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos figuran como no disponibles. La innovacion principal es la normalizacion posterior de la salida mediante reglas explicitas de mapeo (`ح -> 7`, `ع -> 3`, `ق/q -> 9`, `ش/sh -> ch`, `خ/5 -> kh`, `غ/4 -> gh`, `8 -> h`) que el autor aplica sobre la decodificacion para estandarizar el arabizi.

## Capacidades

- Transliteracion de texto dariya en escritura arabe a arabizi latino estandarizado.
- Preservacion de vocales cortas en la salida (`so2al`, `kteb`), frente a transliteradores que las omiten.
- Normalizacion de variantes de arabizi mediante reglas de mapeo de digitos y digrafos.
- Procesamiento por lotes de fragmentos cortos (el codigo de ejemplo usa `padding=True` y `batch_decode`).
- Generacion text2text con pipeline de traduccion en transformers.
- No dispone de tool calling, function calling, modo de razonamiento extendido, vision ni audio.
- Capacidad multilingue limitada al dariya marroqui; no se documenta soporte de arabe estandar ni de otros dialectos.

## Casos de uso

- Preprocesado de corpus de dariya: normalizar grandes volumenes de texto arabe informal a arabizi consistente antes de entrenar modelos de clasificacion, analisis de sentimiento o topic modeling, aprovechando el procesamiento por lotes del codigo de ejemplo.
- Pipelines de redes sociales y chat: convertir mensajes en escritura arabe a una forma latina estandarizada para sistemas de moderacion, busqueda o deduplicacion que operan sobre texto latinizado.
- Construccion de datasets paralelos: generar pares arabe-arabizi para entrenar o evaluar otros transliteradores y modelos de traduccion dialectal.
- Analisis de opiniones en dariya: unificar la representacion de resenas y comentarios antes de pasarlos a un modelo de sentimiento, evitando la dispersion de variantes ortograficas.
- Investigacion linguistica y dialectologia: estudiar la correspondencia entre grafemas arabes y su representacion arabizi vocalizada en corpus marroquies.
- Sistemas de atencion al cliente en dariya: normalizar las entradas del usuario a arabizi para integrarlas en flujos donde el resto del stack usa texto latinizado.
- Enriquecimiento de datasets de audio transcrito: aplicar el modelo a las transcripciones de atlasia/DODa-audio-dataset para obtener una version latinizada coherente con el resto del corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es la perdida de validacion del checkpoint-500 (`val_loss = 0,5816` en fp32).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB solo para pesos, mas activaciones; el modelo cabe holgadamente en cualquier GPU consumer con 8 GB o mas.
- GPU recomendadas: T4 (mencionada explicitamente por el autor, con `fp16=False`), RTX 3060/4060 en adelante, A100 o H100 para despliegues de alto throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 8 GB o mas; tambien puede ejecutarse en CPU para volumenes moderados.
- Opciones de despliegue: transformers con `AutoModelForSeq2SeqLM` (metodo documentado por el autor), text-generation-inference (etiqueta `text-generation-inference` en el repo) y endpoints compatibles; no se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles. El autor recomienda fragmentar el texto en trozos de hasta 160 caracteres y usar `max_new_tokens=220` por fragmento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| byt5-small-darija-arabizi | 299.637.760 | no disponible (fragmentos de 160 caracteres) | Transliteracion dariya arabe a arabizi | Apache 2.0 | Hugging Face |
| google/byt5-small | 299.637.760 | no disponible | Modelo base byte-level multilingue | Apache 2.0 | Hugging Face |
| google/mt5-small | no disponible | no disponible | Traduccion multilingue generica | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de otros transliteradores dariya-arabizi comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia y categoria de tarea.

## Limitaciones y advertencias

- Version v0 (checkpoint-500): es una publicacion inicial, sin validacion extensa ni benchmarks publicos.
- Las palabras formales raras o con hamza pueden vocalizarse de forma incorrecta de manera ocasional, segun el propio autor.
- Requiere fragmentar textos largos en trozos cortos; no se documenta una ventana de contexto efectiva y el ejemplo limita la entrada a `max_length=384`.
- El modelo solo cubre dariya marroqui (ary); no se ha validado para arabe estandar ni otros dialectos.
- Riesgo de alucinacion en la transliteracion de terminos poco frecuentes o prestamos, ya que el modelo genera secuencias y no aplica una tabla determinista.
- La normalizacion posterior depende de reglas externas (`standardize_arabizi`) que el usuario debe implementar; sin ellas, la salida puede no ser consistente.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento, en particular el acceso restringido de atlasia/DODa-audio-dataset.
- El modelo no es un traductor semantico: no convierte dariya a castellano ni a otros idiomas, solo cambia la escritura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayoub-alla/byt5-small-darija-arabizi
- Modelo base: https://huggingface.co/google/byt5-small
- Dataset OiQ/daa-pairs: https://huggingface.co/datasets/OiQ/daa-pairs
- Dataset atlasia/DODa-audio-dataset: https://huggingface.co/datasets/atlasia/DODa-audio-dataset
