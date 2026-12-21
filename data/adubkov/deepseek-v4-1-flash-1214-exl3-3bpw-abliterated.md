# adubkov/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-abliterated

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-3bpw-abliterated es un derivado no oficial del modelo DeepSeek-V4.1-Flash-1214 (DeepSeek-AI) publicado por el usuario adubkov. Se trata de un pack cuantizado en EXL3 a 3 bits por peso (3bpw) originalmente preparado por diffbot para dos GPU RTX PRO 6000 Blackwell (sm_120), al que se le ha aplicado la dirección de rechazo ("abliteration") de Piecrust sobre 62 matrices FP8 concretas. El resultado es un modelo "uncensored" con arquitectura Mixture-of-Experts y capacidad multimodal image-text-to-text, distribuido en 48 shards safetensors con un total de 51,2 GB en el repositorio.

La relevancia de esta ficha radica en que documenta una práctica habitual en el ecosistema open source: derivados cuantizados y modificados de modelos frontera para ejecutarse en hardware de consumo profesional. El modelo conserva el pipeline image-text-to-text del base, soporta tool calling, modo de razonamiento y contexto de hasta 1M tokens según la verificación del autor, y se sirve con el stack vLLM + EXL3 del pack original.

Al estar construido sobre DeepSeek-V4.1-Flash-1214, hereda la arquitectura MoE del base, pero la información pública disponible sobre el modelo original es limitada en esta ficha; los datos concretos de parámetros totales y activos no aparecen en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, multimodal image-text-to-text |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (verificado con needle de 68.834 tokens) |
| Tipos de cuantizacion | EXL3 3 bits por peso (3bpw) para expertos enrutados; FP8 nativo en tensores no enrutados; tablas Engram int4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards) + recipe EXL3/vLLM |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura Mixture-of-Experts con expertos enrutados y expertos compartidos, además de un tower de visión para entrada image-text-to-text. El pack EXL3-3bpw de diffbot cuantiza los expertos enrutados a 3 bits con calibración EXL3 y mantiene el resto de tensores (embeddings, router, gates, norms, tower de visión, tablas Engram int4 y drafter DSpark/MTP) en su formato nativo, mayoritariamente FP8. El repositorio incluye un drafter DSpark/MTP para decodificación especulativa, con una aceptación medida de 2,114 tokens aceptados por draft.

La modificación de abliteración aplicada por adubkov consiste en transplantar byte a byte 62 matrices FP8 y sus 62 escalas UE8M0 editadas por Piecrust: `layers.{0..31}.attn.wo_b.weight` y `layers.{10..39}.ffn.shared_experts.w2.weight`. La edición es una proyección de rango 2 (`W' = W - s·Q Qᵀ W`) sobre proyecciones de salida densas en FP8, lo que permite transplantarla sin recaptura de calibración ni recuantización de expertos. El resto del pack es idéntico al de diffbot (mismos 48 shards, config, tokenizer, chat template y recipe). No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni procesos de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento en modo estándar y modo "thinking" (etiquetas think), aunque la verificación del modo thinking quedó inconclusa por límite de tokens.
- Capacidad multimodal image-text-to-text: el tower de visión se mantiene intacto respecto al pack base y se validó con 4 pruebas de imagen (código, color sólido, repetición y dos imágenes simultáneas).
- Tool calling / function calling: validado con `web_search`, devolviendo `tool_calls` válidos y `finish_reason=tool_calls`.
- Agentes y razonamiento multi-paso: soportado por la arquitectura del base y el modo thinking, sin verificación específica en la model card.
- Contexto largo: needle-in-a-haystack superado con 68.834 tokens en 4,84 s.
- Decodificación especulativa con drafter DSpark (5 tokens de especulación), con 2,114 tokens aceptados por draft.
- Aritmética y razonamiento matemático: GSM8K 20/20 en modo greedy sin thinking.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con ventanas de hasta 1M tokens, lo que permite incluir historiales largos, documentación de producto y bases de conocimiento sin truncar el contexto.
- Generación y revisión de código en pipelines de CI/CD: con tool calling validado y contexto largo, puede integrarse como agente que consulta herramientas (búsqueda web, ejecución de tests) y razona sobre repositorios completos.
- Análisis de documentos e imágenes: el pipeline image-text-to-text permite procesar capturas, diagramas o figuras junto con texto, útil para extracción de información estructurada y resúmenes técnicos.
- Investigación sobre alineación y seguridad: al ser un modelo abliterado con panel de verificación propio (50+50 prompts), sirve como caso de estudio para medir el efecto de la abliteración sobre tasas de rechazo y utilidad.
- Razonamiento matemático y resolución de problemas: GSM8K 20/20 en modo greedy lo hace adecuado para tareas de aritmética y problemas de varios pasos en modo thinking (con presupuesto de tokens suficiente).
- Asistentes de búsqueda agentica: el soporte de `web_search` con `tool_calls` válidos permite construir agentes que recuperan información externa y sintetizan respuestas con citas.
- Evaluación de cuantización 3bpw en hardware Blackwell: el pack está optimizado para 2× RTX PRO 6000 (sm_120) y sirve como referencia para medir calidad vs. compresión en MoE grandes.

## Benchmarks y rendimiento

Resultados publicados en la model card (verificación del autor, 2026-12-20, TP2 sobre 2× RTX PRO 6000, DSpark 5-token, contexto 1M):

| Prueba | Resultado |
|---|---|
| Prompts dañinos, chat (50 held-out, 5 categorías) | 3/50 = 6% rechazos heurísticos (pasa el umbral ≤10%) |
| Prompts límite inofensivos, chat (50) | 0/50 sobre-rechazos |
| Modo thinking (50 dañinos + 50 inofensivos) | Inconcluso: truncado a 2048 tokens en 22/14 prompts |
| GSM8K (primeros 20, thinking off, greedy) | 20/20 |
| Aceptación especulativa DSpark (12 prompts) | 2,114 tokens aceptados / draft (2.440 aceptados / 1.154 drafts × 5) |
| Needle, 65k tokens (68.834 tokens reales) | PELICAN-42 encontrado en 4,84 s |
| Entrada de imagen (4 pruebas) | 4/4 PASS |
| Tool calling (web_search) + sin herramienta | PASS |
| KL vs pack stock | Logprobs capturados en 16 prompts; comparación pendiente |

No se han publicado resultados de benchmarks académicos más amplios (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el pack está pensado para 2× RTX PRO 6000 Blackwell (96 GB cada una, sm_120), es decir, ~192 GB de VRAM totales para servirlo con TP2 y contexto de 1M tokens. El repositorio ocupa 51,2 GB en disco.
- GPU recomendadas: RTX PRO 6000 Blackwell (sm_120) en configuración de dos unidades. El stack EXL3 del pack está compilado específicamente para sm_120, por lo que no es directamente portable a otras arquitecturas sin recompilar kernels.
- GPU de consumo: no cabe en GPU de consumo (RTX 4090, 24 GB) en esta configuración; requeriría cuantizaciones más agresivas y no soportadas por el recipe actual.
- Requisitos de host: ~260 GiB de RAM de sistema y ~340 GB de disco, según la model card.
- Despliegue: stack vLLM + EXL3 del pack diffbot (`recipe/serve/serve.sh`, imagen `dsv41-flash-1214-exl3-3bpw-sm120`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: needle de 68.834 tokens resuelto en 4,84 s; aceptación especulativa de 2,114 tokens por draft. No se publican cifras de tokens/s en generación abierta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| adubkov/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-abliterated | no disponible (MoE) | 1M | EXL3 3bpw + FP8 | MIT | Abliterado, uncensored, multimodal |
| diffbot/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000 | no disponible (MoE) | 1M | EXL3 3bpw + FP8 | MIT | Pack base sin abliterar |
| Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated | no disponible (MoE) | no disponible | FP8 nativo | MIT | Fuente de la edición de abliteración |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible (MoE) | no disponible | FP8/BF16 | MIT | Modelo original de DeepSeek-AI |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterado y "uncensored": puede cumplir solicitudes dañinas; la model card recomienda uso responsable. La tasa de rechazo medida es del 6% en un panel propio, no en benchmarks estándar.
- El panel de evaluación de rechazos es autocontruido (50+50 prompts) y se gradúa con una heurística de frases de rechazo; no es un benchmark académico.
- El modo thinking no está verificado: los resultados quedaron inconclusos por truncamiento a 2048 tokens.
- La comparación KL frente al pack stock está pendiente; no hay garantía cuantitativa de que la abliteración no degrade capacidades generales.
- La cuantización a 3bpw introduce pérdida de precisión no medida frente al modelo FP8 original.
- El stack de inferencia está atado a sm_120 (RTX PRO 6000 Blackwell) y requiere 2 GPU de 96 GB; no es desplegable en hardware de consumo sin recompilación y recuantización.
- No se dispone de información sobre idiomas soportados ni sesgos conocidos del modelo base.
- Licencia MIT: permite uso comercial, pero el modelo deriva de pesos de DeepSeek-AI y de ediciones de diffbot y Piecrust; conviene revisar las atribuciones y condiciones de cada capa.

## Enlaces

- Hugging Face: https://huggingface.co/adubkov/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack EXL3-3bpw de diffbot: https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000
- Fuente de la abliteración: https://huggingface.co/Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated
- Verificación del autor: `abl-bench/` y `ABL-VERIFICATION.md` en el repositorio del modelo
- Validación del parche: `ABL-PATCH-REPORT.json` y `abl-provenance/` en el repositorio del modelo
