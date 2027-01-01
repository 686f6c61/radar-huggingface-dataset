# learnaiwithakds/Qwen3.5-9B-MoE-16x768-A5.9B-GGUF

## Resumen
Qwen3.5-9B-MoE-16x768-A5.9B (GGUF) es una conversion experimental de un modelo denso a mezcla de expertos (MoE) realizada por el usuario learnaiwithakds a partir del checkpoint Qwen/Qwen3.5-9B. El proceso transforma los 32 bloques FFN SwiGLU densos de 12.288 neuronas en un esquema con 2 expertos compartidos siempre activos y 14 expertos enrutados, activando 6 por token (6.144 neuronas, exactamente el 50% del FFN). El resultado tiene ~8,96.000 millones de parametros totales y ~5,9.000 millones activos.

El modelo se empaqueta en el formato nativo Qwen3_5MoeForCausalLM (soportado por llama.cpp como qwen35moe) y se publica en GGUF con cuantizaciones Q4_K_M (5,25 GiB) y Q8_0 (8,88 GiB). Su relevancia es principalmente didactica y practica: demuestra que una MoEficacion de bajo coste (60 pasos de healing, ~122K tokens) puede producir una ganancia real de +22,2% en decodificacion sobre el denso original en una GPU consumer de 12 GB, a costa de un aumento de perplexidad de 7,13 a 10,21. Es un modelo de texto, en ingles, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso convertido a MoE (Qwen3_5MoeForCausalLM, 32 capas, FFN SwiGLU); 2 expertos compartidos + 14 expertos enrutados, top-6 por token |
| Parametros totales | 8.955.769.344 (~9,0B) |
| Parametros activos | ~5,9B (6,144 de 12,288 neuronas FFN por token, 50%) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama-server usa -c 8192) |
| Tipos de cuantizacion | Q4_K_M (5,25 GiB) y Q8_0 (8,88 GiB); exportado con --no-mtp |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (587 tensores estandar, qwen35moe); conversion previa en bfloat16 |

## Arquitectura y entrenamiento
Partiendo de Qwen/Qwen3.5-9B denso (32 capas, FFNs SwiGLU de 12.288 neuronas = 4,83B parametros FFN), cada FFN se descompone en 2 expertos compartidos siempre activos (1.536 neuronas de mayor energia media, generalistas) y 14 expertos enrutados de 768 neuronas cada uno, agrupados mediante Margin-Sorted Balanced Spherical K-Means sobre activaciones de calibracion. Con top-6 expertos enrutados activos por token mas los dos compartidos se obtienen 6.144 neuronas activas (50% del FFN).

El modelo se empaqueta en Qwen3_5MoeForCausalLM con routers lineales entrenados y se somete a 60 pasos de optimizador (healing) sobre ~122K tokens de prosa limpia, codigo Python y chat Alpaca; el 0,31% de parametros entrenables se fusiona sin perdida en bfloat16. La exportacion a GGUF se hace con --no-mtp, retirando el codificador de vision y la cabeza MTP para dejar un modelo puramente textual. La innovacion clave es el uso de clustered co-activation + expertos compartidos como alternativa barata a una continuacion de preentrenamiento completa.

## Capacidades
- Generacion de texto conversacional en ingles (pipeline conversational, etiquetas think soportadas segun el uso con enable_thinking=false).
- Razonamiento basico y aritmetica multi-paso (verificado en el sanity check con 6/6 pruebas).
- Generacion de codigo Python (prueba merge_intervals superada).
- Extraccion estricta de JSON y resumen de conceptos de machine learning.
- Soporte de tool calling y function calling: no disponible explicitamente en la informacion proporcionada; se asume compatible con el template conversacional heredado de Qwen3.5-9B.
- Capacidades multilingues: solo ingles declarado en language.
- Capacidades de vision/audio: no, el encoder de vision fue eliminado.

## Casos de uso
- Prototipado educativo de MoEficacion: usar el modelo para ilustrar como funciona el enrutado de expertos y medir el efecto de la temperatura de clustering sin need de un cluster de entrenamiento.
- Despliegue en GPU consumer de 12 GB (por ejemplo RTX 3060 12 GB, RTX 4070 12 GB): la cuantizacion Q4_K_M de 5,25 GiB cabe con margen y ofrece +22,2% de decodificacion frente al denso original.
- Servidor OpenAI-compatible local con llama-server para pruebas de integracion de agentes conversacionales sencillos (sanity check de 6/6 con JSON estricto, aritmetica y generacion de codigo).
- Investigacion de destilacion de expertos: comparar la perplexidad pre- y post-healing (13,26 -> 10,21) como linea base para experimentos de co-activation clustering o expertos compartidos.
- Generacion de codigo ligero en ingles: util para autocompletado de scripts Python en entornos sin GPU dedicada.
- Extraccion estructurada de datos en pipelines: la prueba de JSON estricto lo hace viable como parser tolerante en tareas de formato fijo.
- Evaluacion comparativa de cuantizaciones (Q4_K_M vs Q8_0) sobre el mismo checkpoint para estudiar trade-offs de velocidad/calidad en hardware limitado.

## Benchmarks y rendimiento

### Velocidad real (`llama-bench`, 1 GPU consumer de 12 GB, `-ngl 99 -fa 1`)

| Modelo (GGUF) | Tamano | Prompt Prefill (`pp512`) | Decodificacion (`tg128`) | Ganancia vs denso |
|---|---:|---:|---:|---:|
| Qwen3.5-9B denso (`Q4_K_M`) | 5,29 GiB | 1.867,7 tok/s | 55,8 tok/s | baseline |
| Qwen3.5-9B-MoE-16x768-A5.9B (`Q4_K_M`) | 5,25 GiB | 2.089,5 tok/s | 68,2 tok/s | +22,2% decode / +11,9% prefill |
| Qwen3.5-9B-MoE-16x768-A5.9B (`Q8_0`) | 8,88 GiB | 2.253,5 tok/s | 48,0 tok/s | cuantizacion de alta precision |

### Perplexidad (BF16 antes de cuantizar, 32.704 tokens disjuntos)

| Modelo | FFN activo | WikiText-2 Test | Python Stdlib | Perplexidad combinada |
|---|---:|---:|---:|---:|
| Qwen3.5-9B denso (16/16) | 100% | 9,61 | 2,91 | 7,13 |
| MoE nativo pre-healing (2S+6R) | 50% | 17,29 | 5,98 | 13,26 |
| MoE nativo post-healing (60 pasos) | 50% | 12,55 | 5,51 | 10,21 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. El sanity check en llama-server (Q4_K_M, enable_thinking=false) paso 6/6 pruebas de explicacion factual, aritmetica multi-paso, generacion de codigo Python, ordenamiento logico, resumen de conceptos ML y extraccion JSON estricta.

## Requisitos de hardware
- VRAM estimada para inferencia: ~5,5-6 GB con Q4_K_M (4,25,5 GiB de pesos + cache KV); ~9,5-10 GB con Q8_0.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 12 GB para Q4_K_M; RTX 4070 Ti 16 GB, RTX 4080, RTX 4090 o A100/H100 para Q8_0 y contextos largos.
- Cabe en GPU consumer de 8-12 GB (Q4_K_M); Q8_0 requiere 12 GB o mas segun el autor.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli, llama-bench), LM Studio, y cualquier build reciente con soporte `qwen35moe`; no disponible para vLLM, TGI o Ollama en la informacion proporcionada.
- Latencia y throughput estimados: ~68 tok/s de decodificacion y ~2.090 tok/s de prefill en una GPU de 12 GB con Q4_K_M; ~48 tok/s y ~2.254 tok/s con Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Perplexidad combinada | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen3.5-9B-MoE-16x768-A5.9B (GGUF) | ~9,0B / ~5,9B | no disponible | 10,21 (post-healing) | Apache-2.0 | Hub HF (GGUF) |
| Qwen/Qwen3.5-9B denso | ~9,0B / ~9,0B | no disponible | 7,13 | Apache-2.0 | Hub HF |
| MoE nativo pre-healing (2S+6R, mismo linaje) | ~9,0B / ~5,9B | no disponible | 13,26 | Apache-2.0 | no publicado como artefacto |

No se han identificado alternativas MoE del mismo tamano (~9B) en la informacion proporcionada; la comparativa se limita al linaje de Qwen3.5-9B.

## Limitaciones y advertencias
- Conversion educativa/experimental curada con solo 60 pasos de optimizador y ~122K tokens en dos GPUs de 12 GB; no es un modelo de continuacion de preentrenamiento a gran escala.
- La perplexidad combinada (10,21) es peor que la del denso original (7,13); cabe esperar menor precision en razonamiento multi-paso dificil y en recuperacion de hechos oscuros.
- El apagado del 50% de neuronas FFN por token introduce ruido adicional que no se corrige completamente con el healing.
- Solo texto: el encoder de vision y la cabeza MTP fueron retirados en la exportacion.
- Idioma declarado: exclusivamente ingles; rendimiento en otros idiomas no esta documentado.
- Licencia Apache-2.0: no impone restricciones de uso comercial conocidas sobre el modelo derivado, pero la atribucion a Qwen/Qwen3.5-9B debe mantenerse.
- Haz clic en el boton "Read the model card" antes de integrarlo en produccion: el propio autor advierte de que es un experimento didactico.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento declarado.

## Enlaces
- Hugging Face: https://huggingface.co/learnaiwithakds/Qwen3.5-9B-MoE-16x768-A5.9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio llama.cpp (soporte qwen35moe): no disponible como enlace en la informacion proporcionada
- Paper, blog o demo asociados: no disponibles en la informacion proporcionada
