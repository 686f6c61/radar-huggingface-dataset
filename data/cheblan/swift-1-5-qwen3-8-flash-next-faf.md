# Cheblan/Swift-1.5-Qwen3.8-Flash-Next-faf

## Resumen

Swift 1.5 Qwen3.8-Flash-Next (faf) es una release cuantizada de produccion del modelo Swift 1.5 Qwen3.8-Flash-Next, publicado por el usuario Cheblan a partir del modelo base de ukisai. Se distribuye en el formato binario propio `.faf` del motor de inferencia `faf`, disenado especificamente para memoria unificada AMD Strix Halo (`gfx1151`, Ryzen AI Max+ 395 con 128 GB de LPDDR5X-8533). Es, por tanto, una build especializada en hardware AMD RDNA 3.5 mas que un lanzamiento generalista.

El modelo base es un MoE de 125B parametros totales con aproximadamente 6B activos, 48 capas hibridas (36 GDN y 12 QSA), 512 expertos enrutados con top-10 mas un experto compartido, y una capa MTP (`mtp.layers.0`) para decodificacion especulativa. La release `.faf` aplica GPTQ con ActOrder en precision FP64 sobre un corpus de calibracion de 61.440 tokens, y reporta una reduccion del 42,5% en divergencia KL frente a BF16 sin cuantizar (`0.037388 -> 0.021508`) manteniendo el mismo tamano de archivo (65,51 GiB) y sin penalizacion de velocidad.

Su relevancia actual es doble: por un lado, demuestra una receta de cuantizacion de MoE de gran escala con presupuesto de precision mixto (Q4/Q6/Q8) y shrink Bayesiano para expertos raros; por otro, es un ejemplo de despliegue de un modelo de 125B en un unico SoC consumer de gama alta con memoria unificada, algo impracticable con GPUs consumer convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 48 capas (36 GDN + 12 QSA), 512 expertos enrutados top-10 + 1 experto compartido, capa MTP |
| Parametros totales | 125B |
| Parametros activos | ~6B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ ActOrder Q4_G128 (exp_gu, exp_down, gdn_in); Q6_G64 (gdn_out, attn_qkv, attn_o, sh_gu, sh_down, ple_kv); Q8_G64 (hc_down, hc_up, lm_head); Q4_G64 (mtp_fc); BF16 (embed) |
| Idiomas soportados | no disponible (el corpus de calibracion incluye trazas en ruso y codigo multilingue) |
| Licencia | swift-open-license-1.0 (etiquetada como `other`) |
| Formato de pesos | `.faf` (formato binario propietario del motor faf); tamano de `weights.faf`: 70.337.409.024 B / 65,51 GiB |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina capas GDN (gated delta network, presumiblemente un mecanismo de atencion lineal o SSM hibrido) con capas QSA en una proporcion de 36 a 12, lo que sugiere un diseno orientado a reducir coste de atencion en secuencias largas manteniendo capacidad de recuperacion. El bloque MoE usa 512 expertos enrutados con top-10 y un experto compartido, mas una capa MTP para decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplico RLHF o DPO.

La contribucion tecnica de esta release es la cuantizacion. Se aplica GPTQ con ActOrder y acumulacion de Hessianas en FP64 estricto (`.double()`), necesario porque los canales atipicos alcanzan RMS ~266 y la acumulacion en FP32 degrada el condicionamiento de Cholesky e invierte permutaciones de ActOrder (penalizacion de +0,0039 KLD en las ablaciones). Los 512 expertos comparten la Hessiana de entrada de capa `H_mlp` para `exp_gu` (porque el enrutamiento por experto es rank-deficient) y usan shrinkage Bayesiano empirico normalizado para `exp_down` con `tau = 384` y `damp = 0.05`. El corpus de calibracion es disjunto (61.440 tokens, `sha256_16 = ddc381dad2eaae6a`) y se verifico que no solapa 50 caracteres con los prompts de evaluacion.

Se descartaron via ablacion AWQ/Imatrix scaling (empeora KLD entre un 7,1% y un 31,6%), Coordinate Descent con refit BF16 y GPTAQ asimetrico (sobreajuste en evaluacion held-out), y la calibracion de `mtp.layers.0` (innecesaria). El diseno `static_groups=True` mantiene rejillas de cuantizacion contiguas sin `g_idx`, de modo que los kernels `linear_q4.hip` y `linear_wmma.hip` se ejecutan sin sobrecoste de gather. El encabezado `.faf` incluye `prebuilt_fingerprint = 1c74e30ce7e5a942` para aislar caches de prompt y perfiles MTP de builds RTN antiguas.

## Capacidades

- Generacion de texto conversacional en pipeline `image-text-to-text`, lo que implica soporte de entrada de imagen junto a texto.
- Razonamiento agentico y uso en terminal: las etiquetas incluyen `agentic` y `terminal-bench`, orientando el modelo a tareas de agente de linea de comandos.
- Tool calling y trazas de herramientas: el corpus de calibracion incluye `ru_math_tools`, lo que sugiere entrenamiento o ajuste en uso de herramientas y matematicas.
- Generacion de codigo y resolucion de incidencias de software: el corpus incluye `swebench` y `code` multilingue.
- Decodificacion especulativa nativa mediante la capa MTP (`mtp.layers.0`), con cache de calibracion propia (`mtp_calib_cache.json`).
- Capacidades multilingues: no confirmadas de forma explicita; la model card no lista idiomas.
- Modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de terminal autonomo: el modelo esta etiquetado con `terminal-bench` y `agentic`, y su capa MTP acelera la decodificacion en bucles de muchos pasos, donde la latencia por token domina el coste total. Encaja en tareas de ejecucion de comandos, edicion de ficheros y verificacion iterativa.
- Asistente de ingenieria de software sobre repositorios: el corpus de calibracion incluye incidencias de `swebench` y codigo multilingue, lo que indica familiaridad con parches y diagnostico de fallos. Con 125B totales y ~6B activos, el coste por token es bajo para la capacidad efectiva.
- Atencion al cliente multimodal: el pipeline `image-text-to-text` permite recibir capturas o documentos junto al texto, util en soporte tecnico donde el usuario adjunta errores de pantalla.
- Razonamiento matematico con herramientas: las trazas `ru_math_tools` del corpus apuntan a resolucion de problemas con calculadora o interprete, adecuado para tutoria o verificacion de calculos.
- Despliegue en estacion de trabajo AMD Strix Halo: es el caso de uso principal declarado. Un Ryzen AI Max+ 395 con 128 GB de memoria unificada puede cargar los 65,51 GiB de pesos y dejar margen para cache KV y contexto, algo imposible en GPUs consumer de 24 GB.
- Evaluacion de recetas de cuantizacion: la release incluye telemetria JSON en `calibration/` y scripts en el repositorio `Cheblan/faf`, por lo que sirve como referencia reproducible para investigar GPTQ en MoE de gran escala.
- Servidor de inferencia con cache de prompt aislada: `faf-server` separa perfiles `.pcache` segun el fingerprint incluido en el encabezado, util en despliegues multi-cliente donde se quiere evitar contaminacion entre prompts calibrados y heredados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas de cuantizacion:

| Metrica | RTN (anterior) | GPTQ ActOrder calibrado | Cambio |
|---|---|---|---|
| KL divergence held-out vs BF16 | 0.037388 | 0.021508 | -42,5% |
| MSE de salida `gdn_in` (q4g128, 36 capas) | 1,0x | 0,5031x | -49,7% |
| MSE de salida `exp_gu` / `exp_down` (referencia Qwen 3.8-FN) | 1,0x | no disponible | -48,7% / -41,5% |
| Tamano `weights.faf` | 70.337.409.024 B | 70.337.409.024 B | 0% |
| Penalizacion de velocidad decode/prefill | 0% | 0% | 0% |

No hay datos de MMLU, HumanEval, GSM8K ni de `terminal-bench` en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada: 65,51 GiB solo para pesos en `.faf`; hay que sumar cache KV y buffers de contexto. El repo completo ocupa 193,4 GB, lo que incluye artefactos de calibracion y posiblemente otras variantes.
- GPU recomendadas: el objetivo declarado es AMD Ryzen AI Max+ 395 (Strix Halo, `gfx1151`, RDNA 3.5) con 128 GB de memoria unificada LPDDR5X-8533. No se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no en GPUs discretas de 24 GB. Solo es viable en SoCs con memoria unificada de 128 GB o en GPUs de datacenter con 80 GB o mas, y estas ultimas no estan soportadas por el motor `faf` segun la informacion disponible.
- Opciones de despliegue: motor `faf` (`faf-server`) con kernels `linear_q4.hip` y `linear_wmma.hip`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI; el formato `.faf` es propietario.
- Latencia y throughput: no disponibles. La model card afirma cero penalizacion de velocidad frente a RTN, pero no publica cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Swift 1.5 Qwen3.8-Flash-Next (faf) | 125B totales / ~6B activos | no disponible | `.faf` | swift-open-license-1.0 | Cuantizado GPTQ ActOrder, orientado a Strix Halo |
| Swift 1.5 Qwen3.8-Flash-Next (base, ukisai) | 125B totales / ~6B activos | no disponible | no disponible | no disponible | Modelo base sin cuantizar del que deriva esta release |
| Alternativas MoE de ~100B+ activos ~6B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se han proporcionado datos suficientes para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- La licencia `swift-open-license-1.0` esta etiquetada como `other`; no se detallan en la informacion disponible las condiciones de uso comercial, atribucion ni restricciones de redistribucion. Es imprescindible revisar el fichero `LICENSE` antes de cualquier uso en produccion.
- El formato `.faf` es propietario y solo lo ejecuta el motor `faf`, orientado a AMD `gfx1151`. Esto limita la portabilidad a otras GPUs y ata el despliegue al mantenimiento de ese motor.
- El modelo esta cuantizado a Q4 en las matrices de mayor varianza (`exp_gu`, `exp_down`, `gdn_in`), con un error RMS relativo del 13,2% al 15,9% por tensor. Aunque la KL frente a BF16 es baja, puede haber degradacion en tareas sensibles a precision numerica.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion. En tareas agenticas de terminal, un error de comando puede tener consecuencias destructivas, por lo que se recomienda sandbox y confirmacion humana.
- Idiomas soportados no declarados. El corpus de calibracion incluye ruso y codigo multilingue, pero no hay garantia de cobertura para castellano ni para otros idiomas.
- Longitud de contexto no disponible, lo que impide dimensionar la cache KV y planificar cargas de trabajo de contexto largo.
- El modelo base tiene una licencia no especificada en la informacion proporcionada; la licencia de la release cuantizada podria no cubrir todos los derechos del modelo original.
- La release tiene 132 descargas y 1 like, con fecha de actualizacion en diciembre de 2026; el soporte de la comunidad y la validacion independiente son minimos.
- No hay soporte documentado para frameworks estandar (vLLM, TGI, llama.cpp), lo que complica la integracion en infraestructura existente.

## Enlaces

- Hugging Face: https://huggingface.co/Cheblan/Swift-1.5-Qwen3.8-Flash-Next-faf
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next
- Repositorio del motor faf: https://github.com/Cheblan/faf
- Coleccion de cuantizaciones faf: https://huggingface.co/collections/Cheblan/faf-quantizations
- Licencia: https://huggingface.co/Cheblan/Swift-1.5-Qwen3.8-Flash-Next-faf/blob/main/LICENSE
