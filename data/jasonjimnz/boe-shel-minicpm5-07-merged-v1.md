# jasonjimnz/BOE-SHEL-minicpm5-07-merged-v1

## Resumen
BOE-SHEL-minicpm5-07-merged-v1 es un modelo de generacion de texto en castellano orientado al dominio legal, publicado por el usuario de Hugging Face jasonjimnz. Se trata de un fine-tune mediante LoRA sobre el checkpoint jasonjimnz/MiniCPM5-2B, fusionado posteriormente con `merge_and_unload` (PEFT) para producir pesos completos en formato safetensors. El resultado es un modelo denso de aproximadamente 2.516 millones de parametros, etiquetado como instructivo y legal, con licencia MIT.

El modelo forma parte de un bucle de entrenamiento interno denominado BOE-SHEL, que encadena iteraciones sobre el peso fusionado de la iteracion anterior. Su interes practico radica en ser un ejemplo de adaptacion de un modelo base pequeno a un dominio especializado (texto legal del ambito espanol, por el acronimo BOE) y en su publicacion abierta bajo MIT, lo que permite uso comercial sin restricciones adicionales.

No obstante, la informacion publica es escasa: la model card no incluye evaluaciones, no detalla la composicion del dataset (descrito como privado) ni especifica la longitud de contexto o los idiomas soportados. Cualquier evaluacion de su calidad debe, por tanto, realizarse de forma empirica por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia llama; no se detalla si es LoRA fusionado sobre MiniCPM5-2B) |
| Parametros totales | 2.516.756.480 (aprox. 2,5 B, segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (compatible con las cuantizaciones estandar de llama.cpp/GGUF al ser arquitectura llama) |
| Idiomas soportados | no disponible oficialmente; la model card lo etiqueta como `es` y el dominio es legal espanol |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
El modelo es un transformer denso de la familia llama, segun la etiqueta `llama` del Hub, con aproximadamente 2,5 mil millones de parametros. Se ha obtenido a partir del checkpoint jasonjimnz/MiniCPM5-2B mediante un fine-tune LoRA ejecutado en "Nan dedicated GPUs" con datos en formato JSONL `messages`. Posteriormente se aplico `merge_and_unload` de PEFT en CPU para generar los pesos completos en safetensors, evitando consumir VRAM de la GPU de inferencia (vLLM) durante la fusion.

El modelo sigue una cadena de iteraciones: el checkpoint de esta iteracion (it2) parte del peso fusionado de la iteracion anterior (it1), que a su vez parte de MiniCPM5-2B. El dataset de entrenamiento es privado (un sub-dataset generado del tema, almacenado en RustFS) y no se publica. No se indica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se han registrado evaluaciones formales ("sin eval registrado todavia").

## Capacidades
- Generacion de texto conversacional en formato instructivo, segun las etiquetas `instruct` y `conversational`.
- Orientacion al dominio legal espanol (etiquetas `legal` y `boe-shel`, identificador BOE).
- Soporte multilingue: no confirmado; la model card solo etiqueta `es`.
- Razonamiento, codigo, matematicas o vision: no disponibles ni documentados en la informacion proporcionada.
- Tool calling / function calling: no documentado.
- Modo de razonamiento explicito (thinking mode): no documentado.
- Capacidades de agentes y razonamiento multi-paso: no documentadas.

## Casos de uso
- Consulta de normativa espanola: el modelo puede emplearse para responder preguntas sobre legislacion del BOE, siempre que se valide la respuesta contra la fuente oficial, dado que se trata de un fine-tune de dominio legal.
- Extraccion de entidades legales: procesar textos normativos o contratos para identificar articulos, plazos y referencias, aprovechando su ajuste al dominio.
- Generacion de resumenes de documentos legales: elaborar sinteis de expedientes o sentencias en castellano, asistiendo a revisores legales.
- Prototipado de asistentes conversacionales legales: integrar el modelo en aplicaciones de atencion al ciudadano sobre procedimientos administrativos mediante la libreria transformers.
- Clasificacion y etiquetado de documentos administrativos: alimentar pipelines que categorizan resoluciones o comunicaciones oficiales por tematica.
- Fine-tuning incremental en cadena: servir como base para nuevas iteraciones del bucle BOE-SHEL o para adaptaciones a otros subdominios legales mediante LoRA.
- Educacion y formacion juridica: entornos de estudio con citas controladas, ya que el modelo esta alineado al estilo del lenguaje juridico espanol.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "sin eval registrado todavia".

## Requisitos de hardware
- VRAM estimada en inferencia: alrededor de 5 GB en fp16 para 2,5 B de parametros (mas KV cache segun contexto); aproximadamente 1,5-2,5 GB en cuantizacion 4 bits (no documentada oficialmente, pero aplicable en formatos estandar).
- GPU recomendadas: para distribucion en servidor, cualquier GPU con al menos 8 GB de VRAM (A10, L4, T4); para entrenamiento se indican "Nan dedicated GPUs" en la model card, sin especificar modelo.
- Cabe en GPUs de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 8GB, RTX 4060, RTX 4070, RTX 4090) en cuantizacion 4 bits o en fp16 con contexto corto.
- Opciones de despliegue: transformers (referencia), vLLM (mencionado en la model card), llama.cpp/Ollama (por ser familia llama, aunque no validado oficialmente), TGI (etiqueta `text-generation-inference` presente). El modelo es compatible con `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| BOE-SHEL-minicpm5-07-merged-v1 | 2,5 B | no disponible | MIT | Fine-tune legal en castellano, sin evals publicadas |
| MiniCPM5-2B (base) | ~2 B (segun nombre) | no disponible | no disponible | Checkpoint base de este modelo |
| Qwen2.5-3B-Instruct | ~3 B | 32.768 tokens (estandar) | Apache 2.0 | Alternativa generalista multilingue, mas documentada |
| Llama-3.2-3B-Instruct | ~3,2 B | 131.072 tokens (estandar) | Llama 3.2 Community License | Alternativa generalista, licencia con restricciones |

Nota: los datos de los modelos alternativos son caracteristicas conocidas de su categoria; los datos del modelo evaluado corresponden exclusivamente a la informacion proporcionada.

## Limitaciones y advertencias
- Modelo de dominio legal con dataset privado: no se conocen posibles sesgos ni las fuentes exactas de su ajuste.
- Riesgo de alucinacion relevante: en ambito legal, las respuestas deben validarse siempre contra fuentes oficiales; el modelo no cita de forma garantizada la normativa.
- No hay evaluaciones publicadas: se desconoce la calidad real en MMLU, HumanEval, GSM8K u otras tareas.
- Idiomas: solo se etiqueta `es`; el comportamiento en otros idiomas no esta confirmado.
- Longitud de contexto no documentada: limita el uso en documentos legales extensos sin truncado.
- Licencia MIT: permite uso comercial sin restricciones, siempre que se mantenga el aviso de copyright; no obstante, el modelo base MiniCPM5-2B podria tener terminos adicionales que deben revisarse si se redistribuye.
- Modelo publicado automaticamente por un bucle de entrenamiento: la calidad puede variar entre iteraciones y la model card no documenta hyperparametros.
- No se ha validado soporte para tool calling ni para agentes; no asumir estas capacidades en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-07-merged-v1
- Modelo base: https://huggingface.co/jasonjimnz/MiniCPM5-2B
