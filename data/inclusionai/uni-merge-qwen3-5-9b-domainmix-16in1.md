# inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1

## Resumen

Uni-Merge-Qwen3.5-9B-DomainMix-16in1 es un modelo multimodal de 9B parametros publicado por inclusionAI el 23 de diciembre de 2026. No es un modelo entrenado desde cero, sino el resultado de fusionar 16 especialistas de codigo abierto (10 generalistas y 6 verticales) derivados del mismo checkpoint base, Qwen/Qwen3.5-9B, mediante el metodo CalibFlow (configuracion λ_gen=1.0, 2-Pass). El objetivo es obtener un modelo unico que cubra razonamiento, matematicas, codigo, OCR, agentes GUI, razonamiento espacial, medicina, comercio electronico, traduccion y AI encarnada, sin reentrenamiento ni sobrecoste de inferencia.

El modelo se distribuye en bfloat16 con pesos safetensors y licencia Apache 2.0, un combinacion que lo hace directamente utilizable en produccion. Su relevancia actual reside en que demuestra que la fusion de modelos puede acumular capacidades de dominios muy dispares a partir de un solo backbone, con mejoras destacadas sobre la base en MATH-500 (51,2 a 81,0), GSM8K (69,8 a 95,4) y MMLU (67,2 a 84,6), y una media de mejoras de +9,61 puntos en 14 benchmarks especializados.

La ficha cubre arquitectura, especificaciones, capacidades, casos de uso, requisitos de hardware, comparativas y limitaciones a partir de la informacion disponible en Hugging Face y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B) con fusion de pesos CalibFlow (model merging) |
| Parametros totales | 9.653.104.368 (~9,65B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (se evaluan benchmarks con ventanas de 16K en modo thinking) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; la model card no lista cuantizaciones oficiales) |
| Idiomas soportados | en, zh, multilingual (incluye capacidades de traduccion evaluadas en FLORES-200 y multilingue africano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, 19,3 GB en el repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B como backbone unico y no se ha entrenado desde cero: la model card indica explicitamente "zero retraining". La estrategia consiste en fusionar los pesos de 16 especialistas independientes, todos ellos fine-tuneados sobre el mismo checkpoint base, usando CalibFlow con λ_gen=1.0 y un esquema de dos pasadas (2-Pass). El diagrama de expertos de la model card agrupa 5 generalistas LLM + 5 generalistas MLLM y 3 verticales LLM + 3 verticales MLLM, con dominios que van del codigo y las matematicas a la interface grafica, el razonamiento espacial, la medicina y el comercio electronico.

Los expertos que contribuyen al merge incluyen, entre otros, ornith-ai/Ornith-1.5-9B, empero-ai/Qwen3.8-9B-Distill, empero-ai/Qwythos-9B-v2, ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200, Tesslate/OmniCoder-9B, microsoft/Sico-GUI-9B, Cloudflare/clairic-flash, tencent/UI-Mate-9B, inclusionAI/VISTA-9B, inclusionAI/ZoomGain-9B, IndexTeam/Index-Translate-9B, FreedomIntelligence/HuatuoGPT-3-9B, McGill-NLP/AfriqueQwen3.5-9B-50Langs-Instruct-v1, adidukrembzuai/MedChain-R1-9B, Alibaba-DAMO-Academy/RynnBrain1.1-9B y tencent/WeMM-Ecom-9B. La innovacion tecnica destacable es el propio metodo de fusion, que combina expertos con capacidades complementarias sin degradar las demas; la model card reporta mejoras en todas las categorias evaluadas frente a la base, tanto en el bloque Common-8 como en los benchmarks especializados.

No se proporciona informacion sobre el numero total de tokens de entrenamiento de los especialistas, la composicion de sus datasets ni si se aplicaron tecnicas de RLHF o DPO especificas, salvo que uno de los expertos es un GRPO sobre IFEval (ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200). Tampoco se detalla la arquitectura interna exacta de Qwen3.5-9B (atencion, posiciones, etc.) mas alla de sus metadatos en el Hub.

## Capacidades

- Generacion de texto, razonamiento y matemáticas: MATH-500 sube de 51,2 a 81,0 y GSM8K de 69,8 a 95,4 respecto a la base.
- Generacion y comprension de codigo: OmniCoder-9B aporta capacidades de codigo; LiveCodeBench en modo 16K pasa de 26,9 a 38,3.
- Razonamiento general y seguimiento de instrucciones: BBH (52,44 a 53,78) e IFEval via el experto GRPO.
- Capacidades multimodales (image-text-to-text): comprension de imagenes, OCR y grounding de interfaces graficas, con mejoras en olmOCR-Bench (49,62 a 50,40) y ScreenSpot-Pro (41,75 a 46,87).
- Agentes GUI y structured output: los expertos Sico-GUI-9B, clairic-flash, UI-Mate-9B y VISTA-9B habilitan grounding de elementos y salidas estructuradas para automatizacion de interfaces.
- Razonamiento espacial visual: ZoomBench (48,70 a 51,66), HR-Bench-4K (72,62 a 78,63) y vstar via ZoomGain-9B.
- Traduccion multilingue: FLORES-200 (60,55 a 62,13) y cobertura de 50 idiomas africanos via AfriqueQwen; soporte de en, zh y multilingue general.
- Dominio medico y salud: huella de HuatuoGPT-3-9B y MedChain-R1-9B; PathVQA (36,90 a 37,30) y contribucion al bloque Jev-Decisions.
- Comercio electronico y AI encarnada: Chinese-EcomQA (74,57 a 77,46) y EmbSpatial (70,40 a 81,60) via RynnBrain1.1-9B y WeMM-Ecom-9B.
- Modo thinking: se evaluan benchmarks con "16K Thinking" y etiquetas think, lo que indica soporte de razonamiento extendido.
- Tool calling / function calling: no se declara de forma explicita en la model card; debe verificarse con el chat template y la libreria transformers.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar texto e imagenes en una misma conversacion (capturas de pedidos, documentos), manteniendo cobertura bilingue en/cn y multilingue gracias a los expertos de traduccion y IFEval.
- Agentes GUI y automatizacion RPA: con grounding de screen (ScreenSpot-Pro 46,87 puntos) y salida estructurada, es adecuado para agentes que localizan botones, extraen texto y ejecutan acciones sobre aplicaciones de escritorio o web.
- OCR y extraccion documental: olmOCR-Bench y la herencia de UI-Mate-9B permiten digitalizar facturas, formularios e interfaces para pipelines de ingestion.
- Asistencia medica de apoyo (no diagnostica): la combinacion de HuatuoGPT-3-9B y MedChain-R1-9B con PathVQA lo hace util para resumen de informes, extraccion de entidades clinicas y soporte a cuestionarios, con la cautela de que la puntuacion de PathVQA es baja (37,30).
- Razonamiento matematico y cientifico: MATH-500 en 81,0 y GSM8K en 95,4 lo posicionan como candidato para tutores, evaluacion automatica de ejercicios y generacion de explicaciones paso a paso en modo thinking.
- Generacion de codigo en pipelines: LiveCodeBench de 38,3 y la aportacion de OmniCoder-9B lo hacen util para autocompletar, revisar y refactorizar codigo, siempre que se validen las salidas con tests.
- Traduccion y localizacion: FLORES-200 (62,13) y el experto de 50 idiomas africanos permiten localizar contenido y atender mercados multilingues con menor dependencia de APIs externas.
- Comercio electronico: Chinese-EcomQA (77,46) y WeMM-Ecom-9B facilitan clasificacion de producto, redaccion de fichas y respuesta a consultas de compradores con imagenes.
- Razonamiento espacial y AI encarnada: EmbSpatial (81,60) y ZoomBench (51,66) son relevantes para planificacion de tareas roboticas y analisis de escenas en entornos de investigacion.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, comparados con la base Qwen/Qwen3.5-9B:

| Categoria | Benchmark | Base | UniMerge | Delta |
|---|---:|---:|---:|---:|
| General MLLM | MMStar | 67,53 | 70,53 | +3,00 |
| General MLLM | MMMU | 57,78 | 60,33 | +2,55 |
| General | BBH | 52,44 | 53,78 | +1,34 |
| General MLLM | MMBench-EN | 89,90 | 90,60 | +0,70 |
| General zh | C-Eval | 77,27 | 77,86 | +0,59 |
| LLM General | GSM8K | 69,75 | 95,38 | +25,63 |
| LLM General | MMLU | 67,23 | 84,63 | +17,40 |
| LLM Vertical | AfriMMLU | 41,80 | 50,00 | +8,20 |
| LLM Vertical | FLORES-200 | 60,55 | 62,13 | +1,58 |
| MLLM General | Jev-Decisions | 55,40 | 66,50 | +11,10 |
| MLLM General | HR-Bench-4K | 72,62 | 78,63 | +6,01 |
| MLLM General | ScreenSpot-Pro | 41,75 | 46,87 | +5,12 |
| MLLM General | ZoomBench | 48,70 | 51,66 | +2,96 |
| MLLM General | olmOCR-Bench | 49,62 | 50,40 | +0,78 |
| MLLM Vertical | EmbSpatial | 70,40 | 81,60 | +11,20 |
| MLLM Vertical | Chinese-EcomQA | 74,57 | 77,46 | +2,89 |
| MLLM Vertical | PathVQA | 36,90 | 37,30 | +0,40 |
| 16K Thinking | MATH-500 | 51,20 | 81,00 | +29,80 |
| 16K Thinking | LiveCodeBench | 26,86 | 38,29 | +11,43 |

Resumen declarado por el autor: Common-8 Improved Avg de 68,98 a 70,62 (+1,64 en 5 benchmarks) y Specialist Improved Avg de 54,81 a 64,42 (+9,61 en 14 benchmarks).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 19,3 GB de pesos (tamano del repo), lo que exige al menos ~24 GB de VRAM para cargar el modelo completo con margen para KV cache.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB o RTX A6000 por encima de 24 GB. Para cuantizaciones 4/8-bit, una RTX 4090 (24 GB) o RTX 3090 es suficiente.
- Consumer GPU: cabe en RTX 4090/3090 solo con cuantizacion (no disponible oficialmente; habria que generarla con llama.cpp o herramientas de cuantizacion compatibles con vision). En GPUs de 12-16 GB seria necesario un offload o cuantizacion agresiva.
- Opciones de despliegue: transformers con procesador multimodal (image-text-to-text); pipelines compatibles con endpoints (el repo esta marcado como endpoints_compatible). No se mencionan vLLM, TGI, llama.cpp ni Ollama de forma explicita en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | ~9,65B | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Apache 2.0 (no especificada en esta info) | Hugging Face |
| inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1 | ~9B | no disponible | Apache 2.0 | Hugging Face |
| inclusionAI/Uni-Merge-Qwen3.5-4B/2B/0.8B-DomainMix-16in1 | 4B/2B/0.8B | no disponible | Apache 2.0 | Hugging Face |

Los modelos de la coleccion Uni-Merge permiten escalar por tamano con la misma receta, pero los datos concretos de contexto y licencias de los modelos comparables no estan presentes en la informacion proporcionada; se recomienda revisar sus respectivas model cards.

## Limitaciones y advertencias

- Al ser un merge de pesos y no un reentrenamiento, las mejoras no estan garantizadas fuera de los benchmarks evaluados; conviene validar cada caso de uso.
- Los expertos se fusionan en un unico conjunto de pesos: no hay enrutado condicional, por lo que las capacidades especializadas pueden interferir entre si en prompts fuera de distribucion.
- La model card no detalla sesgos conocidos; los sesgos de Qwen3.5-9B y de los datasets de los especialistas (medicos, chino/comercio, GUI) pueden persistir.
- Riesgo de alucinacion estandar en modelos de 9B, especialmente en modo thinking con prompts largos; el soporte de tool calling no esta confirmado explicitamente.
- Contexto maximo no documentado: las mejoras en "16K Thinking" sugieren al menos 16K tokens, pero no se garantiza una ventana mayor.
- PathVQA (37,30) y olmOCR-Bench (50,40) son puntuaciones bajas en terminos absolutos; no usar en dominios medicos o documentales sin revision humana.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de 17 modelos base y especialistas, conviene revisar las licencias de cada uno de los expertos (no todas se listan aqui).
- La model card incluye etiquetas con enlaces y datos de contacto no verificados en esta ficha; tratarlos como informacion del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Paper: https://arxiv.org/abs/2612.38977
- PDF del paper: https://arxiv.org/pdf/2612.38977
- Project page: https://www.inclusion-ai.org/Uni-merge/
- GitHub toolkit: https://github.com/inclusionAI/Uni-merge
- Coleccion Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Variante General-10in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
