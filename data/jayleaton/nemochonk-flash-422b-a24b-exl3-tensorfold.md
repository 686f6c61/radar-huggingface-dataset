# jayleaton/NemoChonk-Flash-422B-A24B-EXL3-TensorFold

## Resumen

NemoChonk-Flash-422B-A24B-EXL3-TensorFold es una cuantización EXL3 por niveles (tiered) del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicada por el usuario jayleaton bajo el formato y la librería TensorFold. El modelo base es un transformer MoE de 422,2B parámetros totales con 22,8B parámetros activos, 92 subcapas (40 GDP-3, 12 DSA sparse MQA, 36 MoE latente-1536, 4 FFN densos y 1 MTP3) y un vocabulario Tekken v15 de 262.144 tokens. La cuantización reduce el checkpoint nativo MXFP4+BF16 de 240,53 GiB a un pack unificado de 85,96 GiB, pensado para caber al 100% en la VRAM de una única NVIDIA RTX PRO 6000 Blackwell (96 GB, `sm_120`) con contexto de 460.800 tokens.

La relevancia de esta ficha radica en que demuestra un pipeline de compresión agresivo (EXL3 `mul1` con codebook, poda REAP del 15% de expertos, curación de residuos ridge en `routed_expert_up_proj` y escalas de salida asimétricas) que mantiene una divergencia KL muy baja frente al profesor (KL = 0,0157 en `code16k` assistant, 96,29% Top-1). Además, el pack es compartido sin reconversión con 1x NVIDIA DGX Spark GB10 (`sm_121`, 121 GiB unificados), lo que amplía su portabilidad. El modelo conserva visión multimodal Pixtral (sidecar BF16 de 3,16 GiB) y tool calling nativo Tekken v15.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GDP-3, DSA sparse MQA, MoE latente-1536, FFN densos y MTP3 (92 subcapas) |
| Parametros totales | 422,2B |
| Parametros activos | 22,8B |
| Longitud de contexto | 460.800 tokens (450K) en el pack cuantizado |
| Tipos de cuantizacion | EXL3 (`mul1` codebook, `K2 ∈ {2..8}`), Q6, Q8, Q8_row, BF16 nativo en `routed_expert_up_proj`; 1,7475 bpw activos / 1,4854 bpw todos los expertos |
| Idiomas soportados | no disponible (la model card menciona un "48-language multilingual protection floor" durante la calibración de poda, pero no lista idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`) |
| Formato de pesos | safetensors (librería TensorFold; 36 `layer-LL.safetensors` + `trunk.safetensors` + `head-mtp.safetensors` + `native.safetensors` + sidecar `vision.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 92 subcapas que combina 40 capas GDP-3, 12 capas DSA sparse MQA, 36 capas MoE con dimensión latente 1536 (512 expertos por capa, top-10), 4 FFN densos y 1 capa MTP3. El vocabulario es Tekken v15 con 262.144 tokens. La cuantización EXL3 por niveles aplica Q6 a GDP-3, expertos compartidos, FFN densos y `lm_head`; Q8 a DSA y `routed_expert_down_proj`; BF16 nativo (con curación ridge) a `routed_expert_up_proj`; y Q8_row a los embeddings. El tronco denso ocupa 15,26 GiB y los expertos enrutados 70,69 GiB, para un total GPU-residente de 85,9559 GiB. El sidecar de visión (Pixtral ViT de 30 capas + patch merger + adapter, 276 tensores en BF16 sin pérdida) ocupa 3,1612 GiB y reside por defecto en CPU.

El proceso de compresión incluye cinco palancas técnicas destacadas: (1) una auto-guarda `should_apply_out_scales()` para canales muertos ReLU² que evita un incremento de MSE de 10,6x–45,1x en `w1` MXFP4 y BF16; (2) poda REAP global no uniforme y segura por dominio del 15,0% (2.765 expertos enmascarados con `router_biases[e] = -1e30`), calibrada sobre 382.904 tokens Tekken v15 (137,8M eventos de enrutamiento) con un piso de protección multilingüe de 48 idiomas; (3) asignación asimétrica `w1 > w2` (`w1/w2 = 3,0`) con Fisher-`w1` y `refit_scales`; (4) curación de residuos ridge de forma cerrada en `routed_expert_up_proj` en las 36 capas MoE (-4,2% a -7,5% de reducción de MSE latente por capa, sin bytes ni FLOPs extra); y (5) Hessianos calibrados con propagación de error sobre 256 secuencias barajadas por dominio (144.258 tokens, ~3.980 tokens/expert activo, `n_min_hess = 4096`). La verificación KL en Float64 se realizó sobre datos held-out estrictamente disjuntos por SHA-256 de la calibración. No se especifica en la información disponible si el modelo base recibió RLHF, DPO u otro tipo de alineamiento.

## Capacidades

- Generación de texto y razonamiento multi-dominio (evaluado en `dom6` y `code16k`).
- Generación de código: `code16k` assistant con 96,29% Top-1 y 100,00% Top-5 frente al profesor.
- Matemáticas y razonamiento: suite `dom6` `reasoning` con KL = 0,008879 y 97,63% Top-1.
- Visión multimodal (image-text-to-text) mediante Pixtral ViT de 30 capas + patch merger + adapter, con caché de prefijo por imagen (hash BF16) que acelera turnos con imagen 57,5x (22,52 s -> 0,39 s) y seguimientos post-imagen 21,1x (1,06 s).
- Tool calling / function calling nativo Tekken v15: matriz OpenAI streaming + no-streaming 10/10 PASS, y 3/3 tareas de coding end-to-end con OpenCode CLI PASS sin errores de herramienta.
- Decodificación especulativa MTP nativa de 3 tokens (`--mtp-depth 3`).
- Capacidades multilingües: la calibración de poda incluye un piso de protección de 48 idiomas, aunque no se detallan los idiomas soportados.
- Modo agente y razonamiento multi-paso: validado en tareas de coding agéntico con OpenCode CLI.

## Casos de uso

- Asistente de código en producción con tool calling: el modelo soporta la matriz completa de tool calling OpenAI (streaming y no-streaming) y ha pasado 3/3 tareas de coding end-to-end con OpenCode CLI, por lo que puede integrarse en pipelines de CI/CD y agentes de edición de código con 460.800 tokens de contexto para repositorios grandes.
- Atención al cliente multimodal: el sidecar Pixtral permite procesar imágenes (capturas, documentos, fotos de producto) con caché de prefijo por imagen que reduce la latencia de turnos con imagen de 22,52 s a 0,39 s, adecuado para conversaciones multi-turno con adjuntos visuales.
- Razonamiento matemático y analítico en lote: la suite `dom6` `reasoning` mantiene KL = 0,008879 y 97,63% Top-1 frente al profesor, lo que permite desplegar el modelo como servicio de razonamiento con prefill batcheado de 1.596–1.736 tok/s (2K–32K) y 1.568,3 tok/s a 128K.
- Generación de código a gran escala con contexto largo: con 460.800 tokens de contexto y 78,2 tok/s de decode single-stream (TTFT p50 = 152 ms), es viable para completar archivos, refactorizar módulos y analizar repositorios completos en una sola pasada.
- Agentes autónomos multi-paso: la combinación de MTP3 (3 tokens especulativos), tool calling Tekken v15 y contexto de 450K permite ejecutar bucles de agente con múltiples llamadas a herramientas sin degradación significativa por longitud de contexto.
- Despliegue en hardware de borde unificado: el mismo pack sirve sin reconversión en 1x NVIDIA DGX Spark GB10 (`sm_121`, 121 GiB unificados), lo que facilita entornos de desarrollo o inferencia local con requisitos de espacio reducidos.
- Evaluación y destilación: al mantener una KL baja frente al profesor MXFP4+BF16 (0,0157 en `code16k` assistant), el pack puede usarse como referencia cuantizada para comparar técnicas de compresión o como profesor destilado en pipelines de investigación.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad frente al profesor (KL en Float64 sobre datos held-out) y de rendimiento medido en 1x RTX PRO 6000 `sm_120`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Suite (held-out) | Slice | Tokens | KL mean | KL p50 | KL p95 | KL p99 | TV | Top-1 | Top-5 | ΔNLL |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `code16k` (8 × 2.048 code) | assistant | 13.176 | 0,015684 | 0,000762 | 0,0774 | 0,1978 | 0,0339 | 96,29% | 100,00% | +0,00051 |
| `code16k` | all_tokens | 16.384 | 0,136675 | 0,003339 | 0,5987 | 3,0194 | 0,0820 | 90,88% | 98,08% | -0,00971 |
| `dom6` (6 dominios) | assistant | 15.609 | 0,074248 | 0,002185 | 0,2733 | 1,2898 | 0,0626 | 93,29% | 99,36% | +0,02829 |
| `dom6` | all_tokens | 29.363 | 0,277109 | 0,017344 | 1,3069 | 5,1521 | 0,1315 | 85,80% | 96,80% | +0,01384 |

| Métrica de rendimiento (RTX PRO 6000, 460.800 ctx, mtp-depth 3) | Valor |
|---|---|
| Decode single-stream (mediana ponderada) | 78,2 tok/s |
| TTFT p50 | 152 ms |
| ITL 1%-low | 24,1 tok/s |
| Prefill batcheado 2K–32K | 1.596–1.736 tok/s |
| Prefill batcheado 128K | 1.568,3 tok/s |
| TDP medio (límite 275 W Max-Q) | 96,44% |
| Utilización media de GPU | 94,32% |
| Aceleración caché de prefijo por imagen | 57,5x (22,52 s -> 0,39 s) |
| Aceleración seguimiento post-imagen | 21,1x (1,06 s) |
| VRAM servidor estable (ctx 460.800 + mtp 3) | 91,34 GiB / 95,59 GiB |
| Integridad del pack (`packcheck.py`) | 77.432 / 77.432 tensores (100,000%), 0 errores, 0 avisos |

## Requisitos de hardware

- VRAM estimada para inferencia: 85,9559 GiB de pesos GPU-residentes + 3,1612 GiB de sidecar de visión en BF16 (0,00 GiB de VRAM estable en GPU, por defecto en CPU) = 91,34 GiB / 95,59 GiB de VRAM estable de servidor a contexto 460.800 y `mtp-depth = 3`.
- GPU recomendada: 1x NVIDIA RTX PRO 6000 Blackwell (96 GB, `sm_120`) para el pack completo con contexto máximo.
- Compatibilidad adicional: 1x NVIDIA DGX Spark GB10 (`sm_121`, 121 GiB unificados) usando exactamente el mismo pack sin reconversión.
- ¿Cabe en GPU de consumo? No en la información disponible: el pack de 85,96 GiB excede la VRAM de cualquier GPU de consumo actual (RTX 4090 con 24 GB, RTX 5090 con 32 GB). No se documentan variantes adicionales de cuantización para GPUs de consumo.
- Opciones de despliegue: la model card menciona un servidor con `--mtp-depth 3` y la librería TensorFold; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: decode single-stream 78,2 tok/s (mediana ponderada), TTFT p50 = 152 ms, ITL 1%-low = 24,1 tok/s; prefill batcheado 1.596–1.736 tok/s (2K–32K) y 1.568,3 tok/s a 128K; 96,44% de TDP medio sobre un límite de 275 W Max-Q y 94,32% de utilización media de GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-EXL3-TensorFold (esta ficha) | 422,2B totales / 22,8B activos | 460.800 tokens | EXL3 tiered + Q6/Q8/BF16, 85,96 GiB GPU + 3,16 GiB sidecar visión | mistral-5-ecosystem-open-weight-license | Hugging Face (jayleaton), 0 descargas, 0 likes en el momento de la consulta |
| `mistralai/NemoChonk-Flash-422B-A24B-Preview` (modelo base) | 422,2B totales / 22,8B activos | no disponible | MXFP4+BF16 nativo, 240,53 GiB | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| Alternativas de la misma categoría (otras cuantizaciones EXL3 o MoE de ~400B) | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar el pack cuantizado con su modelo base. No se dispone de datos de otros modelos comparables de la misma categoría en la información disponible.

## Limitaciones y advertencias

- La cuantización introduce divergencia frente al profesor: KL = 0,074248 en `dom6` assistant y 0,277109 en `dom6` all_tokens, con Top-1 de 85,80% en todos los tokens. En producción conviene validar la calidad en el dominio concreto antes de sustituir al modelo base.
- La poda REAP del 15,0% enmascara 2.765 expertos (`router_biases[e] = -1e30`), lo que puede degradar el rendimiento en dominios poco representados en la calibración (382.904 tokens Tekken v15, 137,8M eventos de enrutamiento), pese al piso de protección multilingüe de 48 idiomas.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad ni tasas de alucinación; al ser una cuantización de un modelo base, hereda los sesgos y errores del profesor.
- Idiomas soportados: no disponibles de forma explícita; la model card solo menciona protección multilingüe durante la poda, sin listar idiomas ni métricas por idioma.
- Restricciones de licencia: `mistral-5-ecosystem-open-weight-license` (categoría `other`), por lo que el uso comercial está sujeto a los términos de dicha licencia, no a una licencia permisiva estándar; es necesario revisar `LICENSE.md` antes de desplegar en producción.
- Requisitos de hardware muy específicos: el pack está optimizado para 1x RTX PRO 6000 Blackwell (96 GB, `sm_120`) y 1x DGX Spark GB10 (`sm_121`, 121 GiB unificados); no se documenta compatibilidad con otras GPUs ni con GPUs de consumo.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de repo de 0,0 GB en el momento de la consulta, lo que sugiere que los pesos pueden no estar subidos o que la ficha es reciente; conviene verificar la disponibilidad real de los archivos antes de planificar un despliegue.
- El sidecar de visión reside por defecto en CPU (0,00 GiB de VRAM estable en GPU); si se requiere latencia mínima en turnos con imagen, habrá que evaluar el coste de moverlo a GPU.
- La model card no especifica si el modelo base recibió RLHF, DPO u otro alineamiento, ni detalles de la composición del dataset de entrenamiento del profesor.

## Enlaces

- Hugging Face (este pack): https://huggingface.co/jayleaton/NemoChonk-Flash-422B-A24B-EXL3-TensorFold
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia (referenciada en la model card): `LICENSE.md` en el repositorio del pack
- Papers, blogs, repositorios y demos adicionales: no disponible en la información proporcionada
