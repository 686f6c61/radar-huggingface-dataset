# BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw

## Resumen

Qwen4-35B-A3B-EXL3-4bpw es una cuantizacion de 4 bits por peso (4.00 bpw, codebook `mul1`) del modelo oficial Qwen/Qwen4-35B-A3B, publicada por el usuario BobClawblaw. El modelo base es un transformer MoE multimodal (image-text-to-text) de Qwen, con 32.742.714.003 parametros totales segun los safetensors del repo, del que solo se cuantizan las matrices de expertos enrutados; el resto de pesos (backbone, vision tower, MTP, embeddings, `lm_head`) se conserva en BF16/F32 sin perdida. El objetivo de esta build es servir el modelo completo en una unica GPU de consumo NVIDIA RTX 5090 (32 GB, `sm_120`) mediante el runtime CUDA propietario TensorFold, manteniendo el contexto nativo de 262.144 tokens en KV BF16.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion selectiva (solo expertos MoE en EXL3, backbone intacto, tabla PLE en FP8 mapeada en RAM) que reduce el peso en GPU a 23,15-23,27 GiB frente a los 105,87 GiB del BF16 original; por otro, demuestra que la degradacion de calidad medida con perplexity y divergencia KL es marginal (WikiText-2 pasa de 7,4817 a 7,4741, un -0,10%). El autor publica ademas telemetria reproducible con un harness propio y comparativas token a token contra el modelo BF16 de referencia.

No se trata de un modelo nuevo ni de un fine-tune, sino de un artefacto de despliegue: hereda arquitectura, capacidades y licencia Apache-2.0 del Qwen4-35B-A3B original. Cualquier evaluacion de capacidades debe remitirse al modelo base; esta ficha recoge lo que la model card documenta explicitamente y marca como no disponible todo lo que no aparece en ella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con Gated DeltaNet, atencion QSA, hyper-connections y MTP embebido |
| Parametros totales | 32.742.714.003 (segun safetensors del repo) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, pero la model card no lo confirma) |
| Longitud de contexto | 262.144 tokens (KV BF16 nativo) |
| Tipos de cuantizacion | EXL3 4.00 bpw codebook `mul1` en expertos enrutados; backbone/vision/MTP en BF16/F32 sin perdida; tabla PLE en FP8 E4M3 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors (3 shards de expertos + `backbone-bf16.safetensors` + 5 shards PLE FP8) |

Datos adicionales de despliegue: tamano del repo 45,1 GB; peso en disco 41,91 GiB; pesos en GPU 23,15-23,27 GiB; tabla PLE 19,4 GiB mapeada en RAM de host (0 GiB de VRAM).

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 40 capas transformer y 256 expertos por capa en las capas enrutadas (30.720 matrices de expertos en total, 3 por experto y capa). La model card menciona componentes especificos: Gated DeltaNet, atencion QSA, hyper-connections, shared experts, una vision tower de 27 capas (333 tensores) y un modulo MTP (Multi-Token Prediction) embebido de 31 tensores que actua como decodificador especulativo sin perdida. La tabla PLE (N-Gram Table) se distribuye en 128 shards.

El proceso de cuantizacion aplica EXL3 a 4.00 bpw con codebook `mul1` exclusivamente sobre las matrices de expertos enrutados, calibrando con 250 muestras de 2048 tokens y Hessians por capa. El backbone, la vision tower, las normas, embeddings, `lm_head`, shared experts y MTP se copian bit a bit en BF16/F32. La tabla PLE se convierte a FP8 E4M3 con `weight_scale=0.00512695` y se mapea en RAM del host para no consumir VRAM. No se documenta en la informacion disponible ningun entrenamiento adicional, RLHF ni DPO: es una conversion de pesos, no un fine-tune.

La innovacion tecnica destacable es la combinacion de cuantizacion selectiva (solo expertos), preservacion exacta del backbone y decodificacion especulativa en dos modos: MTP interno (sin perdida) y DFlash2 externo opcional. El autor reporta fidelidad de calibracion por capa con similitud coseno media de 0,999834, SQNR medio de 50,35 dB y error relativo Frobenius medio del 1,22% sobre las 30.720 matrices de expertos.

## Capacidades

- Generacion de texto y razonamiento: la model card verifica 10/10 en un test de compuertas logicas con thinking off y 10/10 con thinking on.
- Modo thinking: el modelo base expone un modo de razonamiento explicito (etiquetas think), verificado en ambos modos por el harness del autor.
- Vision: pipeline `image-text-to-text` con vision tower de 27 capas; el autor verifica 6/6 checks de vision con `--vision` activado.
- Tool calling y salida estructurada: 18/18 en structured output (12/12 de paridad) y 5/5 en tool calling, segun el harness.
- Decodificacion especulativa: MTP interno sin perdida y DFlash2 externo opcional, ambos con paridad exacta token a token (4/4 en la suite de 4 prompts).
- Contexto largo: soporte nativo de 262.144 tokens con KV en BF16.
- Capacidades multilingues: no disponible (la model card no detalla idiomas).
- Capacidades de agente multi-paso: no documentadas explicitamente; el tool calling verificado es la unica evidencia directa.

## Casos de uso

- Asistente de codigo en local con contexto largo: con 262.144 tokens de ventana y tool calling verificado, el modelo puede mantener repositorios enteros en contexto y emitir llamadas a herramientas en un flujo de edicion asistida, sin depender de API externa.
- Analisis de documentos extensos con imagenes: el pipeline image-text-to-text permite procesar PDFs escaneados, diagramas o capturas junto a texto largo, aprovechando la vision tower y el contexto completo en una sola pasada.
- Atencion al cliente multi-turno: el contexto de 262K permite conservar historiales largos y documentacion de producto; el modo thinking ayuda en consultas que requieren razonamiento sobre politicas, y el tool calling permite consultar sistemas internos.
- Razonamiento y resolucion de problemas con traza: el modo thinking verificado (10/10 en compuertas logicas) lo hace adecuado para tareas de diagnostico, planificacion y verificacion paso a paso donde se necesita auditar el razonamiento.
- Despliegue en estacion de trabajo con una sola GPU: al ocupar 23,15-23,27 GiB en una RTX 5090, encaja en un equipo personal para prototipado, generacion de codigo, resumen y analisis sin infraestructura de servidor.
- Pipeline de extraccion estructurada: la salida estructurada 18/18 permite usarlo como extractor JSON fiable en procesos ETL, clasificacion de tickets o normalizacion de datos, con salida validable por esquema.
- Evaluacion comparativa de cuantizaciones: el artefacto incluye telemetria reproducible (KL, perplexity, paridad greedy) que sirve para estudiar el impacto de EXL3 4bpw en modelos MoE antes de adoptarlo en produccion.

## Benchmarks y rendimiento

Calidad frente a BF16 original (WikiText-2, 100 x 2048 = 204.800 tokens, logits completos):

| Metrica | BF16 original | EXL3 4bpw + FP8 PLE | Delta |
|---|---:|---:|---:|
| Perplexity WikiText-2 | 7,4817 | 7,4741 | -0,0076 (-0,10%) |
| Ground-truth en top-1 | 56,50% | 56,52% | +0,02 pp |
| Ground-truth en top-5 | 79,50% | 79,50% | 0,00 pp |
| Concordancia greedy top-1 | — | 92,18% exacta | — |
| KL medio (EXL3 vs BF16) | — | 0,0393 (mediana 0,0128; p90 0,0849) | — |

Rendimiento en 1x RTX 5090 (32 GB, contexto 262.144 BF16 + vision, 1 stream):

| Prueba | MTP interno (23,15 GiB) | DFlash2 externo (23,27 GiB) |
|---|---|---|
| Compuertas logicas, thinking off | 10/10, 290,3 tok/s | 10/10, 366,6 tok/s (pico 516,4) |
| Compuertas logicas, thinking on | 10/10, 276,6 tok/s | 10/10, 399,9 tok/s (pico 512,2) |
| Vision (6 checks) | 6/6, 66,7 tok/s | 6/6, 153,7 tok/s |
| Salida estructurada / tool calling | 18/18 (12/12 paridad) / 5/5 | 18/18 (12/12 paridad) / 5/5 |
| Suite especulativa 4 prompts (256 tok) | 208,1 vs 152,3 tok/s (1,37x) | 181,8 vs 152,8 tok/s (1,19x) |
| Stream 262K / VRAM idle / arranque en frio | 6,58 GiB / 24,55 GiB / 45,1 s | 6,01 GiB / 24,59 GiB / 40,1 s |

Fidelidad de calibracion por capa (250 x 2048, 40 capas, 30.720 matrices): similitud coseno media 0,999834 (rango 0,000035-0,000305 de error), SQNR medio 50,35 dB (42,25-75,60 dB), error Frobenius relativo medio 1,22% (0,44-2,97%), `proxy_err` por experto medio 0,00245 (0,00024-0,00434).

## Requisitos de hardware

- VRAM para inferencia: 23,15-23,27 GiB de pesos en GPU, mas 6,01-6,58 GiB de KV en contexto 262K; idle medido en 24,55-24,59 GiB. La tabla PLE (19,4 GiB) reside en RAM de host, no en VRAM.
- GPU objetivo: una NVIDIA RTX 5090 de 32 GB (`sm_120`). Es el unico hardware verificado en la model card.
- GPU recomendadas: RTX 5090 (verificada). Otras GPU con 32 GB o mas (A100 40/80 GB, H100) no estan verificadas en la informacion disponible; el runtime TensorFold EXL3 es una rama CUDA especifica de este autor.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB. En GPU de 24 GB no cabe con contexto completo segun los pesos y KV medidos.
- Opciones de despliegue: TensorFold (rama CUDA EXL3 `qwen4-35b-5090-exl3`), con soporte de `--vision` y decodificacion especulativa MTP/DFlash2. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 276,6-399,9 tok/s en generacion de texto segun modo de drafting y thinking; 66,7-153,7 tok/s con vision; arranque en frio de 40,1-45,1 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4bpw (este) | 32,74B totales | 262.144 | EXL3 4bpw + BF16 backbone + FP8 PLE | Apache-2.0 | Hugging Face, runtime TensorFold |
| Qwen/Qwen4-35B-A3B (BF16 original) | 32,74B totales | 262.144 | BF16/F32 (105,87 GiB) | Apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no incluye comparativas con modelos de otros autores; la unica referencia cuantitativa es contra el BF16 original del que deriva. Cualquier comparacion con alternativas de la misma categoria (otros MoE multimodales de ~35B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no documentados en la model card; se heredan los del modelo base Qwen4-35B-A3B, no evaluados aqui.
- Alucinacion: no se reportan evaluaciones de factualidad ni de tasa de alucinacion; la paridad con BF16 (92,18% de concordancia greedy) no implica ausencia de alucinaciones.
- Dependencia de hardware y runtime: el artefacto esta construido para TensorFold en RTX 5090 (`sm_120`); no hay evidencia de que funcione en otros runtimes o GPU sin conversion adicional.
- Contexto e idioma: el contexto de 262K esta verificado con KV BF16, pero no se documentan pruebas de recuperacion en el extremo de la ventana ni idiomas soportados.
- Licencia: Apache-2.0 heredada; el uso comercial esta permitido por la licencia, pero deben revisarse los terminos upstream en `README.upstream.md` y `LICENSE`.
- Madurez del artefacto: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia; es una publicacion reciente sin validacion de la comunidad.
- Reproducibilidad: las metricas provienen del harness del propio autor; no hay evaluaciones independientes de terceros.
- Cuantizacion selectiva: la calidad medida es muy cercana a BF16 en WikiText-2, pero la KL es mayor en tokens donde el BF16 es poco confiado (KL medio 0,06609 en el tramo de probabilidad [0,00, 0,25)), lo que puede afectar a tareas de alta entropia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Recipe y guia de serving: https://github.com/BobClawblaw/qwen4-35b-a3b-exl3-5090
- Rama TensorFold CUDA EXL3: https://github.com/BobClawblaw/TensorFold/tree/qwen4-35b-5090-exl3
- Telemetria del recipe-harness: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-a3b-exl3-5090/
