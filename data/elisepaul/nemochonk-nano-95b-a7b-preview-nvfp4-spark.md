# elisepaul/NemoChonk-Nano-95B-A7B-Preview-NVFP4-Spark

## Resumen

NemoChonk-Nano-95B-A7B-Preview-NVFP4-Spark es una derivacion cuantizada en precision mixta del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario elisepaul. Se trata de un modelo MoE (mixture of experts) de 95,2 mil millones de parametros totales con 6,7 mil millones activos por token, compuesto por 512 expertos enrutados mas uno compartido (10 enrutados por token), ventana de contexto nativa de 1M tokens y capacidades de vision heredadas del encoder Pixtral. La ficha se orienta a la ejecucion en un unico nodo NVIDIA DGX Spark (GB10, 128 GiB de memoria unificada LPDDR5x), con el objetivo de reducir el ancho de banda de memoria consumido por token durante la decodificacion.

El trabajo del autor no reentrena el modelo: repaqueta pesos para reducir las lecturas activas por token de aproximadamente 5,66 GiB a 2,84 GiB, sin tocar los expertos enrutados (MXFP4) ni el encoder de vision (BF16). El resultado es un checkpoint de 53,26 GiB (frente a 58,94 GiB del original) que, servido con vLLM y los kernels Humming W4A16, alcanza 60,8 tok/s totales en generacion de codigo Python y 52,0 tok/s en prosa tecnica sobre un DGX Spark, frente a los aproximadamente 27,5 tok/s del checkpoint original. Es relevante porque demuestra que es posible servir un modelo multimodal MoE de casi 100B con contexto de 256K en hardware de escritorio Blackwell con memoria unificada y cero swap.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con encoder de vision Pixtral y drafter MTP/Eagle (multi-token prediction) |
| Parametros totales | 95,2 mil millones |
| Parametros activos | 6,7 mil millones (10 de 512 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.000.000 de tokens nativa; en las pruebas se sirve con `max_model_len=262144` |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), NVFP4 E2M1 con escalas E4M3 de grupo 16 y escala global FP32 (tronco denso y `lm_head`), BF16 (encoder Pixtral y proyector), F32 (gates del router) |
| Idiomas soportados | Ingles, multilingue, codigo |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other` en Hugging Face) |
| Formato de pesos | Safetensors cuantizados (repaquetado para vLLM; sin GGUF publicado) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Mistral con 95,2B de parametros totales y 6,7B activos, 28 capas con gates de enrutamiento en precision F32, 512 expertos enrutados mas un experto compartido, y un encoder de vision Pixtral de 30 capas en BF16 (3,08 GiB) mas un proyector `patch_merger` tambien en BF16. Incluye una capa 40 de drafter MTP/Eagle (1,59 GiB en MXFP4 mas 0,15 GiB en BF16) para decodificacion especulativa multi-token. El vocabulario es de 262.000 tokens, con `tok_embeddings` en BF16 (1,50 GiB).

El checkpoint derivado de elisepaul mantiene intactos los 512 expertos enrutados en MXFP4 (44,62 GiB, copiados bit a bit), el encoder Pixtral, el proyector, el drafter MTP/Eagle, los gates del router y los embeddings. La unica intervencion es la cuantizacion a NVFP4 (E2M1, escalas E4M3 de grupo 16 con escala global FP32) de las 320 capas lineales densas 2D del tronco activo (`attn/gdp`, `shared_experts`, FFN denso, `routed_expert_{down,up}_proj`) y del `lm_head` de 262.000 entradas, que pasa de 1,50 GiB a aproximadamente 0,42 GiB. Las capas pequenas o no alineadas a 64 (`conv1d`, `w_beta`, `w_decay`, `indexer.wk_weights_proj`, normalizaciones y sesgos) se mantienen en su precision original. El autor no proporciona detalles sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento configurable mediante `reasoning_effort` (en las pruebas se usa `low`).
- Generacion de codigo en varios lenguajes, incluyendo Python y tareas de ingenieria de software evaluadas con Terminal-Bench 4.1.
- Capacidad multimodal imagen-texto mediante el encoder Pixtral de 30 capas, mantenido en BF16 para flujos de trabajo con vision y 3D.
- Decodificacion especulativa mediante la capa MTP/Eagle (MTP-2 en las pruebas), con tasa de aceptacion del 51,8% en las cargas medidas.
- Soporte de agentes y razonamiento multi-paso, validado con `mini-swe-agent` en Terminal-Bench.
- Soporte de llamadas a herramientas compatible con servidores OpenAI (`/v1/chat/completions`).
- Capacidades multilingues (la ficha declara ingles, multilingue y codigo, sin detallar la lista de idiomas).
- Contexto largo de hasta 1M de tokens nativos, con 256K usados en las pruebas de rendimiento.

## Casos de uso

- Agentes de ingenieria de software en local: integrado con vLLM y `mini-swe-agent`, el modelo resuelve tareas de depuracion, consolidacion de checkpoints, compactacion LSM y migraciones de esquema sobre un unico DGX Spark, con 15 de 66 tareas de Terminal-Bench 4.1 resueltas en la configuracion probada.
- Generacion de codigo en produccion con asistente multimodal: el encoder Pixtral permite pasar capturas de interfaz o diagramas junto con el prompt, y las 262.000 entradas de vocabulario cubren identificadores y documentos tecnicos sin tokenizacion fragmentada.
- Atencion al cliente automatizada: la ventana de 262K tokens en servicio permite mantener conversaciones multi-turno extensas con historial completo y documentos adjuntos, con un throughput de 52 tok/s en prosa tecnica.
- Analisis de documentacion tecnica con imagenes: manuales, planos o diagramas se procesan en el mismo contexto que las preguntas del usuario, gracias al proyector y encoder Pixtral en BF16 sin recuantizar.
- Despliegue de un modelo de casi 100B en un equipo de escritorio: para desarrolladores que necesitan un MoE grande sin clúster, el checkpoint cabe en 128 GiB de memoria unificada con 14 GiB de margen a 256K de contexto y cero swap.
- Evaluacion de agentes y pipelines de CI/CD: el servidor vLLM expone una API OpenAI compatible que puede integrarse en flujos de revision de codigo o recuperacion de errores, con `LITELLM_REQUEST_TIMEOUT` ajustado a tareas largas.
- Investigacion en cuantizacion de bajo rango: el repaquete NVFP4/MXFP4 con kernels Humming W4A16 sirve como referencia reproducible para medir precision (similitud coseno 0,999996) y rendimiento en Blackwell GB10.

## Benchmarks y rendimiento

Rendimiento medido en un unico DGX Spark (GB10, 128 GiB LPDDR5x, sin swap), con `/v1/chat/completions` en streaming, `max_model_len=262144`, `reasoning_effort="low"`, `temperature=1.0`, `top_p=1.0`, `min_p=0.005`, vision habilitada (`TORCH_SDPA`), `--async-scheduling`, `--no-enable-flashinfer-autotune`, `--moe-backend humming` y MTP-2:

| Checkpoint | Carga | Total (incluye TTFT) | Decodificacion pura | Aceptacion MTP-2 |
|---|---|---:|---:|---:|
| MXFP4 nativo (`mistralai/NemoChonk-Nano-95B-A7B-Preview`) | Interactiva mixta | aprox. 27,5 tok/s | no disponible | 51,8% |
| `NemoChonk-Nano-95B-A7B-Preview-NVFP4-Spark` | Codigo Python (512 tokens) | 60,8 tok/s | 63,5 tok/s | 51,8% (65,0% / 38,5%) |
| `NemoChonk-Nano-95B-A7B-Preview-NVFP4-Spark` | Prosa tecnica (445 tokens) | 52,0 tok/s | 53,9 tok/s | 51,8% (65,0% / 38,5%) |

Memoria y precision:

- Memoria de GPU ocupada por pesos: 54,57 GiB (frente a 59,0 GiB en el nativo).
- Memoria de sistema con contexto de 256K: 107 GiB de 121 GiB usados, 14 GiB libres, 0 B de swap.
- Precision del repaqueteo de kernels: Humming W4A16 NVFP4 frente a la referencia desquantizada, similitud coseno 0,999996.

Terminal-Bench 4.1 (autoinformado, `mini-swe-agent`, no `mistral-vibe`, 66 tareas):

| Benchmark | Arnés | Resueltas | Tasa global | Tasa local ejecutable |
|---|---|---:|---:|---:|
| Terminal-Bench 4.1 (`terminal-bench/terminal-bench@4.1.0`) | `mini-swe-agent` | 15 / 66 | 22,7% | 23,4% (15 / 64) |

Dos tareas fueron excluidas localmente: `cumulative-layout-shift` (requiere Harbor `skills`) y `jax-speedrun-gpu` (requiere una H100 de 80 GB).

## Requisitos de hardware

- Plataforma objetivo: 1x NVIDIA DGX Spark (Blackwell GB10, compute capability `sm_121`), con 128 GiB de memoria unificada LPDDR5x (aproximadamente 121 GiB usables) y ancho de banda teorico de aproximadamente 273 GB/s.
- VRAM/memoria ocupada por los pesos: 54,57 GiB en el checkpoint NVFP4, frente a 59,0 GiB del MXFP4 nativo. Con contexto de 256K el uso total de memoria del sistema es de 107 GiB de 121 GiB.
- GPU recomendadas: DGX Spark (GB10) como objetivo principal, por su arquitectura Blackwell con soporte de FP4 y memoria unificada. No hay datos de despliegue en A100, H100 o RTX 4090 en la informacion disponible; una H100 de 80 GB es mencionada solo como requisito de una de las tareas excluidas de Terminal-Bench.
- Cabe en GPU de consumo: no hay datos sobre GPUs de consumo (RTX 4090, etc.), y el tamano de pesos (54,57 GiB) excede la VRAM de las tarjetas de consumo habituales; la memoria unificada del GB10 es el escenario probado.
- Opciones de despliegue: vLLM con los kernels Humming W4A16 para NVFP4 y backend MoE `humming`, FlashInfer disponible (en las pruebas se desactiva el autotune), MTP-2 para decodificacion especulativa, `TORCH_SDPA` para vision. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 60,8 tok/s totales y 63,5 tok/s en decodificacion pura para codigo Python; 52,0 tok/s totales y 53,9 tok/s para prosa tecnica; tasa de aceptacion MTP-2 del 51,8%. El nativo MXFP4 queda en aproximadamente 27,5 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en GB10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `elisepaul/NemoChonk-Nano-95B-A7B-Preview-NVFP4-Spark` | 95,2B totales / 6,7B activos | 1M nativo (256K en las pruebas) | 60,8 tok/s (codigo Python), 52,0 tok/s (prosa) | mistral-5-ecosystem-open-weight-license | Hugging Face, 57,2 GB de repo |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95,2B totales / 6,7B activos | 1M nativo | aprox. 27,5 tok/s | mistral-5-ecosystem-open-weight-license | Hugging Face, checkpoint de 58,94 GiB |
| Otros derivados NVFP4 del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 del tronco denso y del `lm_head` introduce un error de reconstruccion minimo (similitud coseno 0,999996), pero altera ligeramente la distribucion numerica frente al modelo base; conviene validar en tareas sensibles.
- Las tasas de Terminal-Bench 4.1 son autoinformadas y se obtuvieron con `mini-swe-agent`, no con el arnes `mistral-vibe` de Mistral, por lo que los resultados pueden diferir con otras herramientas.
- La ficha declara idiomas ingles, multilingue y codigo, sin listado detallado; el comportamiento en idiomas distintos del ingles no esta cuantificado.
- La licencia `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`) exige revisar el archivo `LICENSE.md` antes de cualquier uso comercial; no se detallan aqui las restricciones concretas.
- El checkpoint esta optimizado para un unico DGX Spark (GB10); fuera de esa plataforma no hay garantias de rendimiento ni de kernels compatibles.
- Con contexto de 256K el margen de memoria es de solo 14 GiB en 121 GiB; configuraciones de contexto mayor o cargas paralelas pueden provocar falta de memoria.
- Se asume cero swap en el sistema operativo; cualquier configuracion que habilite swap degradaria drasticamente la latencia de decodificacion.
- Riesgo de alucinacion: no se aportan evaluaciones de factualidad del modelo base en la informacion disponible.
- No hay resultados publicados para MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion proporcionada.
- El modelo tiene 45 descargas y 2 likes en el momento de la ficha; es un derivado reciente, publicado el 23 de diciembre de 2026, con validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/elisepaul/NemoChonk-Nano-95B-A7B-Preview-NVFP4-Spark
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: [LICENSE.md](https://huggingface.co/elisepaul/NemoChonk-Nano-95B-A7B-Preview-NVFP4-Spark/blob/main/LICENSE.md)
- Terminal-Bench 4.1: `terminal-bench/terminal-bench@4.1.0`
