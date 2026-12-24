# Lottolabs/Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model

## Resumen

El modelo `Lottolabs/Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model` es un paquete de despliegue (bundle) de inferencia para Qwen4-35B-A3B, un modelo Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos, adaptado especificamente para su ejecucion en un chip Tenstorrent Blackhole P150 con 32 GiB de DRAM. Lo publica Lottolabs y deriva del modelo base `Qwen/Qwen4-35B-A3B`, con licencia Apache 2.0.

El repositorio no contiene un modelo entrenado desde cero, sino una combinacion de pesos cuantizados en un esquema mixto BFP4/BFP8 junto con el servidor vLLM adaptado a Tenstorrent (`vllm_tt_plugin`) y distintos perfiles de ejecucion (`single`, `multi`, `single-vision`, `multi-video`, `single-262k`, `single-524k`, etc.). Incorpora optimizaciones especificas del acelerador: reporting de tokens cacheados, prefill en segundo plano durante periodos de inactividad, decodificacion especulativa multi-token (MTP) y correcciones de precision para el estado recurrente de Gated DeltaNet en BF16.

Su relevancia radica en habilitar un modelo MoE de 35B en un unico chip de inferencia con 32 GiB, una alternativa al despliegue clasico en GPU, y en documentar con detalle los problemas conocidos de cada release (r1-r8) para que los equipos de produccion puedan evaluar el riesgo de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion y capas recurrentes Gated DeltaNet (segun la model card, con actualizacion de estado `S_new = decay * S + outer`); soporte de decodificacion especulativa multi-token (MTP) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | Hasta 524K segun perfiles (`single-262k`, `single-524k`); prompt de hasta 131K citado como medida |
| Tipos de cuantizacion | Mixta BFP4/BFP8 (Block Floating Point 4 y 8 bits, especifica de Tenstorrent) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos para Tenstorrent (Blackhole P150), cargados por vLLM con `vllm_tt_plugin`; no se indica GGUF ni safetensors en la informacion disponible |

## Arquitectura y entrenamiento

La arquitectura es Mixture-of-Experts con capas recurrentes basadas en Gated DeltaNet, gestionando un estado recurrente con actualizacion por paso (`S_new = decay * S + outer`). Se aplica decodificacion especulativa multi-token (perfiles con y sin MTP, como `single-no-mtp`). El bundle incluye pesos en cuantizacion mixta BFP4/BFP8 especifica del chip Tenstorrent Blackhole P150 (32 GiB DRAM) y el plugin `vllm_tt_plugin` para servirlo mediante vLLM con API compatible con OpenAI.

No hay informacion disponible sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset del modelo base Qwen4-35B-A3B en la documentacion proporcionada. La model card esta centrada en el bundle de despliegue y en la correccion de defectos del runtime (precisión BF16 de la decaimiento en Gated DeltaNet, warmup de buckets de prefill, trazas de decodificacion), no en el entrenamiento. Se menciona que no hay cambios de modelo o kernel entre las releases r7.2 y r8, solo en el plugin y los argumentos de perfil.

## Capacidades

- Generacion de texto y razonamiento multi-paso (nativo de Qwen4).
- Capacidades multimodales: el bundle incluye perfiles `single-vision`, `multi-vision`, `single-video`, `multi-video` y `single-262k-video`, lo que indica soporte de imagen y video.
- Servicio en una sola tarjeta mediante vLLM con API compatible con OpenAI (JSON y SSE con `include_usage=true`).
- Reporting de tokens cacheados (`usage.prompt_tokens_details.cached_tokens`).
- Prefill de prefijo en segundo plano durante periodos de inactividad para acelerar TTFT en turnos sucesivos (medido: 1,57 → 0,59 s a 4K; 1,83 → 0,73 s a 32K; 2,50 → 1,11 s a 131K).
- Decodificacion especulativa MTP mediante perfiles con y sin MTP.
- Contexto largo: perfiles de hasta 262K y 524K tokens.
- Soporte de `cache_salt` y adaptadores LoRA con exclusion de prefill en segundo plano y de la cache de prefijo compartida (privacidad entre peticiones).
- Capacidad de tool calling / function calling: no se indica explicita en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: conviene usar un perfil `single*` para aislar sesiones de usuarios; el prefill en segundo plano reduce la latencia entre turnos de conversaciones multi-turno con prompts largos (hasta 262K-524K tokens), mejorando la TTFT en un 30-60 % en los rangos medidos.
- Asistente sobre documentos largos o codebases: con el perfil `single-262k` o `single-524k` se puede mantener un contexto de hasta 524K tokens en un unico chip de 32 GiB, util para analisis de repositorios completos o expedientes extensos sin troceado manual.
- Analisis de imagenes y video: el perfil `single-262k-video` permite procesar largos videos o sequences de frames con un modelo de 35B en una sola tarjeta; adecuado para inspeccion de video industrial o revision de contenido.
- Razonamiento matemático y tareas de alta precision: tras la correccion de la decaimiento en Gated DeltaNet (r7.1), el modelo evita la degradacion en generaciones largas; util para cadenas de razonamiento largas, con la cautela de que no se publican benchmarks actuales.
- Servicio de generacion de texto compatible con OpenAI en entornos sin GPU: integrar con vLLM el endpoint OpenAI para herramientas, agentes o aplicaciones existentes que ya hablen el protocolo de OpenAI, sustituyendo el backend sin cambiar el cliente.
- Prototipado y evaluacion de modelos en arquitecturas no tradicionales: investigadores que quieran evaluar Qwen4-35B-A3B en Blackhole P150 para experimentos de cuantizacion BFP4/BFP8, MTP o prefill en segundo plano, con entorno reproducible por version de release (r7.2, r8, r8.0.1).
- Inferencia privada multi-tenant: usando perfiles `single*` junto con `cache_salt` y LoRA, se evita escribir en la cache de prefijo compartida, aislando tenants sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de runtime: TTFT con prefill en segundo plano (1,57 → 0,59 s a 4K; 1,83 → 0,73 s a 32K; 2,50 → 1,11 s a 131K), coste de preemption de hasta ~1,3 s, incremento de arranque de `single-no-mtp` de +4-6 s, y una matriz de 119 pasos de disparo K7 con `119/119` pasos (max_lp=0.0). Se cita como dato historico que, con el defecto de decaimiento de r1-r7, el modelo obtenia 64,6 % de acierto en 6 problemas AIME25 × 8 semillas con un tope de 48K (el 27,1 % alcanzo el tope), pero no se aportan resultados equivaletn tras r7.1/r8.

## Requisitos de hardware

- Chip objetivo: un unico Tenstorrent Blackhole P150 con 32 GiB de DRAM. No se indica requisito de GPU.
- VRAM/DRAM: la DRAM del P150 (32 GiB) alberga pesos en BFP4/BFP8 mixtos; tamano del repo de 14,5 GB.
- GPU recomendadas: no aplica; el bundle esta compilado para Tenstorrent (tt-metal `8d550597`, vllm `637ba0880`, pesos `8a24f0e3`, `vllm_tt_plugin` `6264498`).
- Si cabe en consumer GPU: no, el bundle no es para GPU; el modelo base podria, pero no se da informacion al respecto.
- Opciones de despliegue: vLLM con `vllm_tt_plugin` y perfiles (`single`, `single-mmap`, `single-no-mtp`, `single-262k`, `single-524k`, `multi`, `multi-mmap`, `multi-vision`, `multi-video`, `single-vision`, `single-video`, `single-262k-video`). No se indica soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT medidos de 0,59 s (4K), 0,73 s (32K) y 1,11 s (131K) con prefill en segundo plano; sin datos de tokens/s ni latencia de decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lottolabs Qwen4-35B-A3B TT Mixed BFP4/BFP8 P150 | 35B total, 3B activos | Hasta 524K segun perfil | Sin benchmarks publicados; TTFT 0,59 s a 4K, 1,11 s a 131K | Apache 2.0 | Hugging Face (repo 14,5 GB), 0 descargas, 2 likes |
| Qwen/Qwen4-35B-A3B (base) | 35B total, 3B activos | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Otros MoE de ~30B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Problema conocido en `r8.0.1` con perfiles `multi*`: una peticion de mas de 2048 tokens cancelada durante la lectura puede afectar a la siguiente peticion que reanude la cache de prefijo en la misma posicion; no se recomienda usar perfiles `multi*` para usuarios que deban estar aislados; usar perfiles `single*`.
- Problema conocido en `r8.0.1` en perfiles con vision o video (`single-vision`, `multi-vision`, `single-video`, `multi-video`, `single-262k-video`): una prompt de texto puede reanudar con posiciones incorrectas si comparte los primeros 2048 o mas tokens con una prompt con imagen o video; para uso solo de texto usar perfiles como `single` o `multi`.
- Defecto fixeado en `r8.0.1`: el perfil `--profile single-no-mtp` colgaba el servidor en la segunda peticion de 65-128 tokens; tambien podia producir texto incorrecto. Las releases r1-r7 tienen ademas degradacion de generacion larga por el redondeo BF16 en la decaimiento de Gated DeltaNet; corregido en r7.1.
- Riesgo de alucinacion: no se dispone de evaluaciones de fiabilidad ni de tasas de alucinacion.
- Restricciones de licencia: Apache 2.0, sin restricciones conocidas para uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B (no indicada en la informacion disponible).
- Caveat de produccion importante: el prefill en segundo plano puede anadir hasta ~1,3 s de espera a una peticion en curso al ser preemptado; la privacidad solo esta protegida si se usa `cache_salt` o LoRA, que excluyen la cache de prefijo compartida.
- No se indica soporte de idiomas; tampoco datos de sesgos.
- El repo tiene 0 descargas y 2 likes, por lo que el soporte comunitario y el mantenimiento son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Lottolabs/Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Bundle de pesos referenciado: `Lottolabs/Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150 @ 8a24f0e34ee432b8e340cdab617d8e74dec632d4`
- Otros enlaces (papers, blogs, repos, demos): no disponible en la informacion proporcionada.
