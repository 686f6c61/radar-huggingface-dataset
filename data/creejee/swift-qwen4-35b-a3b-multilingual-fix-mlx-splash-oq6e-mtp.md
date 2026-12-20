# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp es un modelo derivado (merge) de la familia Qwen4 en su variante Mixture-of-Experts de 35B parametros totales con 3B activos, publicado por el usuario CreeJee sobre Hugging Face. No es un entrenamiento desde cero: parte del esqueleto cuantizado `mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp` (6 bits en expertos MoE y PLE N-gram, 8 bits en el tronco no experto) y le injerta pesos BF16 sin cuantizar procedentes de `ukisai/Swift-Qwen4-35B-A3B`, ademas de fusionar dos LoRA de correccion multilingue (`Baguvics` en el tronco y `LPFchan v3.2` en `lm_head`).

El objetivo declarado es corregir fugas de idioma y mejorar el comportamiento multilingue (con enfasis en coreano) manteniendo la eficiencia de inferencia en Apple Silicon mediante el formato MLX y las optimizaciones Splash/oMLX. El modelo soporta entrada imagen-texto (pipeline `image-text-to-text`), conversacion multi-turno, tool calling, modo de razonamiento con etiquetas think y decodificacion especulativa nativa (MTP).

Su relevancia actual es acotada pero concreta: es un ejemplo de ingenieria de merge quirurgico con verificacion numerica de fidelidad (cosenos de similitud documentados) y de despliegue optimizado para Macs con memoria unificada de 64 GB, donde el offload de la tabla N-gram a SSD permite mantener ~28,7 GiB residentes frente a ~45,4 GiB de almacenamiento total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal DeltaNet (Gated DeltaNet), expertos enrutados, expertos compartidos, N-gram PLE y MTP nativo |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado en la informacion disponible) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e-mtp: 6 bits en expertos MoE enrutados y PLE N-gram (`group_size=32`), 8 bits en tronco no experto, embeddings, shared expert, sparse indexer, hyper-connections y draft MTP (`group_size=64`, affine, escalas/sesgos BF16) |
| Idiomas soportados | no disponibles en metadatos; la model card menciona correccion multilingue con enfasis en coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (10 shards, ~45,37 GiB), con `tokenizer-compat/` y `chat_template.jinja` incluidos |

## Arquitectura y entrenamiento

El modelo combina un tronco de atencion con proyecciones DeltaNet (`linear_attn.{in_proj_qkv,in_proj_z,out_proj,in_proj_a,in_proj_b}`) y atencion estandar (`self_attn.{q,k,v,o}_proj`), junto con una capa MoE de expertos enrutados y un experto compartido, mas un modulo de prediccion N-gram (PLE) y un draft MTP nativo para decodificacion especulativa. La cuantizacion es mixta por diseno: los expertos y la tabla PLE se almacenan a 6 bits para reducir huella, mientras que el tronco, embeddings y componentes auxiliares se mantienen a 8 bits para preservar calidad.

No hay informacion sobre el entrenamiento original de Qwen4-35B-A3B en los datos disponibles (tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es el proceso de construccion de este merge: 190 proyecciones del tronco y `lm_head` se cargan en BF16 sin cuantizar desde `ukisai/Swift-Qwen4-35B-A3B`, se fusiona la LoRA `Baguvics` (`r=16, alpha=16`, escala 1.0) en float32 sobre el tronco, y la LoRA `LPFchan v3.2` (`r=37, alpha=37`, escala 0.80) sobre `lm_head`; despues se cuantiza en una sola pasada a 8 bits con `group_size=64`. Se evita la doble cuantizacion en las 191 proyecciones modificadas. La fidelidad del merge se verifica numericamente: coseno de similitud de pesos completo con media 0,999946 y minimo 0,999883 en el tronco, y coseno fila a fila medio 0,998790 en las 223.789 filas activas de vocabulario de `lm_head`.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento con modo thinking (etiquetas think) y modo no-thinking, con parametros de muestreo recomendados distintos para cada uno.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Tool calling / function calling: la model card muestra una prueba verificada de llamada multiple a herramientas (`search_code`, `read_file`) que termina en `tool_calls`.
- Razonamiento matematico y demostraciones: caso verificado de demostracion matematica en coreano con 1.691 tokens generados.
- Capacidades multilingues mejoradas mediante dos LoRA de correccion (tronco y cabeza), con enfasis declarado en coreano.
- Decodificacion especulativa nativa via MTP (multi-token prediction).
- Capacidades de agente y razonamiento multi-paso (modo agente documentado con ajustes de muestreo especificos).

## Casos de uso

- Atencion al cliente multilingue en Mac: el modelo gestiona conversaciones multi-turno con correccion de fugas de idioma gracias a las LoRA fusionadas, y su huella residente de ~28,7 GiB con offload SSD permite ejecutarlo en un Mac de 64 GB sin GPU dedicada.
- Generacion de codigo asistida con herramientas: el soporte verificado de tool calling (`search_code`, `read_file`) lo hace apto para asistentes de IDE o pipelines que consultan el repositorio antes de responder.
- Agentes de razonamiento multi-paso en local: el modo thinking con etiquetas think y el draft MTP permiten cadenas de razonamiento largas con throughput de ~120-247 tok/s en Apple M5 Max.
- Procesamiento de documentos con imagenes: el pipeline `image-text-to-text` habilita extraccion y resumen de contenido visual en flujos de trabajo locales sin salida a la nube.
- Prototipado de asistentes en coreano y otros idiomas: las correcciones multilingues documentadas (0 caracteres Hangul corruptos y 0 `\ufffd` en las pruebas) lo hacen adecuado para demos y evaluaciones de calidad linguistica en coreano.
- Investigacion sobre tecnicas de merge y cuantizacion: los scripts de reproducibilidad y los ficheros de fidelidad (`merged-hybrid.json`) permiten estudiar el impacto de fusionar LoRA sobre pesos cuantizados.
- Evaluacion de despliegue en Apple Silicon: sirve como referencia para medir throughput y memoria de un MoE de 35B/3B con cuantizacion mixta y offload de tablas N-gram.

## Benchmarks y rendimiento

Los unicos datos publicados son pruebas de rendimiento en Apple M5 Max 64 GB con oMLX 0.8.6rc1, Splash 1.7.6 y DFlash2, con `qwen4_ple_ssd_offload=true`:

| Prueba | Finalizacion | Tokens | Throughput | Han corrupto / `\ufffd` |
|---|---|---|---|---|
| Demostracion matematica en coreano (`seed=42, max_tokens=4096`) | `stop` | 1.691 (think=1.647 caracteres) | 246,79 tok/s | 0 / 0 |
| Llamada multiple a herramientas (busqueda de codigo + lectura, `seed=45`) | `tool_calls` | 197 | 120,01 tok/s | 0 / 0 |
| Blog en coreano con Gated DeltaNet (`seed=101, max_tokens=8192`) | `stop` | 4.126 (contenido=4.958 caracteres) | 121,04 tok/s | 0 / 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: ~45,4 GiB en disco (10 shards MLX safetensors).
- Memoria residente: ~28,7 GiB con offload SSD de la tabla N-gram activado (~16,7 GiB de tabla PLE en SSD); sin offload, la huella se aproxima al tamano completo del modelo.
- Hardware verificado: Apple M5 Max con 64 GB de memoria unificada.
- Cabe en Mac de 64 GB con offload SSD; en Macs de 32 GB no hay datos publicados y la huella residente de 28,7 GiB deja poco margen.
- No hay informacion sobre ejecucion en GPU NVIDIA (A100, H100, RTX 4090) porque el formato es MLX, especifico de Apple Silicon.
- Despliegue: oMLX (runtime MLX con Splash), con `trust_remote_code: true` obligatorio y `qwen4_ple_ssd_offload: true` recomendado en Macs de 64 GB. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 120-247 tok/s en Apple M5 Max segun tarea.
- Parametros de muestreo recomendados: modo thinking/agente con `temperature=0.75, top_p=0.90, top_k=20, repetition_penalty=1.05, presence_penalty=0.7`; modo no-thinking con `temperature=0.70, top_p=0.80, top_k=20, repetition_penalty=1.05, presence_penalty=1.2-1.5`.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Almacenamiento | Residentes (offload SSD) | Licencia | Entorno |
|---|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit | 35B/3B | 4 bits MoE, 8 bits tronco | ~33,0 GiB | ~20,9 GiB | Apache 2.0 | MLX |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp (este) | 35B/3B | 6 bits MoE, 8 bits tronco | ~45,4 GiB | ~28,7 GiB | Apache 2.0 | MLX |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp | 35B/3B | 8 bits MoE, 8 bits tronco | ~57,8 GiB | ~36,3 GiB | Apache 2.0 | MLX |
| mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp (base) | 35B/3B | 6 bits MoE, 8 bits tronco | no disponible | no disponible | no disponible | MLX |
| ukisai/Swift-Qwen4-35B-A3B (origen BF16) | 35B/3B | BF16 | no disponible | no disponible | no disponible | no disponible |

La variante 4bit es la opcion para Macs de menor memoria; la oQ8e-mtp maximiza calidad a costa de ~57,8 GiB de almacenamiento; la oQ6e-mtp es el punto intermedio. Frente a la base `mlx-community`, este modelo anade las dos LoRA de correccion multilingue y la transplantacion BF16 del tronco.

## Limitaciones y advertencias

- Modelo derivado por merge, no entrenado desde cero: la calidad depende de los modelos base y de la fidelidad del merge; los cosenos minimos documentados (0,951279 en la proyeccion direccional del tronco) indican que existe cierta deriva en algunos modulos.
- Formato MLX exclusivo: no es directamente ejecutable en ecosistemas CUDA ni en vLLM/llama.cpp sin conversion, que no esta documentada.
- Requiere `trust_remote_code: true`, lo que implica ejecutar codigo remoto al cargar el modelo.
- La cuantizacion de 6 bits en expertos y PLE puede degradar ligeramente tareas sensibles a precision; no hay benchmarks estandar publicados para cuantificar el impacto.
- Riesgo de alucinacion no evaluado: no hay datos de benchmarks de fidelidad factual en la informacion disponible.
- El modelo esta optimizado para coreano y multilingue; no hay datos sobre rendimiento en castellano ni en otros idiomas.
- Longitud de contexto no disponible: no se puede garantizar el manejo de ventanas largas sin verificar la especificacion del modelo base.
- El offload SSD de la tabla N-gram introduce dependencia del rendimiento del almacenamiento; sin el, la huella de memoria crece.
- El recuento de parametros (35B/3B) procede del nombre del modelo y no esta verificado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribucion y las condiciones de los modelos base (no verificadas) deben revisarse antes de produccion.
- El modelo se actualizo por ultima vez en diciembre de 2026 con el runtime oMLX 0.8.6rc2; versiones anteriores de oMLX o Splash pueden presentar incompatibilidades.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Variante 4bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Variante oQ8e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Esqueleto base: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp
- Modelo origen BF16: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA de correccion del tronco: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA de correccion de la cabeza: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Script de construccion del merge: ./scripts/build_swift_oq4e_hybrid.py (incluido en el repositorio)
- Fichero de fidelidad del merge: ./merged-hybrid.json (incluido en el repositorio)
