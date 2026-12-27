# MOH749/yaatal-ears-nemotron-wol

## Resumen

Boo ears (Wolof) es un modelo de reconocimiento automatico del habla (ASR) en streaming para wolof, derivado de un ajuste fino de `nvidia/nemotron-3.5-asr-streaming-0.6b` realizado por el usuario MOH749. Resuelve la transcripcion de voz en tiempo real en un idioma de bajos recursos como el wolof, un caso en el que los modelos multilingues genericos suelen tener un rendimiento pobre.

El modelo emplea una arquitectura FastConformer con cabeza RNNT (transducer), propia de la familia NeMo de NVIDIA, y cuenta con 648.268.960 parametros. Esta disenado para decodificacion cache-aware en streaming, con tamanos de bloque configurables de 0,56 s y 1,12 s. La relevancia actual reside en que permite desplegar ASR en produccion para wolof con hardware modesto y con una licencia permisiva (OpenMDW-1.1) heredada del modelo base.

El ajuste se realizo sobre las filas de wolof del corpus Bocalantics 2.0 durante 8.000 pasos, finalizado el 3 de octubre de 2026, con un WER de validacion de 0,43 en la epoca 7. El repositorio incluye pesos en formato NeMo (`.nemo`) y tambien variantes GGUF, con un tamano total de 69,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cabeza RNNT (transducer), cache-aware streaming |
| Parametros totales | 648.268.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; ventana de atencion configurable con `att_context_size` (`[56,6]` = 0,56 s, `[56,13]` = 1,12 s por bloque) |
| Tipos de cuantizacion | no disponible en detalle; el repositorio incluye archivos GGUF |
| Idiomas soportados | wolof (`wo`) |
| Licencia | OpenMDW-1.1 (heredada del modelo base) |
| Formato de pesos | NeMo (`.nemo`) y GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura FastConformer de NVIDIA con cabeza de decodificacion RNNT, disenada para ASR en streaming mediante un mecanismo de atencion cache-aware que procesa el audio por bloques con solapamiento de contexto. El ajuste fino partio del checkpoint `nvidia/nemotron-3.5-asr-streaming-0.6b` y se ejecuto durante 8.000 pasos (run `boca2-wol-v1`, finalizado el 2026-10-03) sobre las filas de wolof del corpus Bocalantics 2.0, con el marcado de anotacion eliminado del texto de transcripcion. La receta de entrenamiento esta disponible en `ears_run.py` dentro del repositorio.

Una modificacion destacable respecto al modelo base es el renombrado de un slot de prompt de idioma: el wolof se entreno en el slot 105, y la copia `boca2-wol-v1/final/boca2-wol-v1-wo.nemo` renombra ese slot a `wo` para que la inferencia pueda invocarse con `target_lang=wo` y `strip_lang_tags=true`. No se documento el uso de RLHF, DPO ni datos de entrenamiento adicionales fuera del corpus mencionado.

## Capacidades

- Reconocimiento automatico del habla en streaming para wolof con decodificacion cache-aware.
- Procesamiento por bloques con control del compromiso latencia/precision mediante `att_context_size`: `[56,6]` para bloques de 0,56 s y `[56,13]` para bloques de 1,12 s.
- Inferencia por lotes (`batch_size=1` en el ejemplo oficial), sobre manifiestos JSONL.
- Gestion de etiquetas de idioma mediante prompt de slot y eliminacion de dichas etiquetas en la salida (`strip_lang_tags=true`).
- Salida de transcripciones a un directorio de resultados mediante el script oficial de streaming de NeMo.
- No se documentan capacidades de traduccion, diarizacion, puntuacion automatica ni tool calling.

## Casos de uso

- Transcripcion en tiempo real de llamadas o reuniones en wolof: el modelo procesa audio por bloques de 0,56-1,12 s con atencion cache-aware, lo que permite entregar texto parcial mientras la conversacion sigue en curso.
- Subtitulado de contenido audiovisual en wolof: la decodificacion en streaming con bloques de 0,56 s es adecuada para generar subtitulos casi sincronizados.
- Atencion al cliente automatizada en wolof: la salida ASR puede alimentar un pipeline posterior de traduccion o de respuesta, reduciendo la dependencia de modelos multilingues con WER alto en este idioma.
- Archivo y documentacion de entrevistas o material radiofonico en wolof: el modelo se ejecuta sobre manifiestos JSONL, de modo que puede procesarse un lote de grabaciones de forma desatendida.
- Integracion en aplicaciones moviles o de bajo consumo mediante las variantes GGUF incluidas en el repositorio, que permiten inferencia en CPU o hardware limitado.
- Investigacion en ASR para lenguas de bajos recursos: la receta `ears_run.py` y los datos de Bocalantics 2.0 permiten reproducir o extender el ajuste a otros idiomas del corpus.
- Base para prototipado de asistentes de voz en wolof en entornos de desarrollo con NeMo, empleando el script `speech_to_text_cache_aware_streaming_infer.py`.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| WER de validacion | 0,43 | epoca 7, evaluacion del 2026-10-03 sobre el conjunto de validacion de Bocalantics 2.0 (wolof) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros sistemas ASR o mediciones de latencia y throughput) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 648,27 M de parametros, una inferencia en precision completa (fp16/fp32) requiere del orden de un par de GB, aunque no se ha documentado.
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo no exige GPU de centro de datos por su tamano.
- Consumer GPU: por numero de parametros es compatible con GPU de consumo, si bien el comportamiento concreto en cada modelo no esta documentado.
- Opciones de despliegue: NeMo (script oficial `speech_to_text_cache_aware_streaming_infer.py`), y variantes GGUF para ejecucion en entornos de bajo nivel; no se documenta integracion con vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; tan solo consta el tamano de bloque de streaming (0,56 s o 1,12 s segun `att_context_size`), que acota la latencia intrinseca de agregacion.

## Comparativa con modelos similares

| Modelo | Parametros | Streaming | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOH749/yaatal-ears-nemotron-wol | 648,27 M | Si (cache-aware, bloques de 0,56 s / 1,12 s) | wolof | OpenMDW-1.1 | Hugging Face |
| nvidia/nemotron-3.5-asr-streaming-0.6b (modelo base) | ~600 M (0,6 B segun nombre) | Si | no disponible en detalle | OpenMDW-1.1 | Hugging Face |
| Otros modelos ASR de ~0,6 B para lenguas de bajos recursos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- WER de validacion de 0,43: implica un margen de error considerable en transcripcion, inadecuado para aplicaciones que requieran exactitud alta sin revision humana.
- El modelo solo soporta wolof; no se documenta cobertura de otros idiomas ni de cambio de idioma dentro de una misma locucion.
- No se documentan sesgos especificos, aunque al entrenarse sobre un unico corpus (Bocalantics 2.0) puede heredar la distribucion demografica, dialectal y acustica de ese conjunto.
- Riesgo de alucinacion en RNNT: como en todo transducer, existen inserciones o sustituciones espurias en audio con ruido o silencios prolongados.
- La licencia OpenMDW-1.1 es heredada del modelo base y exige conservar la licencia y las menciones a NVIDIA; debe verificarse su compatibilidad con el uso comercial previsto.
- El autoria del ajuste no entreno el modelo base; cualquier incidencia derivada de la arquitectura de NVIDIA es atribuible al checkpoint original.
- El repositorio ocupa 69,0 GB, lo que puede ser prohibitivo para entornos con almacenamiento limitado.
- El modelo se ha renombrado (`renamed_from: MOH749/yaatal-ears-nemotron-wol`); conviene usar la ruta actual para evitar referencias obsoletas.

## Enlaces

- Repositorio del modelo: https://huggingface.co/MOH749/yaatal-ears-nemotron-wol
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Dataset de entrenamiento: https://huggingface.co/datasets/MOH749/Bocalantics-2.0
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Repositorio NeMo (script de inferencia en streaming): https://github.com/NVIDIA/NeMo
