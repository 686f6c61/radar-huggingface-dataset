# murphy01242/Qwen4-35B-A3B-Heretic-EXL3-4.5bpw-YAQA-ng6

## Resumen

Qwen4-35B-A3B-Heretic-EXL3-4.5bpw-YAQA-ng6 es una cuantizacion en formato ExLlamaV3 (EXL3) del modelo comunitario yanauto/Qwen4-35B-A3B-Heretic, que a su vez es un derivado "abliterated" (con los comportamientos de rechazo reducidos) del Qwen4-35B-A3B del equipo Qwen de Alibaba Cloud. La publica el usuario murphy01242 y esta pensada para inferencia local de alta precision con ExLlamaV3, sin necesidad de parches sobre la libreria upstream.

El modelo conserva la arquitectura MoE del original (35B parametros totales, aproximadamente 3B activos por token) y anade una torre de vision nativa, por lo que su pipeline es image-text-to-text. La cuantizacion se realizo directamente desde tensores BF16 nativos con Hessianos reales, evitando la doble cuantizacion, y se distribuye en shards safetensors estandar listos para cargar.

Es relevante para quienes quieren ejecutar un MoE multimodal bilingue (ingles y chino) en hardware de gama alta con un equilibrio entre calidad y velocidad, y para investigacion sobre modelos sin filtros de rechazo. El repositorio incluye ademas un componente PLE de 20.5B para embeddings n-gram, lo que explica que el tamano del repo (38.6 GB) supere el de los pesos puros del transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision nativa |
| Parametros totales | 35B (nominal, segun nombre del modelo); 11.446.263.424 en safetensors del repo |
| Parametros activos | Aproximadamente 3B (A3B) |
| Longitud de contexto | no disponible (la model card menciona pruebas a 4K y 12K, sin declarar el maximo) |
| Tipos de cuantizacion | EXL3 4.54 bpw promedio; LM head a 8bpw; vision tower a 8bpw; atencion 6bpw; expertos 4-5bpw |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo Qwen4 con aproximadamente 35B parametros totales y unos 3B activos por token, lo que permite throughput alto con un coste computacional por token relativamente bajo. Incorpora una torre de vision nativa (pipeline image-text-to-text) y un componente PLE (ngram_embedding) de 20.5B parametros incluido en el repo. El derivado Heretic aplica una abliteracion "Rank-3 norm-preserving" sobre las proyecciones de atencion (out_proj/o_proj) de las capas L8 a L33, reduciendo los comportamientos de rechazo del modelo original.

La cuantizacion de este repositorio se hizo directamente desde los tensores BF16 nativos del modelo Heretic usando Hessianos reales (Real-Hessian YAQA), sin doble cuantizacion. Se cuantizaron 52 tensores modificados: 26 proyecciones de atencion a 6bpw (error medio 0.000172) y 6.656 proyecciones down_proj de expertos enrutados a 4-5bpw (error medio 0.00220). Los tensores resultantes se fusionaron en tres shards safetensors estandar con indice actualizado, de modo que cargan sin parches sobre turboderp/exllamav3. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO).

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y matematicas, con un modo de esfuerzo configurable (la model card menciona `effort=low` en las pruebas de MathLo).
- Generacion de codigo, con buen rendimiento medido en tareas de Python.
- Salida estructurada en JSON, con las tasas de decodificacion mas altas del conjunto de pruebas.
- Procesamiento de imagen y texto (image-text-to-text) gracias a la torre de vision nativa.
- Escritura creativa y prosa larga, especialmente en chino.
- Contexto largo (probado a 4K y 12K tokens).
- Soporte de decodificacion especulativa mediante un drafter MTP companero (MTP-1208-v4) para acelerar la inferencia.
- Comportamiento sin filtros de rechazo (abliterated), orientado a investigacion y red-teaming.

## Casos de uso

- Escritura creativa y narrativa en chino e ingles: el modelo rinde a 62-65 tok/s en prosa y chat en chino, lo que lo hace adecuado para generacion de ficcion interactiva de forma local.
- Generacion de codigo en local: con 99-101 tok/s en Python, sirve para asistentes de programacion autoalojados en un equipo con GPU de gama alta.
- Razonamiento matematico por lotes: el modo de esfuerzo bajo alcanza 140 tok/s, util para pipelines de resolucion de problemas a gran escala.
- Extraccion de datos estructurados: sus 174-187 tok/s en JSON lo hacen idoneo para convertir texto libre en registros estructurados en procesos ETL.
- Analisis de documentos con imagenes: al ser multimodal, puede procesar capturas, formularios o diagramas junto con texto.
- Investigacion sobre alineacion y seguridad: el caracter abliterated permite estudiar comportamientos sin rechazo en entornos controlados de red-teaming.
- Despliegue conversacional de contexto largo: las pruebas a 4K y 12K tokens con velocidades estables (75 tok/s) lo habilitan para asistentes con memoria extendida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente aporta mediciones de velocidad de decodificacion en una NVIDIA DGX Spark GB10 (273 GB/s de memoria unificada, KV en FP16) con el drafter MTP-1208-v4 a 4bpw:

| Carga de trabajo | Velocidad de decodificacion (tok/s) |
|---|---:|
| Ficcion en chino (NoirCN) | 62,5 |
| Chat en chino (ChatCN) | 65,5 |
| Chat en ingles (ChatEN) | 76,3 |
| Codigo Python (CodePy) | 99,1 - 101,2 |
| Razonamiento matematico (MathLo, effort=low) | 140,4 |
| JSON estructurado (JSON6) | 174,8 - 187,7 |
| Contexto largo (4K / 12K) | 75,5 / 75,6 |
| Media de 8 tareas | 96,2 - 96,7 |

## Requisitos de hardware

- El repo ocupa 38,6 GB, incluyendo pesos EXL3 y el PLE de 20.5B; se necesita VRAM o memoria unificada suficiente para cargar los shards completos.
- Las mediciones se realizaron en una NVIDIA DGX Spark GB10 con 273 GB/s de memoria unificada; este es el unico hardware de referencia documentado.
- No cabe en GPUs de consumo con menos de 24 GB de VRAM de forma holgada; se requiere al menos una GPU de 48 GB o un sistema con memoria unificada amplia (como el GB10).
- Despliegue mediante ExLlamaV3 (exllamav3), cargando el drafter MTP opcional como `draft_model` con `component="mtp"`, `num_draft_tokens=8`, `draft_confidence=0.45` y `sparse_draft_head=4096`.
- El drafter companero aporta hasta un +26% de aceleracion sin perdida de calidad (verificacion exacta).
- No se documentan opciones para vLLM, llama.cpp, Ollama o TGI; el formato EXL3 es especifico de ExLlamaV3.
- Latencia y throughput estimados: los indicados en la tabla de benchmarks (62-187 tok/s segun tarea).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (EXL3 4.5bpw) | 35B (3B activos) | no disponible | Apache 2.0 | safetensors EXL3 | Cuantizacion abliterated multimodal |
| yanauto/Qwen4-35B-A3B-Heretic | 35B (3B activos) | no disponible | Apache 2.0 | BF16 | Modelo base sin cuantizar, mismo comportamiento abliterated |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | Apache 2.0 | safetensors | Modelo fundacional original con filtros de rechazo |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo abliterated, puede generar respuestas sin filtro ante determinados prompts; el autor lo restringe a investigacion licita, escritura creativa, red-teaming y autoalojamiento local.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Soporte limitado a ingles y chino; no se declaran otros idiomas.
- La longitud maxima de contexto no esta especificada; solo se documentan pruebas hasta 12K tokens.
- El formato EXL3 solo es compatible con ExLlamaV3, lo que limita la portabilidad a otros motores de inferencia.
- Requiere hardware con memoria abundante (38,6 GB de repo); no es apto para GPUs de consumo de gama media.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el caracter abliterated puede implicar riesgos legales o de reputacion en despliegues publicos.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion comunitaria documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/murphy01242/Qwen4-35B-A3B-Heretic-EXL3-4.5bpw-YAQA-ng6
- Modelo base (Heretic): https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Modelo fundacional original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter especulativo companero: https://huggingface.co/murphy01242/Qwen4-35B-A3B-Heretic-MTP-1208-v4-EXL3
- Libreria ExLlamaV3: https://github.com/turboderp/exllamav3
