# jasonjimnz/BOE-SHEL-ministral-07-merged-v2

## Resumen

BOE-SHEL-ministral-07-merged-v2 es un modelo de generacion de texto en castellano especializado en ambito legal, publicado por el usuario jasonjimnz en Hugging Face el 23 de diciembre de 2026. Se trata de un fine-tune mediante LoRA sobre la iteracion anterior de la misma cadena (BOE-SHEL-ministral-07-merged-v1), cuyos pesos resultantes se fusionaron con `merge_and_unload` para obtener un checkpoint completo en safetensors. El nombre indica que forma parte de la linea "ministral" (derivada de modelos de la familia Mistral) orientada a la tematica "07" del proyecto BOE-SHEL, un loop automatizado de entrenamiento que encadena iteraciones sobre el modelo fusionado previo.

El repositorio ocupa 16,1 GB y declara 8.019.808.256 parametros de pesos completos en los metadatos del Hub, lo que situa al modelo en la clase de 8B de parametros, con formato denso (no MoE) segun la informacion disponible. No se declara longitud de contexto ni lista de idiomas en la model card. El modelo es relevante para desarrolladores e investigadores que trabajan en aplicaciones juridicas en castellano (consulta de normativa, elaboracion de borradores, extraccion de informacion de textos legales) y que buscan un checkpoint abierto con licencia MIT, aunque debe tenerse en cuenta que los datos de entrenamiento son privados y no hay evaluaciones registradas publicadas.

La publicacion se realizo de forma automatica mediante el script `train/chain.py` del loop de entrenamiento BOE-SHEL, y el modelo cuenta por el momento con 75 descargas y 0 likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral/Ministral, inferida de los tags y del nombre; detalle no disponible en la model card) |
| Parametros totales | 8.019.808.256 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card (al existir pesos safetensors completos, es convertible a GGUF/AWQ/GPTQ, pero no se documenta) |
| Idiomas soportados | No disponible oficialmente (tag `es` sugiere foco en castellano) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repo | 16,1 GB |
| Modelo base | jasonjimnz/BOE-SHEL-ministral-07-merged-v1 |
| Checkpoint de entrenamiento | ckpt-ministral-07-it2 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Mistral (transformer decoder-only con atencion por ventana deslizante en las variantes Ministral), aunque la model card no documenta detalles internos como numero de capas, dimension oculta, cabezas de atencion o funcion de activacion. El proceso de entrenamiento consistio en un fine-tune LoRA ejecutado en "Nan dedicated GPUs" con datos en formato JSONL de tipo `messages`, seguido de una fusion de adaptadores con `merge_and_unload` de PEFT ejecutada en CPU para no consumir VRAM de la GPU GB10 reservada a inferencia con vLLM. El modelo resultante es un checkpoint de pesos completos (base + LoRA fusionados).

Los datos de entrenamiento son privados: segun la model card proceden de un sub-dataset generado del tema y almacenado en RustFS, gestionado por el ledger `BOE-SHEL` del loop. Esta iteracion se entrena sobre el merged de la iteracion anterior (cadena acumulativa), lo que implica que cada version hereda los pesos de la previa. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT adicionales. El autor no ha registrado evaluaciones ("sin eval registrado todavia").

## Capacidades

- Generacion de texto conversacional en formato instruccion (`instruct`), con plantilla de mensajes tipo chat.
- Foco declarado en ambito legal en castellano (tags `legal` y `es`), orientado a tematicas relacionadas con el BOE y normativa espanola.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno mediante el formato `messages` de JSONL.
- Compatible con endpoints de text-generation-inference (`text-generation-inference`, `endpoints_compatible`).
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o modo de pensamiento: no disponible / no documentado en la model card.

## Casos de uso

- Consulta de normativa legal en castellano: el modelo puede responder preguntas sobre textos legales y normativa espanola gracias al fine-tune especifico en datos legales (BOE-SHEL), utilizando el formato conversacional `messages` para interacciones de tipo pregunta-respuesta.
- Elaboracion de borradores de documentos juridicos: puede asistir en la redaccion de clausulas, notificaciones o resumenes a partir de instrucciones textuales, aprovechando el ajuste instruct en un dominio especializado.
- Extraccion y resumen de informacion de textos legales largos: util para procesar documentos normativos y generar resumenes estructurados, siempre que la longitud del documento encaje en la ventana de contexto del modelo (no documentada, por lo que debe validarse).
- Integracion en flujos de trabajo locales de despachos o administraciones: al ser un modelo de ~8B con licencia MIT, puede desplegarse en entornos privados con vLLM o llama.cpp sin dependencia de servicios externos.
- Base para iteraciones posteriores del loop BOE-SHEL: el checkpoint sirve como punto de partida para nuevos fine-tunes LoRA en la cadena de entrenamiento, siendo el modelo un eslabon documentado (merged-v2) del pipeline.
- Investigacion sobre fine-tune legal en castellano: util como referencia o punto de comparacion en estudios sobre adaptacion de modelos open weight a dominios juridicos, dado que la receta (LoRA + merge) esta documentada aunque los datos son privados.
- Generacion asistida de respuestas para chatbots juridicos de primer nivel: el modelo puede gestionar conversaciones de tipo informativo, con la advertencia de que requiere supervision humana y validacion de fuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "sin eval registrado todavia".

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: alrededor de 16 GB para los 8.019.808.256 parametros de pesos, mas overhead de KV cache y buffers (tipicamente 18-22 GB segun longitud de contexto y batch).
- En cuantizacion de 8 bits: aproximadamente 8-9 GB de pesos.
- En cuantizacion de 4 bits: aproximadamente 4-5 GB de pesos, lo que permite ejecucion en GPU consumer de 8 GB o superiores.
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de produccion en precision completa; L40S o RTX 4090 (24 GB) para FP16 con batch moderado; RTX 3090/4080 para cuantizacion 8 bits; RTX 3060/4060 Ti (12-16 GB) o superiores para cuantizacion 4 bits.
- Cabe en GPU consumer en cuantizacion de 4 u 8 bits; en FP16 requiere 24 GB o mas.
- Opciones de despliegue: vLLM (el autor menciona uso con vLLM en GB10), text-generation-inference (compatible por tag), transformers + AutoModelForCausalLM, llama.cpp/Ollama tras conversion a GGUF (no se proporcionan pesos GGUF en el repo, habria que convertirlos).
- Latencia y throughput estimados: no disponibles; la model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Foco |
|---|---|---|---|---|
| BOE-SHEL-ministral-07-merged-v2 | ~8,0 B | No disponible | MIT | Legal en castellano (fine-tune) |
| BOE-SHEL-ministral-07-merged-v1 | No disponible | No disponible | MIT (herencia) | Legal en castellano (iteracion previa) |
| Ministral 8B (Mistral, base) | ~8 B | 128K (segun documentacion oficial de la familia Ministral) | Mistral Research / comercial segun version | Generalista |
| Mistral 7B Instruct | ~7,3 B | 32K | Apache 2.0 | Generalista instruct |

Nota: los datos de contexto y licencia de la familia Ministral corresponden a la documentacion publica del fabricante y pueden variar entre versiones; el valor de contexto de BOE-SHEL no esta documentado en la model card. Rendimiento comparado: no disponible, al no haber benchmarks publicados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el fine-tune sobre datos legales privados puede introducir sesgos derivados del corpus no auditable.
- Riesgo de alucinacion: alto en aplicaciones legales; no se han publicado evaluaciones de fidelidad ni citas verificables, por lo que el modelo puede generar referencias normativas inexactas. Requiere supervision humana en cualquier uso de caracter legal.
- Contexto e idioma: la longitud de contexto no esta documentada; no se recomienda asumir ventanas superiores a las de la familia base. El foco declarado es castellano; rendimiento en otros idiomas no verificado.
- Restricciones de licencia: la model card declara licencia MIT, lo que permite uso comercial, aunque la licencia de los pesos originales de la familia base debe verificarse antes de un despliegue comercial (el autor no documenta la licencia del modelo base original).
- Datos de entrenamiento privados y no publicados: imposibilidad de auditoria del corpus, lo que dificulta conocer la cobertura y la fecha de corte normativa.
- Sin evaluaciones: el uso en produccion debe ir precedido de una evaluacion propia; no hay benchmarks registrados.
- Calidad del merge: la cadena acumulativa de merges (v1 -> v2) puede degradar capacidades generales por sobreajuste al dominio; conviene comparar con el modelo base en tareas generales.
- Uso en produccion: fijar la version exacta del checkpoint (v2, ckpt-ministral-07-it2) y monitorizar cambios, dado que el loop de entrenamiento publica automaticamente nuevas iteraciones.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-ministral-07-merged-v2
- Modelo base (iteracion previa): https://huggingface.co/jasonjimnz/BOE-SHEL-ministral-07-merged-v1
- Repositorio del loop BOE-SHEL (`train/chain.py`): no disponible como enlace publico
- Paper, blog o demo asociados: no disponibles
