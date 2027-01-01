# inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1

## Resumen

Uni-Merge-Qwen3.5-2B-General-10in1 es un modelo multimodal de 2B de parametros desarrollado por inclusionAI (grupo vinculado a Ant Group, segun los correos de contacto de la model card). Se obtiene fusionando diez especialistas open source -cinco LLM y cinco MLLM- todos ellos derivados del mismo checkpoint base, Qwen/Qwen3.5-2B, mediante la tecnica CADS-Flow descrita en el paper arXiv:2612.38977. El resultado es un unico modelo en bfloat16 con cero reentrenamiento y sin sobrecoste de inferencia respecto al base.

El problema que resuelve es la consolidacion de capacidades especializadas dispersas en un solo checkpoint pequeno: razonamiento matematico, codigo, SQL, OCR multilingue (tailandes y turco), parsing de documentos y GUI grounding. Es relevante porque demuestra que la fusion de pesos permite recuperar capacidades que el base no tiene sin necesidad de datos de entrenamiento adicionales ni de aumentar el numero de parametros, lo que lo hace desplegable en hardware de consumo.

La model card reporta mejoras notables frente al base en benchmarks especializados, como GSM8K (20,70 a 79,76), MATH-500 (12,00 a 65,80) y MMLU (33,47 a 69,82), manteniendo el pipeline image-text-to-text y soporte para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM + vision), derivada de Qwen3.5-2B; fusion de pesos via CADS-Flow |
| Parametros totales | 2B (segun la nomenclatura del modelo; recuento de parametros no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona evaluacion "16K Thinking") |
| Tipos de cuantizacion | BF16 (pesos completos), GGUF Q8_0, GGUF Q4_K_M, imatrix; proyector multimodal mmproj-F16.gguf |
| Idiomas soportados | Ingles (en) y chino (zh); capacidades OCR adicionales en tailandes y turco segun los especialistas fusionados |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (raiz, BF16) y GGUF (carpeta gguf/) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una fusion de pesos ("merge") de diez especialistas fine-tuned sobre Qwen/Qwen3.5-2B, cinco de ellos de modalidad texto (LLM) y cinco multimodales (MLLM). La tecnica empleada es CADS-Flow, presentada en el paper arXiv:2612.38977 y soportada por el toolkit github.com/inclusionAI/Uni-merge. Al compartir todos los especialistas el mismo checkpoint base, la fusion de parametros es directa y no requiere datos de entrenamiento ni pasos de RLHF/DPO adicionales.

Los especialistas cubren dominios concretos: matemeticas y razonamiento (empero-ai/Qwen3.8-2B-Distill, occ-ai/Qwen3.5-2B-Unloop), codigo e instrucciones (allenai/tmax-2b, trl-lab/qwen3.5-2b-grpo-sqale), SQL y codigo (AlioLeuchtmann/qwen-3.5-sql-27B-Distill-2B), GUI grounding y OCR (tencent/WePocketModel1.0-2B), OCR tailandes y de documentos (typhoon-ai/typhoon-ocr2-2b), OCR de documentos (AminiTech/Soma-1X-lite, infly/Infinity-Parser2-Flash) y OCR turco (moganai/MoganOCR-TR). La model card no detalla el numero de tokens de entrenamiento de cada especialista ni la composicion exacta de sus datasets.

## Capacidades

- Generacion de texto y razonamiento multi-dominio, con mejoras destacadas en matematicas y conocimiento general.
- Generacion de codigo, incluida generacion de SQL, con soporte de instrucciones.
- Comprension multimodal image-text-to-text: entrada de imagenes junto a texto.
- OCR y parsing de documentos: documentos generales y OCR especifico en tailandes y turco.
- GUI grounding: localizacion de elementos en pantallas (capacidad heredada del especialista WePocketModel1.0-2B).
- Razonamiento extendido en modo "thinking" (etiquetas think), segun la evaluacion de 16K Thinking en benchmarks.
- Multi-step reasoning y tareas de instruccion compleja (BBH, IFEval en los especialistas).
- Capacidades multilingues en ingles y chino, con OCR adicional en tailandes y turco.
- Soporte de despliegue via transformers, llama.cpp, Ollama y LM Studio gracias a los GGUF oficiales.

## Casos de uso

- Atencion al cliente automatizada en ingles o chino: el modelo gestiona conversaciones multi-turno y puede procesar capturas de pantalla o documentos adjuntos gracias a su entrada multimodal; su tamano de 2B permite servirlo en GPU modesta.
- Digitalizacion y parsing de documentos: extraccion de texto e informacion estructurada de facturas, contratos o formularios, apoyandose en las capacidades OCR y de parsing heredadas de los especialistas Infinity-Parser2-Flash, Soma-1X-lite y typhoon-ocr2-2b.
- Automatizacion de tareas GUI (agentes de escritorio): el grounding de elementos en pantalla permite construir agentes que localicen botones o campos de entrada a partir de una captura.
- Asistente de consultas SQL: generacion y correccion de consultas SQL en herramientas internas o pipelines de analitica, gracias al especialista qwen-3.5-sql-27B-Distill-2B integrado.
- Tutoria educativa de matematicas en entornos con recursos limitados: las mejoras en GSM8K y MATH-500 lo hacen viable para explicar problemas paso a paso en despliegues locales.
- Procesamiento OCR en tailandes o turco dentro de aplicaciones de digitalizacion regional, aprovechando los benchmarks TurkishOCR y ThaiOCR reportados.
- Asistente de codigo en IDE o CI/CD: generacion de funciones y parches con soporte de instrucciones, desplegable con llama.cpp u Ollama en estaciones de desarrollo.
- Evaluacion e investigacion en fusion de modelos: sirve como referencia reproducible para experimentar con CADS-Flow y comparar con el base Qwen3.5-2B.

## Benchmarks y rendimiento

Los resultados siguientes provienen de la model card del autor (valores Base frente a UniMerge):

### Benchmarks generales (Common-8)

| Benchmark | Base | UniMerge | Delta vs Base |
|---|---:|---:|---:|
| MMMU | 36,00 | 48,56 | +12,56 |
| BBH | 37,78 | 42,96 | +5,18 |
| MMBench-EN | 82,30 | 85,80 | +3,50 |
| C-Eval | 54,09 | 57,21 | +3,12 |
| HallusionBench | 68,03 | 69,72 | +1,69 |
| ARC-Challenge | 80,46 | 81,57 | +1,11 |
| Media Common-8 (6 benchmarks) | 59,78 | 64,30 | +4,53 |

### Benchmarks especializados

| Categoria | Benchmark | Base | UniMerge | Delta vs Base |
|---|---|---:|---:|---:|
| LLM General | GSM8K | 20,70 | 79,76 | +59,06 |
| LLM General | MMLU | 33,47 | 69,82 | +36,35 |
| MLLM General | ThaiOCRBench | 28,33 | 49,73 | +21,40 |
| MLLM General | TurkishOCR-Bench | 79,37 | 93,37 | +14,00 |
| MLLM General | olmOCR-Bench | 46,96 | 49,15 | +2,19 |
| 16K Thinking | MATH-500 | 12,00 | 65,80 | +53,80 |
| 16K Thinking | GPQA-Diamond | 4,55 | 38,89 | +34,34 |
| 16K Thinking | LiveCodeBench | 1,71 | 15,43 | +13,72 |
| Media especializada (8 benchmarks) | - | 28,39 | 57,74 | +29,36 |

No se han publicado resultados de HumanEval en la informacion disponible; la model card menciona HumanEval+ como benchmark de evaluacion de algunos especialistas, pero no reporta sus valores.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en BF16 (2B parametros x 2 bytes, mas overhead de KV cache y el proyector de vision); alrededor de 2 GB con GGUF Q8_0 y cerca de 1,5 GB con GGUF Q4_K_M.
- El repositorio ocupa 8,8 GB porque incluye pesos BF16 y los GGUF; en despliegue solo se descarga la variante necesaria.
- GPU recomendadas: cualquier GPU de 6-8 GB de VRAM o superior; cabe con holgura en RTX 3060 8 GB, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPUs de consumo, incluidos portatiles con 6-8 GB de VRAM, y en CPU via llama.cpp con cuantizacion Q4_K_M.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp, Ollama y LM Studio (via GGUF oficial en la carpeta gguf/). La model card no menciona vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Uni-Merge-Qwen3.5-2B-General-10in1 | 2B | No disponible | Apache-2.0 | Fusion de 10 especialistas via CADS-Flow; multimodal; en y zh; GGUF oficial |
| Qwen/Qwen3.5-2B | 2B | No disponible | No disponible | Checkpoint base; muy inferior en los benchmarks reportados (GSM8K 20,70; MMLU 33,47) |
| InclusionAI Uni-Merge-Qwen3.5-4B y 9B | 4B / 9B | No disponible | No disponible en la informacion | Variantes mayores de la misma familia Uni-Merge, listadas en la model card |
| Modelos comparables de otro fabricante | No disponible | No disponible | No disponible | No se proporciona informacion de modelos externos de la misma categoria |

## Limitaciones y advertencias

- La evaluacion de benchmarks es autoinformada por el autor; no consta validacion independiente de los resultados.
- Los idiomas declarados son ingles y chino. Aunque los especialistas fusionados procesan OCR en tailandes y turco, no se declara soporte general de generacion en esos idiomas.
- Riesgo de alucinacion inherente a un modelo de 2B; en tareas de conocimiento extenso (MMLU 69,82) el margen frente a modelos mayores es amplio.
- La fusion de diez especialistas puede producir interferencias entre dominios; la model card no documenta evaluacion de degradacion en tareas no cubiertas por los benchmarks.
- Capacidades de vision limitadas por el tamano: MMMU 48,56 y HallusionBench 69,72 indican que las tareas visuales complejas siguen siendo debiles.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias individuales de los diez especialistas fusionados antes de un despliegue comercial; no todas se detallan en la informacion proporcionada.
- El contexto maximo no esta documentado; la referencia a "16K Thinking" sugiere ventanas de al menos 16K, pero no debe asumirse sin verificacion.
- El recuento de parametros no esta verificado por la plataforma (mencion explicita en los metadatos).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Pesos GGUF: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1/tree/main/gguf
- Pagina del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Toolkit GitHub: https://github.com/inclusionAI/Uni-merge
- Paper (arXiv:2612.38977): https://arxiv.org/abs/2612.38977
- PDF del paper: https://arxiv.org/pdf/2612.38977
- Coleccion Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Variante Domain-Mix 16-in-1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Especialista empero-ai/Qwen3.8-2B-Distill: https://huggingface.co/empero-ai/Qwen3.8-2B-Distill
- Especialista allenai/tmax-2b: https://huggingface.co/allenai/tmax-2b
- Especialista AlioLeuchtmann/qwen-3.5-sql-27B-Distill-2B: https://huggingface.co/AlioLeuchtmann/qwen-3.5-sql-27B-Distill-2B
- Especialista occ-ai/Qwen3.5-2B-Unloop: https://huggingface.co/occ-ai/Qwen3.5-2B-Unloop
- Especialista trl-lab/qwen3.5-2b-grpo-sqale: https://huggingface.co/trl-lab/qwen3.5-2b-grpo-sqale
- Especialista tencent/WePocketModel1.0-2B: https://huggingface.co/tencent/WePocketModel1.0-2B
- Especialista typhoon-ai/typhoon-ocr2-2b: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b
- Especialista AminiTech/Soma-1X-lite: https://huggingface.co/AminiTech/Soma-1X-lite
- Especialista infly/Infinity-Parser2-Flash: https://huggingface.co/infly/Infinity-Parser2-Flash
- Especialista moganai/MoganOCR-TR: https://huggingface.co/moganai/MoganOCR-TR
- Contacto: yelan.lj@antgroup.com, yanhong.sjtu@gmail.com
