# imaquantinizer/iloveattention-lora-phi-3.5-mini-instruct

## Resumen

`iloveattention-lora-phi-3.5-mini-instruct` es un adaptador LoRA (PEFT) publicado por el usuario `imaquantinizer` sobre el modelo base `microsoft/Phi-3.5-mini-instruct`. Su propósito no es mejorar las capacidades generales del modelo, sino enseñarle a interpretar un conjunto de macro-tokens (`<DEF_k>`, `<END_DEF_k>` y `<SYM_k>`, con `k = 0..63`) generados por la librería `dynamic_attention`, que pliega tramos repetidos de un prompt y sustituye las apariciones posteriores por referencias simbólicas.

El mecanismo reduce la longitud efectiva del prompt y, en la misma proporción, el tamaño de la KV cache. Los embeddings de tokens (`embed_tokens` y `lm_head`) se redimensionan y se entrenan, por lo que el tokenizador de este repositorio es obligatorio para cargar el adaptador. El adaptador se entrenó con el dataset `imaquantinizer/iloveattention-macros-v1` y está pensado para escenarios con alta redundancia (logs, código repetido, recuperación tipo needle-in-a-haystack).

Es relevante porque aborda un cuello de botella real: la memoria y el coste de prefill en contextos largos. El autor reporta reducciones de KV cache superiores al 94 % y aceleraciones de entre 3,4x y 4,8x en prefill/decode sobre una Radeon RX 9060 XT de 16 GB con ROCm, aunque las mediciones son con texto sintético y altamente repetitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only `microsoft/Phi-3.5-mini-instruct` |
| Parametros totales | No disponible en la información proporcionada (modelo base: 3.8B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible explícitamente (heredada del modelo base); benchmarks realizados con prompts de hasta 7234 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se carga en bfloat16 en el ejemplo oficial) |
| Idiomas soportados | Inglés (`language: en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se añade mediante PEFT sobre el transformer decoder-only Phi-3.5-mini-instruct, sin modificar la arquitectura base salvo por el redimensionamiento de la tabla de embeddings y de la cabeza de salida (`embed_tokens` y `lm_head`) para acomodar los 64 conjuntos de macro-tokens. El uso correcto requiere llamar a `resize_token_embeddings(len(tokenizer))` antes de cargar el adaptador para que las formas coincidan.

El entrenamiento se realizó sobre el dataset `imaquantinizer/iloveattention-macros-v1`, de naturaleza sintética y con patrones altamente repetitivos: desreferenciación de macros, needle-in-a-haystack e intercalado de logs y código. No se informa del número de tokens, la composición exacta del dataset ni de si se aplicó RLHF o DPO. La innovación principal no está en la arquitectura del adaptador sino en el pipeline con la librería `dynamic_attention`: la primera aparición de un tramo repetido se marca con `<DEF_k>` ... `<END_DEF_k>` y las posteriores con `<SYM_k>`, de modo que el prefijo se comprime y la KV cache se reduce en la misma fracción. El adaptador enseña al modelo a leer y responder preguntas sobre esa forma comprimida. El ejemplo oficial aplica el modo `mad` con `experimental_output_fold=False` y namespace `apply.iloveattention.true`, con soporte explícito para ROCm y AMD.

## Capacidades

- Generación de texto conversacional y de instrucciones, heredadas del modelo base Phi-3.5-mini.
- Lectura y respuesta sobre prompts comprimidos con marcos `<DEF_k>` / `<END_DEF_k>` / `<SYM_k>` (hasta 64 símbolos definibles simultáneamente).
- Recuperación de información en contextos largos con alta redundancia (needle-in-a-haystack sintético).
- Compresión de prefijos con cierre dinámico de la atención sobre la parte repetida.
- Capacidad de aprovechar la reducción de KV cache para manejar prompts que en el modelo base agotarían la VRAM.
- Soporte de ROCm y aceleración SDPA nativa en GPU AMD.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes o razonamiento multi-paso específicas del adaptador: no disponible.
- Multilingüe: no; el adaptador está etiquetado solo en inglés.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Compresión de logs en producción: para prompts que contienen plantillas repetitivas (errores con el mismo stack trace, líneas de log con la misma estructura), la librería pliega los tramos repetidos con `<DEF_k>`/`<SYM_k>`, el adaptador lee la versión comprimida y se logra la misma respuesta con una fracción de la KV cache.
- Atención a código repetitivo: en revisión o resumen de ficheros con bloques de boilerplate idénticos, la cadena repetida se colapsa y el modelo puede seguir respondiendo preguntas sobre el código restante sin saturar la ventana.
- Búsqueda needle-in-a-haystack sobre documentos duplicados: cuando el corpus contiene múltiples copias de un mismo anexo, la compresión reduce el coste de prefill y mantiene el recall del dato buscado (según el autor, 100 % en 8/8 muestras sintéticas).
- Despliegue en GPU de consumo con VRAM limitada: en el benchmark del autor, un prompt de 7234 tokens con el modelo base rozaba el límite de 16 GiB y a 256 líneas provocaba OOM; con compresión el mismo tipo de prompt baja a ~295 tokens y ~113 MiB de KV cache.
- Evaluación en placas AMD con ROCm: el adaptador y la librería están probados sobre Radeon RX 9060 XT (`gfx1200`) con PyTorch ROCm 7.16, lo que permite montar un pipeline de investigación sobre hardware AMD sin depender de CUDA.
- Investigación sobre reducción de KV cache y atención dinámica: como referencia reproducible para experimentos que comparen la atención densa frente a mecanismos de plegado de prefijo.
- Preprocesado de prompts largos antes de un pipeline de generación: la función `da.compress(long_text, mode="mad")` actúa como paso previo, independiente del modelo de generación, útil para medir el impacto de la compresión sobre el modelo base.

## Benchmarks y rendimiento

Mediciones del autor sobre AMD Radeon RX 9060 XT (`gfx1200`, 16 GB), PyTorch ROCm 7.16, SDPA nativo, con `microsoft/Phi-3.5-mini-instruct` + este adaptador.

Test 1: `haystack_lines=64, decode=16, samples=8`

| Modo | Prompt (toks) | Reduccion KV (%) | KV cache (KiB) | Prefill (ms) | Decode (ms) | Total (ms) | Speedup | Recall NIAH |
|---|---|---|---|---|---|---|---|---|
| base | 3634.0 | +0.0 | 1 395 456.0 | 1562.36 | 605.63 | 2167.99 | 1.00x | 100.0 % (8/8) |
| mad | 210.5 | +94.2 | 80 832.0 | 118.68 | 515.00 | 633.68 | 3.42x | 100.0 % (8/8) |
| safe | 210.5 | +94.2 | 80 832.0 | 117.75 | 511.06 | 628.81 | 3.45x | 100.0 % (8/8) |

Test 2: `haystack_lines=128, decode=64, samples=8`

| Modo | Prompt (toks) | Reduccion KV (%) | KV cache (KiB) | Prefill (ms) | Decode (ms) | Total (ms) | Speedup | Recall NIAH |
|---|---|---|---|---|---|---|---|---|
| base | 7234.0 | +0.0 | 2 777 856.0 | 3400.89 | 834.96 | 4235.85 | 1.00x | 100.0 % (8/8) |
| mad | 294.6 | +95.9 | 113 136.0 | 172.39 | 716.19 | 888.58 | 4.77x | 100.0 % (8/8) |
| safe | 296.4 | +95.9 | 113 808.0 | 171.74 | 714.03 | 885.76 | 4.78x | 100.0 % (8/8) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. A `haystack_lines=256` la ejecución base agotó la memoria en 16 GiB (OOM de `HIPCachingAllocator` durante el forward base); `haystack_lines=128` funcionó con la versión base cerca del techo de VRAM. No se reportan resultados de la Radeon 780M (`gfx1103`), que el código soporta pero no está benchmarkada.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa ~1,3 GB en el repositorio; el modelo base Phi-3.5-mini en bfloat16 necesita aproximadamente 7-8 GB de pesos, por lo que el conjunto entra holgadamente en 16 GB y de forma justa en 12 GB.
- Por encima de ese margen, la KV cache es el factor limitante: en `haystack_lines=128` el modo base ocupa ~2,7 GiB de KV cache y en el test de 256 líneas se produce OOM en 16 GiB; el modo comprimido reduce la KV cache a ~110 MiB en esos mismos tests.
- GPU probadas: Radeon RX 9060 XT (`gfx1200`, 16 GB) con PyTorch ROCm 7.16 y SDPA nativo.
- GPU AMD mencionadas pero no benchmarkadas: Radeon 780M (`gfx1103`).
- Cabe en GPU de consumo: sí, en modelos con al menos 12-16 GB de VRAM (RX 9060 XT 16 GB, RX 7900 XTX 24 GB, RTX 4090 24 GB, RTX 4080 16 GB). Modelos como RTX 3060 de 12 GB quedarían muy justos con el modo base.
- Opciones de despliegue: `transformers` + `peft` (único camino documentado en la ficha), con `attn_implementation="sdpa"` y `device_map={"": 0}`. La librería `dynamic_attention` se instala desde `git+https://github.com/fatal-distro-user/dynamic_attention`. vLLM, llama.cpp, Ollama y TGI no están documentados en la información proporcionada.
- Latencia y throughput observados en el benchmark: `mad` pasa de 3400.89 ms a 172.39 ms de prefill (7234 → 294.6 tokens de prompt) en el segundo test; el decode mejora de 834.96 ms a 716.19 ms con `decode=64`. La ganancia se concentra fundamentalmente en prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adaptador `iloveattention` sobre Phi-3.5-mini | ~3.8B base + LoRA | Heredado de Phi-3.5-mini (no especificado) | Compresión de prompts con macro-tokens y atención dinámica | MIT | Hugging Face (50 descargas, 0 likes, repo 1,3 GB) |
| `microsoft/Phi-3.5-mini-instruct` | 3.8B | 128K tokens (según las especificaciones públicas del modelo base; no confirmado en la información proporcionada) | Transformer decoder-only con atención de contexto largo | MIT | Hugging Face |
| Otros adaptadores LoRA para compresión de contexto | No disponible | No disponible | No disponible | No disponible | No disponible |

No se ha encontrado información en la búsqueda sobre alternativas directas que apliquen un esquema de macro-tokens `<DEF_k>`/`<SYM_k>` comparable. El contraste más relevante es frente al modelo base sin adaptador, que a 7234 tokens necesita ~2,7 GiB de KV cache y ~4,2 s de latencia total frente a ~0,89 s con el modo `mad`.

## Limitaciones y advertencias

- El entrenamiento se hizo con datos sintéticos altamente repetitivos; las ganancias sobre texto natural con poca redundancia serán mucho menores.
- El recall NIAH del 100 % se midió en un banco sintético con 8 muestras por test, no es una garantía general de contexto largo.
- El adaptador exige el tokenizador del repositorio y la llamada `resize_token_embeddings(len(tokenizer))` antes de cargar el LoRA; sin ello fallan las formas de los embeddings.
- Si la carga falla con un argumento `astra_config` inesperado, hay que actualizar `peft` (el adaptador se guardó con peft 0.22.0) o eliminar la clave `astra_config` de `adapter_config.json`.
- Los benchmarks son de una única GPU AMD; el resto de hardware no está medido.
- El idioma de entrenamiento es solo inglés; no hay validación multilingüe.
- Riesgo de alucinación heredado del modelo base Phi-3.5-mini; el adaptador no mitiga ese problema.
- Sesgos conocidos del modelo base: no disponible en la información proporcionada. El adaptador no los evalúa.
- Impacto limitado en tareas de generación de código o escritura creativa: fuera del entrenamiento sintético, la compresión no aporta nada y el modelo se comporta como el base.
- La licencia MIT permite uso comercial y modificación, pero al derivar de Phi-3.5-mini-instruct conviene revisar también la licencia del modelo base.
- El adaptador se publica como PEFT: no es un modelo empaquetado; requiere el modelo base y la instalación de la librería `dynamic_attention` desde su repositorio de GitHub.
- La librería `dynamic_attention` es un proyecto personal (`fatal-distro-user`), lo que implica un riesgo de mantenimiento y soporte.
- Aunque la arquitectura permite ampliar hasta 64 símbolos, la compresión solo funciona si los tramos repetidos son exactos; variaciones mínimas (espacios, marcas de tiempo) rompen el plegado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/imaquantinizer/iloveattention-lora-phi-3.5-mini-instruct
- Modelo base: https://huggingface.co/microsoft/Phi-3.5-mini-instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/imaquantinizer/iloveattention-macros-v1
- Repositorio de `dynamic_attention`: https://github.com/fatal-distro-user/dynamic_attention
