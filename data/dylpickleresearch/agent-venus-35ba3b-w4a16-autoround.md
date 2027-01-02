# DylpickleResearch/Agent-Venus-35BA3B-W4A16-AutoRound

## Resumen

Agent-Venus-35BA3B-W4A16-AutoRound es una cuantizacion int4 calibrada en GPU del modelo inclusionAI/Agent-Venus-35BA3B, un fine-tune agentico completo de Qwen/Qwen4-35B-A3B. Lo publica DylpickleResearch en un formato propietario denominado Xenithium, disenado especificamente para GPUs Intel Arc Battlemage (Arc Pro B60, B65 y B70). La cuantizacion emplea el algoritmo AutoRound con packing auto_gptq y grupo simetrico de 128 elementos para los expertos enrutados, ademas de una tabla PLE n-gram en int4 con escalas FP16 por grupo de 32.

El modelo resuelve el cuello de botella de memoria de un MoE de 35B parametros con 3B activos al reducirlo a 32,94 GiB en disco y a un entorno de ejecucion apto para una unica GPU de 24 GiB junto a un equipo con 32 GB de RAM, gracias a la descarga de la tabla PLE en memoria principal. La relevancia actual reside en su encaje en el ecosistema de inferencia local de Intel mediante Xenithium v0.5.0, que no es compatible con transformers, vLLM, SGLang ni llama.cpp.

La ficha refleja que el checkpoint conserva capacidades de razonamiento, generacion de codigo, tool calling y vision (torre de vision en BF16), y ofrece decodificacion especulativa nativa con la capa MTP incluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4/A3B) con capas GDN, QSA y mezcladores HC; torre de vision BF16 y capa MTP |
| Parametros totales | 35B (35BA3B segun el nombre del modelo base) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Hasta 320K (configuracion probada); 196608 recomendado como valor seguro en 24 GiB |
| Tipos de cuantizacion | int4 g128 simetrico (expertos enrutados y MTP, packing auto_round:auto_gptq); int4 g32 con escalas FP16 (tabla PLE); tronco almacenado en BF16 y convertido a int8 en tiempo de carga; KV int8-v4 opcional |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout Xenithium: experts-LNN, ple-int4, trunk-NN, mtp-experts) |

## Arquitectura y entrenamiento

El modelo base es un fine-tune agentico de Qwen/Qwen4-35B-A3B, un Mixture of Experts con 35B parametros totales y 3B activos. La arquitectura combina expertos enrutados con una capa MTP para decodificacion especulativa, ratios GDN (gated delta networks), QSA y mezcladores HC, junto con una torre de vision preservada en BF16 y una tabla PLE n-gram que actua a modo de memoria por lookup. Esta ultima es la pieza principal de la compresion: pasa de 19,7 GiB en int8 a 10,73 GiB en int4 y puede residir en RAM del host.

La cuantizacion se realizo con AutoRound sobre los expertos enrutados y la capa MTP: 256 filas de calibracion por experto (lote 64), unit-RMS normalizadas y alineadas con el vector del router, con 200 iteraciones de SignSGD por experto que optimizan los offsets de redondeo y el recorte por grupo con activaciones A8 fake-cuantizadas. La reduccion media de MSE frente a RTN ronda el 76% (rango -85,0% a -72,7% en 41 capas). El checkpoint admite decodificacion W4A16 y prefill W4A8 en Xenithium; el tronco se mantiene sin perdida y las GEMM del tronco se convierten a int8 al cargar. No se dispone de informacion sobre volumen total de tokens de entrenamiento del modelo base ni sobre fases de RLHF o DPO.

## Capacidades

- Generacion de texto con modo de pensamiento separado (temperatura de razonamiento distinta de la de salida), con etiquetas think.
- Razonamiento matematico y de proposito general: en la prueba del autor resuelve correctamente un problema de razonamiento de 300 tokens generados.
- Generacion de codigo y prompts largos: soporta 320K tokens de contexto en las pruebas publicadas.
- Tool calling y function calling en formato OpenAI, con finish_reason "tool_calls" y JSON limpio.
- Comportamiento agentico y razonamiento multi-paso, orientado a tareas de agente.
- Capacidades multilingues no documentadas en la informacion disponible.
- Vision image-text-to-text: la torre de vision se conserva en BF16, pero el autor indica que las entradas de imagen aun no se han probado de extremo a extremo en este repack.
- Decodificacion especulativa nativa con la drafter MTP embebida (--mtp self), con tasas de aceptacion del 50-56%.

## Casos de uso

- Atencion al cliente automatizada: gestiona conversaciones multi-turno con hasta 196K-320K tokens de contexto, lo que permite pegar el historial y la documentacion de producto sin trocear; la licencia Apache-2.0 permite uso comercial sin restricciones.
- Agentes de linea de comandos (CLI): el tool calling OpenAI-compatible con JSON limpio y la respuesta en 0,81 s de wall time para una llamada run_shell lo hace apto para bucles de agente que ejecutan comandos de forma autonoma.
- Generacion de codigo en produccion: con 320K de contexto puede ingerir repositorios o ficheros extensos (la prueba usa una prompt de 6.587 tokens con 256 tokens de salida y 4.885 tok/s de prefill); opcionalmente con un drafter DFlash-2/DBlaze-V4 adicional para acelerar la decodificacion.
- Asistente local de programacion en estaciones de trabajo con GPU Intel Arc: el consumo de memoria (unos 3,5-4 GiB de VRAM para el tronco int8 mas KV) deja espacio para caché KV extensa en una Arc Pro B60 de 24 GiB.
- Despliegue en un unico nodo con RAM moderada: gracias a la tabla PLE int4 en RAM (10,73 GiB) puede arrancar en equipos de 32 GB de RAM que no podrian con la version int8 de 19,7 GiB.
- Prototipado de agentes con vision: la torre de vision BF16 esta presente y puede habilitar tareas de captura de pantalla o analisis de UI, si bien el autor advierte que falta validacion extremo a extremo de imagen en este repack.
- Investigacion de cuantizacion de MoE: sirve como referencia reproducible de AutoRound con calibracion libre de datos alineada al router y con objetivo W4A8 SwiGLU.
- Despliegue con razonamiento controlado: la separacion de temperatura de pensamiento y salida permite tareas de planificacion donde el modelo delibera internamente antes de emitir la respuesta final.

## Benchmarks y rendimiento

El autor publica mediciones de servidor con Xenithium v0.5.0 sobre 1 x Intel Arc Pro B60 24 GiB, Ryzen 5 5600G, 64 GB DDR4, Debian 13 e Intel oneAPI 2026.2.1, con contexto de 320K, KV int8-v4, PLE en RAM y MTP propio. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Carga de trabajo | Prefill | Decode | Aceptacion MTP | Notas |
|---|---:|---:|---:|---|
| Razonamiento matematico corto (73 prompt / 300 gen) | 490 tok/s (149 ms TTFT) | 111,1 tok/s | 56,0% (188/336) | Respuesta correcta (48 km/h) |
| Tool call OpenAI (run_shell) | - | 0,81 s de pared total | - | JSON con finish_reason tool_calls |
| Prompt de codigo largo (6.587 prompt / 256 gen) | 4.885,9 tok/s (1,35 s TTFT) | 121,3 tok/s | 50,7% (149/294) | Contexto 320K, PLE en RAM |

Los datos comparativos con otros modelos no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM: el tronco en BF16 ocupa 6,19 GiB en disco y se convierte a int8 al cargar, unos 3,5-4 GiB de VRAM; el resto del presupuesto lo consumen la caché KV int8-v4 y buffers. Configuracion probada en una sola GPU de 24 GiB con contexto de 196608 y opcionalmente 320K.
- RAM del host: unos 11 GiB reservados por la tabla PLE int4 (opcion --ple-ram 1), lo que permite sistemas con 32 GB de RAM; el peso en disco completo es de 35,4 GB.
- GPU recomendadas: Intel Arc Pro B60, B65 y B70 (Battlemage) con Xenithium v0.5.0 o superior. No se indica soporte para A100, H100 ni RTX 4090, ya que el cargador no funciona en transformers, vLLM, SGLang ni llama.cpp.
- Despliegue: exclusivamente mediante Niluthon/Xenithium (cliente servidor, con opciones --tp, --kv, --ple-ram, --mtp, --lm-head int4-rescore y drafter externo DFlash-2/DBlaze-V4). El cargador alternativo nxtlvlyt/b-line no soporta aun ple-int4.
- Latencia y throughput: segun las pruebas del autor, 111-121 tok/s en decodificacion con MTP activo, TTFT de 149 ms en prompt corto y 1,35 s en prompt de 6.587 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento conocido | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-W4A16-AutoRound (esta ficha) | 35B totales / 3B activos | Hasta 320K | 111-121 tok/s decode con MTP en Arc B60 | Apache-2.0 | Xenithium v0.5.0+ |
| inclusionAI/Agent-Venus-35BA3B (base, sin cuantizar) | 35B / 3B | No disponible | No disponible | Apache-2.0 | Transformers y otros motores (no detallado) |
| Qwen/Qwen4-35B-A3B (modelo padre) | 35B / 3B | No disponible | No disponible | No disponible | No disponible |
| Otras cuantizaciones comunitarias del mismo base | 35B / 3B | No disponible | No disponible | No disponible | No disponible |

La comparativa cuantitativa frente a modelos alternativos no esta disponible en la informacion consultada.

## Limitaciones y advertencias

- Incompatibilidad de motores: el checkpoint emplea el layout nativo Xenithium (experts-LNN, ple-int4, trunk-NN) y no carga en transformers, vLLM, SGLang ni llama.cpp. Requiere Xenithium v0.5.0 o posterior.
- El proyecto de cargador alternativo nxtlvlyt/b-line aun no incluye lector ple-int4, por lo que no es una via de ejecucion valida.
- Vision sin validar: la torre de vision esta presente en BF16, pero las entradas de imagen no se han probado de extremo a extremo en este repack.
- Riesgo de bucles en razonamiento: el autor menciona que la penalizacion de presencia alta (1,5) se uso solo como prueba de estres; para esquemas JSON estrictos recomienda los valores por defecto del modelo base (temperatura 1,0, top_p 0,95, top_k 20, sin penalizacion).
- Idiomas soportados sin documentar; no hay informacion sobre sesgos conocidos en la fuente.
- Riesgo de alucinacion no cuantificado en las pruebas publicadas; solo hay un ejemplo de razonamiento resuelto correctamente.
- La cuantizacion afecta a los expertos enrutados y a la capa MTP (int4) y al tronco (conversion a int8 en carga); cualquier comparacion de calidad con el modelo base no esta documentada en la informacion disponible.
- El rendimiento reportado corresponde a una sola configuracion de hardware y a 320K de contexto; en contextos mas largos o con hardware inferior no hay datos.
- La licencia Apache-2.0 cubre el checkpoint y se incluye el fichero LICENSE del modelo base; no se indican restricciones adicionales para uso comercial.

## Enlaces

- https://huggingface.co/DylpickleResearch/Agent-Venus-35BA3B-W4A16-AutoRound
- https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- https://github.com/Niluthon/Xenithium
