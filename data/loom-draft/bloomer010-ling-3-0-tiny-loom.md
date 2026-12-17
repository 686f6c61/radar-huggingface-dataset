# loom-draft/bloomer010-Ling-3.0-tiny-loom

## Resumen

`loom-draft/bloomer010-Ling-3.0-tiny-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `bloomer010/Ling-3.0-tiny-GGUF` (concretamente `Ling-3.0-tiny-Q4_K_XL.gguf`), que a su vez deriva del modelo Ling-3.0-tiny. No es un modelo entrenado desde cero, sino un artefacto de portabilidad: traduce un GGUF existente a un formato ejecutable por el runtime Loom sobre GPUs AMD, con especial atencion al chip Strix Halo (gfx1151).

El paquete lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (commit `c78994a957`), sin intervencion de un LLM en el bucle, compilado contra ROCm/hrx-system `4804a0259e`. Su relevancia es acotada y experimental: permite servir el modelo con una API compatible con OpenAI (`/v1/chat/completions`) en hardware AMD mediante `loom-serve` o Lemonade, pero el propio autor advierte de que es un runtime en borrador y que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.

El repo tiene 0 descargas, 0 likes y un tamano de 0.0 GB en el momento de la consulta, y la model card no incluye datos de arquitectura, parametros, entrenamiento ni benchmarks del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete solo describe el runtime Loom; no detalla la arquitectura del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card) |
| Tipos de cuantizacion | Q4_K_XL (checkpoint GGUF de origen); no se documentan otras variantes en este repo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Ling-3.0-tiny-Q4_K_XL.gguf`) empaquetado como programas Loom (`program/*.loom`, `weights.loom`) mas `tokenizer.json`, `llm_config.json`, `model.json` |

Otros datos tecnicos declarados en la model card:

| Parametro | Valor |
|---|---|
| Concurrencia | 1 peticion concurrente |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| API | `/v1/chat/completions` estilo OpenAI |
| Decodificacion especulativa | no aplicable |
| Entrada de imagen | no aplicable |
| Entrada/salida de audio | no aplicable |
| Tool calling | no determinado |
| Razonamiento / thinking | no determinado |
| Esfuerzo de razonamiento | no determinado |
| Muestreo (sampling) | no determinado |
| Version de esquema de tarjeta | `loom-card/3` |
| Generador de tarjeta | `7742274` |
| Commit de loom-port | `c78994a957` |
| Revision de hrx-system | `4804a0259e` |
| Revision del checkpoint de origen | `1689ed1` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo Ling-3.0-tiny ni su proceso de entrenamiento: no hay datos de tipo de transformer, numero de capas, dimensiones, tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO. Lo unico que se documenta es el pipeline de empaquetado: `loom-port` toma el GGUF `Ling-3.0-tiny-Q4_K_XL.gguf` del repo `bloomer010/Ling-3.0-tiny-GGUF` (revision `1689ed1`) y genera programas Loom (`.loom`) junto con un `model.json`, un `tokenizer.json` y un `llm_config.json` a partir de los cuales se compilan los kernels.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: Loom ejecuta los programas generados sobre GPUs AMD mediante ROCm/hrx-system, con opciones como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva por adelantado el pool de memoria del preset en lugar de crecimiento elastico). La model card incluye un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) frente a referencias de llama.cpp, pero todas aparecen como "not yet re-measured" en Strix Halo, es decir, sin evidencia registrada.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con hasta 4.096 tokens de salida.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: no determinado (la model card lo marca como "?").
- Razonamiento / thinking y esfuerzo de razonamiento: no determinados.
- Capacidades multilingues: no disponibles (el campo de idiomas del repo esta vacio).
- Vision: no aplicable.
- Audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Muestreo avanzado (temperature, top_k, seed, min_p, penalizaciones): no determinado.
- Ejecucion en GPUs AMD mediante `loom-serve` o Lemonade, con backend ROCm/hrx-system.

## Casos de uso

- Servicio local de chat en hardware AMD Strix Halo: el paquete permite levantar un endpoint `/v1/chat/completions` en una maquina con Ryzen AI Max+ 395 (gfx1151) usando `loom-serve` con `--device=amdgpu://`, lo que resulta util para prototipos de inferencia local sin GPU NVIDIA.
- Evaluacion comparativa de runtimes: las puertas de correccion (`golden`, `compare`, `kl`, `agent`, `sampling`) estan disenadas para contrastar la salida de Loom con llama.cpp sobre el mismo GGUF, por lo que el paquete sirve como banco de pruebas para validar la fidelidad numerica del runtime.
- Integracion en Lemonade: la model card documenta `lemonade pull loom-draft/bloomer010-Ling-3.0-tiny-loom`, pensado para flujos de gestion de modelos locales en escritorio, aunque el autor advierte de que las versiones publicadas de Lemonade todavia no pueden servir estos programas.
- Procesamiento de documentos de hasta 40k tokens: el limite de contexto por peticion permite resumir o extraer informacion de documentos largos (por ejemplo, informes de 1k-32k tokens, el rango que usan las puertas `golden` y `kl`), siempre que se acepte la concurrencia de 1.
- Experimentacion con agentes multi-turno: existe una puerta `agent` y `agent_think_off` para bucles de tool calling con reutilizacion de historial, de modo que el paquete puede emplearse para probar agentes, aunque el soporte de tool calling no esta confirmado ("not determined").
- Desarrollo de kernels y portabilidad de modelos: al estar generado con `loom-port` y compilado con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), es un caso de uso tecnico para quien necesite reproducir el pipeline de portado de GGUF a Loom.
- Benchmarking de memoria y latencia en iGPU: las opciones `completion_spin_ns` y `--pool_backing=fixed` permiten medir el impacto de la espera activa y de la reserva fija de memoria en el rendimiento de la iGPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para este paquete "are not yet re-measured" en Strix Halo (gfx1151, Ryzen AI Max+ 395), y todas las puertas de correccion aparecen sin medicion registrada:

| Puerta | Descripcion | Strix Halo |
|---|---|---|
| `kernel_tests` | Tests unitarios de los kernels generados frente a implementaciones de referencia | no re-medido |
| `golden` | Referencia de llama.cpp sobre el mismo GGUF: tokens greedy y top-5 log-probs, prompts cortos y documentos de 1k-32k | no re-medido |
| `compare` | Salida greedy frente a llama.cpp token a token; divergencias solo en empates cercanos | no re-medido |
| `kl` | Distancia de las probabilidades de siguiente palabra frente a la matematica exacta del modelo (ejecucion f32 del mismo GGUF) | no re-medido |
| `vision` | Entrada de imagen frente a llama.cpp con el mismo proyector | no re-medido |
| `consistency` | Peticiones concurrentes equivalentes a peticiones aisladas | no re-medido |
| `spec` | Decodificacion especulativa activada equivalente a desactivada | no re-medido |
| `agent` | Bucle multi-turno de tool calling: renderizado de prompt, reutilizacion de historial, validez de llamadas | no re-medido |
| `agent_think_off` | Bucle de tool calling con thinking desactivado | no re-medido |
| `sampling` | temperature, top_k y seed; primera distribucion de token frente a llama.cpp | no re-medido |
| `logits` | Lectura de logits en host (`llm.logits on`): argmax y top-k frente a llama.cpp | no re-medido |
| `decision` | Respuestas de decision (choice, score, noul probabilities) frente a llama.cpp | no re-medido |

## Requisitos de hardware

- VRAM estimada: no disponible. El paquete esta orientado a ejecucion en iGPU AMD Strix Halo (Ryzen AI Max+ 395, gfx1151), que comparte memoria con el sistema; la model card no publica cifras de memoria.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el objetivo declarado. No se documentan otras GPU.
- GPU de consumo: el hardware objetivo es una iGPU de consumo/aprendizaje (Strix Halo), no una GPU discreta; no hay datos de compatibilidad con NVIDIA ni con Radeon discretas.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/bloomer010-Ling-3.0-tiny-loom`) y descarga directa con `loom-fetch huggingface:loom-draft/bloomer010-Ling-3.0-tiny-loom:chat --output=Ling-3.0-tiny`. El autor advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas y hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles. No se han publicado mediciones para este paquete en Strix Halo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de arquitectura, parametros ni rendimiento del modelo Ling-3.0-tiny que permitan compararlo con alternativas de la misma categoria. Como referencia de categoria, el propio paquete se compara internamente frente a llama.cpp como runtime de referencia sobre el mismo GGUF, pero no se aportan cifras.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/bloomer010-Ling-3.0-tiny-loom` | no disponible | 40.960 tokens | no disponible (puertas sin re-medir) | MIT | Hugging Face, 0 descargas |
| `bloomer010/Ling-3.0-tiny-GGUF` (origen) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| llama.cpp sobre el mismo GGUF | no disponible | no disponible | usado como referencia, sin cifras publicadas aqui | no disponible | open source |

## Limitaciones y advertencias

- Runtime en borrador: la model card indica que los programas provienen de loom-port `c78994a957` con backports de runtime y que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las 12 puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured"; una puerta sin ejecucion registrada no aporta evidencia.
- Rendimiento no medido: no hay resultados de rendimiento en Strix Halo para este paquete.
- Concurrencia de 1: solo admite una peticion concurrente, lo que limita despliegues en produccion con trafico paralelo.
- Capacidades sin determinar: tool calling, razonamiento/thinking, esfuerzo de razonamiento y muestreo aparecen como "not determined".
- Idiomas no disponibles: el campo de idiomas del repo esta vacio y la model card no los detalla.
- Sesgos y alucinacion: no hay informacion especifica sobre sesgos ni tasas de alucinacion del modelo subyacente.
- Licencia MIT: permite uso comercial, pero el paquete es un artefacto de portabilidad y no se documentan garantias ni soporte.
- Estado del repo: 0 descargas, 0 likes y 0.0 GB de tamano en el momento de la consulta; el artefacto es experimental y no cuenta con validacion de la comunidad.
- Dependencia de hardware concreto: el objetivo es AMD Strix Halo (gfx1151) con ROCm/hrx-system; no se documenta compatibilidad con otras plataformas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bloomer010-Ling-3.0-tiny-loom
- Checkpoint GGUF de origen: https://huggingface.co/bloomer010/Ling-3.0-tiny-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
