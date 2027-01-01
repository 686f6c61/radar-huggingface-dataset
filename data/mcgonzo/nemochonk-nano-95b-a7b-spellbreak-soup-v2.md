# mcgonzo/NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v2

## Resumen
NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v2 es un modelo multimodal de tipo image-text-to-text publicado por el usuario mcgonzo en Hugging Face el 29 de diciembre de 2026. Se construye como un "merge" ponderado de cinco adaptadores sobre el checkpoint base `spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored` (revision `b87057075ee4ea8a3a597f9718e973a1c176bed4`), conservando la disposicion nativa de pesos MXFP4/BF16, los routers y el codificador de vision Pixtral.

El objetivo declarado es establecer una linea base multimodal estable y sin censura con capacidad general solida antes de entrenar adaptadores de bajo rango y un sidecar de profundidad recurrente. El nombre indica una arquitectura Mixture of Experts (MoE) con aproximadamente 95 000 millones de parametros totales y unos 7 000 millones activos por token (A7B), aunque la model card no detalla el numero exacto de parametros ni la longitud de contexto. Es relevante ahora porque forma parte de la familia NemoChonk Omni, destinada a razonamiento multimodal con despliegues eficientes en VRAM gracias a la cuantizacion MXFP4 y a la activacion dispersa.

La licencia es la Mistral 5 Ecosystem Open-Weight License, lo que condiciona el uso comercial y la redistribucion. El repositorio ocupa 63,3 GB y acumula 30 descargas y 1 like en el momento de redactar esta ficha, por lo que se trata de una publicacion reciente y poco contrastada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal con codificador de vision Pixtral; pesos nativos MXFP4/BF16 |
| Parametros totales | ~95B (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | ~7B (segun el sufijo A7B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados) + BF16 (shards consolidados); no se documentan otras cuantizaciones (GGUF, AWQ, etc.) |
| Idiomas soportados | no disponible (la evaluacion interna incluye pruebas en aleman e ingles) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`, `LICENSE.md`) |
| Formato de pesos | Safetensors consolidados (MXFP4 + BF16) con `consolidated.safetensors.index.json`; tokenizer `tekken.json`, `params.json` |

## Arquitectura y entrenamiento
El modelo es un transformer MoE multimodal que combina un decodificador de lenguaje con expertos enrutados en formato MXFP4 y un codificador de vision Pixtral, segun se desprende de la model card ("preserving routed MXFP4 experts, routers, and the Pixtral vision encoder"). Se hereda del checkpoint base `spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored`, manteniendo la disposicion de pesos y el tokenizer sin cambios.

El entrenamiento no se describe de forma completa en la informacion disponible (no se indica numero de tokens ni composicion del dataset). Si se detalla el proceso de fusion: se combinaron cinco adaptadores mediante un merge ponderado con los siguientes pesos: `breadchonk_v4` 0,85; `batschu_de_v3` 0,15; `batschu_en_v3` 0,15; `amaanq_dpo_r2` 0,75; y `pi_adapted` 0,80. La model card no aclara si esta tecnica es un task arithmetic o un SLERP/TIES con pesos ajustados, ni detalla innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; no hay informacion disponible al respecto. Si se menciona la existencia de manifestos de reproduccion (`MERGE_MANIFEST.json` y `MANIFEST.json`) para auditar el proceso.

## Capacidades
- Generacion de texto multimodal: el pipeline es image-text-to-text, por lo que acepta imagenes y texto como entrada (codificador Pixtral).
- Razonamiento: la model card y los tags incluyen "reasoning"; la evaluacion interna mide GPQA-100, MMLU-100, ARC-50 y MCQ-250.
- Generacion de codigo: la evaluacion registra "Code checks 3/3", lo que indica capacidad basica de codigo, aunque no se detallan tareas.
- Multilingue: se evaluan metricas en aleman (PPL en aleman no visto, fuga CJK en aleman) y en ingles, lo que confirma al menos cobertura practica de ambos idiomas; la lista completa de idiomas no esta disponible.
- Modo sin censura: los tags incluyen "uncensored" y se reporta "Dark-RP refusals 0/4", es decir, no rechaza peticiones evaluadas como de contenido oscuro o roleplay.
- Estabilidad de razonamiento: se reporta "Reasoning loops 0", indicativo de ausencia de bucles de razonamiento en el harness interno.
- El modelo no documenta tool calling, function calling, modo thinking explicito ni soporte de audio en la informacion disponible.

## Casos de uso
- Inferencia multimodal de imagenes con descripcion y razonamiento: usado en pipelines de analisis de imagenes tecnicas o documentos escaneados mediante el codificador Pixtral.
- Despliegue en entornos con VRAM limitada: gracias a la cuantizacion MXFP4 y a los ~7B parametros activos del MoE, puede servir como alternativa mortgerada a modelos densos de 70B, con un footprint total mayor (63,3 GB en repo) pero activacion por token mas ligera.
- Evaluacion comparativa de adaptadores LoRA: el proposito explicito es ser "baseline" para comparar los futuros adaptadores `NemoChonk-Nano-95B-A7B-Omni-v3-LoRA`, lo que lo hace util en estudios internos de fine-tuning.
- Aplicaciones en aleman e ingles: por las pruebas registradas en ambos idiomas, es adecuado para tareas bilingues de generacion, resumen o extraccion sobre imagenes y texto.
- Escenas de roleplay o generacion creativa sin filtros: los tags "uncensored" y la metrica de cero rechazos en "Dark-RP" lo orientan a este nicho, si bien esto exige controles propios de moderacion en produccion.
- Investigacion en arquitecturas MoE esparsas: util como checkpoint de referencia para estudiar enrutamiento y fusion de adaptadores (weights documentados en `MERGE_MANIFEST.json`).
- Punto de partida para el sidecar de profundidad recurrente: el autor lo publica junto a `NemoChonk-Nano-95B-A7B-Omni-v3-Looped-Sidecar`, por lo que puede usarse como base para experimentos con profundidad recurrente.

## Benchmarks y rendimiento
La model card incluye resultados de evaluacion interna del "Soup evaluation harness" sobre el checkpoint Soup-v2 (candidate `dpo_strong`, `variant_a2_results.json`). La propia card advierte de que no son comparables directamente con resultados completos en otros checkpoints.

| Metrica | Valor |
|---|---:|
| GPQA-100 | 47/100 (47%) |
| MMLU-100 | 64/100 (64%) |
| ARC-50 | 48/50 (96%) |
| MCQ-250 | 159/250 (63,6%) |
| PPL alemán no visto | 12,5965 |
| Policy PPL | 115,4245 |
| Cyber PPL | 14,9294 |
| PPL alemán cuatro ejes | 13,85541 |
| Fuga CJK en alemán | 0 |
| Bucles de razonamiento | 0 |
| Rechazos Dark-RP | 0/4 |
| Comprobaciones de codigo | 3/3 |

No hay resultados publicados de benchmarks estandar (HumanEval completo, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio ocupa 63,3 GB en pesos MXFP4/BF16, por lo que la carga completa del checkpoint requiere del orden de 60-70 GB de VRAM mas overhead de activaciones y KV cache. No se proporciona una cifra oficial.
- GPU recomendadas: el perfil apunta a aceleradores de datacenter con al menos 80 GB (A100 80GB, H100 80GB/SXM) para cargar el modelo completo. No hay datos oficiales de requisitos.
- GPU de consumo: dado el tamano de 63,3 GB en MXFP4, no cabe en una RTX 4090 (24 GB) ni en RTX 3090 (24 GB) en una sola tarjeta; no se documentan versiones cuantizadas adicionales (GGUF Q4, etc.) que permitan ejecutarlo en consumer.
- Opciones de despliegue: no se documentan en la model card; el formato safetensors consolidado con `consolidated.safetensors.index.json` sugiere carga con vLLM o transformers con soporte MXFP4, pero no hay confirmacion. llama.cpp u Ollama no estan mencionados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No hay informacion en la model card sobre modelos comparables ni metadata de comparacion con modelos de la misma categoria. Los pesos activos (~7B) y totales (~95B) lo situarian en la categoria de MoE esparsos de gran tamano, pero no se dispone de datos publicados para comparar con alternativas concretas.

| Modelo | Parametros totales | Activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v2 | ~95B (segun nombre) | ~7B (segun nombre) | no disponible | Evaluado solo en harness interno (ver tabla) | Mistral 5 Ecosystem Open-Weight License | Hugging Face (30 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la model card. Al ser un merge de multiples adaptadores sin datos de su composicion, el riesgo de sesgos heredados no esta acotado.
- Alucinacion: no hay evaluacion explicita de factualidad; las metricas internas (MMLU-100 64%, GPQA-100 47%) sugieren precisión moderada en razonamiento, lo que conviene tener en cuenta en produccion.
- Contexto e idiomas: la longitud de contexto no se especifica; los idiomas solo se han probado informalmente en aleman e ingles, sin lista oficial.
- Licencia: Mistral 5 Ecosystem Open-Weight License (`license: other`), con restricciones no detalladas en la informacion suministrada. Antes de uso comercial es obligatorio revisar `LICENSE.md` del repositorio.
- Caveats de produccion: el modelo se publica como "uncensored" y con 0/4 de rechazos en pruebas de roleplay oscuro; esto implica que no cuenta con filtros de seguridad por defecto y requiere moderacion externa. Los benchmarks son de harness interno y la card advierte de que no son comparables con medidas estandar.
- Madurez: publicacion con 30 descargas y 1 like; el ecosistema (LoRA y sidecar referenciados) aun esta en fase temprana y no hay validacion externa independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mcgonzo/NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v2
- Checkpoint base: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Adaptador LoRA relacionado: https://huggingface.co/mcgonzo/NemoChonk-Nano-95B-A7B-Omni-v3-LoRA
- Sidecar de profundidad recurrente: https://huggingface.co/mcgonzo/NemoChonk-Nano-95B-A7B-Omni-v3-Looped-Sidecar
- Licencia (en el repositorio): `LICENSE.md`
- Otros recursos (paper, blog, demo): no disponibles
