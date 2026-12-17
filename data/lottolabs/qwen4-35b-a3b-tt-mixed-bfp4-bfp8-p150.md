# Lottolabs/Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150

## Resumen

Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150 es un paquete de pesos pre-cuantizados de Qwen4-35B-A3B, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, desarrollado originalmente por Qwen y adaptado por Lottolabs para ejecutarse en un acelerador Tenstorrent Blackhole P150 con 32 GB de GDDR6. El objetivo es permitir la inferencia de un modelo de 35B en un unico dispositivo de 32 GB, algo inviable en BF16, mediante una mezcla de cuantizacion BFP4/BFP8 nativa de Tenstorrent y una tabla de embeddings por capa (PLE) en INT8.

El paquete se complementa con un bundle de servicio (`tt-model`) que se ejecuta con el comando `tt serve` y soporta contextos de hasta 131.072 tokens, con decodificacion especulativa MTP-1 y perfiles para 64 GB o 32 GB de RAM de host. Es relevante porque demuestra una ruta de despliegue de modelos MoE grandes sobre hardware no-GPU con cuantizacion de bajo bit y calibracion GPTQ de contexto largo.

La calidad se ha validado por coincidencia de distribucion frente a la referencia BF16 (KL enmascarada de 0,0565 y Top-1 del 93,69 % en un gate de prefill de 42K), no mediante benchmarks de tareas como AIME25 o GPQA-Diamond, que aun no se han ejecutado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) con MTP-1 (multi-token prediction) y Per-Layer Embeddings (PLE) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 131.072 tokens (131K) |
| Tipos de cuantizacion | BFP4 (expertos MoE enrutados y expertos compartidos/MTP), BFP8 (pesos densos y LM head), INT8 (tabla PLE), GPTQ con calibracion de 131K tokens |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carpeta `hf/`), `.tensorbin` TTNN TILE_LAYOUT (expertos y compartidos), tablas INT8 (PLE) |
| Tamano del repositorio | 47,7 GB (~44 GB de artefactos efectivos) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Hardware objetivo | Tenstorrent Blackhole P150 (32 GB GDDR6) |
| Revision de pesos fijada | `1b8abfb911113d1b9132de04472415a13f3b0a62` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de Qwen4 con 35B de parametros totales y 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamano equivalente. Sobre esa base, Lottolabs aplica una cuantizacion mixta orientada a Tenstorrent: los pesos densos no-MoE, el LM head y el drafter MTP-1 se cargan en dispositivo como BFP8; los expertos MoE enrutados y los expertos compartidos/MTP se cuantizan a BFP4 nativo con GPTQ calibrado sobre 131K tokens (64 x 2.048), con `damp=0.01`, `blocksize=128`, `act_order=True` y `clip_search=2`. La tabla PLE (Per-Layer Embedding) se cuantiza a INT8 y reside en RAM de host o en mmap sobre NVMe.

Los artefactos se organizan en tres directorios: `hf/` (~6,86 GiB) con pesos densos, LM head, drafter MTP-1, tokenizer y configuraciones; `experts_bfp4_gptq_131k/` (~17,1 GiB) con los expertos MoE enrutados; y `ple_int8/` (~20,8 GiB) con la tabla PLE. Ademas, la revision `r7` anade `shared_bfp4_gptq_131k/` con 80 ficheros `.tensorbin` (40 capas x gate_up y down compartidos, 67,53 MiB en total) calibrados con el mismo corpus balanceado. La regeneracion es reproducible al 99,96 %-99,9998 % de elementos, no byte a byte, por el orden de reduccion en coma flotante.

La innovacion tecnica principal es la combinacion de cuantizacion BFP4/BFP8 con GPTQ de contexto largo y decodificacion especulativa MTP-1, que logra una tasa de aceptacion del 80,21 % en la auditoria de decodificacion trazada.

## Capacidades

- Generacion de texto autoregresiva con ventana de hasta 131.072 tokens.
- Razonamiento y matematicas (heredados del modelo base Qwen4; sin benchmarks de tarea publicados en este paquete).
- Generacion de codigo (capacidad del modelo base; no verificada especificamente en este paquete).
- Decodificacion especulativa mediante drafter MTP-1 con aceptacion medida del 80,21 %.
- Recuperacion de aguja en contexto largo (needle recall) verificada a 32K, 64K y 131K.
- Modo texto unicamente: no hay soporte de vision ni audio en este paquete.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- Multilingue: no disponible (los idiomas no estan declarados en la model card).

## Casos de uso

- Procesamiento de documentos largos: con 131K tokens de contexto y needle recall verificado a 131K, el modelo puede resumir o responder preguntas sobre contratos, informes o expedientes completos sin troceado.
- Analisis de codigo en repositorios: el contexto de 131K permite cargar ficheros multiples y mantener coherencia entre modulos en tareas de revision o explicacion.
- Generacion aumentada por recuperacion (RAG) de alta ventana: al soportar 131K tokens, se pueden insertar decenas de fragmentos recuperados en un unico prompt sin reordenacion agresiva.
- Despliegue en entornos sin GPU: sobre un Blackhole P150 de 32 GB, el paquete ofrece una alternativa a GPUs de datacenter para inferencia de un MoE de 35B.
- Servicio de chat de baja concurrencia: con `max_num_seqs=1` y throughput de 92-113 tok/s en decodificacion codiciosa, es adecuado para asistentes interactivos de un solo usuario.
- Evaluacion y prototipado de cuantizacion de bajo bit: la calibracion GPTQ de 131K y los gates de KL/Top-1 publicados sirven como referencia reproducible para estudiar BFP4/BFP8 en MoE.
- Auditoria de calidad de cuantizacion: los scripts `gptq_shared_131k.py` y los manifiestos permiten reproducir y comparar calibraciones frente a la referencia BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, AIME25, GPQA-Diamond) en la informacion disponible. La model card indica explicitamente que AIME25 y GPQA-Diamond no se han ejecutado. Si se publican metricas de coincidencia de distribucion y de rendimiento del sistema:

| Metrica | Valor |
|---|---|
| Gate de prefill 42K (KL enmascarada) | 0,0565 ± 0,0188 |
| Gate de prefill 42K (Top-1) | 93,69 % ± 0,81 % |
| Gate de prefill 42K (delta PPL) | +1,24 % ± 0,74 % |
| Auditoria de decodificacion M=1 (KL enmascarada) | 0,0883 |
| Auditoria de decodificacion M=1 (Top-1) | 89,04 % (98,95 % de acuerdo con head exacto) |
| Auditoria MTP-1 verify (Top-1) | 89,14 % |
| Tasa de aceptacion MTP-1 | 80,21 % |
| Throughput greedy (decodificacion / extremo a extremo) | 113,0 / 92,0 tok/s |
| Throughput muestreo T=0,7 | 99,6 / 83,3 tok/s |
| Throughput con penalizacion | 101,7 / 87,1 tok/s |
| Needle recall 32K | PASS, 79,9 tok/s |
| Needle recall 64K | PASS, 70,2 tok/s |
| Needle recall 131K | PASS, 60,0-63,0 tok/s |

## Requisitos de hardware

- Dispositivo objetivo: un unico Tenstorrent Blackhole P150 con 32 GB de GDDR6.
- RAM de host: perfil por defecto con 64 GB; perfil `single-mmap` con 32 GB usando mmap sobre NVMe para la tabla PLE.
- Almacenamiento: ~44 GB de artefactos (47,7 GB de repositorio); con `single-mmap` se requiere espacio NVMe suficiente para la tabla PLE (~20,8 GiB).
- No cabe en GPU de consumo: el paquete esta empaquetado en formatos TTNN (`.tensorbin`, BFP4/BFP8) especificos de Tenstorrent, no en GGUF ni safetensors estandar para CUDA.
- Despliegue: mediante `tt serve` con el bundle `Lottolabs/Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: 113,0 tok/s en decodificacion codiciosa en streaming y 92,0 tok/s extremo a extremo (incluyendo TTFT para respuestas de 128 tokens); 60-80 tok/s en contextos de 32K-131K.
- Restriccion de concurrencia: `max_num_seqs=1` (una sola secuencia simultanea).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base, BF16) | 35B totales / 3B activos | no disponible en la informacion | Apache-2.0 | Hugging Face (Qwen) | Referencia de calidad; requiere ~70 GB en BF16, no cabe en P150 de 32 GB |
| Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150 (este) | 35B totales / 3B activos | 131.072 | Apache-2.0 | Hugging Face (Lottolabs) | Cuantizado BFP4/BFP8/INT8 para Blackhole P150; calidad validada por KL/Top-1, no por benchmarks de tarea |
| Alternativas MoE de ~30-35B en cuantizacion de 4 bits para GPU | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa numerica con modelos equivalentes de otros fabricantes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al derivar del modelo base Qwen4, hereda los sesgos de este, no evaluados aqui.
- Riesgo de alucinacion: no se han ejecutado benchmarks de tarea (AIME25, GPQA-Diamond) que permitan acotar la tasa de error en razonamiento; la validacion se limita a coincidencia de distribucion con BF16.
- Limitaciones de contexto: maximo 131.072 tokens; no hay prefix caching ni chunked prefill, lo que penaliza cargas con prompts repetidos o muy largos.
- Concurrencia: `max_num_seqs=1`, no apto para servicios multiusuario de alto rendimiento.
- Modalidad: solo texto; sin vision ni audio.
- Atencion: atencion densa sin QSA upstream, lo que puede afectar la eficiencia en contextos muy largos frente al modelo base.
- Licencia: Apache-2.0, permisiva para uso comercial, pero el paquete depende de `tt-metal` y del bundle `tt-model` con desviaciones respecto a la version estandar de `tt-metal`; conviene revisar esas desviaciones antes de produccion.
- Portabilidad: los pesos `.tensorbin` y la cuantizacion BFP4/BFP8 son especificos de Tenstorrent; no son directamente utilizables en GPUs NVIDIA/AMD sin reconversion.
- Reproducibilidad: la regeneracion de los ficheros GPTQ no es byte a byte identica (99,96 %-99,9998 % de elementos coincidentes) por el orden de reduccion en coma flotante; para resultados exactos hay que fijar la revision de pesos publicada.
- Idiomas: no declarados; no se puede garantizar cobertura multilingue mas alla del modelo base.

## Enlaces

- Repositorio de pesos: https://huggingface.co/Lottolabs/Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150
- Bundle de servicio: https://huggingface.co/Lottolabs/Qwen4-35B-A3B-TT-Mixed-BFP4-BFP8-P150-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
