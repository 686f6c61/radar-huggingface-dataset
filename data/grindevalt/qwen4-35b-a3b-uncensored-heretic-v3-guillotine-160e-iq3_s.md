# GrinDeValt/Qwen4-35B-A3B-Uncensored-Heretic-v3-Guillotine-160E-IQ3_S

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v3-Guillotine-IQ3_S es una cuantizacion GGUF de 3 bits (formato IQ3_S) del modelo MoE Qwen4-35B-A3B, publicada por el usuario GrinDeValt y derivada del paquete OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF. Se trata de un modelo de generacion de texto con arquitectura Mixture of Experts de 35B parametros totales y aproximadamente 3B activos por token, al que se le han aplicado procesos de abliteration y decensoring ("Heretic") y una poda selectiva de expertos con la herramienta gguf-guillotine.

La relevancia de esta variante radica en su huella de memoria: la poda deja 160 de los 256 expertos por capa (un -37,5%), reduciendo el core del modelo a 11,49 GB y el total con los dos shards a 23,01 GB. El repositorio ofrece tambien una variante de 192 expertos (24,72 GB). Gracias a ello el modelo puede ejecutarse en equipos de 16 GB de RAM con Apple Silicon o en GPU de 12 GB de VRAM combinada con RAM del sistema, lo que situa un MoE de 35B al alcance de hardware de consumo.

El modelo base completo tiene 43.987.044.224 parametros segun los metadatos del Hub, el repo ocupa 47,7 GB con todas las variantes y la licencia declarada es Apache 2.0. El autor reporta 43/50 en una suite propia de 50 tareas en modo think=off, identico al modelo upstream sin podar, aunque con ejecuciones unicas (n=1) sin intervalos de confianza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), etiquetado como qwen4exp |
| Parametros totales | 43.987.044.224 (modelo base completo); variante 160E con 160 de 256 expertos por capa |
| Parametros activos | No disponible de forma explicita; el nombre A3B indica aproximadamente 3B activos |
| Longitud de contexto | 32.768 tokens (valor usado en los comandos de ejemplo del autor) |
| Tipos de cuantizacion | IQ3_S (3 bits) con imatrix (GSQ-RCO-IQ3_S) |
| Idiomas soportados | en y ru (mejor en ingles; ruso degradado por la cuantizacion y la poda); otros idiomas no objetivo degradados |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en dos shards (00001-of-00002 y 00002-of-00002) |

Datos adicionales de las variantes publicadas (GB decimales): 160E ocupa 11,49 GB de core y 23,01 GB en total (-30,8% de core); 192E ocupa 13,20 GB de core y 24,72 GB en total (-20,6%); la version sin podar 256E ocupa 16,61 GB de core y 28,13 GB en total. El Shard 2 compartido mide 11,52 GB (10,73 GiB) y se mantiene en RAM o mmap en lugar de memoria de GPU o Metal.

## Arquitectura y entrenamiento

El modelo es un transformer Mixture of Experts de la familia Qwen4, identificado en los tags como qwen4exp, con 256 expertos por capa en la version upstream y aproximadamente 35B parametros totales y 3B activos. Sobre el modelo base se han aplicado dos transformaciones encadenadas: primero un proceso de abliteration y decensoring ("Heretic") que elimina las direcciones de rechazo del modelo, y despues una poda de expertos guiada por rutado mediante gguf-guillotine. La poda elimina bloques de expertos completos sin re-cuantizar los bloques supervivientes, que se copian byte a byte; el autor advierte que la eliminacion de expertos altera el modelo y puede cambiar las salidas.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens, la composicion del corpus ni si hubo fases de RLHF o DPO: la model card no los documenta. Como innovaciones destacables en el despliegue, la model card menciona el uso de decodificacion especulativa con MTP y draft de 2 tokens en bmoe-server, atencion flash y cache KV cuantizada a q8_0 en llama-server, y estrategias de offload especificas para MoE (--n-cpu-moe N, -ot per_layer_token_embd=CPU) que permiten repartir expertos entre VRAM y RAM.

## Capacidades

- Generacion de texto conversacional en ingles y ruso, con calidad superior en ingles.
- Razonamiento con modo de pensamiento activable (think=on / think=off via enable_thinking en la plantilla de chat).
- Generacion de codigo en Python y en lenguajes como Go, Java, C#, Swift y Kotlin, que la model card senala como dominios bien conservados tras la poda.
- Tool calling y function calling, evaluado con BFCL v4 (14/15 en la variante 160E en modo think=off).
- Soporte de agentes locales con razonamiento multi-paso, evaluado en tareas locales con salida JSON y carga en ruso.
- Generacion de interfaces frontend (frontend_ui) entre los dominios preservados.
- Razonamiento matematico dentro de la suite de evaluacion del autor.
- Capacidades multilingues limitadas: en y ru; los idiomas CJK, arabe, tailandes y otros scripts no objetivo se degradan por el router tras la poda (160E elimina el 66,33% de la masa de rutado hacia foreign_cjk).

## Casos de uso

- Asistente de codigo local en portatiles Apple Silicon de 16 GB: con la variante 160E y bmoe-server el modelo alcanza entre 26,4 tok/s en decodificacion corta y 30,8-34,9 tok/s en decodificacion larga sobre un M1 Pro, lo que permite autocompletado y generacion de funciones Python en local sin API externa.
- Agente con tool calling en entornos con GPU de 24 GB: los 14/15 en BFCL v4 Tool del modelo 160E lo hacen adecuado para pipelines de function calling con esquemas JSON, invocacion de APIs y ejecucion de acciones encadenadas.
- Chat conversacional sin filtros de contenido para investigacion de alineacion: el proceso Heretic elimina las direcciones de rechazo, y la variante IQ3_S permite ejecutar el modelo en un equipo de consumo para estudiar comportamiento post-abliteration.
- Generacion de interfaz frontend en prototipado rapido: el dominio frontend_ui se mantiene tras la poda, de modo que puede generar plantillas de componentes y maquetacion en HTML/CSS en entornos de desarrollo offline.
- Extension para IDE en entornos aislados: el modelo no requiere conexion a red, admite contexto de 32.768 tokens y la plantilla de chat Jinja compatible con llama-server simplifica su integracion mediante la API OpenAI-compatible.
- Desarrollo en Go, Java, C# o Swift en estaciones con 12 GB de VRAM y 32 GB de RAM: usando --n-cpu-moe N conjunto con -ot per_layer_token_embd=CPU los expertos residen en RAM y el modelo se mantiene operativo para refactorizaciones y revisiones de codigo.
- Evaluacion de tecnicas de poda de MoE en investigacion: la publicacion de tres variantes (160E, 192E y 256E) con una suite de 50 tareas permite comparar el impacto de la poda de expertos por dominio y modo de pensamiento.

## Benchmarks y rendimiento

Suite propia del autor de 50 tareas (15 BFCL tool + 5 BFCL no-tool + 15 HumanEval + 15 local-agent/RU/JSON), ejecutada en un MacBook Pro 14 con M1 Pro de 16 GB de memoria unificada, bmoe-server -c 32768. Todos los valores son ejecuciones unicas (n=1) sin intervalos de confianza.

Calidad con think=off:

| Metrica | Stock 256E | 160E | 192E |
|---|---|---|---|
| Total 50 tareas | 43/50 (86,0%) | 43/50 (86,0%) | 43/50 (86,0%) |
| BFCL v4 Tool (15) | 13/15 | 14/15 | 14/15 |
| BFCL v4 No-Tool (5) | 4/5 | 3/5 | 4/5 |
| HumanEval Python (15) | 11/15 | 12/15 | 12/15 |
| Local Agent / RU / JSON (15) | 15/15 | 14/15 | 13/15 |

Calidad con think=on:

| Metrica | Stock 256E | 160E | 192E |
|---|---|---|---|
| Total 50 tareas | 42/50 (84,0%) | 40/50 (80,0%) | 39/50 (78,0%) |
| BFCL v4 Tool (15) | 13/15 | 12/15 | 13/15 |
| BFCL v4 No-Tool (5) | 4/5 | 3/5 | 4/5 |
| HumanEval Python (15) | 13/15 | 12/15 | 13/15 |
| Local Agent / RU / JSON (15) | 12/15 | 13/15 | 9/15 |

Rendimiento en M1 Pro de 16 GB: 160E alcanza 26,4 tok/s en decodificacion corta y 30,8-34,9 tok/s en decodificacion larga; 192E alcanza 25,2 tok/s en decodificacion corta. En la ejecucion 160E con think=on la model card reporta avg_tps=22,4 tok/s. No se han publicado resultados de MMLU, GSM8K u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Huella de memoria: 160E ocupa 11,49 GB de core mas un Shard 2 compartido de 11,52 GB; en total 23,01 GB. El autor indica que el Shard 2 permanece en RAM o mmap, no en GPU o Metal.
- 192E ocupa 13,20 GB de core y 24,72 GB en total; la version sin podar (256E) llega a 16,61 GB de core y 28,13 GB en total.
- Apple Silicon: probado en MacBook Pro 14 M1 Pro con 16 GB de memoria unificada mediante bmoe-server (proyecto BigMoeOnEdge), con 32.768 tokens de contexto, MTP y draft de 2.
- GPU con VRAM de 24 GB o superior: llama-server o llama.cpp (PR #33626 o posterior) con -ngl 99, -fa on, cache KV q8_0 en K y V y contexto de 32.768 tokens.
- GPU de consumo (6-8 GB de VRAM + 16-32 GB de RAM): usar --n-cpu-moe N junto con -ot per_layer_token_embd=CPU para descargar expertos a la CPU; la model card etiqueta el modelo como apto para 12 GB de VRAM.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), bmoe-server para Apple Silicon; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Ajustes recomendados: presence_penalty=0.0 y repeat_penalty=1.0; para desactivar el modo de pensamiento, --chat-template-kwargs '{"enable_thinking": false}'.
- Los dos shards deben residir en la misma carpeta para que el segundo se cargue automaticamente; se puede enlazar por symlink o hardlink el Shard 2 compartido entre variantes para ahorrar 11,52 GB de descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Expertos/layer | Contexto | Suite 50 tareas (think=off) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4 Heretic 160E IQ3_S (este) | ~35B totales MoE | 160/256 | 32.768 | 43/50 | Apache 2.0 | GGUF en Hub |
| Qwen4 Heretic 192E IQ3_S | ~35B totales MoE | 192/256 | 32.768 | 43/50 | Apache 2.0 | GGUF en Hub |
| Qwen4 Heretic 256E IQ3_S (upstream) | ~35B totales MoE | 256/256 | 32.768 | 43/50 | Apache 2.0 | GGUF en Hub |
| Otros modelos de ~35B MoE | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Dentro de la propia familia, la diferencia esta en la huella de memoria y el impacto sobre el dominio local_agent en modo think=on: 160E obtiene 13/15 y 192E solo 9/15, un -1,71 GB frente al -3,57 GB de core del 160E. No se dispone de datos comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo decensored y abliterated: el proceso elimina mecanismos de rechazo, por lo que puede producir contenido que los modelos alineados bloquean; requiere politicas de moderacion propias en produccion.
- Poda de expertos: en 160E se elimina el 66,33% de la masa de rutado hacia los idiomas CJK y similares, y los modelos de scripts no objetivo (CJK, arabe, tailandes) se degradan notablemente.
- El ruso aguanta peor que el ingles e incluso el codigo: la model card advierte que la combinacion IQ3_S y poda de expertos penaliza la memoria factual en ruso y el chat informal.
- Los benchmarks del autor son ejecuciones unicas (n=1) sobre 50 tareas creadas por el propio autor; no son rankings estables y no hay intervalos de confianza.
- La cuantizacion de 3 bits (IQ3_S) introduce perdida adicional de calidad frente a pesos de mayor precision, especialmente en tareas de conocimiento factual.
- Impacto variable segun la tarea y el modo: en think=on, 192E cae a 9/15 en local_agent frente a 12/15 del upstream, y 160E baja del 86,0% al 80,0% global.
- Restricciones de licencia: se declara Apache 2.0 para esta cuantizacion, pero el modelo base es un derivado de Qwen4 con modificaciones de terceros (OS-Software) y ablacion propia; conviene verificar la licencia del upstream antes de un uso comercial.
- Latencia sensible al reparto VRAM/RAM: el uso de offload de expertos a CPU reduce el throughput; en M1 Pro el 160E con think=on reporta 22,4 tok/s frente a 26,4-34,9 tok/s en think=off.
- Riesgo de alucinacion y errores de formato JSON en tareas de agente con contexto largo; no hay datos publicados sobre comportamiento en contextos por encima de 32.768 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GrinDeValt/Qwen4-35B-A3B-Uncensored-Heretic-v3-Guillotine-160E-IQ3_S
- Modelo base (upstream): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Herramienta gguf-guillotine: https://github.com/disneyyensid6-cmyk/gguf-guillotine
- BigMoeOnEdge (bmoe-server): https://github.com/Helldez/BigMoeOnEdge
- llama.cpp PR #33626: https://github.com/ggml-org/llama.cpp/pull/33626
