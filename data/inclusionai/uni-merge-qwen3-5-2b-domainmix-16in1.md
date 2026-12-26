# inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1

## Resumen

Uni-Merge-Qwen3.5-2B-DomainMix-16in1 es un modelo multimodal (texto e imagen) de 2.274 millones de parametros publicado por inclusionAI el 23 de diciembre de 2026. Se ha construido fusionando 16 especialistas de codigo abierto (10 de proposito general y 6 verticales) todos derivados del mismo punto de partida, Qwen/Qwen3.5-2B, mediante la tecnica ModuleFit, sin reentrenamiento y sin coste adicional de inferencia. El resultado es un unico checkpoint en `bfloat16` que hereda las competencias de sus partes: razonamiento matematico, codigo y SQL, OCR y parsing de documentos, grounding de interfaz grafica, traduccion, medicina y comercio electronico.

El problema que aborda es la fragmentacion de la familia Qwen3.5-2B: existen decenas de fine-tunes de 2B especializados en dominios muy concretos y en la practica es inviable desplegar uno por tarea. Uni-Merge los integra en un modelo de tamano contenido (2B, apto para GPU de consumo) que conserva las ganancias de los especialistas en sus benchmarks de dominio, con subidas notables sobre el modelo base: GSM8K pasa de 20,7 a 81,0, MATH-500 de 12,0 a 57,8, MMLU de 33,5 a 65,3 y GPQA-Diamond de 4,5 a 21,2. Los pesos ocupan 4,6 GB e incluyen la torre de vision. El modelo esta bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Qwen3.5 (derivada de Qwen/Qwen3.5-2B); detalles finos no disponibles |
| Parametros totales | 2.274.069.824 (2,27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los benchmarks de razonamiento se evaluan con 16K) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en `bfloat16`, admite cuantizacion estandar a 8/4 bits |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue (incluye especialistas de traduccion y OCR de tailandes y turco) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); entorno compatible con endpoints |
| Modulo de vision | Si (pipeline `image-text-to-text`) |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y aplica ModuleFit, la metodo de fusion propuesto en el articulo arXiv:2612.38977. La idea es que los 16 especialistas comparten el mismo checkpoint base, por lo que sus diferencias con el base residen en modulos especificos; ModuleFit los combina modulo a modulo, sin necesidad de fine-tuning adicional ni de inferencia adicional (no hay enrutado de expertos en tiempo de ejecucion). El resultado es un unico modelo denso de 2,27B que conserva la arquitectura y la interfaz originales (transformers, `image-text-to-text`).

Los especialistas fusionados son 10 de proposito general (empero-ai/Qwen3.8-2B-Distill, allenai/tmax-2b, AlioLeuchtmann/qwen-3.5-sql-27B-Distill-2B, occ-ai/Qwen3.5-2B-Unloop, trl-lab/qwen3.5-2b-grpo-sqale, tencent/WePocketModel1.0-2B, typhoon-ai/typhoon-ocr2-2b, AminiTech/Soma-1X-lite, infly/Infinity-Parser2-Flash, moganai/MoganOCR-TR) y 6 verticales (IndexTeam/Index-Translate-2B, OpenMed/Qwen3.5-2B-WSP-Clinical, OpenMed/Qwen3.5-2B-MedVL, qvac/TranslatePsy-AfriSLM-2B, Alibaba-DAMO-Academy/RynnBrain1.1-2B, tencent/WeMM-Ecom-2B). No se ha publicado numero de tokens, dataset ni procedimiento de RLHF/DPO del modelo final, dado que no ha habido entrenamiento: la ficha no detalla datos de entrenamiento adicionales.

## Capacidades

- Generacion de texto, razonamiento en varios pasos y modo de pensamiento ("etiquetas think") evaluado a 16K.
- Razonamiento matematico (GSM8K, MATH-500) y cientifico (GPQA-Diamond).
- Generacion de codigo (HumanEval+, LiveCodeBench) y de SQL.
- Comprension imagen-texto: MMMU, MMStar, MMBench-EN, HallusionBench, VQA-RAD, PathVQA.
- OCR y parsing de documentos (olmOCR-Bench, ThaiOCRBench, TurkishOCR-Bench).
- Grounding de interfaz grafica (ScreenSpot-Pro).
- Traduccion multilingue (FLORES-200) y todavia soporte para tailandes y turco en OCR.
- Dominio medico y clinico (MedMCQA, OpenMed) y comercio electronico (Chinese-EcomQA).
- Espacial y embodied AI (EmbSpatial).
- Soporte multilingue en/zh y otros idiomas segun la etiqueta de modelo.
- No se documenta en la model card soporte explicito de tool calling ni de uso en agentes; no disponible.

## Casos de uso

- Asistente de matematicas y ciencias: el modelo tiene GSM8K 80,97 y MATH-500 57,80, muy por encima del base (20,70 y 12,00); util para tutoria o resolucion automatica de problemas escolares con pasos intermedios.
- Generacion de codigo en pipelines de CI: soporta los benchmarks de HumanEval+ y LiveCodeBench (13,71 en LiveCodeBench 16K), por lo que puede integrarse en revision automatizada de parches y generacion de tests.
- Asistente SQL sobre bases de datos: el especialista de SQL (qwen-3.5-sql-27B-Distill-2B) ha sido fusionado, de modo que el modelo puede traducir preguntas en lenguaje natural a consultas SQL en produccion.
- Parsing y OCR de documentos en back-office: con olmOCR-Bench 49,56 y soporte tailandes (ThaiOCRBench 42,46) y turco (TurkishOCR-Bench 81,20), sirve para extraer tablas, facturas y documentos escaneados.
- Automatizacion de interfaces graficas (GUI agents): ScreenSpot-Pro 24,60, adecuado para grounding de clics sobre capturas de pantalla en tareas repetitivas de escritorio o web.
- Asistencia clinica y medica: MedMCQA 51,50, VQA-RAD 56,32 y PathVQA 39,00 tras la fusion de los modelos OpenMed; puede recomendar informes preliminares o responder preguntas sobre imagenes medicas con revision humana.
- Atencion al cliente en comercio electronico: Chinese-EcomQA 73,41; dadas las capacidades multilingues, es apropiado para consultas de producto y soporte en chino e ingles.
- Traduccion asistida: el especialista Index-Translate-2B y TranslatePsy-AfriSLM-2B estan fusionados, lo que permite traducir contenido multilingue (FLORES-200) residiendo en 4,6 GB.

## Benchmarks y rendimiento

| Benchmark | Base | UniMerge | Delta |
|---|---:|---:|---:|
| GSM8K | 20,70 | 80,97 | +60,27 |
| MATH-500 (16K) | 12,00 | 57,80 | +45,80 |
| MMLU | 33,47 | 65,33 | +31,86 |
| GPQA-Diamond (16K) | 4,55 | 21,21 | +16,66 |
| ThaiOCRBench | 28,33 | 42,46 | +14,13 |
| LiveCodeBench (16K) | 1,71 | 13,71 | +12,00 |
| MMMU | 36,00 | 43,44 | +7,44 |
| VQA-RAD | 49,67 | 56,32 | +6,65 |
| PathVQA | 32,50 | 39,00 | +6,50 |
| BBH | 37,78 | 42,67 | +4,89 |
| Chinese-EcomQA | 69,36 | 73,41 | +4,05 |
| EmbSpatial | 64,70 | 68,50 | +3,80 |
| MedMCQA | 47,80 | 51,50 | +3,70 |
| C-Eval | 54,09 | 57,73 | +3,64 |
| MMBench-EN | 82,30 | 84,90 | +2,60 |
| olmOCR-Bench | 46,96 | 49,56 | +2,60 |
| MMStar | 59,73 | 62,27 | +2,54 |
| TurkishOCR-Bench | 79,37 | 81,20 | +1,83 |
| ARC-Challenge | 80,46 | 81,14 | +0,68 |
| HallusionBench | 68,03 | 68,66 | +0,63 |
| ScreenSpot-Pro | 24,48 | 24,60 | +0,12 |

Media mejorada en Common-8 (7 benchmarks): 62,97 frente a 59,77 del base (+3,20). Media mejorada en 14 benchmarks de especialista: 51,83 frente a 36,83 del base (+15,00).

## Requisitos de hardware

- VRAM estimada en `bfloat16`: ~4,6 GB de pesos mas overhead de activaciones y contexto; cuantizado a 8 bits ~2,5 GB, a 4 bits ~1,3-1,6 GB.
- GPU recomendadas para `bfloat16`: A100 40GB, H100 80GB o L40S; para lotes y contexto largo, tarjetas con >=16 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080/4070 Ti (16-12 GB) en `bfloat16`, y en GPUs con 6-8 GB cuantizando a 4 bits.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI (compatibles con Qwen3.5 bf16), llama.cpp/Ollama solo mediante conversion a GGUF (no hay GGUF oficial en el repo).
- Latencia y throughput: no se han publicado mediciones en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---:|---|---|
| Uni-Merge-Qwen3.5-2B-DomainMix-16in1 | 2,27B | no disponible | Apache 2.0 | Fusion de 16 especialistas; multimodal; 80,97 GSM8K, 65,33 MMLU |
| Qwen/Qwen3.5-2B | ~2B | no disponible | Apache 2.0 | Modelo base; GSM8K 20,70, MMLU 33,47 |
| inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1 | ~2B | no disponible | Apache 2.0 | Variante General-10in1 del mismo proyecto |
| inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1 | ~4B | no disponible | Apache 2.0 | Misma receta sobre 4B |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | ~9B | no disponible | Apache 2.0 | Misma receta sobre 9B |

## Limitaciones y advertencias

- La evaluacion se ha hecho con los benchmarks del proyecto; no hay resultados independientes de terceros.
- Los benchmarks de razonamiento MATH-500, GPQA-Diamond y LiveCodeBench se miden en modo "16K thinking"; el rendimiento en modo directo puede ser inferior.
- Algunos benchmarks de especialista tienen mejoras muy pequenas (ScreenSpot-Pro +0,12, HallusionBench +0,63, ARC-Challenge +0,68), por lo que la fusion no mejora de forma homogenea todos los dominios.
- El modelo hereda los sesgos de sus 16 especialistas y de Qwen3.5-2B; no se documenta analisis de sesgo.
- Riesgo de alucinacion en tareas medicas, juridicas o de comandos SQL; requiere revision humana en produccion.
- La model card solo declara en, zh y multilingue; el soporte real fuera de esos idiomas no se ha medido.
- Uso comercial permitido por Apache 2.0, con la obligacion de incluir el aviso de licencia y los textos de atribucion por el origen de los modelos fusionados.
- No hay GGUF oficial, por lo que el despliegue en llama.cpp/Ollama exige conversion propia.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante General-10in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Pagina del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Toolkit GitHub: https://github.com/inclusionAI/Uni-merge
- Paper: https://arxiv.org/abs/2612.38977
- PDF: https://arxiv.org/pdf/2612.38977
- Coleccion Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Contacto: mailto:yanhong.sjtu@gmail.com
