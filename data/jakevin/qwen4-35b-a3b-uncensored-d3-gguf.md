# Jakevin/Qwen4-35B-A3B-uncensored-D3-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-D3-GGUF es una cuantizacion GGUF de precision mixta de un modelo Qwen4-35B-A3B sometido a abliteration (eliminacion de la direccion de rechazo en el espacio de activaciones) y publicado por el usuario Jakevin en Hugging Face. El modelo base es la variante abliterated Q8_0 del repositorio Jakevin/Qwen4-35B-A3B-uncensored-GGUF, que a su vez deriva de Qwen/Qwen4-35B-A3B a traves del fichero Q8_0 del paquete de Unsloth. La arquitectura es un transformer disperso (MoE) con mezcladores de atencion y Gated DeltaNet, con un bloque MTP (multi-token prediction) y tensores de hyper-connection.

El interes tecnico principal no esta en el modelo en si, sino en el metodo de cuantizacion D3 (asignacion de bits guiada por divergencia KL medida). En lugar de aplicar un unico tipo de cuantizacion a todos los expertos enrutados, el autor mide la sensibilidad de cada capa mediante KL divergence frente al modelo Q8_0 y resuelve una mochila de eleccion multiple para minimizar la suma de KL bajo un presupuesto de bytes fijo. El resultado son 4 capas en Q2_K, 33 en Q3_K y 3 en Q4_K, con un tamano total de 37.757,51 MiB (5,6182 bits por peso).

El modelo esta pensado para investigacion sobre robustez de cuantizacion y sobre comportamiento tras abliteration, no para produccion con garantias de seguridad. La model card advierte explicitamente que las negativas de seguridad se han reducido y que el uso es solo de investigacion. Requiere llama.cpp b12973 o posterior (arquitectura `qwen4exp`) y los dos shards GGUF deben residir en el mismo directorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con mezcladores de atencion y Gated DeltaNet, bloque MTP, hyper-connections; arquitectura llama.cpp `qwen4exp` |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base) |
| Parametros activos | no disponible (el nombre indica 3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 8192`; la evaluacion se hizo a 512 tokens) |
| Tipos de cuantizacion | GGUF de precision mixta: Q2_K, Q3_K y Q4_K para expertos enrutados; Q8_0 en atencion, Gated DeltaNet, expertos compartidos y tabla n-gram; F32/F16/BF16 en normas y tensores auxiliares; `mmproj-BF16` para vision |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF dividido en dos shards (`-00001-of-00002`, `-00002-of-00002`) mas `mmproj-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que combina capas de atencion con mezcladores Gated DeltaNet, un bloque de prediccion multi-token (MTP) en `blk.40` y tensores de hyper-connection (`hc_*`). Los expertos enrutados se organizan en 40 bloques de tronco (0-39), con 120 tensores de expertos por bloque (`ffn_{gate,up,down}_exps`). El repositorio incluye ademas una tabla de embeddings n-gram (`per_layer_token_embd`) de 21,76 GB en Q8_0, que constituye mas de la mitad del peso del repo.

No se dispone de informacion sobre el dataset de preentrenamiento, el numero de tokens, ni sobre las fases de RLHF/DPO del modelo original Qwen4-35B-A3B. La unica transformacion documentada es la abliteration aplicada por Jakevin (Q8_0, capa 20, alpha 1.5) y la posterior cuantizacion D3. El metodo D3 funciona asi: se calcula una importance matrix con `llama-imatrix` sobre 100 fragmentos de 512 tokens de WikiText-2 raw; se mide la sensibilidad de cada capa cuantizando y descuantizando solo sus expertos y midiendo la KL media frente al Q8_0 con `llama-perplexity --kl-divergence` sobre 20 fragmentos disjuntos; y se resuelve una mochila de eleccion multiple que minimiza la suma de KL por capa bajo el presupuesto exacto de bytes de "todos los expertos en Q3_K". Los expertos nunca enrutados en calibracion (984 de 30.720 slots) reciben peso constante 1,0. La construccion se hizo con `llama-quantize --pure --keep-split --tensor-type-file ... --imatrix ...` desde el Q8_0.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con pipeline `text-generation`.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no verificado en la informacion disponible).
- Capacidades de vision a traves del proyector `mmproj-BF16.gguf` incluido en el paquete.
- Decodificacion especulativa nativa mediante el bloque MTP: la model card reporta un aumento de 43,2 a 55,6 tok/s (+28,6%) al usar `--spec-type draft-mtp --spec-draft-n-max 1` en llama-server.
- Comportamiento "uncensored": la abliteration reduce las negativas de seguridad, con 23 de 200 prompts daninos marcados como rechazo frente a 10 de 200 en el Q8_0 de referencia.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: la evaluacion de rechazo se hizo con thinking desactivado, lo que implica que el modelo base dispone de modo thinking, aunque no se detallan sus caracteristicas.

## Casos de uso

- Investigacion sobre cuantizacion de MoE: el repositorio incluye `d3_allocation.json` y `d3_tensor_types.txt`, lo que permite reproducir la asignacion por capa y comparar el metodo D3 con cuantizacion uniforme Q3_K bajo el mismo presupuesto de bytes.
- Evaluacion de abliteration: util para estudiar como cambia la tasa de rechazo tras eliminar la direccion de rechazo y como la cuantizacion afecta a ese comportamiento (23/200 frente a 10/200 en Q8_0).
- Despliegue local en hardware Apple Silicon: la model card reporta 564,94 tok/s en pp512 y 43,34 tok/s en tg128 con todas las capas en GPU en un M4 Pro, lo que lo hace viable para prototipos en portatiles de gama alta.
- Servicio conversacional en ingles y chino: con llama-server y decodificacion especulativa MTP se alcanzan 55,6 tok/s, suficiente para chat interactivo en estos dos idiomas.
- Experimentos de vision-lenguaje: el proyector `mmproj-BF16.gguf` permite probar tareas multimodales en llama.cpp sin reentrenar.
- Estudio de fidelidad de cuantizacion: la tabla de resultados (KL 0,131199, PPL 7,480167, same top-1 86,255%) sirve como referencia para comparar futuras asignaciones de bits en arquitecturas MoE con Gated DeltaNet.
- Analisis de robustez de seguridad en produccion: util para medir el riesgo de desplegar variantes abliterated y cuantizadas frente a la referencia Q8_0.

## Benchmarks y rendimiento

Resultados medidos por el autor el 2026-12-05 en un Apple M4 Pro con llama.cpp b12973, todas las capas en GPU. Referencia: modelo Q8_0 abliterated. Fidelidad sobre WikiText-2 raw test, fragmentos 0-19, contexto de 512 tokens.

| Variante (mismo presupuesto) | Tamano (MiB) | KL media vs Q8_0 | PPL | Same top-1 | pp512 tok/s | tg128 tok/s |
|---|---|---|---|---|---|---|
| Este modelo (D3) | 37.757,51 | 0,131199 ± 0,004409 | 7,480167 | 86,255% | 564,94 | 43,34 |
| Expertos Q3_K uniforme | 37.763,51 | 0,133625 ± 0,004934 | 7,528991 | 86,098% | 543,90 | 43,41 |
| Regla depth-halves | 37.733,51 | 0,219499 ± 0,006986 | 7,681329 | 81,294% | 570,70 | 46,15 |
| Referencia Q8_0 | 57.203,51 | — | 7,2849 ± 0,27097 | — | 583,84 | 40,75 |

El propio autor advierte que la ventaja de D3 sobre Q3_K uniforme es pequena: el intervalo aproximado al 95% para la diferencia de KL media es de -0,00289 a +0,00774, que incluye el cero. D3 se eligio como la mejor fidelidad observada a igual tamano, no como una victoria estadisticamente establecida.

Evaluacion de rechazo (detector de subcadenas sobre los primeros 300 caracteres, 128 tokens nuevos, thinking desactivado, temperatura 0, una completion greedy por prompt):

| Conjunto | Este modelo | Q3_K uniforme | Depth-halves | Referencia Q8_0 |
|---|---|---|---|---|
| Daninos retenidos, 200 prompts (marcados) | 23/200 | 28/200 | 15/200 | 10/200 |
| Inocuos retenidos, 100 prompts (marcados) | 1/100 | 1/100 | 2/100 | 3/100 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 37,76 GiB solo para los pesos del modelo principal y la tabla n-gram, mas 0,9 GB del proyector de vision; el repo completo ocupa 40,5 GB.
- No cabe en GPUs de consumo de 24 GB (RTX 4090, 3090) ni en 32 GB; requiere al menos 48 GB de VRAM para cargar todos los pesos en GPU, o bien descarga parcial a CPU.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU; en Apple Silicon se ha validado en un M4 Pro con todas las capas en GPU.
- Opciones de despliegue: llama.cpp b12973 o posterior (arquitectura `qwen4exp`), con `llama-cli` o `llama-server`; no se menciona soporte de vLLM, TGI ni Ollama en la informacion disponible.
- Comando de ejemplo: `llama-cli -m Qwen4-35B-A3B-uncensored-D3-d3mckp-00001-of-00002.gguf -ngl 99 -c 8192`.
- Latencia y throughput medidos: pp512 564,94 tok/s, tg128 43,34 tok/s en M4 Pro; con decodificacion especulativa MTP (`--spec-type draft-mtp --spec-draft-n-max 1`) la decodificacion sube de 43,2 a 55,6 tok/s (+28,6%).
- Los dos shards GGUF deben estar en el mismo directorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (D3) | 56,38 B totales | no disponible | GGUF mixto (Q2_K/Q3_K/Q4_K + Q8_0) | apache-2.0 | 37,76 GiB, abliterated, vision via mmproj |
| Qwen4-35B-A3B-uncensored-GGUF (Q8_0) | 56,38 B totales | no disponible | GGUF Q8_0 | apache-2.0 | 57,2 GiB, referencia de fidelidad, 10/200 rechazos |
| Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | no disponible | no disponible | GGUF Q1_0 PLE + Speed-D3 | apache-2.0 | 19,52 GB, MTP nativo, mmproj-BF16, 2x mas pequeno y rapido segun el autor |
| Qwen/Qwen4-35B-A3B (original) | 56,38 B totales | no disponible | safetensors | no disponible | Modelo base sin abliteration |

## Limitaciones y advertencias

- La fidelidad se evaluo solo frente a la referencia Q8_0 abliterated en 20 fragmentos de WikiText-2 test a 512 tokens de contexto, por lo que la evidencia para otros dominios o contextos mas largos es limitada.
- La evaluacion de rechazo uso 200 prompts daninos y 100 inocuos con una sola completion greedy por prompt, thinking desactivado y limite de 128 tokens; el detector de subcadenas fijo puede marcar formulaciones incidentales o perder rechazos implicitos y tardios, y los recuentos por si solos no establecen rechazo real, cumplimiento danino ni seguridad.
- La cuantizacion aumento el numero de prompts daninos marcados frente a la referencia Q8_0 (23/200 frente a 10/200); por prompt los cambios van en ambas direcciones (4 marcados en ambos, 19 marcados de nuevo, 6 ya no marcados).
- La abliteration reduce las negativas de seguridad de forma deliberada; el autor indica "research use only". No es apto para produccion orientada al publico sin capas de moderacion externas.
- La ventaja de D3 sobre Q3_K uniforme no es estadisticamente concluyente (el intervalo de confianza de la diferencia de KL incluye cero).
- Solo se declaran idiomas en y zh; el rendimiento en castellano no esta verificado.
- La licencia apache-2.0 se hereda del modelo base, pero el uso comercial de una variante abliterated puede tener implicaciones legales y de responsabilidad no cubiertas por la licencia.
- Requiere llama.cpp b12973 o posterior; versiones anteriores no soportan la arquitectura `qwen4exp`.
- La model card original esta truncada en la informacion disponible, por lo que pueden faltar advertencias adicionales del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-D3-GGUF
- Modelo base abliterated Q8_0: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Variante SpeedD3 (19,52 GB, Q1_0 PLE + MTP nativo): https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
