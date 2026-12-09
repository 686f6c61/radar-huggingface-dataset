# aiguancez/Qwen4-35B-A3B-Uncensored-IQ4XS-Q8-1M

## Resumen

Qwen4-35B-A3B-Uncensored-IQ4XS-Q8-1M es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario aiguancez. Se trata de una variante "abliterated" (sin censura) del modelo base, cuantizada con imatrix a IQ4_XS con la capa de salida en Q8, y empaquetada en dos fragmentos. El resultado es un modelo de aproximadamente 30,31 GiB que, segun la model card, alcanza una longitud de contexto efectiva de 1.000.642 tokens.

El modelo conserva la arquitectura del Qwen4-35B-A3B original (presumiblemente un transformer con mezcla de expertos, dado el sufijo A3B que indica unos 3.000 millones de parametros activos), pero anade capacidades multimodales mediante un proyector de vision mmproj en BF16 cargado con cuantizacion w4a8. Ademas incorpora decodificacion especulativa mediante un drafter DFlash2 MTP y esta pensado para ejecutarse sobre el motor seppia v0.6.3.

Es relevante para desarrolladores e investigadores que necesiten desplegar un modelo de gran contexto en hardware de consumo (la model card reporta pruebas en una RTX 5090 de 24 GB) y que requieran eliminar los filtros de rechazo del modelo original. No obstante, la licencia qwen-research restringe el uso comercial, y el modelo solo declara soporte para chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el sufijo A3B del modelo base; detalles no disponibles |
| Parametros totales | 35B (segun el nombre del modelo base Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3B (inferido del sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | 1.000.642 tokens (medido) |
| Tipos de cuantizacion | IQ4_XS con capa de salida en Q8; KV cache con esquema seal2; vision en w4a8 |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | qwen-research (licencia "other" en Hugging Face) |
| Formato de pesos | GGUF, dividido en 2 fragmentos (00001 = cuerpo principal, 00002 = PLE) |
| Tamano en disco | 30,31 GiB (19,58 + 10,73 GiB) |
| Vision | mmproj-BF16.gguf (carga w4a8) |
| Decodificacion especulativa | DFlash2 MTP |
| Motor recomendado | seppia v0.6.3 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen4-35B-A3B mas alla de lo que sugiere su nomenclatura: un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

Lo que si documenta la model card es el proceso de cuantizacion: se parte de pesos "abliterated" (sin censura) derivados del modelo base, se aplica calibracion imatrix y se cuantiza a IQ4_XS con la capa de salida en Q8. El paquete incluye un proyector de vision en BF16 cargado con cuantizacion w4a8, un drafter DFlash2 MTP para decodificacion especulativa y una cache KV con esquema seal2. La innovacion tecnica destacable es la consecucion de 1M de contexto efectivo en una sola GPU de 24 GB, algo que la model card atribuye al motor seppia v0.6.3 junto con el presupuesto de VRAM configurable (`--vram-budget 18gb`).

## Capacidades

- Generacion de texto en chino e ingles.
- Razonamiento y comprension de contexto largo: la model card reporta 16/16 aciertos en la prueba de "aguja en pajar" con 1M de tokens.
- Capacidades multimodales de vision mediante el proyector mmproj-BF16.
- Generacion sin filtros de rechazo (variante "uncensored" / abliterated): la model card menciona pruebas de "拒答" (rechazo) realizadas.
- Decodificacion especulativa con DFlash2 MTP para acelerar la inferencia.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento agente multi-paso en la informacion disponible.
- No se documenta un modo de razonamiento (thinking mode) explicito, aunque el modelo base podria incluirlo; no disponible.

## Casos de uso

- Procesamiento de documentos extensos: con 1M de tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de codigo y responder preguntas sobre ellos sin fragmentacion, algo validado por la prueba de aguja en pajar de la model card.
- Analisis de imagenes combinado con texto largo: el proyector de vision permite describir o razonar sobre capturas, diagramas o documentos escaneados junto a grandes volumentes de texto de contexto.
- Investigacion sobre alineacion y censura: al ser una variante abliterated, sirve para estudiar como cambia el comportamiento del modelo al eliminar los filtros de rechazo, comparando con el modelo base original.
- Despliegue en estacion de trabajo con GPU de consumo: la model card demuestra su funcionamiento en una RTX 5090 de 24 GB con presupuesto de 18 GB de VRAM, lo que permite prototipado local sin infraestructura de centro de datos.
- Traduccion y generacion bilingue chino-ingles: el modelo declara soporte para ambos idiomas, adecuado para tareas de traduccion tecnica o atencion al cliente en esos mercados.
- Generacion de codigo y documentacion tecnica: aunque no se documenta tool calling, el modelo puede emplearse para autocompletar y explicar codigo en pipelines internos, siempre que la licencia qwen-research lo permita (uso no comercial).
- Evaluacion de cuantizacion IQ4_XS: util como referencia para medir la perdida de calidad de IQ4_XS frente a pesos de mayor precision en un MoE de 35B con contexto de 1M.

## Benchmarks y rendimiento

La model card reporta mediciones de inferencia en una RTX 5090 de 24 GB con `--vram-budget 18gb`:

| Metrica | Valor |
|---|---|
| Contexto maximo medido | 1.000.642 tokens |
| Pico de VRAM a 1M de contexto | ~23,0 GB |
| Prueba de aguja en pajar (1M) | 16/16 aciertos |
| Prefill | ~9.036 tok/s |
| Decode (a 1M de profundidad) | ~495 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~23,0 GB de pico a 1M de contexto con presupuesto de 18 GB; la model card recomienda dejar al menos 1 GB de margen de VRAM del sistema.
- GPU recomendada segun la model card: RTX 5090 de 24 GB (probada en configuracion de una sola tarjeta).
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas de VRAM (RTX 5090 confirmada; otras de 24 GB no verificadas).
- Opciones de despliegue: motor seppia v0.6.3 (el unico documentado en la model card). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de ~9.036 tok/s y decode de ~495 tok/s a 1M de profundidad en RTX 5090; los datos de textos cortos y 32K se recogieron con presupuesto de 19 GB, pero los valores concretos no se detallan.
- El modelo requiere cargar dos fragmentos GGUF (cuerpo principal y PLE) mas el drafter DFlash2 y el proyector de vision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-IQ4XS-Q8-1M (este) | 35B totales / ~3B activos | 1.000.642 | qwen-research | GGUF (2 fragmentos) | Variante abliterated, vision, DFlash2, motor seppia |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / ~3B activos | No disponible | qwen-research | No disponible | Modelo original con filtros de rechazo; sin datos de cuantizacion ni contexto en la informacion disponible |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La licencia qwen-research es restrictiva y no permite el uso comercial sin autorizacion; verificar los terminos completos antes de cualquier despliegue en produccion.
- Solo declara soporte para chino e ingles; el rendimiento en castellano no esta verificado y podria degradarse.
- La variante "uncensored" / abliterated elimina los filtros de rechazo, lo que aumenta el riesgo de generar contenido danino, sesgado o ilegal; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion IQ4_XS, que puede degradar la precision frente a pesos de mayor bit depth.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad especificas.
- El contexto de 1M con presupuesto de 18 GB esta cerca del limite de VRAM; la propia model card advierte que es necesario dejar margen de 1 GB o mas.
- Compatibilidad de despliegue limitada: solo se documenta el motor seppia v0.6.3; no se garantiza el funcionamiento en otros runtimes GGUF.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no hay validacion de la comunidad.
- La fecha de creacion (2026-12-09) y el nombre Qwen4 sugieren un modelo muy reciente o de disponibilidad limitada; verificar la existencia y los terminos del modelo base antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/aiguancez/Qwen4-35B-A3B-Uncensored-IQ4XS-Q8-1M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
