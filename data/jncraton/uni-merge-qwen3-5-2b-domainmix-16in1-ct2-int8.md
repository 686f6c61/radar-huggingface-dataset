# jncraton/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-ct2-int8

## Resumen

Uni-Merge-Qwen3.5-2B-DomainMix-16in1 es un modelo multimodal de 2.000 millones de parametros que fusiona 16 especialistas de codigo abierto (10 generalistas y 6 verticales) sobre el mismo checkpoint base, Qwen/Qwen3.5-2B. La receta de fusion es ModuleFit, presentada en el articulo arXiv:2612.38977, y la replica de la mezcla la publica jncraton en un formato cuantizado en int8 (ct2-int8) derivado de la version oficial de inclusionAI.

El objetivo es obtener en un unico modelo de 2B capacidades que normalmente requieren varios especialistas separados: OCR y parsing de documentos (incluido tailandes y turco), grounding de interfaces graficas, SQL, matematicas, razonamiento clinico, traduccion multilingue y embodied AI. La mezcla se realiza sin reentrenamiento y sin coste adicional de inferencia, segun la model card.

Es relevante ahora porque demuestra que fusionar modulos de hasta 16 adaptaciones del mismo modelo base permite escalar cobertura de dominios en un presupuesto de 2B de parametros, que cabe en GPU de consumo. Las ganancias reportadas frente al base en la mezcla oficial en `bfloat16` son llamativas en tareas que el base practicamente no resolvia, como GSM8K (20,70 a 80,97) o MATH-500 (12,00 a 57,80).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) sobre Qwen3.5-2B; detalles internos no disponibles |
| Parametros totales | 2B (modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la ficha; la model card evalua tareas de razonamiento a 16K |
| Tipos de cuantizacion | ct2-int8 (int8, la variante publicada por jncraton); el merge oficial se publica en bfloat16 |
| Idiomas soportados | en, zh, multilingue (english, chinese, multilingual) |
| Licencia | Apache-2.0 |
| Formato de pesos | transformers (repo de 1,9 GB, coherente con pesos int8) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3.5-2B, un modelo causal multimodal capaz de recibir imagenes y texto (`pipeline_tag: image-text-to-text`). El repo `jncraton/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-ct2-int8` es una exportacion cuantizada en int8 de la mezcla oficial, no un modelo entrenado desde cero.

El proceso de mezcla, ModuleFit (Uni-Merge), parte de 16 especialistas fine-tuneados todos desde el mismo checkpoint Qwen/Qwen3.5-2B y combina sus modulos a nivel de componente sin aplicar gradientes ni reentrenar. Segun los tags y la model card, los 16 expertos cubren: matematicas y razonamiento (empero-ai/Qwen3.8-2B-Distill, occ-ai/Qwen3.5-2B-Unloop), codigo (allenai/tmax-2b, trl-lab/qwen3.5-2b-grpo-sqale), SQL (AlioLeuchtmann/qwen-3.5-sql-27B-Distill-2B), GUI grounding (tencent/WePocketModel1.0-2B), OCR y parsing de documentos (typhoon-ai/typhoon-ocr2-2b, AminiTech/Soma-1X-lite, infly/Infinity-Parser2-Flash, moganai/MoganOCR-TR), traduccion (IndexTeam/Index-Translate-2B, qvac/TranslatePsy-AfriSLM-2B), clinica y biomedica (OpenMed/Qwen3.5-2B-WSP-Clinical, OpenMed/Qwen3.5-2B-MedVL), embodied AI (Alibaba-DAMO-Academy/RynnBrain1.1-2B) y e-commerce (tencent/WeMM-Ecom-2B).

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; los expertos incluyen al menos un fine-tune con GRPO (trl-lab/qwen3.5-2b-grpo-sqale). La model card indica "zero retraining, zero inference overhead" para la fusion.

## Capacidades

- Generacion de texto y razonamiento general, con mejoras notables en matematicas y logica (GSM8K, MATH-500, BBH).
- Generacion y comprension de codigo (HumanEval+, LiveCodeBench) y de consultas SQL.
- Vision y comprension de imagenes: MMMU, MMStar, MMBench-EN, VQA-RAD, PathVQA.
- OCR multilingue y parsing de documentos: thai, turco, documentos generales (ThaiOCRBench, TurkishOCR-Bench, olmOCR-Bench).
- Grounding de interfaz grafica (ScreenSpot-Pro), util para agentes GUI.
- Razonamiento clinico y biomedico (MedMCQA), VQA medica.
- Traduccion multilingue (FLORES-200 segun la tabla de expertos).
- Razonamiento espacial encarnado (EmbSpatial) y QA de e-commerce en chino (Chinese-EcomQA).
- Razonamiento en modo thinking a 16K: la model card evalua MATH-500, GPQA-Diamond y LiveCodeBench en ese regimen. No se confirma en la informacion disponible si existen etiquetas think explicitas en la plantilla de chat.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: implicitas en grounding GUI y tool use no confirmado; no disponible como dato explicito.

## Casos de uso

- Digitalizacion de documentos con OCR multilingue: el modelo integra especialistas en OCR thai, turco y parsing de documentos, por lo que puede procesar facturas, formularios y PDF rasterizados en esos idiomas y devolver texto estructurado, con una ventana evaluada al menos hasta 16K tokens.
- Automatizacion de agentes GUI: el especialista de grounding (ScreenSpot-Pro) permite localizar elementos de interfaz en capturas de pantalla y encadenar clics; util para RPA sobre aplicaciones sin API.
- Asistente SQL sobre bases de datos: el experto de texto-a-SQL mas el de codigo permiten traducir preguntas en lenguaje natural a consultas, con un modelo de 2B desplegable en una sola GPU.
- Triaje clinico preliminar: las variantes medicas (MedMCQA, VQA-RAD, PathVQA) ofrecen soporte para respuesta a preguntas medicas y sobre imagenes radiologicas; adecuado como asistente interno con supervision humana.
- Tutoria de matematicas en castellano o ingles: la mejora de GSM8K (+60 puntos sobre el base) lo hace viable para resolver problemas de aritmetica y algebra de nivel escolar, con modo thinking a 16K para problemas mas largos.
- Traduccion y localizacion de bajo coste: el experto de traduccion (Index-Translate-2B) y el multilingue cubren en combinacion idiomas minoritarios y de psicologia; util para traduccion por lotes en infraestructura propia.
- Analisis de catalogos de e-commerce: el componente WeMM-Ecom-2B aporta QA de producto en chino; aplicable a extraccion y comparacion de atributos de imagenes de producto.
- Prototipado de robots o agentes embodied: EmbSpatial (+3,80 puntos) permite responder preguntas de relaciones espaciales sobre imagenes, util en pipelines de navegacion simplificada.

## Benchmarks y rendimiento

Los resultados de la model card corresponden a la mezcla oficial Uni-Merge-Qwen3.5-2B-DomainMix-16in1 en bfloat16 (fuente: model card y arXiv:2612.38977). No se publican resultados especificos para la variante int8 de jncraton.

| Benchmark | Base (Qwen3.5-2B) | Uni-Merge | Delta |
|---|---:|---:|---:|
| MMMU | 36,00 | 43,44 | +7,44 |
| BBH | 37,78 | 42,67 | +4,89 |
| C-Eval | 54,09 | 57,73 | +3,64 |
| MMBench-EN | 82,30 | 84,90 | +2,60 |
| MMStar | 59,73 | 62,27 | +2,54 |
| ARC-Challenge | 80,46 | 81,14 | +0,68 |
| HallusionBench | 68,03 | 68,66 | +0,63 |
| GSM8K | 20,70 | 80,97 | +60,27 |
| MMLU | 33,47 | 65,33 | +31,86 |
| MedMCQA | 47,80 | 51,50 | +3,70 |
| ThaiOCRBench | 28,33 | 42,46 | +14,13 |
| olmOCR-Bench | 46,96 | 49,56 | +2,60 |
| TurkishOCR-Bench | 79,37 | 81,20 | +1,83 |
| ScreenSpot-Pro | 24,48 | 24,60 | +0,12 |
| VQA-RAD | 49,67 | 56,32 | +6,65 |
| PathVQA | 32,50 | 39,00 | +6,50 |
| Chinese-EcomQA | 69,36 | 73,41 | +4,05 |
| EmbSpatial | 64,70 | 68,50 | +3,80 |
| MATH-500 (16K) | 12,00 | 57,80 | +45,80 |
| GPQA-Diamond (16K) | 4,55 | 21,21 | +16,66 |
| LiveCodeBench (16K) | 1,71 | 13,71 | +12,00 |

Promedios agregados en la model card: Common-8 (7 benchmarks) de 59,77 a 62,97 (+3,20) y promedio de 14 benchmarks de especialista de 36,83 a 51,83 (+15,00).

## Requisitos de hardware

- VRAM estimada: el repo int8 ocupa 1,9 GB; en inferencia en int8 se puede esperar aproximadamente 2-3 GB de VRAM mas overhead de KV cache (cifra estimada, no publicada). La version bfloat16 requeriria del orden de 4-5 GB de pesos.
- GPU recomendadas: por tamano, cabe en GPU de consumo de gama media-alta y alta (RTX 3060 12 GB, RTX 4070, RTX 4090), y tambien en A10G, L4, A100 o H100 para despliegue en servidor con lotes grandes.
- Cabe en GPU de consumo: si, el modelo int8 de 1,9 GB entra incluso en tarjetas de 8 GB. No se aportan requisitos minimos oficiales.
- Opciones de despliegue: el repo esta etiquetado como libreria `transformers`, con `endpoints_compatible` (compatible con Inference Endpoints de Hugging Face). No se confirma en la informacion disponible soporte de llama.cpp, Ollama, vLLM ni TGI para el formato ct2-int8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card enlaza con otras variantes de la misma familia Uni-Merge construidas sobre Qwen3.5 y con el propio LLM denominado General-10in1. Comparativa basada solo en lo disponible en la informacion:

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-2B-DomainMix-16in1 (int8, jncraton) | 2B | no disponible (evaluado a 16K) | Ganancias de la mezcla oficial en tabla anterior | Apache-2.0 | Hugging Face, transformers |
| Uni-Merge-Qwen3.5-2B-DomainMix-16in1 (inclusionAI) | 2B | no disponible | Igual que la tabla | Apache-2.0 (no detallada en la informacion) | Hugging Face, bfloat16 |
| Uni-Merge-Qwen3.5-2B-General-10in1 | 2B | no disponible | no disponible | no disponible | Hugging Face |
| Uni-Merge-Qwen3.5-0.8B/4B/9B-DomainMix-16in1 | 0,8B / 4B / 9B | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Referencia inferior en la tabla | Apache-2.0 (no detallada en la informacion) | Hugging Face |

## Limitaciones y advertencias

- Los benchmarks publicados son de la mezcla oficial en bfloat16; no hay datos especificos del resultado tras cuantizar a int8.
- Rendimiento bajo en algunas tareas: GPQA-Diamond (21,21), LiveCodeBench (13,71) y ScreenSpot-Pro (24,60) siguen siendo bajos en terminos absolutos; no sustituye a modelos generalistas mas grandes en codigo o razonamiento cientifico.
- Riesgo de alucinacion: al reunir 16 especialistas y dominios clinicos y OCR, la salida puede contener contenido plausible pero no verificado; el modelo no esta validado para uso clinico.
- Fusion de modulos sin reentrenamiento: la model card no documenta verificaciones de seguridad (jailbreaks, sesgos) ni evaluaciones en lenguas distintas de ingles y chino; el soporte multilingue se infiere de los expertos y no de una evaluacion del merge.
- Licencias de los expertos: aunque la licencia de la mezcla es Apache-2.0, no se detallan en la informacion las licencias de los 16 modelos base; conviene verificar antes de uso comercial.
- Cuantizacion int8 puede degradar tareas sensibles (RAG factual, OCR de glifos raros, razonamiento numerico), no cubierto por la informacion disponible.
- Repo con 0 descargas y 0 likes y creado poco antes de la fecha de la ficha; sin evidencia comunitaria de uso en produccion.
- No se documenta en la informacion soporte explicito de agentes ni de function calling, aunque parte de los expertos lo impliquen; requeriria pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/jncraton/Uni-Merge-Qwen3.5-2B-DomainMix-16in1-ct2-int8
- Pagina del proyecto Uni-Merge: https://www.inclusion-ai.org/Uni-merge/
- Repositorio del toolkit: https://github.com/inclusionAI/Uni-merge
- Paper: https://arxiv.org/abs/2612.38977
- PDF: https://arxiv.org/pdf/2612.38977
- Coleccion Uni-Merge en Hugging Face: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variantes Uni-Merge: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 , https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1 , https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 , https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Contacto del autor original: mailto:yanhong.sjtu@gmail.com
