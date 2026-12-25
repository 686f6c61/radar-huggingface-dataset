# Joakimpalm-Zen/Inkling-2-Mini-selective-Q4_K-expNVFP4-GGUF

## Resumen

Inkling-2-Mini-selective-Q4_K-expNVFP4-GGUF es una cuantizacion GGUF de precision selectiva del modelo Inkling 2 Mini de Thinking Machines Lab, un MoE con bucle de 26.070.391.296 parametros y 24 capas (48 aplicaciones, capas 6 a 17 repetidas 3 veces, 128 expertos, 8 activos) segun los metadatos del Hub. La cuantizacion la publica el usuario Joakimpalm-Zen y esta pensada para servirse con el Xyntetik Runner (v1.23.0 o superior en CUDA/CPU; v1.29.0 o superior para Metal 4 residente en Apple Silicon), aunque tambien carga en llama.cpp (verificado en build b344b48).

El archivo mide 14,89 GB (14.887.162.944 bytes) y su rasgo diferenciador frente a cuantizaciones mixtas de la clase de 14 GB es que conserva las 40 pilas de expertos NVFP4 del publicador byte a byte y convierte las 8 pilas finales en BF16 (blk.20 a blk.23) a NVFP4, logrando 48/48 pilas de expertos uniformes en NVFP4. Para compensar el peso dentro del presupuesto de 14,89 GB, `token_embd.weight`, `attn_v.weight` y los `attn_output.weight` de frontera de blk.0 y blk.23 se cuantizan a Q6_K (27 tensores). La licencia declarada es Apache 2.0.

Su relevancia ahora es practica: permite ejecutar el modelo completo en una GPU CUDA de 16 GB con decodificacion residente de 48 aplicaciones y CUDA Graph, manteniendo una fidelidad medida frente a la referencia float32 del publicador (KLD medio de 0,02322 en texto crudo y 0,01396 en chat en ruta CPU; 0,02361 y 0,01295 en ruta CUDA). Es, por tanto, un artefacto de despliegue de bajo nivel mas que un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped MoE), 24 capas y 48 aplicaciones; capas 6 a 17 repetidas 3 veces; 128 expertos con 8 activos |
| Parametros totales | 26.070.391.296 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el codigo de ejemplo de Runner usa `-c 4096` y `-c 32768`) |
| Tipos de cuantizacion | GGUF selectivo: 48/48 pilas de expertos en NVFP4; 27 tensores Q6_K (`token_embd.weight`, `attn_v.weight`, `attn_output.weight` de blk.0 y blk.23); `output.weight` y el resto segun el plan de tipos (`plan.json`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Inkling-2-Mini-selective-q4_k-expnvfp4.gguf`) |
| Tamano del archivo | 14.887.162.944 bytes (14,89 GB) |
| Modelo base | thinkingmachines/Inkling-2-Mini (commit `b85c3cfa615f`, via unsloth/Inkling-2-Mini-GGUF `45fd08764f2b`, `UD-Q8_K_XL`) |
| Matriz de importancia | 308K tokens (`--imatrix`) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE con bucle: 24 capas que generan 48 aplicaciones, porque las capas 6 a 17 se ejecutan tres veces, con 128 expertos por capa y 8 activos. El archivo GGUF mantiene todas las pilas de expertos en NVFP4 de forma uniforme, lo que permite al Runner ejecutar el paso de decodificacion residente de 48 aplicaciones en CUDA, CUDA Graph y el prefill con `mpp::tensor_ops` de Metal 4 sin despacho por operacion desde host. La cuantizacion se genero con `--rewrite --type-plan --type-plan-strict --imatrix` del Runner en el commit `265a288d` (binario con sha256 `58e71197...`), partiendo de la copia bit-exacta `UD-Q8_K_XL` del checkpoint del publicador y usando una matriz de importancia de 308K tokens.

La fidelidad declarada frente a la referencia float32 del publicador (script `scripts/gold-logits.py`, 1.991 posiciones por corpus, top 20) cumple el umbral interno (`mean KLD <= 0.05`, `top-1 margin-qualified >= 97%`) en las cuatro evaluaciones: en ruta CPU vectorizada (`--gpu off`, 12 hilos) se obtienen 0,02322 de KLD medio y 99,07% de top-1 en texto crudo, y 0,01396 con 99,43% en chat; en ruta CUDA residente (`RUNNER_INKLING2_CUDA=1 -c 4096 -b 64`, todo en dispositivo, `step=on`) se obtienen 0,02361 y 98,94% en texto crudo, y 0,01295 y 99,38% en chat. En Apple M5 con Metal 4 la ruta residente coincide con la ruta CPU en 511/511 predicciones top-1 (100,00%), con KLD medio de 2,55e-12 y maximo de 4,98e-11. No se proporcionan datos sobre el entrenamiento del modelo original (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional (el archivo esta etiquetado como `conversational` y `text-generation`).
- Ejecucion de MoE con bucle de 48 aplicaciones y decodificacion residente en GPU (`step=on`, CUDA Graph).
- Tool calling y protocolos de herramientas: comprobacion en vivo en Metal 4 con `scripts/tool-protocol-check.py`, casos A, B y C en modo con buffer y streaming, resultado PASS (6/6).
- Contrato de servidor compatible con endpoints: `chat`, `stream`, `json_schema`, `tool_call`, contrato de error 400 en `/v1/embeddings` y concurrencia de 2 slots con `RUNNER_GPU_FALLBACK=fail`, todo en estado PASS.
- Generacion determinista: comprobacion CLI con greedy (`-c 4096 --gpu auto -b 256 --temp 0 -s 1 -n 64`) produce 408 bytes con `output_sha256` `1e47069dff568993cb019315635fc0ae2aa5bc0b9ef5b259afd985c7c15bc143`.
- Compatibilidad de carga con llama.cpp (verificado en build b344b48).
- Etiquetas think: el modelo base pertenece a la familia Inkling 2 con bucle; la model card de esta cuantizacion no documenta modo de razonamiento explicito ni plantilla de chat propia (la plantilla, `tokenizer.chat_template` de 6.868 bytes con sha256 `53a9035f32559457...`, es byte-identica a la del `UD-Q8_K_XL` validado).
- Idiomas soportados: no disponible.

## Casos de uso

- Despliegue en una GPU CUDA de 16 GB: el archivo cabe completo en tarjeta con `-c 32768 --kv q8 --kv-ring on -b 256`, lo que permite servir el MoE de 48 aplicaciones en un solo dispositivo sin particionar expertos; util para entornos con una unica GPU de gama media con VRAM amplia.
- Inferencia local en Apple Silicon: en M5 con Metal 4 la ruta residente reproduce exactamente (511/511) la ruta CPU, lo que habilita ejecucion en portatiles Apple sin dependencia de nube y con resultados deterministas.
- Servidor compatible con API de chat y streaming: el archivo pasa el contrato de servidor (`chat`, `stream`, `json_schema`, `tool_call`, `/v1/embeddings` con 400 esperado), por lo que se puede exponer como backend de una aplicacion conversacional con salida JSON estructurada.
- Integracion con agentes que usan herramientas: los casos A, B y C del protocolo de herramientas (buffered y streaming) pasan, de modo que el modelo puede encadenar llamadas a funciones en flujos multi-paso con esquema compacto.
- Evaluacion y experimentacion con cuantizacion selectiva: al conservar las 40 pilas NVFP4 del publicador y reconvertir las 8 finales de BF16 a NVFP4, sirve como referencia para estudiar el efecto de la uniformidad NVFP4 frente a cuantizaciones mixtas IQ3_XXS/IQ4_NL en la misma clase de 14 GB.
- Ejecucion en llama.cpp sobre CPU con 12 hilos: la ruta CPU vectorizada mantiene 0,02322 de KLD medio y 99,07% de top-1 en texto crudo, suficiente para pruebas de regresion y validacion de plantillas de chat en maquinas sin GPU.
- Generacion determinista reproducible en CI: la comprobacion greedy de 64 tokens con semilla fija produce un sha256 estable, lo que permite usarlo como prueba de humo de despliegue en pipelines de integracion continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se documentan metricas de fidelidad de cuantizacion frente a la referencia float32 del publicador:

| Evaluacion | Ruta CPU vectorizada (`--gpu off`, 12 hilos) | Ruta CUDA residente (`-c 4096 -b 64`, `step=on`) |
|---|---|---|
| Texto crudo, KLD medio | 0,02322 | 0,02361 |
| Texto crudo, top-1 margin-qualified | 99,07% | 98,94% |
| Chat, KLD medio | 0,01396 | 0,01295 |
| Chat, top-1 margin-qualified | 99,43% | 99,38% |

| Evaluacion | Metal 4 residente (Apple M5) |
|---|---|
| Top-1 frente a ruta CPU | 511/511 (100,00%) |
| KLD medio | 2,55e-12 |
| KLD maximo | 4,98e-11 |

Metodologia: `scripts/gold-logits.py`, 1.991 posiciones por corpus, comparacion de top 20, commit `265a288d` del Runner, binario con sha256 `58e71197...`.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 14,89 GB; la model card indica que cabe completo en una GPU CUDA de 16 GB con `-c 32768 --kv q8 --kv-ring on -b 256`.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; la model card cita una GPU CUDA de 16 GB como minimo practico para ejecucion residente y Apple Silicon con Metal 4 (verificado en Apple M5).
- Cabe en GPU de consumo: si, en tarjetas CUDA de 16 GB o mas de VRAM; no se detallan restricciones de compute capability.
- Opciones de despliegue: Xyntetik Runner 1.23.0 o superior en CUDA/CPU; Xyntetik Runner 1.29.0 o superior (PR #1276, commit `265a288d`) para Metal 4 residente en Apple Silicon; llama.cpp desde la build b344b48; servidor con contrato compatible con endpoints (`chat`, `stream`, `json_schema`, `tool_call`).
- Latencia y throughput: no disponibles en la informacion proporcionada. En los ejemplos se mencionan `-b 256` y `-b 64` como tamanos de lote, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-selective-Q4_K-expNVFP4-GGUF (este) | 26,07B (MoE con bucle, 128 expertos, 8 activos) | no disponible | GGUF selectiva de 14,89 GB; 48/48 pilas NVFP4; 27 tensores Q6_K | Apache 2.0 | Requiere Runner para la ruta residente de 48 aplicaciones; carga en llama.cpp |
| Hermano mixto IQ3_XXS / IQ4_NL de la misma clase de 14 GB | 26,07B segun el modelo base | no disponible | GGUF mixta IQ3_XXS / IQ4_NL | Apache 2.0 (heredada del base) | Citado en la model card como alternativa de la misma clase; no conserva todas las pilas NVFP4 |
| unsloth/Inkling-2-Mini-GGUF (`UD-Q8_K_XL`) | 26,07B | no disponible | GGUF Q8_K_XL, mayor que 14 GB | Apache 2.0 (heredada del base) | Fuente bit-exacta usada para generar esta cuantizacion; mayor calidad, mayor tamano |
| thinkingmachines/Inkling-2-Mini (base, `b85c3cfa615f`) | 26,07B | no disponible | Pesos originales (no GGUF) | Apache 2.0 | Publicador; referencia float32 usada en la evaluacion de fidelidad |

## Limitaciones y advertencias

- Artefacto de cuantizacion, no modelo nuevo: cualquier limitacion del modelo base Thinking Machines Inkling 2 Mini aplica aqui; esta ficha no documenta sesgos, alucinacion ni calidad de razonamiento del base.
- El archivo sacrifica precision en capas concretas: `token_embd.weight`, `attn_v.weight` y los `attn_output.weight` de blk.0 y blk.23 se bajan a Q6_K para encajar en 14,89 GB, lo que puede afectar a tareas sensibles a la capa de entrada/salida.
- La degradacion medida es pequena pero no nula: KLD medio de hasta 0,02361 en CUDA o 0,02322 en CPU y top-1 en el rango 98,94%-99,43% frente a la referencia float32, de modo que no es equivalente al `UD-Q8_K_XL`.
- Ruta residente de 48 aplicaciones ligada al Runner: la optimizacion completa (`step=on`, CUDA Graph, 48 pilas NVFP4) solo se aprovecha con Xyntetik Runner 1.23.0+; en llama.cpp el archivo carga pero no se describe ese camino de ejecucion.
- Metal 4 residente requiere Runner 1.29.0+ (PR #1276); versiones anteriores no lo cubren.
- Repositorio recien creado: 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- Idiomas y longitud de contexto no declarados: no hay garantia documentada de cobertura multilingue ni de ventana maxima mas alla de los ejemplos `-c 4096` y `-c 32768` usados en las pruebas.
- Licencia Apache 2.0: permite uso comercial con atribucion y avisos, pero no se incluye en la informacion proporcionada ningun aviso adicional del publicador del modelo base.
- No hay benchmarks de tareas (MMLU, codigo, matematicas) ni cifras de latencia o throughput: no debe asumirse rendimiento comparable al base sin medirlo.

## Enlaces

- Hugging Face: https://huggingface.co/Joakimpalm-Zen/Inkling-2-Mini-selective-Q4_K-expNVFP4-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Conversion GGUF del base: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Xyntetik Runner (repositorio): https://github.com/Joakimpalm-Zen/xyntetik-runner
- Documentacion de modelos y conversion del Runner: https://github.com/Joakimpalm-Zen/xyntetik-runner#models-and-conversion
- PR #1276 del Runner (Metal 4 residente): https://github.com/Joakimpalm-Zen/xyntetik-runner/pull/1276
- Resultados de la comunidad: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/community-results.md
- Solicitud de modelos: https://github.com/Joakimpalm-Zen/xyntetik-runner/issues/new?template=model_request.yml
- Informe de resultados: https://github.com/Joakimpalm-Zen/xyntetik-runner/issues/new?template=result_report.yml
- Coleccion Runner Releases: https://huggingface.co/collections/Joakimpalm-Zen/runner-releases-6aa98baaed03bba0e8a561ae
- Coleccion Pruning and Quantization Frontiers: https://huggingface.co/collections/Joakimpalm-Zen/xyntetik-research-pruning-and-quantization-frontiers-6aa98badc3307048c060ebe2
- Todos los archivos del autor: https://huggingface.co/Joakimpalm-Zen
- Evidencia en el repo: `Inkling-2-Mini-selective-q4_k-expnvfp4.gguf.quant.json`, `plan.json`, `SHA256SUMS`
