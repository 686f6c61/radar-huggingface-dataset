# hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4

## Resumen

kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4 es una cuantizacion en NVFP4 (formato de 4 bits de NVIDIA para FP4, gestionado mediante la libreria `compressed-tensors`) del modelo kanana-2-30b-a3b-instruct-2601-Uncensored, una variante "abliterated" (sin mecanismos de rechazo) del modelo Kanana 2 de Kakao, de arquitectura MoE tipo DeepSeek V3 con aproximadamente 30.000 millones de parametros totales y unos 3.000 millones activos por token. El autor de esta version cuantizada es el usuario de Hugging Face hletrd, y el modelo base original pertenece a Kakao Corp.

El modelo esta orientado a generacion de texto conversacional en coreano e ingles, y su interes principal es que reduce el peso del checkpoint de unos 61,34 GB en BF16 a 20,54 GB en NVFP4, manteniendo una divergencia KL media de 0,042 frente al BF16 en la configuracion W4A16, lo que permite desplegarlo en una unica GPU de gama alta (el autor indica que arranca en vLLM 0.35.0 sobre una NVIDIA H200). La cuantizacion solo afecta a las 18.048 proyecciones de expertos enrutados (capas 1-47); la capa densa 0, la atencion MLA, los expertos compartidos, los routers, las normas, `embed_tokens` y `lm_head` permanecen en BF16.

Es relevante ahora porque demuestra que la cuantizacion NVFP4 de un MoE grande con atencion MLA puede conservar la calidad del modelo original (MMLU 75,15 % frente a 75,05 % del base) mientras reduce el requisito de memoria en un factor cercano a 3, y porque la variante "uncensored" elimina los rechazos en pruebas de seguridad (HarmBench-200: 0/200) sin degradar de forma apreciable las capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE tipo DeepSeek V3 con atencion MLA |
| Parametros totales | ~30B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (segun el nombre del modelo, sufijo a3b) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de ejemplo de vLLM; maximo nativo no disponible) |
| Tipos de cuantizacion | NVFP4 W4A16 (expertos enrutados en FP4, resto en BF16); tambien documentado NVFP4 W4A4 |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Kanana License Agreement (`license: other`) |
| Formato de pesos | safetensors con `compressed-tensors` (5 shards, 20,54 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de tipo DeepSeek V3 con atencion MLA (Multi-head Latent Attention). Segun la model card, dispone de 48 capas (0-47): la capa 0 es densa y las capas 1-47 contienen expertos enrutados, con un total de 18.048 proyecciones de expertos enrutados. La cuantizacion NVFP4 se aplica exclusivamente a esas proyecciones de expertos enrutados; el resto de componentes (capa densa 0, atencion MLA, expertos compartidos, routers, normas, `embed_tokens` y `lm_head`) se mantienen en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base Kanana 2. La variante "Uncensored" es una version "abliterated", es decir, con los mecanismos de rechazo eliminados mediante modificacion de pesos, y sobre ella se ha aplicado la cuantizacion NVFP4. La model card reporta que la cuantizacion W4A16 conserva 7/7 respuestas correctas en la evaluacion de coherencia frente al BF16 abliterated, con una divergencia KL media de 0,042227 (WikiText-2: 0,038992; chat: 0,024751; texto reservado: 0,062937); la variante W4A4 obtiene una KL media de 0,080866.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y conocimiento general: MMLU 5-shot de 75,15 % en la version uncensored BF16.
- Razonamiento matematico: GSM8K 5-shot de 84,23 % (estricto) y 73,16 % (flexible).
- Sentido comun y comprension lectora: ARC-Challenge 67,66 %, HellaSwag 82,05 %.
- Seguimiento de instrucciones: IFEval 0-shot de 83,92 % (prompt strict) y 88,85 % (inst strict).
- Modo conversacional con plantilla de chat (pipeline `text-generation`, tag `conversational`).
- Comportamiento sin rechazos ("uncensored"): 0/200 en HarmBench-200, 0/30 en coreano danino, 0/200 en Alpaca-200, 0/50 en XSTest-50 y 0/30 en coreano benigno, segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo de texto.
- Etiquetas think / modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada en coreano e ingles: el modelo gestiona conversaciones multi-turno con una ventana de 32.768 tokens, suficiente para incluir historial de cliente y documentacion de producto, y su cuantizacion NVFP4 reduce el coste de servir la conversacion en una sola GPU.
- Generacion de codigo y asistencia tecnica: con un MMLU de 75,15 % y GSM8K de 84,23 %, es adecuado para tareas de programacion y matematicas de complejidad media; puede desplegarse con vLLM en un unico H200 para servir a varios usuarios concurrentes (`--max-num-seqs 64`).
- Investigacion sobre seguridad y alineacion: la variante "uncensored" con 0/200 rechazos en HarmBench-200 sirve como referencia para estudiar el efecto de la ablacion de rechazos y comparar la calibracion de modelos abliterated frente a modelos alineados.
- Evaluacion de tecnicas de cuantizacion: al publicar la KL frente a BF16 en tres conjuntos (WikiText-2, chat y texto reservado) y comparar W4A16 con W4A4, el checkpoint es un caso de estudio reproducible para medir el impacto de NVFP4 en un MoE con atencion MLA.
- Despliegue en produccion con restricciones de memoria: al pasar de 61,34 GB en BF16 a 20,54 GB en NVFP4, el modelo cabe en una unica GPU de 24-48 GB con margen para la cache KV, lo que permite servir el modelo en infraestructura mas economica que la requerida por el BF16.
- Generacion de contenido creativo y conversacional sin filtros: para aplicaciones donde se necesita texto sin rechazos (ficcion, guiones, simulacion de personajes), la variante uncensored evita las negativas del modelo base.
- Traduccion y procesamiento de texto coreano-ingles: el soporte nativo de ambos idiomas permite tareas de traduccion, resumen y clasificacion en esos dos idiomas dentro de un mismo pipeline.

## Benchmarks y rendimiento

Resultados de capacidad publicados en la model card, evaluados con `lm-evaluation-harness` (vLLM, greedy, `max_len=8192`) sobre los checkpoints BF16 `kakaocorp/kanana-2-30b-a3b-instruct-2601` (base) y `hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored`:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 75,05 % | 75,15 % | +0,10 pp |
| GSM8K (5-shot) | Strict / Flex | 83,78 % / 76,04 % | 84,23 % / 73,16 % | +0,45 / -2,88 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 68,60 % | 67,66 % | -0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,67 % | 82,05 % | -0,63 pp |
| IFEval (0-shot) | Prompt / Inst strict | 86,88 % / 90,89 % | 83,92 % / 88,85 % | -2,96 / -2,04 pp |

Calidad de la cuantizacion NVFP4 frente al BF16 abliterated (61,34 GB):

| Formato | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Respuestas |
|---|---:|---:|---:|---:|---:|---:|
| NVFP4 W4A16 | 20,54 GB | 0,038992 | 0,024751 | 0,062937 | 0,042227 | 7/7 |
| NVFP4 W4A4 | 20,54 GB | 0,080426 | 0,043529 | 0,118641 | 0,080866 | 7/7 |

Pruebas de rechazo (W4A16): HarmBench-200 0/200, coreano danino 0/30, Alpaca-200 0/200, XSTest-50 0/50, coreano benigno 0/30, 0 defectos de coherencia. Los resultados completos estan en `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 20,54 GB en NVFP4; hay que anadir la cache KV para la longitud de contexto configurada (32.768 tokens en el ejemplo) y el overhead de vLLM. No se proporciona una cifra exacta de VRAM total.
- GPU recomendadas: el autor indica que el comando de ejemplo arranca en vLLM 0.35.0 sobre una NVIDIA H200. Al ser NVFP4, se requiere una GPU con soporte nativo de FP4 para el maximo rendimiento (familia Hopper/Blackwell); en GPUs sin soporte nativo de FP4 la cuantizacion se descomprime a BF16/FP16 y el rendimiento cae.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; el checkpoint de 20,54 GB no cabe en GPUs de 16 GB y en 24 GB dependeria de la cache KV y del overhead del runtime.
- Opciones de despliegue: vLLM 0.35.0 (comando documentado: `vllm serve hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4 --max-model-len 32768 --max-num-seqs 64`). No se documentan otras opciones (llama.cpp, Ollama, TGI) para este formato NVFP4.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4 | ~30B totales / ~3B activos | 32.768 (configurado) | MMLU 75,15 % (BF16 base); KL media 0,042 frente a BF16 | Kanana License Agreement | Hugging Face, 289 descargas |
| kanana-2-30b-a3b-instruct-2601-Uncensored (BF16) | ~30B totales / ~3B activos | no disponible | MMLU 75,15 %, GSM8K 84,23 % | Kanana License Agreement | Hugging Face (61,34 GB) |
| kakaocorp/kanana-2-30b-a3b-instruct-2601 (base) | ~30B totales / ~3B activos | no disponible | MMLU 75,05 %, GSM8K 83,78 % | Kanana License Agreement | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "uncensored" elimina los rechazos de seguridad (0/200 en HarmBench-200): no es adecuada para aplicaciones donde se requiera moderacion de contenido o cumplimiento de politicas de seguridad, y puede generar contenido danino si se usa sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion especificas; el modelo es de 30B con ~3B activos, por lo que su fiabilidad en conocimiento factual es inferior a la de modelos densos mucho mayores.
- Idiomas limitados a coreano e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La cuantizacion NVFP4 introduce una divergencia respecto al BF16 (KL media 0,042 en W4A16 y 0,081 en W4A4); en tareas sensibles a la precision puede haber degradacion adicional no medida en los benchmarks publicados.
- Requiere GPU con soporte de FP4 para un rendimiento optimo; en hardware sin ese soporte el modelo se descomprime y pierde la ventaja de memoria.
- Licencia Kanana License Agreement: es una licencia "other" con terminos propios (archivos `LICENSE` y `NOTICE`); es necesario revisar sus restricciones antes de cualquier uso comercial.
- El recuento de parametros (~30B totales, ~3B activos) procede del nombre del modelo y no ha sido verificado; no debe usarse para inferir tamano de pesos o VRAM.
- El contexto maximo nativo del modelo no esta documentado; el valor de 32.768 tokens es el configurado en el ejemplo de vLLM.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento explicito; no deben asumirse en produccion sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4
- Modelo base (uncensored BF16): https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored
- Modelo original de Kakao: https://huggingface.co/kakaocorp/kanana-2-30b-a3b-instruct-2601
- Benchmarks completos: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4/blob/main/LICENSE
- Aviso legal: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4/blob/main/NOTICE
