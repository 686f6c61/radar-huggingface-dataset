# arktixord/qwen3.5-0.8b-tool-lora

## Resumen

arktixord/qwen3.5-0.8b-tool-lora es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3.5-0.8B para la generacion de llamadas a herramientas en formato JSON estricto. Lo publica el usuario arktixord y su contenido tiene origen academico: la model card lo identifica como una tarea ("HW3") con campos de autor y grupo sin cumplimentar. El adaptador no modifica los pesos del modelo base y ocupa 0,0 GB en el repositorio, con 10 223 616 parametros entrenables.

El problema que resuelve es acotado y bien definido: dado un listado de herramientas en JSON y una consulta del usuario, devolver un array JSON con los nombres y argumentos de las llamadas pertinentes, o un array vacio cuando ningun instrumento aplica. Para ello se entrena con 6250 ejemplos (5000 de entrenamiento mas 1250 sinteticos de "sin herramienta") durante una epoca, 391 pasos de optimizacion, con el formato de prompt fijado en `common.SYSTEM_PROMPT` y `build_user_content`.

Es relevante por su tamano reducido (base de 0,8B) y por servir como referencia reproducible de ajuste eficiente para function calling: se entreno completo sobre una unica Tesla T4 de 16 GB en 39,6 minutos, con un pico de memoria de 13,80 GB. Sus metricas en el conjunto de desarrollo (300 ejemplos, `score.py`) son accuracy exacta de 0,8100, name_accuracy de 0,9500 y valid_share de 0,9900.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-0.8B; `task_type="CAUSAL_LM"`, target modules en las 10 proyecciones lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_z`, `out_proj`, `gate_proj`, `up_proj`, `down_proj`) |
| Parametros totales | No disponible (el adaptador tiene 10 223 616 parametros entrenables; los parametros del modelo base no se detallan) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible de forma explicita; durante el entrenamiento se uso `max_length=1536` |
| Tipos de cuantizacion | No disponible; el entrenamiento y el ejemplo de inferencia usan `float16` |
| Idiomas soportados | No disponible (la model card esta redactada parcialmente en ruso, sin declaracion de idiomas del modelo) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango `r=16`, `alpha=32`, `dropout=0.05`, `bias="none"` y `task_type="CAUSAL_LM"`, aplicado sobre las diez proyecciones lineales del transformer base: atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), los modulos recurrentes o de estado (`in_proj_qkv`, `in_proj_z`, `out_proj`) y el bloque feed-forward (`gate_proj`, `up_proj`, `down_proj`). La presencia de `in_proj_qkv`, `in_proj_z` y `out_proj` es coherente con una base hibrida que combina atencion con una capa recurrente de tipo SSM/Mamba, aunque la model card no describe la arquitectura interna de Qwen3.5-0.8B ni su ventana de contexto.

El entrenamiento empleo 6250 ejemplos: `data/train.jsonl` con 5000 lineas mas 1250 ejemplos sinteticos sin herramienta generados de forma determinista (semilla 1042) eliminando las herramientas de las llamadas de referencia, conservando los distractores y fijando `answers=[]`. Una sola epoca, 391 pasos, `batch_size=4` con `grad_accum=4` (lote efectivo 16), `lr=2e-4`, calendario coseno, 12 pasos de warmup, `max_length=1536`, agrupacion de lotes por longitud y gradient checkpointing. El base se cargo en `float16` sin AMP, lo que evito gradientes inestables. No se declaran datos de RLHF, DPO ni preferencias humanas: el ajuste es de instruccion supervisada sobre pares prompt/respuesta JSON.

El formato de prompt es contractual y debe reproducirse en inferencia: una instruccion de sistema que exige exclusivamente una lista JSON `[{"name": ..., "arguments": {...}}]` o `[]` si no hay herramienta adecuada, y un mensaje de usuario con `Tools:\n<JSON-lista de herramientas>\n\nQuery: <consulta>`. La generacion es codiciosa con `max_new_tokens=512` y el parser solo acepta JSON top-level valido.

## Capacidades

- Generacion de llamadas a herramientas en JSON estricto: devuelve una lista de objetos con `name` y `arguments`, o `[]` cuando ninguna herramienta aplica.
- Decodificacion de ausencia de herramienta: se entreno explicitamente con 1250 ejemplos negativos para evitar llamadas espurias (tasa de acierto en el subconjunto sin herramienta: 0,9333).
- Seleccion de funcion entre distractores: el prompt incluye un catalogo de herramientas con elementos distractores y el modelo debe elegir la correcta (name_accuracy de 0,9500 en dev).
- Salida con alta tasa de validez sintactica: valid_share de 0,9900 en dev y 99,6 % de respuestas parseables en el conjunto de test de 500 lineas.
- Soporte de function calling dentro de un bucle de agente en un unico paso: el adaptador emite la llamada; la ejecucion, orquestacion multi-turno y el re-injectado de resultados quedan fuera del modelo.
- Generacion de texto en espanol o ingles: no disponible (la model card no documenta idiomas ni capacidades generales; el entrenamiento se centra en esquemas de herramientas, parcialmente descritos en ruso).
- Razonamiento extendido, vision, audio, thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Orquestacion de agentes con catalogo grande de herramientas: el adaptador permite a un modelo de 0,8B seleccionar la funcion correcta y sintetizar sus argumentos con name_accuracy de 0,95, lo que lo hace apto para enrutadores de bajo coste en servicios donde el contexto de herramientas llega a 1536 tokens.
- Enrutado previo a un modelo mayor: usar este LoRA como clasificador-de-accion barato que decide si una consulta requiere herramienta y cual, y delegar la respuesta final a un modelo de mas capacidad. Reduce coste y latencia en la primera etapa del pipeline.
- Asistentes de servidor en produccion con presupuesto de GPU minimo: con base 0,8B y cuantizacion de 4 bits cabe en GPU de consumo; suitable for microservicios que solo resuelven function calling.
- Extraccion estructurada en pipelines de datos: convertir consultas en lenguaje natural en llamadas parametricas a APIs internas (busqueda, calculadora, acceso a base de datos) con salida JSON parseable al 99,6 %, integrrable en un DAG de ingesta.
- Evaluacion academica y reproduccion de experimentos de PEFT: el repositorio incluye `predict.py`, `common.py` y el script `score.py` de evaluacion, lo que permite reproducir exactamente el protocolo de entrenamiento e inferencia en una unica T4.
- Filtrado de falsos positivos en automatizacion de soporte: los 1250 ejemplos negativos entrenan al modelo a responder `[]` cuando no procede llamar; util para evitar invocaciones innecesarias a APIs de pago.
- Generacion de las especificaciones JSON de herramientas para clientes MCP: el modelo puede validar y normalizar la representacion JSON de un catalogo antes de pasarla a un cliente que ejecute las llamadas, aunque la calidad en esquemas largos no esta garantizada (ver limitaciones).

## Benchmarks y rendimiento

Metricas publicadas en el conjunto de desarrollo (300 ejemplos, script oficial `score.py`):

| Metrica | Valor |
|---|---:|
| accuracy (coincidencia exacta de llamadas) | 0,8100 |
| name_accuracy | 0,9500 |
| valid_share | 0,9900 |
| subconjunto con herramienta (240 ejemplos) | 0,7792 |
| subconjunto sin herramienta (60 ejemplos) | 0,9333 |
| respuestas parseables en test (500 lineas) | 0,9960 |

| Desglose de errores en dev | Casos |
|---|---:|
| Desajuste de argumentos frente a la referencia | 42 de 57 |
| Funcion o numero de llamadas incorrecto | 7 |
| Llamada extra | 4 |
| JSON no parseable | 3 |
| Llamada omitida | 1 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras baterias generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como orientacion, con base de 0,8B en `float16` y el adaptador LoRA de 10,2 M de parametros, el peso de los parametros ronda 1,6 GB; a ello hay que sumar la cache KV para hasta 1536 tokens de contexto.
- VRAM durante el entrenamiento: pico medido de 13,80 GB sobre un total de 16 GB en una Tesla T4 (margen aproximado de 2 GB). La model card advierte de que aumentar el lote o la longitud de contexto puede provocar OOM; en el primer paso el allocator emitio un aviso de OOM (peticion de 4,33 GB con 3,40 GB libres) que se resolvio reintentando la asignacion.
- GPU recomendadas: cualquier GPU con al menos 16 GB para reproducir el entrenamiento (Tesla T4, RTX 4080/4090, L4, A10). Para inferencia en `float16` bastan GPU de consumo con 6-8 GB; para entrenamiento de una T4 de 16 GB es el minimo empirico documentado.
- Cabe en GPU de consumo: si, en inferencia (base de 0,8B); el entrenamiento completo tal como se realizo no cabe en GPU con menos de 16 GB.
- Opciones de despliegue: `transformers` + `peft` (ejemplo de la model card), `predict.py` incluido en el repositorio con los argumentos `--adapter`, `--input` y `--output`. Despliegue en vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada; el adaptador se publica en formato PEFT/safetensors y requiere fusionarse o cargarse como LoRA en un backend compatible.
- Latencia y throughput: no disponibles. La model card solo documenta `max_new_tokens=512` y decodificacion codiciosa.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Formato de salida | Licencia |
|---|---|---|---|---|---|
| arktixord/qwen3.5-0.8b-tool-lora | LoRA PEFT sobre Qwen3.5-0.8B | Base 0,8B + 10,2 M entrenables | No disponible (entrenado a 1536) | JSON estricto de llamadas | No disponible |
| Qwen/Qwen3.5-0.8B | Modelo base sobre el que se aplica el LoRA | 0,8B | No disponible | Texto libre | No disponible en la informacion proporcionada |
| Modelos de function calling de 0,8B-7B (alternativas) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos publicados (rendimiento, latencia o accuracy) frente a otros adaptadores de function calling en la informacion proporcionada. La unica comparacion directa es contra su propio base sin adaptar, que no se reporta en la model card.

## Limitaciones y advertencias

- El modelo base es de 0,8B: el 74 % de los errores en dev (42 de 57) son desajustes de argumentos frente a la referencia, ya que la metrica exige coincidencia exacta incluidos los `{}` vacios; 7 son erratas de funcion o numero de llamadas, 4 son llamadas extra, 3 son JSON no parseable y 1 es un call omitido.
- Las esquemas de herramientas largos pueden degradar la precision; la model card lo admite explicitamente y no se han afinado tecnicas como constrained decoding o gramaticas JSON.
- El formato de prompt no es un contrato de API sino una convencion del repositorio: `common.SYSTEM_PROMPT` y `build_user_content` deben reproducirse literalmente, y el parser solo acepta JSON top-level valido. Cualquier cambio en el envoltorio del prompt invalidara los resultados.
- La licencia del adaptador no se declara ("no disponible"), y el origen de las herramientas y respuestas del dataset de entrenamiento no se especifica; conviene confirmar con el autor antes de uso comercial o de redistribucion.
- La model card indica que el codigo y la propia model card se prepararon con asistencia de un LLM, de acuerdo con las normas del trabajo academico; no hay revision humana documentada.
- El repositorio los campos de autor y grupo sin rellenar (`<FIO>`, `<grupo>`) y el README esta parcialmente en ruso, lo que apunta a un artefacto de tarea no publicado como modelo de produccion: cero descargas y cero likes en el momento del analisis.
- No hay datos de sesgos, riesgo de alucinacion en argumentos, cobertura de idiomas ni evaluacion de seguridad; no se recomienda su uso en dominios regulados sin evaluacion adicional.
- Durante el entrenamiento se observo un aviso de OOM en el primer paso; el margen de VRAM de alrededor de 2 GB en T4 deja poco espacio para aumentar lote o longitud de contexto.
- No se ha publicado una version fusionada del LoRA con el base ni soporte en backends de inferencia de alto rendimiento (vLLM, llama.cpp), lo que anade friccion al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/arktixord/qwen3.5-0.8b-tool-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- PEFT: https://github.com/huggingface/peft
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la busqueda web realizada.
