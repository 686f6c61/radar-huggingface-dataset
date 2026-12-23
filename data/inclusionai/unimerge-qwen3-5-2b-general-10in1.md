# inclusionAI/UniMerge-Qwen3.5-2B-General-10in1

## Resumen

UniMerge-Qwen3.5-2B-General-10in1 es un checkpoint multimodal de 2.274 millones de parametros obtenido mediante fusion de modelos (model merging) sin entrenamiento adicional. Lo publica inclusionAI y combina diez especialistas de dominio general (cinco LLM y cinco MLLM) que derivan del mismo checkpoint base, Qwen/Qwen3.5-2B, usando el metodo CADS-Flow.

El objetivo es consolidar en un unico modelo de 2B capacidades dispersas en diez fine-tunes distintos: matematicas, codigo, SQL, razonamiento general, seguimiento de instrucciones, GUI grounding, OCR de documentos, OCR en tailandes y en turco, y parsing de documentos. El resultado es un checkpoint en `bfloat16` que conserva el 104,91% del rendimiento general del base (Common-8) y absorbe el 93,39% del rendimiento de los especialistas, con una mejora de +33,95 puntos en razonamiento con modo thinking a 16K tokens.

Es relevante porque demuestra que la fusion de modelos permite agregar especialidades multimodales y de texto en un modelo pequeno sin reentrenar, lo que reduce el coste de despliegue frente a mantener diez modelos separados o uno mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-2B; detalles internos de capas no disponibles |
| Parametros totales | 2.274.069.824 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (se evalua con modo thinking a 16K tokens) |
| Tipos de cuantizacion | No disponible en la model card; pesos publicados en bfloat16 |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo no se entrena: es el resultado de una fusion training-free de diez especialistas con CADS-Flow, todos ellos fine-tunes del mismo checkpoint Qwen/Qwen3.5-2B. Al compartir base, los pesos son compatibles y la fusion se aplica directamente sobre ellos, produciendo un unico checkpoint en `bfloat16` de 4,6 GB de repositorio.

Los diez especialistas fusionados son: empero-ai/Qwen3.8-2B-Distill (matematicas y razonamiento), allenai/tmax-2b (codigo), AlioLeuchtmann/qwen-3.5-sql-27B-Distill-2B (SQL y codigo), occ-ai/Qwen3.5-2B-Unloop (razonamiento general), trl-lab/qwen3.5-2b-grpo-sqale (codigo e instrucciones, entrenado con GRPO), tencent/WePocketModel1.0-2B (GUI grounding y OCR), typhoon-ai/typhoon-ocr2-2b (OCR tailandes y de documentos), AminiTech/Soma-1X-lite (OCR de documentos), infly/Infinity-Parser2-Flash (parsing de documentos) y moganai/MoganOCR-TR (OCR turco). No se dispone de datos sobre el numero de tokens de entrenamiento de los especialistas ni sobre el proceso de alineacion (RLHF/DPO) de cada uno.

La innovacion tecnica destacable es el propio metodo CADS-Flow, que permite absorber capacidades de varios especialistas sin degradar el rendimiento general del base, algo que en fusiones clasicas suele producir interferencias entre tareas.

## Capacidades

- Generacion de texto y razonamiento general, con modo thinking (`enable_thinking=True`) evaluado a 16K tokens.
- Razonamiento matematico y resolucion de problemas (GSM8K, MATH-500).
- Generacion y comprension de codigo, incluyendo LiveCodeBench y HumanEval+.
- Generacion de SQL y tareas de codigo relacionadas.
- Seguimiento de instrucciones (IFEval).
- Capacidades multimodales de vision: comprension de imagenes (MMStar, MMMU, MMBench-EN) y robustez ante alucinacion visual (HallusionBench).
- OCR de documentos, OCR en tailandes y en turco, y parsing de documentos estructurados.
- GUI grounding (localizacion de elementos en pantallas, evaluado en ScreenSpot-Pro).
- Soporte multilingue limitado a ingles y chino en la configuracion declarada, aunque los especialistas aportan capacidades de OCR en tailandes y turco.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Procesamiento de documentos en produccion: el modelo integra tres especialistas de OCR y parsing (Soma-1X-lite, Infinity-Parser2-Flash y typhoon-ocr2-2b), por lo que puede extraer texto y estructura de facturas, contratos o formularios en un unico checkpoint en lugar de encadenar varios modelos.
- Digitalizacion de documentos en tailandes o turco: los especialistas typhoon-ocr2-2b y MoganOCR-TR permiten cubrir esos idiomas sin desplegar modelos adicionales, util en entornos de back-office internacional.
- Automatizacion de interfaces (GUI agents): la capacidad de GUI grounding heredada de WePocketModel1.0-2B permite localizar botones y campos en capturas de pantalla, base para agentes que operan aplicaciones de escritorio o web.
- Asistente de codigo y SQL en herramientas de desarrollo: la fusion de tmax-2b, qwen-3.5-sql-27B-Distill-2B y qwen3.5-2b-grpo-sqale aporta generacion de codigo, SQL y seguimiento de instrucciones en un modelo de 2B desplegable en una sola GPU.
- Razonamiento matematico en modo thinking: con `enable_thinking=True` y hasta 16K tokens de salida, el modelo obtiene 40,04 de media en GPQA-Diamond, MATH-500 y LiveCodeBench, adecuado para tutoria o resolucion de problemas paso a paso.
- Clasificacion y analisis de imagenes en pipelines de vision: las capacidades MLLM (MMMU 48,56, MMBench-EN 85,80) permiten tareas de VQA y comprension de documentos escaneados dentro de un flujo multimodal.
- Despliegue en entornos con recursos limitados: al ser un modelo de 2B en bfloat16, puede servir como modelo unico para tareas mixtas de texto y vision en hardware de gama media, evitando mantener diez especialistas separados.

## Benchmarks y rendimiento

Resultados publicados en la model card (Base frente a Merged):

| Benchmark | Modalidad | Base | Merged | Retencion (M/B) |
|---|---:|---:|---:|---:|
| MMStar | MLLM | 59,73 | 59,67 | 99,89% |
| MMMU | MLLM | 36,00 | 48,56 | 134,88% |
| MMBench-EN | MLLM | 82,30 | 85,80 | 104,25% |
| HallusionBench | MLLM | 68,03 | 69,72 | 102,47% |
| IFEval | LLM | 68,02 | 52,31 | 76,90% |

Metricas agregadas:

| Metrica | Base | Merged | Resultado |
|---|---:|---:|---:|
| Retencion general (Common-8) | 60,80 | 62,22 | 104,91% (+1,42 pp) |
| Absorcion de especialistas LLM (4 owners) | — | — | 94,76% |
| Absorcion de especialistas MLLM (2 owners) | — | — | 90,64% |
| Absorcion total de especialistas (6 owners) | — | — | 93,39% |
| Razonamiento thinking 16K (media de 3 benchmarks) | 6,09 | 40,04 | +33,95 pp |

El promedio de 16K thinking combina GPQA-Diamond (198 items), MATH-500 (500 items) y LiveCodeBench (175 items) con `enable_thinking=True` y `max_tokens=16.384`. No se publican en la informacion disponible los resultados individuales de GSM8K, HumanEval+, C-Eval, ARC-Challenge, BBH, ScreenSpot-Pro, ThaiOCRBench, olmOCR-Bench ni TurkishOCR-Bench para el modelo fusionado.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,5-5 GB solo para pesos, mas memoria para KV cache y procesamiento de imagen; en la practica, del orden de 6-8 GB con contexto moderado.
- En cuantizacion de 8 bits, el peso baja a unos 2,3 GB; en 4 bits, a unos 1,2 GB, aunque la model card no publica checkpoints cuantizados oficiales.
- GPU recomendadas: cabe en GPUs de consumo como RTX 4090, RTX 4080 o RTX 3090 en bfloat16; en GPUs de datacenter como A100, H100 o L40S sobra memoria y permite mayor batch y contexto.
- Opciones de despliegue: al estar en formato transformers/safetensors, es compatible con vLLM, TGI y transformers; para llama.cpp u Ollama seria necesario convertir y cuantizar los pesos, algo no documentado por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Common-8 Ret. | Absorcion total | Licencia |
|---|---:|---:|---:|---:|---|
| UniMerge-Qwen3.5-2B-General-10in1 | 2,27B | no disponible | 104,91% | 93,39% | Apache 2.0 |
| UniMerge-Qwen3.5-4B-General-10in1 | no disponible | no disponible | 113,73% | 95,47% | Apache 2.0 |
| UniMerge-Qwen3.5-9B-General-10in1 | no disponible | no disponible | 101,62% | 102,71% | Apache 2.0 |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | 100% (referencia) | — | Apache 2.0 |

La comparativa natural es con los otros dos modelos de la misma familia UniMerge: el de 4B obtiene mejor retencion general (113,73%) y absorcion (95,47%), mientras que el de 9B alcanza la mayor absorcion (102,71%) y el mejor resultado en thinking 16K (69,73% frente a 40,04% del 2B). Frente al base Qwen3.5-2B, el modelo fusionado mejora en MMMU (+12,56 puntos), MMBench-EN (+3,50) y HallusionBench (+1,69), pero pierde en IFEval (52,31 frente a 68,02).

## Limitaciones y advertencias

- Caida notable en seguimiento de instrucciones: IFEval baja de 68,02 en el base a 52,31 en el fusionado (retencion del 76,90%), la peor metrica de la ficha; conviene revisar este aspecto antes de usar el modelo en tareas que dependan de instrucciones estrictas.
- Idiomas declarados limitados a ingles y chino; aunque hay especialistas de OCR en tailandes y turco, no se garantiza generacion fluida en esos idiomas.
- Riesgo de alucinacion en vision: HallusionBench se mantiene en 69,72, sin mejora sustancial, por lo que persiste el riesgo de describir contenido inexistente en imagenes.
- La absorcion de especialistas es del 93,39% de media, lo que implica que algunas capacidades especificas de los expertos no se recuperan al 100%; el detalle por benchmark no esta publicado.
- La fusion es training-free y no se documenta una fase de alineacion posterior (RLHF/DPO) sobre el checkpoint fusionado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias de los diez especialistas fusionados, ya que la model card no las detalla una a una.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, por lo que carece de validacion de la comunidad; su uso en produccion deberia ir precedido de evaluacion propia.
- No se documenta soporte de tool calling ni de agentes multi-paso, ni la longitud de contexto efectiva.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-2B-General-10in1
- Pagina del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Repositorio GitHub del toolkit: https://github.com/inclusionAI/Uni-merge
- Coleccion UniMerge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 4B: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-4B-General-10in1
- Variante 9B: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-9B-General-10in1
- Variante Domain-Mix 16-in-1: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-2B-DomainMix-16in1
- Especialistas fusionados: https://huggingface.co/empero-ai/Qwen3.8-2B-Distill, https://huggingface.co/allenai/tmax-2b, https://huggingface.co/AlioLeuchtmann/qwen-3.5-sql-27B-Distill-2B, https://huggingface.co/occ-ai/Qwen3.5-2B-Unloop, https://huggingface.co/trl-lab/qwen3.5-2b-grpo-sqale, https://huggingface.co/tencent/WePocketModel1.0-2B, https://huggingface.co/typhoon-ai/typhoon-ocr2-2b, https://huggingface.co/AminiTech/Soma-1X-lite, https://huggingface.co/infly/Infinity-Parser2-Flash, https://huggingface.co/moganai/MoganOCR-TR
