# kingjones777/LFM2.5-24B-A2B-ROCmFP4-GGUF

## Resumen

LFM2.5-24B-A2B-ROCmFP4-GGUF es una cuantización de 4 bits en formato GGUF del modelo LiquidAI/LFM2.5-24B-A2B, un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Liquid AI. Esta versión concreta la publica el usuario kingjones777 y está optimizada para GPUs AMD con arquitectura RDNA 3.5, en particular el chip Strix Halo (Ryzen AI Max+ 395, gfx1151), mediante el tipo de tensor ROCmFP4 que requiere el motor Super ROC, un fork de llama.cpp.

El modelo base emplea 64 expertos con enrutamiento top-4, 40 capas (30 de convolución corta con doble compuerta y 10 de atención con grouped-query attention), 2 capas densas iniciales, tamaño oculto de 2048 y un vocabulario de 128K con embeddings atados. Su contexto nativo es de 131K tokens y el total de parámetros ronda los 24.000 millones, de los cuales solo una fracción se activa por token (denominación A2B).

La relevancia de esta ficha radica en que demuestra que un MoE de ~24B puede ejecutarse en hardware AMD de consumo profesional (Strix Halo con 128 GiB de memoria unificada) a velocidades de generación cercanas a 100 tok/s y procesamiento de prompt de casi 4.000 tok/s, algo que hasta hace poco requería GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 30 capas de convolución corta con doble compuerta + 10 capas de grouped-query attention, 2 capas densas iniciales |
| Parametros totales | 23.971.587.712 (~24B) |
| Parametros activos | 2B (denominación A2B; no se especifica el número exacto en la información disponible) |
| Longitud de contexto | 131K tokens nativos; ejemplo de servicio con 32.768 |
| Tipos de cuantizacion | Q4_0_ROCMFP4 para expertos, atención, proyecciones de convolución corta y feed-forward denso; Q6_K para embedding/head atado; F32 para routers, normas, `exp_probs_b` y estado de convolución corta. 4,53 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (other) |
| Formato de pesos | GGUF (tipo de tensor ROCmFP4, IDs 100+) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido con mezcla de expertos: 64 expertos con selección top-4, 40 capas totales de las cuales 30 son de convolución corta con doble compuerta y 10 de atención con grouped-query attention, más 2 capas densas de entrada. El tamaño oculto es 2048, el vocabulario de 128K con embeddings atados a la cabeza de salida y el contexto nativo de 131K tokens. El modelo no incluye cabeza MTP (multi-token prediction). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

La cuantización aquí presentada se construyó a partir del archivo QAD (quantization-aware) Q4_0 del proveedor, no desde BF16. El autor documenta que aplicar la receta LEAN sobre BF16 produce una perplejidad de 16,0320 (1,044× el Q4_K_M estándar), mientras que partir del archivo QAD reduce la perplejidad a 14,2330 (0,927×), una mejora sustancial de calidad. El proceso usa `llama-quantize` para reconvertir a F16 y después `superroc-quant` con el preset de protección `lfm2moe-v0` (una única regla: `token_embd.weight` en Q6_K). El resultado son 428 tensores a 4,53 bits por peso.

## Capacidades

- Generación de texto conversacional en formato chat.
- Razonamiento y generación de código (el autor reporta pruebas de generación de código con 6 prompts).
- Soporte de tool calling en formato pythonic propio del modelo, incluyendo llamadas obligatorias (`tool_choice` required), con nombre, paralelas y en streaming; el autor reporta 7/7 aciertos con `tool_choice` required y 6/7 en auto.
- Compatibilidad con endpoints de la API de chat (tag `endpoints_compatible`).
- Contexto largo de hasta 131K tokens nativos.
- Capacidades multilingües: no disponible en la información proporcionada.
- No se mencionan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Asistente de código en estación de trabajo AMD: el modelo puede servir como backend local de un asistente tipo Copilot sobre un Ryzen AI Max+ 395, con ~100 tok/s de generación y tool calling funcional, suficiente para autocompletado y refactorización interactiva sin depender de la nube.
- Atención al cliente multi-turno: con 131K tokens de contexto nativo, el modelo puede mantener conversaciones largas con historial extenso y documentos adjuntos, y usar tool calling para consultar sistemas internos.
- Agentes multi-paso en local: la combinación de tool calling (incluidas llamadas paralelas y en streaming) y contexto largo permite orquestar flujos de varios pasos sobre datos privados sin salir del equipo.
- Procesamiento de documentos extensos: prompts de 16K-20K tokens con procesamiento a ~3.700-4.000 tok/s en Strix Halo hacen viable resumir o extraer información de contratos, informes o expedientes largos en segundos.
- Servidor de inferencia en laboratorio con hardware AMD: despliegue con Super ROC (`superroc serve`) expuesto como endpoint compatible con OpenAI para que varios investigadores compartan el modelo en una máquina con memoria unificada de 128 GiB.
- Evaluación de cuantizaciones y benchmarking de kernels ROCm: el repo documenta perplejidad y velocidades comparadas con llama.cpp estándar, por lo que sirve como referencia reproducible para medir mejoras de kernels FP4 en RDNA 3.5.
- Prototipado de pipelines de CI/CD con generación de código: la velocidad de generación corta (~100 tok/s) y el soporte de tool calling permiten integrar el modelo en tareas de revisión o generación de parches dentro de un runner con GPU AMD.

## Benchmarks y rendimiento

Calidad (perplejidad en wikitext-2 test, contexto de 512 tokens, 320 chunks, llama.cpp build ROCmFPX):

| Build | Perplejidad | Ratio vs stock Q4_K_M |
|---|---:|---:|
| Vendor QAD-Q4_0 | 13,9774 | 0,910 |
| Este archivo (LEAN desde QAD) | 14,2330 | 0,927 |
| Stock Q4_K_M | 15,3536 | 1,000 |
| LEAN desde BF16 | 16,0320 | 1,044 |

En Super ROC el mismo archivo mide 14,5655 en la ruta de decode y 14,5154 en prefill por lotes, frente a 14,5560 en llama.cpp (ROCmFPX) con el mismo archivo y texto.

Velocidad en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151, 128 GB, ROCm 7.13.0), una petición a la vez, temperatura 0, caché de prompt en frío, sin drafter:

| Medición | Resultado |
|---|---:|
| Procesamiento de prompt (1.518 tokens) | 2.459,2 tok/s |
| Generación tras ese prompt (hasta 256 tokens) | 97,8 tok/s |
| Generación de código, 6 prompts, media (rango) | 101,8 tok/s (101,7-101,8) |
| Tool calls correctas, tool_choice required / auto | 7/7 / 6/7 |

Con Super Roc 0.26.6 y `-t 0 --prompt-lookup --recipe tuned`: procesamiento de prompt de 3.976 tok/s en prompts de 14.758 a 20.803 tokens y generación de 99,5 tok/s en peticiones cortas de código. Comparativa misma máquina, misma petición, sin drafter (Super Roc 0.21.3 vs llama.cpp ROCm): prompt 3.992 vs 1.914 tok/s (~2K tokens, 2,1×), 3.740 vs 1.725 (~16K, 2,2×), generación corta 103,4 vs 98,6 tok/s (1,05×); a 16K llama.cpp genera más rápido (86,1 vs 79,7 tok/s).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el archivo GGUF ocupa 13.578.191.040 bytes (~13,6 GB), por lo que requiere al menos ~14 GB de memoria de GPU o memoria unificada.
- GPU objetivo principal: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, Strix Halo) y 128 GiB de memoria unificada.
- Otras GPUs AMD (preview): RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante el build AMD Preview 1 de Super ROC; sin velocidades publicadas.
- Si la GPU tiene menos memoria que el modelo, Super ROC puede mantener algunas capas en memoria del sistema a menor velocidad.
- No compatible con llama.cpp estándar: los tipos de tensor ROCmFP4 (IDs 100+) no se cargan en el build oficial. Requiere Super ROC (https://github.com/kingjones30/superroc).
- Despliegue: `superroc serve --host 127.0.0.1 --port 8080 llm -m /ruta/al/gguf --served-model-name lfm2.5 --context 32768`, con `GPU_MAX_HW_QUEUES=2`.
- Throughput y latencia estimados: ver tabla de benchmarks (2.459-3.992 tok/s de prompt processing y ~98-103 tok/s de generación en Strix Halo). La caché de prompt funciona: un prompt repetido de 2.412 tokens alcanza el primer token en 2,2 ms.
- No se recomienda usar drafter: el modelo no tiene cabeza MTP y los drafters DSpark corren exactos pero a la mitad de velocidad que sin drafter.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B-ROCmFP4-GGUF (esta ficha) | ~24B totales, ~2B activos | 131K | lfm1.0 | GGUF ROCmFP4, solo Super ROC | Optimizado para Strix Halo/gfx1151 |
| LiquidAI/LFM2.5-24B-A2B (base) | ~24B totales, ~2B activos | 131K | lfm1.0 | Pesos originales (BF16/QAD) | Requiere cuantización para consumo; referencia de calidad |
| LFM2.5-24B-A2B Q4_K_M (stock) | ~24B totales, ~2B activos | 131K | lfm1.0 | GGUF estándar, llama.cpp | Perplejidad 15,3536; portable a más hardware |

No se dispone en la información proporcionada de comparativas con otros modelos MoE de tamaño similar (por ejemplo, otras familias de ~20-30B con ~2B activos); no disponible.

## Limitaciones y advertencias

- El archivo solo carga en Super ROC; llama.cpp estándar, Ollama, vLLM o TGI no soportan los tipos de tensor ROCmFP4 (IDs 100+). Esto limita la portabilidad.
- Las velocidades publicadas corresponden exclusivamente a Strix Halo (gfx1151); para el resto de GPUs AMD cubiertas por el preview no hay mediciones.
- La cuantización a 4,53 bits introduce pérdida de calidad: perplejidad 14,2330 frente a 13,9774 del QAD original (ratio 0,927 vs stock Q4_K_M).
- El modelo no incluye cabeza MTP y no hay drafter DSpark medido para el modelo de 24B; usar drafter reduce la velocidad a la mitad.
- Licencia lfm1.0: es una licencia "other" con términos propios; es necesario revisar el enlace de licencia antes de uso comercial.
- Idiomas soportados no documentados en la información disponible; no se puede asumir cobertura multilingüe amplia.
- Riesgo de alucinación y sesgos: no hay documentación específica en la información proporcionada; aplican los riesgos habituales de un LLM de ~24B cuantizado a 4 bits.
- Tool calling: aunque funciona en formato pythonic, la tasa en modo auto fue 6/7, no perfecta; en producción conviene usar `tool_choice` required o validación posterior.
- El modelo base es de octubre de 2026 según metadatos del Hub; verificar actualizaciones de la versión base y de Super ROC antes de fijar una versión en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/LFM2.5-24B-A2B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Licencia lfm1.0: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B/blob/main/LICENSE
- Motor Super ROC: https://github.com/kingjones30/superroc
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
- Vídeo de velocidad: https://huggingface.co/kingjones777/LFM2.5-24B-A2B-ROCmFP4-GGUF/resolve/main/media/lfm2.5-24b-a2b.mp4
