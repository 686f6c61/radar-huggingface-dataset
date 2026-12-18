# milkboyinchina/Ling-3.0-tiny-EXL3-4.0bpw-mul1

## Resumen

Ling-3.0-tiny-EXL3-4.0bpw-mul1 es una cuantizacion EXL3 no oficial, creada por la comunidad (usuario milkboyinchina), del modelo inclusionAI/Ling-3.0-tiny, un MoE disperso de atencion hibrida publicado por InclusionAI bajo licencia MIT. El artefacto resultante ocupa 4,10 GiB en tres shards safetensors y reduce los pesos del decodificador y de los expertos enrutados a 4,0 bits por peso (bpw) mediante el codebook `mul1` de ExLlamaV3, manteniendo el `lm_head` a 5 bits y los embeddings a 16 bits.

La relevancia de esta ficha radica en que demuestra que un modelo MoE de 2.202 millones de parametros totales con 131.072 tokens de contexto nativo puede ejecutarse en una GPU integrada de gama baja (Radeon 680M, RDNA2) con un presupuesto de VRAM de unos 5 GB, lo que habilita inferencia local de contexto largo en hardware de consumo. No obstante, se trata de una cuantizacion de terceros sin benchmarks de calidad publicados, por lo que su uso en produccion exige validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `BailingMoeV3ForCausalLM` (`bailing_hybrid`: atencion hibrida KDA + MLA, FFN MoE disperso) |
| Parametros totales | 2.202.159.264 (2,20 mil millones) |
| Parametros activos | 8 expertos enrutados de 128 + 1 compartido por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 131.072 tokens (`max_position_embeddings`, `rope_scaling: null`) |
| Tipos de cuantizacion | EXL3 4,0 bpw uniforme en decodificador y expertos enrutados; `lm_head` a 5 bpw; embeddings a 16 bpw; codebook `mul1`; escalas de salida siempre activas |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (3 shards, 36.214 tensores, 9.001 trellises `mul1`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE disperso con atencion hibrida: combina KDA (atención lineal del tipo kernelized delta attention) con MLA (multi-head latent attention) en 24 capas de dimension oculta 1536, con un vocabulario de 157.184 tokens. El FFN emplea 128 expertos enrutados con 8 activos por token mas un experto compartido, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano total.

Esta cuantizacion concreta se genero con ExLlamaV3 (commit `01194eba7a506a160ec9e05c8e172f2361a0b519`) a partir de pesos en BF16, usando calibracion de 250 filas por 2.048 columnas y un limite de shard de 2.048 MiB. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO; la model card de la cuantizacion no los detalla. Como innovacion tecnica destacable, el artefacto usa el codebook `mul1`, que requiere una compilacion de ExLlamaV3 o de shifter-680m con soporte especifico para ese codebook y para el cargador `bailing_hybrid`.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, con plantilla de chat `chat_template.jinja`).
- Razonamiento y generacion de codigo: capacidades esperables del modelo base, aunque no hay evaluaciones publicadas para esta cuantizacion.
- Contexto largo: ventana nativa de 131.072 tokens, verificada en pruebas de humo a 4.096, 32.768 y 131.072 tokens.
- Soporte multilingue: no disponible; la model card no declara idiomas.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponible; el artefacto es solo texto.

## Casos de uso

- Inferencia local en mini PC o portatil con GPU integrada RDNA2: el modelo cabe en un carve UMA de 8 GB (pico de 5.061 MB a 131K de contexto) y ofrece 31,9 tok/s de decodificacion con prompts de 1K, lo que permite asistentes conversacionales offline sin GPU dedicada.
- Procesamiento de documentos largos en local: con 131.072 tokens de contexto se pueden resumir o extraer informacion de contratos, informes o libros completos en una sola pasada, sin troceado ni recuperacion externa.
- Prototipado de agentes conversacionales: la plantilla de chat incluida y el formato safetensors permiten integrar el modelo en un servidor HTTP local (`serve.py` de shifter-680m) para pruebas de flujos multi-turno antes de escalar a un modelo mayor.
- Evaluacion de arquitecturas MoE hibridas: investigadores pueden estudiar el comportamiento de la atencion KDA+MLA y del enrutado de 128 expertos en un modelo de 2,2 mil millones de parametros ejecutable en hardware modesto.
- Generacion de codigo asistida en entornos air-gapped: al ser un artefacto MIT de 4,1 GiB, se puede desplegar en maquinas sin conexion para autocompletado o explicacion de codigo, siempre que se valide la calidad de la cuantizacion.
- Base para experimentos de cuantizacion: el artefacto sirve como referencia reproducible de EXL3 a 4,0 bpw con codebook `mul1`, util para comparar tecnicas de cuantizacion sobre modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son mediciones de velocidad en hardware concreto:

| Prompt | Prefill `pp` (tok/s) | Decode `tg` (tok/s) |
|---|---|---|
| ~1K (1.094–1.097 tokens) | 447,8 (447,3–448,4) | 31,9 (31,9–32,3) |
| ~3,5K (3.621–3.623 tokens) | 249,3 (249,3–249,6) | 24,3 (24,3–24,3) |

Medido en un GMKtec K16 (Ryzen 7 7735HS, Radeon 680M, 32 GB LPDDR5 con 8 GB de carve UMA), runtime shifter-680m, `--capacity 131072 --spec-k 0`, temperatura 0, 256 tokens maximos, cache de prompt desactivada, mediana de 3 repeticiones. Prueba de humo de contexto largo: PASS a 4.096, 32.768 y 131.072 tokens; pico de 5.061 MB de VRAM y 81 MB de GTT a 131K, sin fallos de GPU.

## Requisitos de hardware

- VRAM estimada: unos 4,1 GiB para los pesos; pico medido de 5.061 MB a 131K de contexto (incluye KV cache y buffers).
- GPU recomendadas: ninguna GPU de datacenter ha sido probada en la informacion disponible; el artefacto esta verificado en Radeon 680M (RDNA2, Vulkan) y es compatible con ExLlamaV3 en GPUs NVIDIA/AMD con soporte CUDA o ROCm.
- Cabe en GPU de consumo: si, en iGPU RDNA2 con 8 GB de carve UMA; tambien deberia caber en GPUs dedicadas de 8 GB o mas, aunque no hay mediciones publicadas para ellas.
- Opciones de despliegue: ExLlamaV3 (compilacion con soporte `mul1`), shifter-680m (runtime Vulkan para RDNA2 con cargador `bailing_hybrid`), Transformers con `trust_remote_code=True` usando los ficheros de modelado incluidos.
- Latencia y throughput: 31,9 tok/s de decodificacion con prompt de 1K y 24,3 tok/s con 3,5K en Radeon 680M; prefill de 447,8 y 249,3 tok/s respectivamente.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a alternativas. Comparativa estructural:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-EXL3-4.0bpw-mul1 | 2,20 mil millones (MoE, 8+1 activos) | 131.072 | EXL3 4,0 bpw (`mul1`) | MIT | Hugging Face, 4,10 GiB |
| inclusionAI/Ling-3.0-tiny (base) | 2,20 mil millones (MoE) | 131.072 | BF16 | MIT | Hugging Face |
| Otras cuantizaciones EXL3 del mismo base | no disponible | 131.072 | EXL3, distintos bpw/codebooks | MIT | no disponible |

No se han identificado en la informacion proporcionada modelos comparables de otros autores con datos verificables de rendimiento.

## Limitaciones y advertencias

- Cuantizacion no oficial de la comunidad: no es un lanzamiento de InclusionAI y no ha pasado validacion de calidad; no hay benchmarks que cuantifiquen la perdida frente al modelo base en BF16.
- Solo texto: no soporta vision, audio ni otras modalidades.
- Decodificacion plana: las mediciones se hicieron con `--spec-k 0` (sin decodificacion especulativa); no hay datos de rendimiento con decodificacion especulativa activada.
- Requiere runtimes especificos: ExLlamaV3 con soporte del codebook `mul1` o shifter-680m con cargador `bailing_hybrid`; con Transformers es obligatorio `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio.
- Idiomas no declarados: no se puede asumir un buen rendimiento multilingue sin evaluacion previa.
- `serve.py` de shifter-680m no incluye autenticacion: debe mantenerse en loopback o detras de un proxy autenticado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin evaluaciones publicadas no se puede acotar su magnitud en esta cuantizacion.
- Licencia MIT: permisiva para uso comercial, pero al ser una cuantizacion derivada conviene conservar la atribucion al modelo base y revisar los terminos del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/milkboyinchina/Ling-3.0-tiny-EXL3-4.0bpw-mul1
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- shifter-680m: https://github.com/milkboyinchina/shifter-680m
