# huggingfaceglass/chitose-Qwen4-35B-A3B-JA

## Resumen

`chitose-Qwen4-35B-A3B-JA` es un ajuste fino en japones del modelo MoE `Qwen/Qwen4-35B-A3B` de Alibaba, publicado por el usuario `huggingfaceglass` bajo licencia Apache 2.0. El objetivo declarado es producir un LLM en japones con registro natural, estabilidad alta y capacidad de razonamiento, corrigiendo los defectos tipicos de los derivados japoneses de modelos Qwen: mezcla de kanji fuera del conjunto JIS, vocabulario chino, inserciones de ingles y degradacion o respuestas vacias en modo thinking.

Se distribuye como un unico archivo GGUF cuantizado en Q4_K_M de aproximadamente 30,64 GiB (32.897.838.272 bytes), con 40 capas y sin proyector multimodal (`mmproj`), por lo que es un modelo exclusivamente de texto. Los metadatos del Hub declaran 55.518.065.792 parametros de peso completos, coherentes con un MoE de 35B activos y 3B activos por token. La ficha incluye evaluaciones ciegas propias sobre `ELYZA-tasks-100` y pruebas internas de contaminacion linguistica, conocimiento de Japon y generacion de codigo.

Su relevancia actual radica en que demuestra un pipeline de ajuste fino sobre un MoE grande en espacio BF16 (liberando tambien los routed experts), seguido de cuantizacion con imatrix orientada a japones, destilacion de salida en las ultimas 6 capas y una optimizacion quirurgica de la tabla de embeddings PLE que toca solo el 0,014 % de las filas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen4-35B-A3B; incluye Attention, DeltaNet y Shared Expert segun la model card) |
| Parametros totales | 55.518.065.792 (metadatos del Hub) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado); imatrix calibrado con 70 % japones y 30 % multilingue/codigo/herramientas; PLE en IQ4_NL |
| Idiomas soportados | ja, en, zh, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico `chitose-Qwen4-35B-A3B-JA-Q4_K_M.gguf`, 32.897.838.272 bytes) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B`, un MoE con 35B parametros totales y 3B activos por token que, segun la model card, combina capas de atencion clasica con DeltaNet y shared experts. El ajuste se realizo en cuatro etapas:

1. **SFT en BF16 sobre texto completo**: 5.188 ejemplos (5.159 validos) que integran datos de escritura en japones, conocimiento sobre Japon, respuestas neutrales y anclas de preservacion de capacidades (codigo, herramientas, multilingue). Se aplicaron LoRA con rango 16 a Attention, DeltaNet y Shared Expert, y rango 8 a los routed experts, que concentran la mayor parte de los 35B. Las etiquetas think se enmascararon en la funcion de perdida para entrenar solo el cuerpo de la respuesta.
2. **Cuantizacion con imatrix orientada a japones**: 140 fragmentos de calibracion (70 % japones, 30 % multilingue/codigo/herramientas), con coincidencia completa de tipos de tensor (43/43) en las 40 capas para producir un unico GGUF Q4_K_M.
3. **Destilacion de salida (exit distillation)**: ajuste de las ultimas 6 capas mas `lm_head` con destilacion KL sobre todo el vocabulario y supresion de bucles repetitivos. La model card reporta reducciones del 90 % en kanji fuera de JIS y vocabulario chino frente al modelo base.
4. **Optimizacion quirurgica de PLE n-gram**: con los 35B de pesos congelados al 100 %, se optimizaron y reescribieron 22.662 filas de 160.003.584 (0,014163 %) de `per_layer_token_embd.weight`, cubriendo etiquetas con y sin thinking. El autor declara cero efectos secundarios en 16 tareas de vocabulario cotidiano.

Para generar parte de los datos de entrenamiento (respuestas neutrales verificables, correcciones de conocimiento y reescrituras coherentes con el modo thinking) se uso un modelo interno denominado Nipponium.

## Capacidades

- Generacion de texto conversacional en japones con registro natural, orientado a uso diario, profesional y creativo.
- Razonamiento en modo thinking, con etiquetas think, mantenido estable segun las evaluaciones del autor (media de 3,86 sobre 5 en 50 preguntas de `ELYZA-tasks-100` con thinking).
- Generacion de codigo y soporte de llamadas a herramientas: la model card reporta 60/60 en un `CodeBench` interno de 60 preguntas (Python y tool calling), tanto con thinking como sin el.
- Capacidades multilingues en japones, ingles, chino y coreano, con preservacion explicita del chino en instrucciones (13 respuestas correctas frente a 8 en la etapa previa).
- Conocimiento sobre instituciones y practicas cotidianas de Japon (impuestos, sanidad, etiqueta social) y desambiguacion de falsos amigos chino-japoneses (por ejemplo 手紙, 汽車, 愛人, 娘/老婆).
- Modo conversacional con plantilla de chat compatible con endpoints (`endpoints_compatible` en los tags).
- Sin capacidades de vision ni audio: es un modelo de texto puro y no incluye `mmproj`.

## Casos de uso

- **Atencion al cliente en japones**: el modelo gestiona conversaciones multiturno con registro natural y evita la mezcla de kanji fuera de JIS y vocabulario chino, problemas frecuentes en derivados japoneses de modelos Qwen que obligan a postprocesado. Adecuado para soporte de nivel 1 y 2 en mercados japoneses.
- **Generacion de codigo en produccion**: con tool calling funcional y 60/60 en el `CodeBench` interno, puede integrarse en pipelines de CI/CD para generacion de tests, revision de cambios o ejecucion de herramientas dentro de un agente.
- **Redaccion y creacion de contenido**: la evaluacion ciega sobre `ELYZA-tasks-100` incluye tareas de escritura creativa y roleplay con puntuaciones de 5/5 en algunos casos; util para generacion de articulos, guiones y ficcion en japones.
- **Asistencia en tramites y conocimiento institucional**: el refuerzo quirurgico sobre `jafacts` (20/20 con thinking, 19/20 sin el) lo hace apto para responder preguntas sobre fiscalidad, sanidad y normas sociales japonesas, con la cautela de que no es una fuente legal autorizada.
- **Traduccion y localizacion ja-en-zh-ko**: el soporte de cuatro idiomas y la correccion de falsos amigos chino-japoneses permiten usarlo en flujos de traduccion asistida o localizacion de documentacion tecnica.
- **Agentes multi-paso**: el modo thinking y el soporte de tool calling permiten construir agentes que razonan antes de invocar funciones, utiles en automatizacion de tareas administrativas.
- **Despliegue en hardware de consumo**: al estar en un unico GGUF Q4_K_M de unos 30,6 GiB, es viable en equipos con 32-48 GB de VRAM o en configuraciones con offload a RAM, algo impracticable con el modelo base en BF16.

## Benchmarks y rendimiento

Evaluacion ciega sobre `ELYZA-tasks-100` con el mismo build de `llama.cpp` y los mismos parametros de muestreo (150 respuestas por modelo: 100 sin thinking y 50 con thinking; 600 respuestas en total, 0 errores de generacion). Puntuacion en escala de 5, con nombres de modelo ocultos y 7 evaluadores en paralelo:

| Posicion | Modelo | Media total (150) | Sin thinking (100) | Con thinking (50) | Kanji fuera de JIS | Vocabulario chino | Ingles mezclado | Bucles de respuesta | Respuestas vacias |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | `chitose v1` (este modelo) | 3,72 | 3,65 | 3,86 | 0 | 3 | 0 | 0 | 2 |
| 2 | `Enpitsu-JA` (UD-Q4_K_XL) | 3,50 | 3,60 | 3,30 | 5 | 15 | 0 | 0 | 1 |
| 3 | `Uncensored-ja-fixed` (MXFP4) | 3,23 | 3,38 | 2,94 | 3 | 1 | 2 | 1 | 15 |
| 4 | `Qwen4-35B Base` (Q4_K_M) | 3,13 | 3,27 | 2,86 | 54 | 22 | 2 | 0 | 0 |

Comparacion uno contra uno (perspectiva de `chitose v1`, 150 respuestas):

| Rival | Victorias | Empates | Derrotas | Tasa de victoria | Tasa de derrota |
|---|---:|---:|---:|---:|---:|
| vs `Qwen4-35B Base` | 72 | 58 | 20 | 48,0 % | 13,3 % |
| vs `Uncensored-ja-fixed` | 70 | 44 | 36 | 46,7 % | 24,0 % |
| vs `Enpitsu-JA` | 59 | 57 | 34 | 39,3 % | 22,7 % |

Evaluacion interna `bench40` (80 respuestas) y pruebas funcionales:

| Metrica | Base Q4_K_M (llama.cpp) | Step 6-A, antes de PLE (llama.cpp) | `chitose v1` (Strata-Red) |
|---|---:|---:|---:|
| Kanji fuera de JIS (/80) | 30 | 3 | 2 |
| Vocabulario chino (/80) | 20 | 2 | 2 |
| Ingles mezclado (/80) | 7 | 3 | 5 |
| Bucles de respuesta (/80) | 1 | 1 | 0 |
| Bucles de thinking (/80) | 0 | 0 | 0 |
| Respuestas vacias (/80) | 2 | 1 | 0 |
| `jafacts` sin thinking (/20) | no disponible | 16 | 19 |
| `jafacts` con thinking (/20) | no disponible | 17 | 20 |
| `CodeBench` sin / con thinking (cada uno /30) | 29 / 29 | 29 / 30 | 30 / 30 |
| Efectos secundarios en vocabulario cotidiano (/16) | no disponible | no disponible | 0 |

Nota del autor: la evaluacion de `ELYZA-tasks-100` es una valoracion ciega por LLM sujeta a la tendencia del evaluador y a las diferencias de cuantizacion entre modelos (Q4_K_M, UD-Q4_K_XL, MXFP4). Las pruebas internas `bench40`, `jafacts` y `CodeBench` son de tamano reducido, y `Base` y `Step 6-A` se midieron en `llama.cpp` mientras que `chitose v1` se midio en `Strata-Red`, por lo que incluyen diferencias de motor de inferencia.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el archivo Q4_K_M ocupa 32.897.838.272 bytes (unos 30,64 GiB), por lo que se necesita al menos ese espacio mas la cache KV y el overhead del runtime; en la practica, entre 34 y 40 GB de VRAM para carga completa.
- **GPU recomendadas**: A100 80 GB, H100 80 GB o H200 para carga completa y mayor throughput; en GPUs de 40-48 GB (A6000 Ada, L40S, RTX 6000 Ada) cabe con margen reducido.
- **GPU de consumo**: no cabe completo en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) en Q4_K_M; es necesario offload parcial de capas a RAM del sistema o usar cuantizaciones mas agresivas no publicadas en este repositorio.
- **Opciones de despliegue**: llama.cpp y sus derivados (Ollama, LM Studio, llama-cpp-python) son el camino natural al ser un GGUF unico; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo servidor. vLLM y TGI no estan documentados para este repositorio, aunque el modelo base si puede servirse con ellos si se dispone de pesos no cuantizados.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en `ELYZA-tasks-100` (media, 150 respuestas) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `chitose-Qwen4-35B-A3B-JA` | 55,5B totales / 3B activos | no disponible | 3,72 | Apache 2.0 | GGUF Q4_K_M en Hugging Face |
| `Qwen4-35B-A3B-Enpitsu-JA-GGUF` | 55,5B totales / 3B activos (mismo base) | no disponible | 3,50 | no disponible | GGUF UD-Q4_K_XL |
| `Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-GGUF` | 55,5B totales / 3B activos (mismo base) | no disponible | 3,23 | no disponible | GGUF MXFP4 |
| `Qwen4-35B-A3B` (base, ggml-org GGUF) | 55,5B totales / 3B activos | no disponible | 3,13 | Apache 2.0 | GGUF Q4_K_M |

Los tres modelos comparados comparten arquitectura y modelo base, por lo que las diferencias se deben al ajuste fino, la cuantizacion y el pipeline de destilacion. `chitose` lidera en la media global y en el subconjunto con thinking, mientras que `Uncensored-ja-fixed` obtiene menos contaminacion por vocabulario chino (1 frente a 3) a costa de 15 respuestas vacias.

## Limitaciones y advertencias

- Las evaluaciones presentadas son del propio autor; la comparacion ciega se realizo con un evaluador LLM y no con anotadores humanos independientes, y los modelos se midieron con cuantizaciones distintas.
- Las pruebas internas (`bench40`, `jafacts`, `CodeBench`) son de tamano reducido (20 a 80 respuestas) y no sustituyen a benchmarks publicos estandarizados.
- El modelo base y el ajuste se entrenaron con datos de japones, chino, ingles y coreano; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion no cuantificado: no hay datos de evaluacion de veracidad factual fuera del conjunto `jafacts` interno.
- El archivo se distribuye unicamente en Q4_K_M; no hay versiones en BF16, Q8 ni cuantizaciones menores para equipos con poca VRAM.
- No incluye soporte multimodal: cualquier caso de uso con imagenes o audio requiere otro modelo.
- La model card menciona el uso de un modelo interno (`Nipponium`) para generar parte de los datos de entrenamiento, sin detallar su procedencia ni su licencia.
- Al ser un derivado con ajuste fino sobre un MoE, el comportamiento en tool calling y agentes fuera de los casos evaluados por el autor no esta verificado de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/huggingfaceglass/chitose-Qwen4-35B-A3B-JA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version prototipo citada: https://huggingface.co/huggingfaceglass/chitose-Qwen4-35B-A3B-JA-proto
- Comparativa `Enpitsu-JA`: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-GGUF
- Comparativa `Uncensored-ja-fixed`: https://huggingface.co/soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-GGUF
- GGUF del modelo base: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Archivo de sumas de verificacion citado en la model card: https://huggingface.co/huggingfaceglass/chitose-Qwen4-35B-A3B-JA/blob/main/SHA256SUMS
