# Amida-AI/Shikigami-594B-A17B-GGUF

## Resumen

Shikigami-594B-A17B-GGUF es una distribucion no oficial de pesos cuantizados en formato GGUF del modelo Inkling 2 Small de Thinking Machines, un transformer de tipo Mixture of Experts (MoE) con 594.000 millones de parametros totales y 17.000 millones activos por token. La ficha de Hugging Face reporta 58.734.705.856 parametros en el campo de parametros reales, lo que refleja el conteo de tensores del artefacto publicado y no el total del modelo base. El autor de la cuantizacion es Amida-AI, que aplica su esquema propietario "Trellis" de precision mixta (1, 1,5 y 2 bits) sobre los expertos del MoE.

El modelo resuelve el problema de desplegar un MoE de escala frontier en hardware de una sola maquina: las cuatro variantes publicadas ocupan entre 58 GB y 79 GB en disco, frente al peso en BF16 del modelo original, y conservan entre el 89,7% y el 94,1% de la calidad del modelo completo segun la propia evaluacion del autor. Dos de las variantes incorporan un adaptador nativo `inkling2_loop` que recircula las 12 capas centrales en dos pasadas, elevando el computo efectivo de 48 a 60 capas sin anadir parametros.

Es relevante ahora porque demuestra que un MoE de 594B puede ejecutarse a 36-60 tok/s en un nodo de 128 GB de memoria unificada (NVIDIA GB10) o en tres GPU Intel Arc Pro B70, y porque incluye soporte de vision mediante proyector multimodal, decodificacion especulativa con drafter dedicado y un ecosistema de forks de llama.cpp mantenidos por el propio autor. La licencia es Apache-2.0, aunque el uso queda sujeto a la Acceptable Use Policy de Thinking Machines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), 48 capas base; variantes Looped recirculan las 12 capas centrales (2 pasadas, 60 visitas efectivas) |
| Parametros totales | 594B (modelo base); 58.734.705.856 en safetensors del artefacto publicado |
| Parametros activos | 17B por token |
| Longitud de contexto | no disponible (el drafter se publica con ventana de 32k, `v32k`) |
| Tipos de cuantizacion | Trellis mixta 1 / 1,5 / 2 bits en los expertos MoE, sin descartar expertos; cuatro variantes: TQ1T (58,01 GB), TQ1T-Looped (58,13 GB), TQ2T (79,03 GB), TQ2T-Looped (79,15 GB) |
| Idiomas soportados | no disponible en la informacion proporcionada; los benchmarks cubren ingles y japones |
| Licencia | Apache-2.0 (derivado no oficial), sujeta a la Acceptable Use Policy de Thinking Machines |
| Formato de pesos | GGUF (multi-shard, 8-11 shards por variante), mas `mmproj-BF16.gguf` para vision y drafters DSpark en GGUF |
| Modelo base | thinkingmachines/Inkling-2-Small |
| Libreria | trellis |
| Tamano del repositorio | 447,2 GB |
| Descargas | 24.198 |

## Arquitectura y entrenamiento

Inkling 2 Small es un transformer MoE con 48 capas y 594B parametros totales, de los que 17B se activan por token mediante enrutamiento disperso. La cuantizacion de Amida-AI no modifica la topologia: mantiene todos los expertos y aplica precision mixta Trellis (1, 1,5 y 2 bits) segun la sensibilidad de cada tensor, con un perfil de expertos (`expert-profile.bin`) que Strata usa para cache dinamico en GPUs de 48 GB. Las variantes Looped integran un adaptador BF16 nativo de 108,9 MiB (`inkling2_loop`) que ejecuta dos pasadas sobre las capas [24, 36), de modo que el modelo recorre 60 capas efectivas con el mismo numero de parametros; los shards intermedios son binariamente identicos a la version no looped.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, fases de RLHF o DPO) en la informacion proporcionada. La innovacion tecnica del artefacto es doble: por un lado, la cuantizacion mixta que preserva todos los expertos frente a enfoques de poda; por otro, la decodificacion especulativa DSpark con un drafter de 1,24 GB y 60 visitas, que alcanza tasas de aceptacion del 59,4% al 93,2% y multiplica el throughput hasta 105,9 tok/s en codigo. Los motores incorporan ademas Prompt Lookup sin VRAM adicional, activo incluso sin drafter.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo no-thinking (`reasoning_effort=none` en las evaluaciones publicadas).
- Codigo: la variante TQ1T con DSpark alcanza 86,7-105,9 tok/s en tareas de programacion, el mejor resultado de la tabla de velocidad.
- Matematicas: incluida como dominio en la evaluacion KL held-out (Math = 0,0338 en TQ2T-Looped).
- Function calling / tool calling: dominio evaluado explicitamente (Function Calling = 0,0737 en TQ2T-Looped).
- Vision: soportada mediante `mmproj-BF16.gguf` (655 MB), proyector de imagen comun a todas las variantes.
- Multilingue: evaluado en ingles y japones (KQA 600 incluye `en_sa`, `ja_mc` y `ja_sa`); el resto de idiomas no esta documentado.
- Decodificacion especulativa: drafters DSpark dedicados por variante (con y sin loop), mas Prompt Lookup integrado en los motores.
- Ejecucion en hardware heterogeneo: CUDA, NVIDIA GB10 (memoria unificada de 128 GB) e Intel Arc via SYCL/XMX.

## Casos de uso

- Asistente de codigo en estacion de trabajo unica: la variante TQ1T (58 GB) con DSpark alcanza 86,7-105,9 tok/s en generacion de codigo sobre tres Intel Arc Pro B70, suficiente para autocompletado interactivo y refactorizacion en un solo nodo sin cluster.
- Atencion al cliente multilingue ingles-japones: el modelo mantiene 72,0-73,5% en seleccion multiple japonesa y 73,0-75,5% en respuesta corta inglesa en KQA 600, adecuado para triaje y respuestas de dominio acotado en esos dos idiomas.
- Procesamiento de documentos con imagenes: el proyector `mmproj-BF16.gguf` permite extraer texto y estructura de capturas, formularios y diagramas en pipelines de digitalizacion por lotes.
- Agentes con tool calling: el dominio Function Calling obtiene KL de 0,0737 frente a BF16 en TQ2T-Looped, lo que respalda integrar el modelo como planificador en flujos multi-paso con llamadas a APIs externas.
- Inferencia en GB10 de 128 GB: TQ1T corre a 23,0-23,9 tok/s sin drafter y hasta 37,8 tok/s con DSpark, viable para prototipado y demos en una maquina de sobremesa con memoria unificada.
- Servicio de razonamiento matemático y analisis cuantitativo: el dominio Math conserva KL de 0,0338 en TQ2T-Looped, lo que permite usarlo en verificacion de calculos y generacion de explicaciones paso a paso.
- Despliegue con cache dinamico en GPU de 48 GB: el fork Strata con `expert-profile.bin` permite ejecutar el modelo manteniendo solo los expertos calientes en VRAM y sirviendo el resto desde host, util para servir varias peticiones concurrentes en una sola A6000 o L40S.

## Benchmarks y rendimiento

KQA 600 (NVIDIA GB10 / TensorFold, `temperature=0`, `reasoning_effort=none`):

| Modelo | Total (600) | Ingles corto `en_sa` | Japones multiple `ja_mc` | Japones corto `ja_sa` |
|---|---:|---:|---:|---:|
| TQ2T | 59,7% (358) | 75,5% (151/200) | 72,0% (144/200) | 31,5% (63/200) |
| TQ2T-Looped | 59,0% (354) | 73,0% (146/200) | 73,5% (147/200) | 30,5% (61/200) |
| TQ1T-Looped | 55,5% (333) | 72,5% (145/200) | 67,5% (135/200) | 26,5% (53/200) |
| TQ1T | 54,0% (324) | 72,0% (144/200) | 64,5% (129/200) | 25,5% (51/200) |

KL held-out frente a BF16 (14 suites, 105.398 tokens; menor es mejor):

| Modelo | Media 14 | Media core 5 | Code | Math | Function Calling | English | Japones |
|---|---:|---:|---:|---:|---:|---:|---:|
| TQ2T-Looped | 0,1163 | 0,0609 | 0,0336 | 0,0338 | 0,0737 | 0,0785 | 0,0885 |
| TQ2T | 0,1252 | 0,0674 | 0,0372 | 0,0355 | 0,0862 | 0,0900 | 0,0905 |
| TQ1T-Looped | 0,1718 | 0,0887 | 0,0497 | 0,0522 | 0,0875 | 0,1460 | 0,1219 |
| TQ1T | 0,2004 | 0,1087 | 0,0556 | 0,0596 | 0,1149 | 0,1954 | 0,1330 |

En la evaluacion sin truncar (116.978 tokens, incluye `showH` de contexto largo a 16k), TQ2T-Looped obtiene 0,1053 (`showH` = 0,0147) y TQ2T 0,1135 (`showH` = 0,0152).

Velocidad en tres Intel Arc Pro B70 (SYCL/XMX, motor Yasakani):

| Configuracion | Sin drafter | Con DSpark (media 4 dominios) | Con DSpark (max. codigo) | Aceptacion |
|---|---:|---:|---:|---:|
| TQ1T (58 GB) | 48,8 tok/s | 60,3 tok/s | 86,7-105,9 tok/s | 77,4-93,2% |
| TQ2T (79 GB) | 46,3 tok/s | 50,5 tok/s | 62,2 tok/s | 79,3% |
| TQ1T-Looped (58 GB) | 36,2 tok/s | 41,0 tok/s | 54,9 tok/s | 59,4-84,9% |
| TQ2T-Looped (79 GB) | 35,5 tok/s | 38,3 tok/s | 55,0 tok/s | 69,9-83,5% |

Velocidad en NVIDIA GB10 (128 GB de memoria unificada):

| Configuracion | Sin drafter | Con DSpark (TensorFold) | Con DSpark (Yasakani, KV 4-bit) | Aceptacion |
|---|---:|---:|---:|---:|
| TQ1T (58 GB) | 23,0 / 23,9 tok/s | 21,3-37,8 tok/s | 31,0 tok/s (codigo) | 77,4-84,3% |
| TQ2T (79 GB) | 22,9 / 21,2 tok/s | no disponible | 23,4-27,0 tok/s | 79,3% |
| TQ1T-Looped (58 GB) | 18,5 / 19,2 tok/s | 20,3-38,3 tok/s | 20,2-24,7 tok/s | 59,4-89,0% |
| TQ2T-Looped (79 GB) | 18,5 / 17,1 tok/s | 19,2 tok/s (media) | 19,0-23,0 tok/s | 69,9% |

## Requisitos de hardware

- VRAM / memoria necesaria: 58,01-58,13 GB para las variantes TQ1T y TQ1T-Looped; 79,03-79,15 GB para TQ2T y TQ2T-Looped, mas overhead de contexto KV y el proyector de vision de 655 MB si se usa.
- GPU recomendadas: NVIDIA GB10 con 128 GB de memoria unificada (un solo nodo), tres Intel Arc Pro B70 (48 GB cada una) en configuracion SYCL/XMX, y GPUs CUDA de 48 GB con el fork Strata y cache dinamico de expertos.
- GPU de consumo: no cabe en ninguna GPU consumer individual (RTX 4090 tiene 24 GB); requiere agregacion de memoria o cache de expertos en host.
- Motores de despliegue: los forks oficiales de llama.cpp / Ollama / LM Studio no funcionan. Hay que usar Amida-AI/TensorFold (rama `inkling2-tq-small`), Amida-AI/yasakani (rama `shikigami-tq`), Amida-AI/llama.cpp (rama `ink2v`), Amida-AI/Strata (rama `inkling2-tq-cuda`) o Amida-AI/XeStrata (rama `b70-local`).
- Throughput: 48,8 tok/s (TQ1T sin drafter, 3x Arc B70) hasta 105,9 tok/s con DSpark en codigo; en GB10, 23,0-23,9 tok/s sin drafter y hasta 38,3 tok/s con DSpark. Las variantes Looped son entre un 20% y un 25% mas lentas por el computo adicional de las 12 capas recirculadas.
- Latencia: no se publican cifras de time-to-first-token en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Shikigami-594B-A17B-GGUF (TQ2T-Looped) | 594B | 17B | no disponible | Apache-2.0 + AUP | GGUF 79,15 GB | 94,1% de calidad BF16, 35,5-38,3 tok/s en 3x Arc B70 |
| Inkling 2 Small (BF16, base) | 594B | 17B | no disponible | Apache-2.0 + AUP | safetensors | Referencia de calidad (100%); requiere ~1,2 TB en BF16 |
| Shikigami TQ1T | 594B | 17B | no disponible | Apache-2.0 + AUP | GGUF 58,01 GB | 89,7% de calidad BF16, el mas rapido (48,8 tok/s sin drafter) |
| Shikigami TQ2T | 594B | 17B | no disponible | Apache-2.0 + AUP | GGUF 79,03 GB | 93,5% de calidad BF16, sin loop |

No se dispone de datos de benchmarks de modelos de terceros comparables en la informacion proporcionada; la comparativa se limita a las variantes del propio repositorio y al modelo base.

## Limitaciones y advertencias

- Distribucion no oficial: no esta publicada por Thinking Machines y el autor la etiqueta explicitamente como derivado no oficial; el uso queda sujeto a la Acceptable Use Policy del modelo base ademas de la licencia Apache-2.0.
- Incompatibilidad con tooling estandar: no funciona en llama.cpp, Ollama ni LM Studio oficiales; requiere forks mantenidos por Amida-AI, lo que implica menor soporte comunitario y riesgo de divergencia.
- Perdida de calidad medible: incluso la mejor variante (TQ2T-Looped) se queda en 94,1% de la calidad BF16 en los cinco dominios core y 89,0% en los catorce; TQ1T baja a 89,7% y 81,8%. El japones de respuesta corta es el dominio mas degradado (25,5-31,5% de acierto en KQA 600).
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni de calibracion; la cuantizacion agresiva a 1-2 bits puede amplificar derivas en generacion larga.
- Cobertura idiomatica limitada en la documentacion: solo se evaluan ingles y japones; el rendimiento en castellano no esta medido.
- Contexto no especificado: la model card no declara la ventana de contexto nativa; el drafter se limita a 32k (`v32k`), lo que sugiere un techo practico en ese rango para decodificacion especulativa.
- Requisitos de memoria elevados: minimo 58 GB, lo que excluye GPUs consumer y obliga a memoria unificada, multi-GPU o cache de expertos en host con penalizacion de latencia.
- Las variantes Looped son mas lentas (hasta un 25% menos de throughput) y su ventaja de calidad solo se manifiesta en algunas metricas (mejor `ja_mc` y KL global, peor `en_sa`).
- Fecha de publicacion futura en los metadatos (diciembre de 2026) y solo 1 like, lo que indica un ecosistema aun muy joven y poca validacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Amida-AI/Shikigami-594B-A17B-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Acceptable Use Policy de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Fork TensorFold (rama `inkling2-tq-small`): https://github.com/Amida-AI/TensorFold/tree/inkling2-tq-small
- Fork Yasakani (rama `shikigami-tq`): https://github.com/Amida-AI/yasakani/tree/shikigami-tq
- Fork llama.cpp (rama `ink2v`): https://github.com/Amida-AI/llama.cpp/tree/ink2v
- Fork Strata (rama `inkling2-tq-cuda`): https://github.com/Amida-AI/Strata/tree/inkling2-tq-cuda
- Fork XeStrata (rama `b70-local`): https://github.com/Amida-AI/XeStrata/tree/b70-local
