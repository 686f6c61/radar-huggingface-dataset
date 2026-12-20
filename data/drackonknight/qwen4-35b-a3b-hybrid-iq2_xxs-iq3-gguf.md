# DrackonKnight/Qwen4-35B-A3B-Hybrid-IQ2_XXS-IQ3-GGUF

## Resumen

Qwen4-35B-A3B-Hybrid-IQ2_XXS-IQ3-GGUF es una cuantizacion GGUF hibrida de 2 y 3 bits del modelo Qwen4-35B-A3B, publicada por el usuario DrackonKnight. Se trata de un unico fichero de 23,963 GB con 912 tensores, derivado de la base UD-IQ2_XXS de Unsloth (licencia Apache-2.0) y orientado a ejecutar un modelo MoE de 35.000 millones de parametros totales en equipos de consumo con solo 4 GB de VRAM y 16 GB de RAM.

La propuesta tecnica no es una cuantizacion uniforme: aplica una mezcla por clases de tensores con precisiones selectivas. Las proyecciones down de los expertos enrutados se mantienen mayoritariamente en IQ3_XXS, los expertos compartidos (siempre activos) y las hyper-connections suben a Q8_0, las salidas de atencion y SSM a Q6_K, y el indexer disperso y las claves/valores PLE se conservan en BF16. El objetivo es preservar la calidad en los componentes que mas impactan en la salida mientras se comprime agresivamente la parte dispersa del MoE.

El modelo esta pensado para `llama.cpp` (build b13435 o superior) con Direct I/O y la cache de expertos calientes en grafo CUDA. El autor reporta 23,5 tok/s sostenidos en chat de 12 turnos y 29,06 tok/s en decodificacion en caliente sobre una RTX 3050 Ti Laptop de 4 GB, con contexto de 16.384 tokens. Es relevante porque demuestra que un MoE grande puede ejecutarse en portatiles modestos con cuantizacion selectiva y gestion de cache de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion y DeltaNet/SSM, hyper-connections y atencion dispersa (indexer) |
| Parametros totales | 35B (nomenclatura A3B: ~3B activos por token) |
| Parametros activos | ~3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 16.384 tokens (configuracion recomendada en la ficha) |
| Tipos de cuantizacion | Mezcla hibrida IQ2_XXS / IQ2_XS / IQ2_S / IQ3_XXS / IQ4_NL / Q4_K / Q5_K / Q6_K / Q8_0 / BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (unico fichero, 23,963 GB, 912 tensores) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer disperso (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. La ficha de cuantizacion revela componentes adicionales: expertos compartidos siempre activos (`ffn_*_shexp`), hyper-connections (`hc_*`) para proyecciones de flujo entre capas, una rama DeltaNet/SSM (`ssm_out.weight`) junto a la atencion clasica, atencion dispersa con indexer (`indexer.{k,q}_proj`) y embeddings por capa (`per_layer_token_embd`, PLE).

No se dispone de datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la informacion proporcionada. La cuantizacion parte de la base UD-IQ2_XXS de Unsloth y aplica sobreescrituras de precision segun la clase de tensor: IQ3_XXS en las proyecciones down de expertos enrutados, Q8_0 en expertos compartidos y hyper-connections, Q6_K en salidas de atencion y SSM, BF16 en el indexer y PLE, e IQ4_NL en embeddings (fijados a CPU). El autor recomienda decodificacion especulativa con draft MTP (`--spec-type draft-mtp`) y la cache de expertos calientes en grafo CUDA (`--moe-cache-mib 960`).

## Capacidades

- Generacion de texto autoregresiva con contexto de hasta 16.384 tokens en la configuracion recomendada.
- Razonamiento multi-paso y conversaciones multi-turno (el autor reporta 12 turnos sostenidos).
- Ejecucion de MoE disperso con `k=8` expertos activos por token.
- Atencion dispersa mediante indexer, orientada a eficiencia en contexto largo.
- Rama DeltaNet/SSM combinada con atencion clasica.
- Soporte de decodificacion especulativa con draft MTP en `llama.cpp`.
- Compatibilidad con plantillas Jinja (`--jinja`) en `llama-server`.
- Capacidades de codigo, matematicas o tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en portatil de 4 GB de VRAM: el modelo cabe con la configuracion `-ngl 99 -cmoe` y cache de expertos de 960 MiB, permitiendo chat multi-turno a 23,5 tok/s sostenidos sin GPU dedicada de gama alta.
- Prototipado de agentes MoE en hardware de consumo: permite evaluar el comportamiento de un MoE de 35B (enrutamiento, expertos compartidos, atencion dispersa) antes de desplegar en infraestructura mayor.
- Inferencia offline en entornos sin conectividad: al ser un unico fichero GGUF con `llama.cpp`, puede distribuirse y ejecutarse en equipos aislados con 16 GB de RAM.
- Investigacion sobre cuantizacion selectiva: la mezcla por clases de tensor (IQ3_XXS en down, Q8_0 en shared experts, BF16 en indexer) sirve como referencia reproducible para estudiar el impacto de la precision por componente.
- Servicio local con API compatible OpenAI: `llama-server` con `--jinja` expone un endpoint HTTP para integrar el modelo en aplicaciones de escritorio o scripts.
- Evaluacion de decodificacion especulativa MTP: la configuracion con draft MTP (`--spec-draft-n-max 3`) permite medir ganancias de throughput en GPUs de 4 GB.
- Despliegue en estaciones de trabajo con RAM abundante y GPU modesta: al fijar embeddings a CPU (`-ot per_layer_token_embd=CPU,token_embd.weight=CPU`), se libera VRAM para la cache de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta metricas de velocidad de inferencia:

| Metrica | Valor | Entorno |
|---|---|---|
| Decodificacion sostenida (chat 12 turnos) | 23,5 tok/s | RTX 3050 Ti Laptop 4 GB, k=8, contexto 16.384 |
| Decodificacion en caliente (motor sin interfaz) | 29,06 tok/s | RTX 3050 Ti Laptop 4 GB, k=8, contexto 16.384 |

## Requisitos de hardware

- VRAM: 4 GB es el minimo objetivo; el autor recomienda dejar 350-400 MiB libres para evitar spill WDDM a RAM del sistema.
- RAM: 16 GB recomendados; los embeddings (`token_embd.weight`, `per_layer_token_embd`) se fijan a CPU.
- GPU recomendadas: RTX 3050 Ti Laptop 4 GB (probada por el autor); cualquier GPU con 4 GB o mas y soporte CUDA para la cache de expertos en grafo.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB o superiores con la configuracion indicada.
- Opciones de despliegue: `llama.cpp` build b13435+ (`llama-server` o `llama-cli`) con `-ngl 99 -cmoe`, `--load-mode dio`, `--lazy-mode on`, `--moe-cache-mib 960`, `--moe-cache-cpu-share 0.40`, `-fa on`, `-ctk q8_0 -ctv q4_0`.
- Latencia y throughput: 23,5 tok/s sostenidos en chat y 29,06 tok/s en decodificacion en caliente segun el autor.
- Ajuste fino de cache: bajar `--moe-cache-mib` a 768 o 832 si otras aplicaciones consumen VRAM.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada. Como referencia estructural, la unica comparacion disponible es con la base de la que deriva:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Hybrid-IQ2_XXS-IQ3-GGUF | 35B totales / ~3B activos | 16.384 (config. recomendada) | Hibrida 2/3 bits selectiva, 23,963 GB | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face |
| UD-IQ2_XXS de Unsloth (base de cuantizacion) | 35B totales / ~3B activos | no disponible | IQ2_XXS uniforme | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a 2 y 3 bits en las proyecciones de expertos enrutados introduce perdida de calidad frente al modelo base en BF16; no hay evaluaciones publicadas que cuantifiquen esa degradacion.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, por lo que no existe validacion comunitaria ni evidencia independiente de su comportamiento.
- La configuracion recomendada depende de una build concreta de `llama.cpp` (b13435+) y de flags especificos (`-cmoe`, `--moe-cache-mib`, `--spec-type draft-mtp`); versiones anteriores pueden no soportar estas opciones.
- El rendimiento reportado (23,5 tok/s) se midio en una RTX 3050 Ti Laptop con `k=8` expertos activos y contexto de 16.384; en contextos mayores o con menos VRAM libre el throughput caera.
- Riesgo de spill WDDM a RAM del sistema si no se mantienen 350-400 MiB de VRAM libres, con impacto severo en latencia.
- No se dispone de informacion sobre sesgos, idiomas soportados ni capacidades de tool calling del modelo base en la documentacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad del modelo cuantizado.
- El campo de pipeline aparece como "no disponible", por lo que no se declara una tarea concreta en la ficha de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/DrackonKnight/Qwen4-35B-A3B-Hybrid-IQ2_XXS-IQ3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de launchers y benchmarks: https://github.com/DrackonKnight/edge-moe-speed-builds
- Repositorio de continuidad KV y MFlashKV: https://github.com/DrackonKnight/Omega-Continuity
