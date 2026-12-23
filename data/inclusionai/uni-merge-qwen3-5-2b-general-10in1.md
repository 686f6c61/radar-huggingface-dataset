# inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1

## Resumen

Uni-Merge-Qwen3.5-2B-General-10in1 es un checkpoint multimodal (image-text-to-text) de 2.274.069.824 parametros publicado por inclusionAI, obtenido fusionando diez especialistas open source (cinco LLM y cinco MLLM) construidos todos sobre Qwen/Qwen3.5-2B. La fusion se realiza sin entrenamiento adicional mediante el metodo CADS-Flow, que combina los pesos en un unico checkpoint en bfloat16. El resultado es un modelo de 2B que cubre simultaneamente matematicas y razonamiento, SQL y codigo, OCR y parsing de documentos, GUI grounding y razonamiento multimodal general.

La relevancia practica del modelo esta en que un solo checkpoint de 2B, desplegable en una GPU de consumo, retiene capacidades de diez dominios especializados sin el coste de servir diez adaptadores o diez modelos separados. Segun la model card, alcanza un 104,91 % de retencion general en el conjunto Common-8 (+1,42 pp sobre la base), absorbe el 93,39 % del rendimiento de los especialistas (94,76 % en LLM y 90,64 % en MLLM) y mejora en +33,95 pp el razonamiento en modo thinking con 16K tokens sobre la base (6,09 a 40,04).

El modelo esta pensado para escenarios de inferencia con presupuesto de memoria reducido donde se necesita vision, OCR, parsing documental, codigo y razonamiento en un mismo endpoint. Su licencia Apache-2.0 y el formato safetensors compatible con transformers facilitan la integracion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; la evaluacion de razonamiento usa max_tokens=16.384 |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (checkpoint publicado en bfloat16) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un checkpoint fusionado, no entrenado desde cero. Parte de Qwen/Qwen3.5-2B como base comun y de diez especialistas derivados de ese mismo checkpoint: cinco LLM (empero-ai/Qwen3.8-2B-Distill, allenai/tmax-2b, AlioLeuchtmann/qwen-3.5-sql-27B-Distill-2B, occ-ai/Qwen3.5-2B-Unloop y trl-lab/qwen3.5-2b-grpo-sqale) y cinco MLLM (tencent/WePocketModel1.0-2B, typhoon-ai/typhoon-ocr2-2b, AminiTech/Soma-1X-lite, infly/Infinity-Parser2-Flash y moganai/MoganOCR-TR). La fusion se ejecuta con CADS-Flow, un metodo training-free que opera sobre los pesos en bfloat16 y produce un unico modelo sin necesidad de datos de entrenamiento ni de ajuste posterior.

Los especialistas cubren dominios concretos: matematicas y razonamiento, codigo, SQL, seguimiento de instrucciones, GUI grounding, OCR en tailandes y turco, y parsing de documentos. La model card reporta que el checkpoint fusionado conserva el rendimiento general de la base (Common-8 al 104,91 %) mientras absorbe el 93,39 % del rendimiento de los especialistas. Tambien se documenta una mejora sustancial en razonamiento con modo thinking a 16K tokens, con un promedio de 40,04 frente a 6,09 de la base en GPQA-Diamond, MATH-500 y LiveCodeBench. No se dispone de informacion sobre la composicion del dataset de los especialistas, ni sobre si hubo RLHF, DPO o GRPO en sus entrenamientos originales, mas alla de que uno de los especialistas incluye GRPO en su nombre.

## Capacidades

- Generacion de texto y razonamiento general en ingles y chino.
- Razonamiento matematico y resolucion de problemas, con soporte de modo thinking (enable_thinking=True) y ventanas de hasta 16K tokens en la evaluacion publicada.
- Generacion de codigo y SQL, con evaluacion en HumanEval+ y LiveCodeBench.
- Seguimiento de instrucciones (IFEval) y tareas de razonamiento multi-paso (BBH).
- Comprension de imagenes y texto (pipeline image-text-to-text): razonamiento multimodal evaluado en MMStar, MMMU, MMBench-EN y HallusionBench.
- OCR y parsing de documentos, incluyendo OCR en tailandes y turco segun los especialistas fusionados.
- GUI grounding (localizacion de elementos de interfaz), evaluado en ScreenSpot-Pro.
- Capacidades multilingues limitadas a ingles y chino en la ficha oficial; los especialistas aportan OCR en tailandes y turco, pero no se documenta soporte conversacional en esos idiomas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.

## Casos de uso

- Parsing de documentos y facturas: el modelo integra cuatro especialistas MLLM de OCR y parsing documental (Soma-1X-lite, Infinity-Parser2-Flash, typhoon-ocr2-2b y MoganOCR-TR), lo que permite extraer texto y estructura de imagenes de documentos en un unico endpoint de 2B sin encadenar varios modelos.
- Automatizacion de interfaces graficas: el especialista WePocketModel1.0-2B aporta GUI grounding evaluado en ScreenSpot-Pro; el modelo fusionado puede localizar botones, campos y elementos de pantalla para agentes de automatizacion de escritorio o navegador.
- Asistente de SQL en herramientas internas: el especialista qwen-3.5-sql-27B-Distill-2B destila capacidades de SQL de un modelo de 27B a 2B, adecuado para generar y revisar consultas en asistentes de BI o editores de consultas.
- Generacion de codigo en pipelines de CI/CD: los especialistas tmax-2b y qwen3.5-2b-grpo-sqale aportan HumanEval+ y LiveCodeBench; el modelo puede usarse para autocompletado, generacion de tests o revision de parches en entornos con VRAM limitada.
- Razonamiento matematico en tutoria o evaluacion automatica: el modo thinking con 16K tokens y la mejora de +33,95 pp en el promedio de GPQA-Diamond, MATH-500 y LiveCodeBench lo hacen util para resolver problemas paso a paso en aplicaciones educativas.
- Atencion al cliente multimodal en ingles o chino: al aceptar imagen y texto, puede procesar capturas de pantalla o documentos adjuntos en conversaciones multi-turno, aunque la longitud de contexto no esta documentada en la informacion disponible.
- OCR multilingue en mercados de Turquia y Tailandia: los especialistas MoganOCR-TR y typhoon-ocr2-2b cubren OCR en turco y tailandes, util para digitalizacion de documentos en esos idiomas dentro de un modelo unico.

## Benchmarks y rendimiento

La model card publica resultados parciales del conjunto Common-8 y de absorcion de especialistas. La tabla siguiente recoge los datos disponibles:

| Benchmark | Modalidad | Base | Media expertos | Mejor experto | Fusionado | Retencion (M/B) | Abs. (M/Media) | Abs. (M/Mejor) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MMStar | MLLM | 59,73 | 57,61 | 61,87 | 59,67 | 99,89 % | 103,58 % | 96,44 % |
| MMMU | MLLM | 36,00 | 37,99 | 47,11 | 48,56 | 134,88 % | 127,81 % | 103,07 % |
| MMBench-EN | MLLM | 82,30 | 81,6 | no disponible | no disponible | no disponible | no disponible | no disponible |

Resumen agregado publicado:

| Metrica | Base | Fusionado | Resultado |
|---|---:|---:|---:|
| Retencion general (Common-8) | 60,80 | 62,22 | 104,91 % (+1,42 pp) |
| Absorcion especialistas LLM (4 propietarios) | — | — | 94,76 % |
| Absorcion especialistas MLLM (2 propietarios) | — | — | 90,64 % |
| Absorcion global de especialistas (6 propietarios) | — | — | 93,39 % |
| Razonamiento thinking 16K (media 3 benchmarks) | 6,09 | 40,04 | +33,95 pp |

La evaluacion de razonamiento a 16K usa GPQA-Diamond (198 items), MATH-500 (500 items) y LiveCodeBench (175 items) con enable_thinking=True y max_tokens=16.384. El resto de resultados por benchmark (IFEval, C-Eval, ARC-Challenge, BBH, HumanEval+, GSM8K, ScreenSpot-Pro, ThaiOCRBench, olmOCR-Bench, TurkishOCR-Bench) no aparece desglosado en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en bfloat16 ocupa aproximadamente 4,6 GB en disco (tamano del repo), por lo que la inferencia en bfloat16 requiere del orden de 5-6 GB de VRAM contando overhead de activaciones y cache KV; en cuantizacion de 8 bits o 4 bits el requisito baja a rangos de 2-4 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 4090 (24 GB), RTX 4080 (16 GB) o RTX 3090 (24 GB) en bfloat16; tambien en GPUs de datacenter como A100, H100 o L40S, donde el margen de memoria permite lotes mayores y contextos mas largos. En GPUs de 8 GB solo seria viable con cuantizacion.
- Cabe en consumer GPU: si, en tarjetas de 16 GB o mas en bfloat16 y en tarjetas de 8 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada en la ficha del Hub, con pipeline image-text-to-text). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

La model card incluye una comparativa dentro de la propia familia UniMerge General-10in1, que sirve como referencia de escalado:

| Modelo | Base | Metodo | Retencion Common-8 | Abs. LLM | Abs. MLLM | Abs. global | Media 3 benchmarks 16K |
|---|---|---:|---:|---:|---:|---:|---:|
| Uni-Merge-Qwen3.5-9B-General-10in1 | Qwen3.5-9B | CADS-Flow | 101,62 % | 108,81 % | 98,64 % | 102,71 % | 69,73 % |
| Uni-Merge-Qwen3.5-4B-General-10in1 | Qwen3.5-4B | CADS-Flow | 113,73 % | 94,92 % | 96,03 % | 95,47 % | 57,06 % |
| Uni-Merge-Qwen3.5-2B-General-10in1 (este) | Qwen3.5-2B | CADS-Flow | 104,91 % | 94,76 % | 90,64 % | 93,39 % | 40,04 % |

Frente a la base Qwen/Qwen3.5-2B: mismo tamano (2,27B), misma licencia Apache-2.0 y misma modalidad, pero el fusionado mejora la retencion Common-8 (+1,42 pp) y el razonamiento thinking 16K (+33,95 pp). No se dispone de datos de benchmarks de modelos externos comparables (por ejemplo, otros VLM de 2B) en la informacion proporcionada, por lo que no se incluye comparativa con modelos de terceros.

## Limitaciones y advertencias

- Idiomas: la ficha oficial declara solo en y zh; los especialistas aportan OCR en tailandes y turco, pero no se documenta soporte conversacional ni generacion en esos idiomas.
- Longitud de contexto: no se publica en la informacion disponible; la evaluacion usa 16.384 tokens en modo thinking, pero el contexto maximo real no esta confirmado.
- Riesgo de alucinacion: no se documentan tasas de alucinacion; al ser un modelo de 2B fusionado de diez especialistas, es esperable degradacion en tareas fuera de los dominios cubiertos.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia: Apache-2.0, permite uso comercial y modificacion, pero se recomienda revisar las licencias de los diez especialistas fusionados, ya que la model card solo declara la licencia del checkpoint resultante.
- Caveat de produccion: el modelo es un merge training-free; la absorcion de especialistas no es completa (93,39 % global, 90,64 % en MLLM), por lo que puede rendir por debajo de los especialistas individuales en tareas muy especificas.
- Soporte de tool calling y agentes no documentado; conviene validarlo antes de usarlo en pipelines que dependan de function calling.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion de la comunidad es minima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Pagina del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Toolkit GitHub: https://github.com/inclusionAI/Uni-merge
- Coleccion UniMerge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Variante Domain-Mix 16-in-1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Especialistas fusionados: https://huggingface.co/empero-ai/Qwen3.8-2B-Distill, https://huggingface.co/allenai/tmax-2b, https://huggingface.co/AlioLeuchtmann/qwen-3.5-sql-27B-Distill-2B, https://huggingface.co/occ-ai/Qwen3.5-2B-Unloop, https://huggingface.co/trl-lab/qwen3.5-2b-grpo-sqale, https://huggingface.co/tencent/WePocketModel1.0-2B, https://huggingface.co/typhoon-ai/typhoon-ocr2-2b, https://huggingface.co/AminiTech/Soma-1X-lite, https://huggingface.co/infly/Infinity-Parser2-Flash, https://huggingface.co/moganai/MoganOCR-TR
