# inclusionAI/UniMerge-Qwen3.5-9B-DomainMix-16in1

## Resumen
UniMerge-Qwen3.5-9B-DomainMix-16in1 es un modelo multimodal (image-text-to-text) publicado por inclusionAI el 23 de diciembre de 2026. Se obtiene fusionando 16 especialistas de código abierto derivados del checkpoint base Qwen/Qwen3.5-9B (10 de proposito general y 6 verticales) mediante la tecnica CalibFlow (configuracion λ_gen=1.0, 2-Pass), sin reentrenamiento adicional y sin coste extra de inferencia. El resultado es un unico modelo en bfloat16 de aproximadamente 9.653 millones de parametros (9,65B) que combina en un solo artefacto capacidades de razonamiento, codigo, matematicas, GUI grounding, OCR, razonamiento espacial, traduccion multilingue, medicina, comercio electronico y embodied AI.

La relevancia del modelo radica en que evita mantener y desplegar 16 especialistas separados, consolidandolos en un solo checkpoint con licencia Apache 2.0. Frente al modelo base, el autor reporta mejoras notables en benchmarks especializados: MATH-500 pasa de 51,20 a 81,00 (+29,80), GSM8K de 69,75 a 95,38 (+25,63), MMLU de 67,23 a 84,63 (+17,40) y LiveCodeBench de 26,86 a 38,29 (+11,43). Tambien mejora en tareas multimodales como EmbSpatial (+11,20), Jev-Decisions (+11,10) y ScreenSpot-Pro (+5,12).

El modelo se publica junto a una coleccion de variantes de distinto tamano (4B, 2B, 0.8B) y una version General-10in1, lo que facilita su adopcion en distintos escenarios de despliegue.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5), fusion de 16 expertos mediante CalibFlow; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 9.653.104.368 (~9,65B) |
| Parametros activos | no disponible (no es un modelo MoE segun los datos disponibles) |
| Longitud de contexto | no disponible (se menciona evaluacion en regimen "16K Thinking", lo que sugiere soporte de al menos 16K tokens, pero no se confirma como longitud maxima oficial) |
| Tipos de cuantizacion | no disponible (el checkpoint publicado esta en bfloat16; no se detallan cuantizaciones oficiales) |
| Idiomas soportados | en, zh, multilingual (se incluye un experto de traduccion evaluado en FLORES-200 y un experto AfriqueQwen3.5-9B-50Langs-Instruct-v1 para 50 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, 19,3 GB de tamano de repositorio) |

## Arquitectura y entrenamiento
El modelo es una fusion (merge) de 16 especialistas, todos ellos fine-tuned del mismo checkpoint base Qwen/Qwen3.5-9B. Los 10 expertos generales son: Ornith-1.5-9B (codigo y razonamiento), Qwen3.8-9B-Distill (matematicas y razonamiento), Qwen3.5-9B-GRPO-ifeval-v0-think-step200 (seguimiento de instrucciones), Qwythos-9B-v2 (razonamiento general), OmniCoder-9B (codigo), Sico-GUI-9B (GUI grounding), clairic-flash (salida estructurada), UI-Mate-9B (OCR y GUI grounding), VISTA-9B (GUI grounding) y ZoomGain-9B (razonamiento espacial). Los 6 expertos verticales son: Index-Translate-9B (traduccion multilingue), HuatuoGPT-3-9B (medico), AfriqueQwen3.5-9B-50Langs-Instruct-v1 (50 idiomas), MedChain-R1-9B (medico), RynnBrain1.1-9B (embodied AI) y WeMM-Ecom-9B (comercio electronico).

La tecnica de fusion, denominada CalibFlow y documentada en el articulo arXiv:2612.38977, aplica una fusion calibrada en dos pasadas con λ_gen=1.0. El autor destaca que la fusion no requiere reentrenamiento y no introduce sobrecoste en inferencia (el modelo final es un unico checkpoint bfloat16 con el mismo coste computacional que el modelo base de 9B). No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta de los datasets de cada experto, ya que al tratarse de un merge de modelos ya entrenados no se realiza preentrenamiento adicional en este paso.

## Capacidades
- Generacion de texto y razonamiento general en ingles y chino, con soporte multilingue.
- Razonamiento matematico de alta intensidad (MATH-500 de 51,20 a 81,00; GSM8K de 69,75 a 95,38).
- Generacion y evaluacion de codigo (LiveCodeBench de 26,86 a 38,29; el experto Ornith-1.5-9B se evalua ademas en HumanEval+).
- Seguimiento de instrucciones (se incluye un experto GRPO-ifeval).
- Vision y multimodalidad: pipeline image-text-to-text, con capacidad de interpretar imagenes y texto conjuntamente.
- GUI grounding: localizacion de elementos de interfaz en pantalla (ScreenSpot-Pro de 41,75 a 46,87).
- OCR: reconocimiento de texto en imagenes (olmOCR-Bench de 49,62 a 50,40).
- Razonamiento espacial y de alta resolucion (ZoomBench, HR-Bench-4K, vstar).
- Salida estructurada (experto clairic-flash, evaluado en Jev-Decisions).
- Traduccion multilingue (FLORES-200 de 60,55 a 62,13; cobertura de hasta 50 idiomas con AfriqueQwen3.5-9B-50Langs-Instruct-v1).
- Dominio medico y sanitario (expertos HuatuoGPT-3-9B y MedChain-R1-9B; PathVQA de 36,90 a 37,30).
- Comercio electronico (experto WeMM-Ecom-9B; Chinese-EcomQA de 74,57 a 77,46).
- Embodied AI (experto RynnBrain1.1-9B; EmbSpatial de 70,40 a 81,60).
- Modo de razonamiento extendido "16K Thinking" para tareas complejas de matematicas y codigo.
- Soporte de conversacion multi-turno (tag "conversational").
- Tool calling / function calling y capacidad de agentes: no se detalla de forma explicita en la informacion disponible, aunque el tag "gui-agent" sugiere orientacion a agentes de interfaz.

## Casos de uso
- Atencion al cliente multilingue: el modelo soporta conversacion multi-turno y traduccion entre decenas de idiomas gracias al experto Index-Translate-9B y al experto de 50 idiomas, lo que permite atender usuarios en ingles, chino y otros idiomas con un unico despliegue.
- Automatizacion de agentes de interfaz (GUI agents): con las mejoras en ScreenSpot-Pro (46,87) y Jev-Decisions (66,50), el modelo puede localizar y actuar sobre elementos de UI en tareas de automatizacion de escritorio o web.
- Digitalizacion de documentos y OCR: el modelo incluye capacidades de OCR (olmOCR-Bench 50,40) y procesamiento de imagenes, adecuado para extraer texto e informacion estructurada de facturas, formularios y escaneos.
- Asistencia medica y sanitaria (con supervision): los expertos HuatuoGPT-3-9B y MedChain-R1-9B aportan conocimiento clinico; el modelo mejora PathVQA a 37,30, util como apoyo a profesionales para consulta de informacion medica, siempre con validacion humana.
- Generacion de codigo y revision en CI/CD: el modelo combina un experto de codigo (OmniCoder-9B) y otro de codigo y razonamiento (Ornith-1.5-9B), con LiveCodeBench en 38,29, util para asistencia en desarrollo y automatizacion de revision de codigo.
- Razonamiento matematico y educativo: MATH-500 en 81,00 y GSM8K en 95,38 lo hacen adecuado para tutoria matematica y resolucion de problemas paso a paso en modo 16K Thinking.
- Traduccion y localizacion de contenidos: FLORES-200 en 62,13 y soporte de 50 idiomas permiten usarlo como motor de traduccion en pipelines de localizacion.
- Comercio electronico: el experto WeMM-Ecom-9B y la mejora en Chinese-EcomQA (77,46) lo orientan a tareas de descripcion de producto, atencion al cliente o analisis de imagenes de catalogo.
- Robtica y embodied AI: con EmbSpatial en 81,60, el modelo puede emplearse en tareas de comprension espacial para agentes fisicos o simulados.

## Benchmarks y rendimiento
Resultados publicados por el autor comparando UniMerge frente al modelo base Qwen/Qwen3.5-9B:

| Categoria | Benchmark | Base | UniMerge | Delta vs base |
|---|---|---:|---:|---:|
| General (Common-8) | MMStar | 67,53 | 70,53 | +3,00 |
| General (Common-8) | MMMU | 57,78 | 60,33 | +2,55 |
| General (Common-8) | BBH | 52,44 | 53,78 | +1,34 |
| General (Common-8) | MMBench-EN | 89,90 | 90,60 | +0,70 |
| General (Common-8) | C-Eval | 77,27 | 77,86 | +0,59 |
| General (Common-8) | Media de 5 benchmarks | 68,98 | 70,62 | +1,64 |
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
| Especialistas (media de 14) | Media especialistas | 54,81 | 64,42 | +9,61 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos de terceros (solo frente al modelo base Qwen3.5-9B).

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: aproximadamente 20 GB solo de pesos (9,65B x 2 bytes), a los que se suma memoria para contexto KV y overhead; no se publican cifras oficiales.
- GPU recomendadas para bf16 completo: NVIDIA A100 (40 GB o 80 GB), H100, o GPUs consumer de gama alta con al menos 24 GB (por ejemplo RTX 4090) para contexto corto y batch pequeno.
- Cabe en GPU consumer: si, en tarjetas con 24 GB o mas en bf16 con cargas reducidas, o en tarjetas de 16-24 GB si se aplica cuantizacion (no se ofrecen cuantizaciones oficiales, habria que generarlas con herramientas externas).
- Opciones de despliegue: transformers (libreria declarada), y en general cualquier runtime compatible con safetensors/Qwen3.5 como vLLM, TGI o llama.cpp/Ollama si se convierte a GGUF; no se documentan configuraciones oficiales para estos runtimes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Rendimiento destacado | Disponibilidad |
|---|---|---|---|---|---|
| UniMerge-Qwen3.5-9B-DomainMix-16in1 | 9,65B | no disponible (evaluado en 16K Thinking) | Apache 2.0 | MATH-500 81,00; GSM8K 95,38; MMLU 84,63 | Hugging Face, transformers |
| Qwen/Qwen3.5-9B (modelo base) | ~9B (no especificado en la informacion) | no disponible | no disponible en esta ficha | MATH-500 51,20; GSM8K 69,75; MMLU 67,23 | Hugging Face |
| UniMerge-Qwen3.5-9B-General-10in1 | 9B (segun nomenclatura) | no disponible | Apache 2.0 (segun coleccion) | no disponible | Hugging Face |
| UniMerge-Qwen3.5-4B/2B/0.8B-DomainMix-16in1 | 4B / 2B / 0,8B | no disponible | Apache 2.0 (segun coleccion) | no disponible | Hugging Face |

No se dispone de comparativas frente a modelos de terceros de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar contenido incorrecto; los benchmarks de razonamiento y matematicas no eliminan el riesgo en produccion.
- Los resultados de benchmarks corresponden a evaluaciones del autor; no se han verificado de forma independiente en la informacion disponible, y no se compara con modelos fuera de la familia Qwen3.5.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones especificas de seguridad o toxicidad.
- Cobertura de idiomas: el modelo declara en y zh como idiomas principales, con soporte multilingue adicional; el rendimiento en espanol no se ha evaluado de forma especifica en la informacion disponible.
- Limitaciones de contexto: aunque se menciona el regimen "16K Thinking", no se confirma la longitud maxima de contexto oficial.
- Uso medico: los expertos clinicos (HuatuoGPT-3-9B, MedChain-R1-9B) y las mejoras en PathVQA (37,30) son limitadas; no debe emplearse como sustituto de diagnostico profesional.
- Calidad de la fusion: al tratarse de un merge de 16 expertos, el rendimiento puede degradarse en tareas no representadas por los benchmarks y existe riesgo de interferencia entre especialidades.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que los modelos base y expertos de terceros que componen la fusion no impongan restricciones adicionales (la informacion disponible solo indica licencia Apache 2.0 para el modelo final).
- No se ofrecen cuantizaciones oficiales, lo que puede limitar el despliegue en hardware de menor capacidad.
- El modelo fue creado y actualizado en diciembre de 2026, por lo que puede no estar ampliamente validado en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-9B-DomainMix-16in1
- Pagina del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Repositorio del toolkit: https://github.com/inclusionAI/Uni-merge
- Articulo: https://arxiv.org/abs/2612.38977
- PDF del articulo: https://arxiv.org/pdf/2612.38977
- Coleccion Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Variante General-10in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Contacto: mailto:yanhong.sjtu@gmail.com
