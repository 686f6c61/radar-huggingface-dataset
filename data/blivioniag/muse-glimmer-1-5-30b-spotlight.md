# BlivionIaG/Muse-Glimmer-1.5-30B-Spotlight

## Resumen

Muse-Glimmer-1.5-30B-Spotlight es un sidecar head de poda de contexto publicado por el usuario BlivionIaG sobre el modelo base meta-models/Muse-Glimmer-1.5-30B. No es un modelo generativo completo, sino un componente auxiliar de 212,3 KiB (`spotlight_head.safetensors`) pensado para servirse con el runtime hix2 mediante el endpoint `POST /v1/spotlight`. Su funcion es mapear las puntuaciones de atencion de las 13 capas globales por 32 cabezas de consulta (416 cabezas en total) a probabilidades calibradas en el intervalo [0, 1] de relevancia de linea, sin gastar tokens de decodificacion.

El problema que resuelve es el desperdicio de contexto: en lugar de mantener toda la ventana activa, el head puntua las lineas relevantes y permite podar el resto. Segun la evaluacion del autor, aplicado sobre commits futuros de SWE, mejora Hit@1 de 0,4100 a 0,6200 y MRR@10 de 0,5447 a 0,7228, y reduce los tokens necesarios para alcanzar un 95 % de recall del 26,15 % al 40,97 %. Es relevante ahora porque permite reducir coste y latencia de inferencia con contexto largo en modelos de 30B sin reentrenar el modelo base.

El activo es ligero y se distribuye bajo licencia Apache-2.0. El repo tiene un tamano de 0,0 GB y, en el momento de la consulta, registra 0 descargas y 0 likes; la fecha de creacion y actualizacion es 2026-12-28.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecar head (MLP sobre puntuaciones de atencion); modelo base transformer con 13 capas globales y 32 cabezas de consulta |
| Parametros totales | No disponible para el sidecar (peso F32 de 212,3 KiB); 30B en el modelo base segun el nombre del repo |
| Parametros activos | No disponible |
| Longitud de contexto | No especificada para el sidecar; el modelo base soporta al menos 53.000 tokens segun la prueba NIAH |
| Tipos de cuantizacion | Sidecar en F32; el modelo base se ofrece en BF16, INT4 QAT (grupo 256) y GGUF |
| Idiomas soportados | No disponibles (el sidecar es agnostico al idioma; depende del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con `adapter_config.json` y `eval_report.json` en el bundle) |

Detalles adicionales del head: dimensiones `[13, 32]` (416 cabezas), MLP con `in=1664` y `hidden=32`, calibracion Platt por cabeza (`per_head_calibrated=true`), SHA-256 parcial `e03c9e8a151944f7...`.

## Arquitectura y entrenamiento

El componente es un MLP de tres capas sobre las puntuaciones de atencion agregadas de las 13 capas globales del modelo base: recibe un vector de 1664 entradas por cabeza, lo proyecta a una capa oculta de 32 unidades y produce una probabilidad de relevancia calibrada. El head no modifica los pesos del modelo base; se acopla en tiempo de servicio a traves de hix2 con `--spotlight-head` o por autodeteccion del archivo hermano `spotlight_head.safetensors` (referencia hix2#464). El autor indica `zero_rocm_maps=true`, es decir, sin mapas ROCm requeridos para su uso.

El entrenamiento se realizo sobre 166 ejemplos de commits de los repositorios hix2, hi2, opengfx1030_vllm-rdna y xgrammar-0.2.8, con una particion de calibracion Platt de 36 ejemplos. La evaluacion se hizo sobre 100 commits estrictamente futuros de esos mismos repositorios, sin solapamiento con train ni calibracion. No se indica numero de tokens de entrenamiento, regimen de RLHF/DPO ni datos de composicion del dataset; al tratarse de un head auxiliar de clasificacion de lineas, no aplica un entrenamiento generativo.

## Capacidades

- Puntuacion de relevancia de lineas de contexto con probabilidades calibradas en [0, 1] y error de calibracion bajo (ECE 0,0347).
- Seleccion de contexto para modelos de 30B servidos con hix2, con poda de hasta el 40,97 % de tokens manteniendo un 95 % de recall.
- Funcionamiento sin tokens de decodificacion: la puntuacion no consume presupuesto generativo.
- Deteccion automatica como sidecar (archivo hermano `spotlight_head.safetensors`) o carga explicita via `--spotlight-head`.
- Endpoint HTTP dedicado `POST /v1/spotlight` en hix2, con conformidad de wire verificada (`GET 204`, CORS en `OPTIONS`, peticiones `identity` de 1 y 32 queries, `zstd`, chat concurrente en estado PASS).
- Evaluacion NIAH multi-profundidad con 100 % de acierto en rank #1 a 4.096, 16.384 y 53.000 tokens.
- Compatible con las variantes BF16, INT4 QAT y GGUF del modelo base, aunque hix2 usa safetensors/INT4.

## Casos de uso

- Poda de contexto en agentes de codigo sobre repositorios grandes: el head puntua las lineas de commits y ficheros relevantes antes de construir el prompt, reduciendo la ventana activa un 40,97 % sin perder recall, lo que abarata la inferencia en modelos de 30B.
- Revision de pull requests con contexto largo: con NIAH al 100 % a 53.000 tokens, el modelo base puede localizar el hunk relevante en diffs extensos y el head descarta el resto, manteniendo la precision en la identificacion de lineas.
- Busqueda semantica sobre historial de commits: usar las probabilidades del head como senal de ranking (MRR@10 de 0,7228) en un indice de commits o issues para recuperar cambios similares a una consulta.
- Servicio de chat con ventana larga en produccion: desplegar el modelo base INT4 en hix2 con el sidecar evita degradar el contexto indiscriminadamente; la latencia mediana solo aumenta 21 ms (de 4985,5 a 5006,5 ms) mientras baja el coste por token.
- Preprocesado de logs o documentacion extensa: puntuar parrafos o lineas con el head y alimentar solo los segmentos con probabilidad alta al modelo base en tareas de resumen o extraccion.
- Evaluacion de calidad de contextos y calibracion: usar las probabilidades del head (ECE 0,0347) como metrica de confianza de recuperacion en pipelines RAG, en lugar de umbrales heuristicos de similitud.
- Integracion en pipelines CI/CD de revision automatizada: invocar `POST /v1/spotlight` con las puntuaciones de atencion de una ejecucion previa para decidir que fragmentos de codigo se incluyen en la siguiente llamada al modelo.

## Benchmarks y rendimiento

Evaluacion en 100 commits futuros reservados (SWE), comparativa entre modelo base sin head y con adaptador:

| Metrica | Base | Adaptador | Delta |
|---|---:|---:|---:|
| Hit@1 | 0,4100 | 0,6200 | +0,2100 |
| Hit@3 | 0,6200 | 0,8200 | +0,2000 |
| Hit@5 | 0,7100 | 0,8500 | +0,1400 |
| MRR@10 | 0,5447 | 0,7228 | +0,1780 |
| nDCG@10 | 0,4019 | 0,5935 | +0,1916 |
| Macro AUROC | 0,6312 | 0,7695 | +0,1383 |
| BCE | 0,9178 | 0,4447 | -0,4731 |
| ECE | 0,1903 | 0,0347 | -0,1556 |
| Tokens ahorrados @ 95 % recall | 26,15 % | 40,97 % | +14,82 pp |
| Latencia p50 (ms) | 4985,5 | 5006,5 | +21,0 |

Prueba NIAH multi-profundidad con el adaptador:

| Longitud de contexto | Needle rank #1 | Contraste needle/p95 | Margen de puntuacion | Throughput (tok/s) |
|---:|---:|---:|---:|---:|
| 4096 | 100,00 % | 3,18 | 0,6794 | 306,1 |
| 16384 | 100,00 % | 2,97 | 0,6632 | 292,8 |
| 53000 | 100,00 % | 3,32 | 0,6983 | 256,0 |

No se publican resultados en benchmarks genericos como MMLU, HumanEval o GSM8K porque el componente no es un modelo generativo; las cifras corresponden a tareas de recuperacion de lineas y de aguja en pajar.

## Requisitos de hardware

- VRAM del sidecar: despreciable; 212,3 KiB de pesos F32, que en memoria ocuparian menos de 1 MiB incluso con overhead.
- Requisitos efectivos marcados por el modelo base: un modelo de 30B en BF16 necesita aproximadamente 60 GB de VRAM; en INT4 QAT (grupo 256) ronda los 16-18 GB, y en GGUF depende del nivel de cuantizacion elegido.
- GPUs: el autor entreno y evaluo sobre INT4 con tensor-parallel 1 (TP=1), lo que sugiere que cabe en una GPU con al menos 16-24 GB, como A10G, L4, L40S, RTX 4090 o A6000; en BF16 se requeriran A100/H100 o un nodo con multiples GPUs.
- Consumer GPU: si, en las variantes INT4 o GGUF de menor precision sobre RTX 4090 (24 GB) o tarjetas equivalentes.
- Despliegue: hix2 es el runtime de referencia (`hix2 serve ... --spotlight-head ...`). El sidecar no se usa con vLLM, llama.cpp, Ollama ni TGI segun la documentacion disponible; hix2 consume safetensors/INT4, aunque el repo base tambien se publica en GGUF para otros runtimes.
- Latencia y throughput: latencia p50 de 5006,5 ms con el adaptador a 53.000 tokens de contexto; throughput de 306,1 tok/s a 4.096 tokens, 292,8 tok/s a 16.384 y 256,0 tok/s a 53.000. El coste anadido del head es de 21 ms de mediana.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la informacion proporcionada: el componente es un sidecar especifico de Muse-Glimmer-1.5-30B y no hay otros heads de poda de contexto de referencia en la misma categoria.

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Spotlight | Sidecar head | 212,3 KiB | dependiente del base | Hit@1 0,6200; MRR@10 0,7228; 40,97 % tokens ahorrados | Apache-2.0 |
| Muse-Glimmer-1.5-30B (base) | Modelo generativo | 30B | al menos 53.000 | Hit@1 0,4100 sin head | No disponible |
| Muse-Glimmer-1.5-30B-INT4 | Modelo generativo cuantizado | 30B | al menos 53.000 | entrenado y evaluado como referencia principal del head | No disponible |
| Muse-Glimmer-1.5-30B-GGUF | Modelo generativo GGUF | 30B | al menos 53.000 | misma arquitectura | No disponible |

Las alternativas de la misma categoria (otros sidecar heads de poda de contexto) quedan como no disponibles.

## Limitaciones y advertencias

- Se trata de un head auxiliar, no de un modelo autonomo: no genera texto ni responde peticiones sin el modelo base y el runtime hix2.
- Entrenado con solo 166 ejemplos de cuatro repositorios concretos y evaluado en 100 commits de esos mismos repositorios; la generalizacion a otros dominios o lenguajes de programacion no esta validada.
- La evaluacion de NIAH se limita a 53.000 tokens; no hay datos por encima de esa longitud ni con ventanas mucho mayores.
- No se han probado ni documentado comportamientos con modelos de contexto muy corto ni con contextos muy fragmentados.
- Al ser un clasificador de relevancia, puede descartar lineas utiles en dominios distintos al del entrenamiento; conviene monitorizar recall en produccion antes de fijar un umbral de poda agresivo.
- Requiere hix2 para su uso, lo que limita el despliegue a un unico runtime no estandar (etiquetas hix2); no hay integracion documentada con vLLM, TGI, llama.cpp ni Ollama.
- El repo esta vacio en cuanto a pesos del modelo base: el bundle publica solo el head, los metadatos y el informe de evaluacion; la autodeteccion depende de que `spotlight_head.safetensors` este junto al modelo servido.
- Aunque la licencia del head es Apache-2.0, los modelos base asociados tienen licencias no disponibles en la informacion proporcionada; revisarlas antes de uso comercial.
- Riesgo de alucinacion: no aplica directamente al head, pero si al modelo base que produce la respuesta; el head solo selecciona contexto.
- Sesgos: no hay analisis de sesgos publicado para este componente ni para el modelo base en la informacion disponible.

## Enlaces

- Repositorio del sidecar: https://huggingface.co/BlivionIaG/Muse-Glimmer-1.5-30B-Spotlight
- Modelo base BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante INT4 QAT: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Variante GGUF: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Runtime hix2 (referencia de integracion hix2#464): no disponible como URL directa en la informacion proporcionada
