# hostkimjang/Qwen4-35B-A3B-Heretic-MTP-KO-NVFP4

## Resumen

Qwen4-35B-A3B-Heretic-MTP-KO-NVFP4 es una variante afinada y cuantizada del modelo Qwen4-35B-A3B de Qwen (Alibaba), publicada por el usuario hostkimjang en Hugging Face. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades multimodales de imagen, texto y video, orientado a la generacion de texto, razonamiento y codigo, y modificado para eliminar los rechazos de contenido (abliteracion o "uncensoring") y para corregir la fuga de caracteres de escrituras no latinas en texto coreano.

El modelo parte de la rama abliterada synthetic0x/Qwen4-35B-A3B-Heretic y aplica una correccion V2 sobre las proyecciones densas del tronco, un parche de vocabulario (LoRA Rank-24 sobre lm_head) para evitar la contaminacion de hanzi y otras escrituras extranas en prosa coreana, y una cuantizacion NVFP4 W4A16 de los expertos enrutados mediante NVIDIA ModelOpt. Mantiene en BF16 las capas densas, el lm_head, los tensores de vision y los tensores MTP (multi-token prediction) para decodificacion especulativa.

Es relevante ahora porque combina tres tendencias tecnicas: cuantizacion de bajo nivel (NVFP4) compatible con aceleracion Marlin en A100/Hopper/Blackwell, decodificacion especulativa nativa con MTP (hasta 3.001 tokens aceptados por paso), y contexto nativo de 1.048.576 tokens. El repositorio ocupa 85,1 GB y el checkpoint declara 56.823.261.843 parametros totales en safetensors, lo que sugiere que la etiqueta "35B-A3B" del nombre no coincide con el conteo real de pesos del artefacto publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion lineal hibrida y modulo MTP; capas densas y expertos enrutados |
| Parametros totales | 56.823.261.843 (safetensors del repo); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmacion en la model card) |
| Longitud de contexto | 1.048.576 tokens (contexto nativo, segun la model card) |
| Tipos de cuantizacion | NVFP4 W4A16 (group size 16) en expertos enrutados; BF16 en capas densas, lm_head, vision y MTP; repo etiquetado como 8-bit / modelopt |
| Idiomas soportados | Coreano (ko), ingles (en) y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); existe variante GGUF en el modelo base Heretic |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con atencion lineal hibrida (aparecen tensores linear_attn.out_proj y ssm_out en la descripcion del parche V2) y un modulo de prediccion multi-token (MTP) de 31 tensores BF16 que coincide por SHA-256 con los pesos oficiales de Qwen/Qwen4-35B-A3B en el commit e45bb952 ("Update MTP weights (1207)"). Los expertos enrutados se cuantizan a W4A16 NVFP4 con group size 16 mediante nvidia-modelopt 0.48.0, mientras que las capas densas, el lm_head, los 20.5B parametros de Engram/PLE, los 333 tensores de vision y los 31 tensores MTP permanecen en BF16 (unos 63 GB en total).

El proceso de modificacion combina varias tecnicas. La abliteracion V1 parte de synthetic0x/Qwen4-35B-A3B-Heretic y la V2 aplica una proyeccion ortogonal QR en base residual FP32 exacta sobre 52 proyecciones densas del tronco (o_proj, linear_attn.out_proj, shared_expert.down_proj, capas 8-33) con scale=1.50, verificando min_subspace_cosine = 1.0000 en los 52 tensores. Ademas se fusiona una LoRA de rango 24 unicamente sobre lm_head.weight (LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA, rev 1807ec86) a escala 1.0, sin coste de inferencia, para eliminar la fuga de hanzi y otras escrituras en prosa coreana. Tambien se incorpora un parche del parser de tool calling (lookahead (?=\r?\n<parameter=|\s*$)) en encoding_qwen4.py y qwen4_detector.py para no truncar cadenas literales de cierre de parametro dentro de argumentos de herramienta. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset original de Qwen4-35B-A3B.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana nativa de 1.048.576 tokens.
- Generacion de codigo: EvalPlus HumanEval 95,1% y MBPP 92,3% en la configuracion V2 NVFP4.
- Razonamiento matematico y de sentido comun (no se aportan cifras de GSM8K ni MMLU en la informacion disponible).
- Capacidades multimodales nativas de imagen, video y texto (pipeline image-text-to-text, 333 tensores visual.* en BF16).
- Tool calling / function calling con parser corregido para argumentos que contienen cadenas de cierre de parametro literales.
- Modo thinking (etiquetas think) con hasta 1.024 tokens de razonamiento en las pruebas de throughput.
- Decodificacion especulativa MTP-3 con verificacion exacta del modelo objetivo (matematicamente sin perdida).
- Multilingue con enfasis en coreano e ingles; correccion especifica de fuga de escrituras no latinas en coreano (0,00 por 10k en KoMT 10q).
- Comportamiento "uncensored" / abliterated: reduce los rechazos de contenido respecto al modelo base.

## Casos de uso

- Generacion de codigo en produccion: el modelo alcanza 95,1% en HumanEval y 92,3% en MBPP con NVFP4, y su soporte de tool calling permite integrarlo en pipelines de CI/CD para autocompletar, revision de parches y generacion de tests.
- Atencion al cliente en coreano e ingles: la ventana de 1M tokens permite mantener historiales largos y documentos de referencia en contexto, y la correccion de fuga de escrituras evita artefactos en respuestas en coreano.
- Analisis de documentos multimodales: al aceptar imagen y texto, puede procesar capturas, diagramas o PDFs escaneados junto con instrucciones textuales en un mismo prompt.
- Agentes multi-paso: la combinacion de tool calling con parser corregido y MTP-3 (hasta 3.001 tokens aceptados por paso) reduce la latencia en bucles de agente que encadenan llamadas a herramientas.
- Asistente de investigacion en contexto largo: con 1.048.576 tokens nativos puede resumir corpus extensos, comparar articulos o responder preguntas sobre bases de codigo completas sin trocear.
- Generacion de contenido creativo sin filtros: el caracter abliterated lo hace adecuado para ficcion, guiones o divulgacion donde el modelo base rechazaria temas sensibles, siempre con supervision humana.
- Traduccion y localizacion ko-en: el parche de vocabulario y el enfasis multilingue lo orientan a tareas de traduccion tecnica y localizacion de interfaces.

## Benchmarks y rendimiento

Resultados publicados por el autor (V2 NVFP4, vLLM 0.35.0rc1, thinking=on, temp=0.0, max_tokens=4096, 2x A100-80GB PCIe, BF16 KV cache, Marlin W4A16, CUDA Graph ON, MTP-3 dinamico):

| Benchmark | V2 NVFP4 | V1 (1x A100-40GB) | Qwen3.8-Flash-Next (2x A100-80GB) |
|---|---:|---:|---:|
| EvalPlus HumanEval (Base, 164) | 95,1% (101 s, 1.372 tok/s) | 96,3% (169 s) | 93,3% (297 s) |
| EvalPlus HumanEval+ (80x extra) | 89,6% | 88,4% | 89,6% |
| EvalPlus MBPP (Base, 378) | 92,3% (419 s, 1.004 tok/s) | 91,0% (438 s) | 89,2% (735 s) |
| EvalPlus MBPP+ (35x extra) | 73,0% | 72,8% | 79,9% |
| KMMLU (100q, 5 asignaturas, 4K-cap) | 65,0% (65/100) | 64,0% | 66,0% |

Desglose KMMLU V2: IT 90%, CS 85%, Economia 65%, Derecho 60%, Historia de Corea 25%.

Throughput con MTP oficial 1207 (e45bb952) frente a la revision anterior (849378c8), en 2x A100-80GB PCIe con NVFP4 Marlin + MTP-3:

| Thinking (cap) | Carga | Throughput (tok/s) | Mejora | Longitud media aceptada |
|---|---|---:|---:|---:|
| off (512) | Decodificacion mono-stream | 172,00 -> 263,92 | +53,4% | 2,441 -> 3,001 |
| off (512) | Agregado batch-4 | 512,24 -> 704,26 | +37,5% | 2,553 -> 3,072 |
| on (1.024) | Decodificacion mono-stream | — -> 227,89 | — | — -> 2,605 |
| on (1.024) | Agregado batch-4 | — -> 677,76 | — | — -> 2,683 |

No se han publicado resultados de MMLU, GSM8K ni benchmarks de vision en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo en BF16 pesa unos 63 GB (dense + lm_head + vision + MTP) y el repo ocupa 85,1 GB; en NVFP4 los expertos reducen el peso, pero el despliegue real medido usa 2x A100-80GB PCIe con offload de PLE a CPU.
- GPU recomendadas: A100-80GB (SM80 con Marlin W4A16), H100 y Blackwell (compatibilidad NVFP4 declarada); el autor tambien reporta una ejecucion V1 en 1x A100-40GB.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB sin cuantizacion adicional y offload agresivo; no se aportan datos de ejecucion en consumer.
- Opciones de despliegue: vLLM 0.35.0rc1 (referencia medida), con soporte de Marlin W4A16, CUDA Graph y MTP-3 dinamico; existe variante GGUF del modelo base Heretic para llama.cpp.
- Latencia y throughput medidos: 263,92 tok/s mono-stream y 704,26 tok/s en batch-4 con thinking off; 227,89 tok/s mono-stream y 677,76 tok/s en batch-4 con thinking on (cap 1.024).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | MBPP | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwen4-35B-A3B-Heretic-MTP-KO-NVFP4 (este) | 56,8B (safetensors) | 1.048.576 | 95,1% | 92,3% | Apache 2.0 | Hugging Face, safetensors NVFP4 |
| Qwen4-35B-A3B-Heretic V1 NVFP4 | no disponible | no disponible | 96,3% | 91,0% | Apache 2.0 | Hugging Face |
| Qwen3.8-Flash-Next-NVFP4 | no disponible | no disponible | 93,3% | 89,2% | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | ~35B (nominal) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos publicados por el autor; no se dispone de cifras del modelo base sin modificar ni de otros MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El nombre comercial "35B-A3B" no coincide con los 56.823.261.843 parametros declarados en safetensors; conviene verificar el conteo real antes de dimensionar el despliegue.
- Modelo abliterated: la eliminacion de rechazos puede aumentar la probabilidad de contenido danino, sesgado o inexacto; requiere filtros y supervision en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; no hay evaluaciones de veracidad ni de calibracion.
- El enfasis linguistico es coreano e ingles; el rendimiento en castellano no esta documentado y el parche de vocabulario esta orientado a evitar fuga de escrituras en coreano, no a mejorar otros idiomas.
- La cuantizacion NVFP4 W4A16 solo afecta a los expertos enrutados; el rendimiento puede degradarse respecto a BF16 completo en tareas sensibles a la precision numerica.
- Requiere vLLM reciente (0.35.0rc1 en las pruebas) y kernels Marlin/NVFP4; el soporte en otros frameworks (TGI, llama.cpp) no esta confirmado para este checkpoint.
- El repositorio ocupa 85,1 GB y el despliegue medido exige 2x A100-80GB con offload de PLE a CPU, lo que limita su uso en infraestructura pequena.
- Licencia Apache 2.0 permite uso comercial, pero las modificaciones de abliteracion pueden entrar en conflicto con las politicas de uso aceptable del modelo original; revisar los terminos de Qwen antes de desplegar.
- No se han publicado evaluaciones de sesgo, toxicidad ni seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hostkimjang/Qwen4-35B-A3B-Heretic-MTP-KO-NVFP4
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Commit de pesos MTP oficiales (1207): https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Commit de pesos del checkpoint: https://huggingface.co/hostkimjang/Qwen4-35B-A3B-Heretic-MTP-KO-NVFP4/commit/8cfacf785670ab4fe5a8d642ed47a2d36d9c9873
- Rama abliterada V1: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- GGUF del modelo Heretic y discusion del parche V2: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF/discussions/3
- LoRA de correccion multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Paper de decodificacion especulativa: https://proceedings.mlr.press/v202/leviathan23a.html
