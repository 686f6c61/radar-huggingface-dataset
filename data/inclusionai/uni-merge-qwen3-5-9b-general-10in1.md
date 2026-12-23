# inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1

## Resumen

Uni-Merge-Qwen3.5-9B-General-10in1 es un checkpoint multimodal (image-text-to-text) de 9.653 millones de parametros publicado por inclusionAI, obtenido fusionando diez especialistas de dominio general (5 LLM y 5 MLLM) derivados del mismo modelo base, Qwen/Qwen3.5-9B. La fusion se realiza sin entrenamiento adicional mediante el metodo CADS-Flow, una variante de model merging que combina pesos de los expertos en un unico checkpoint en `bfloat16`.

El modelo resuelve un problema practico: consolidar en un solo conjunto de pesos capacidades que normalmente estan repartidas entre diez fine-tunes distintos (matematicas, codigo, seguimiento de instrucciones, GUI grounding, OCR, salida estructurada y razonamiento espacial) sin degradar el rendimiento general del modelo base. Segun la model card, el checkpoint retiene el 101,62% de la puntuacion Common-8 del base y absorbe el 102,71% del rendimiento de los especialistas.

Es relevante porque demuestra que el merging training-free puede competir con pipelines de destilacion o ensamblado de adaptadores, y ademas mejora de forma notable el razonamiento en modo thinking con contexto largo: +23,68 puntos en la media de GPQA-Diamond, MATH-500 y LiveCodeBench a 16K tokens. La licencia Apache 2.0 y el soporte de `transformers` facilitan su evaluacion y despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-9B; detalles internos de capas y atencion no disponibles |
| Parametros totales | 9.653.104.368 (9,65B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la evaluacion de razonamiento se realiza con `max_tokens=16.384`, lo que sugiere soporte de al menos 16K tokens en modo thinking) |
| Tipos de cuantizacion | No disponible en la model card (el checkpoint se publica en `bfloat16`; el repo ocupa 19,3 GB) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |
| Pipeline | image-text-to-text |
| Metodo de obtencion | Model merging training-free con CADS-Flow (10 expertos) |
| Modelo base | Qwen/Qwen3.5-9B |

## Arquitectura y entrenamiento

El checkpoint no se entrena desde cero: es el resultado de fusionar diez modelos especialistas que comparten el mismo punto de partida (Qwen/Qwen3.5-9B). Los cinco expertos LLM son Ornith-1.5-9B (codigo y razonamiento), Qwen3.8-9B-Distill (matematicas y razonamiento), Qwen3.5-9B-GRPO-ifeval-v0-think-step200 (seguimiento de instrucciones), Qwythos-9B-v2 (razonamiento general) y OmniCoder-9B (codigo). Los cinco expertos MLLM son Sico-GUI-9B (GUI grounding), clairic-flash (salida estructurada), UI-Mate-9B (OCR y GUI grounding), VISTA-9B (GUI grounding) y ZoomGain-9B (razonamiento espacial).

La tecnica empleada es CADS-Flow, un algoritmo de merging sin entrenamiento que combina los pesos de los expertos en un unico checkpoint `bfloat16`. La model card no detalla la formulacion matematica del metodo ni el numero de tokens de entrenamiento de cada experto; esa informacion deberia consultarse en la pagina del proyecto o en el repositorio del toolkit. El resultado es un modelo unico que conserva la modalidad imagen-texto del base y agrega las capacidades especializadas de los diez fine-tunes.

## Capacidades

- Generacion de texto y razonamiento general, con modo thinking activable (`enable_thinking=True`) y evaluado a 16K tokens.
- Razonamiento matematico: el experto Qwen3.8-9B-Distill aporta capacidades medidas en GSM8K y MMLU; el checkpoint fusionado se evalua en MATH-500.
- Generacion y comprension de codigo: expertos OmniCoder-9B y Ornith-1.5-9B, evaluados en HumanEval+ y LiveCodeBench.
- Seguimiento de instrucciones: experto GRPO-ifeval, evaluado en IFEval.
- Comprension multimodal de imagen y texto (pipeline image-text-to-text): MMStar, MMMU, MMBench-EN y HallusionBench como benchmarks de referencia.
- OCR: experto UI-Mate-9B, evaluado en olmOCR-Bench.
- GUI grounding y agentes de interfaz: expertos Sico-GUI-9B, UI-Mate-9B y VISTA-9B, evaluados en ScreenSpot-Pro.
- Salida estructurada: experto clairic-flash, evaluado en Jev-Decisions.
- Razonamiento espacial: experto ZoomGain-9B, evaluado en ZoomBench, vstar y HR-Bench-4K.
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: inferido por los dominios GUI-agent y GUI grounding de los expertos, aunque la model card no documenta un protocolo de agente concreto.

## Casos de uso

- Agentes de interfaz grafica (GUI agents): el modelo integra tres expertos de GUI grounding (Sico-GUI-9B, UI-Mate-9B, VISTA-9B) evaluados en ScreenSpot-Pro, por lo que puede localizar elementos en capturas de pantalla y asistir en automatizacion de escritorio o navegador.
- Extraccion de texto en documentos e imagenes (OCR): el experto UI-Mate-9B, evaluado en olmOCR-Bench, permite digitalizar formularios, facturas o capturas con texto denso dentro de un pipeline multimodal unico.
- Razonamiento matematico y cientifico en modo thinking: con `enable_thinking=True` y hasta 16K tokens de generacion, el checkpoint obtiene 69,73 de media en GPQA-Diamond, MATH-500 y LiveCodeBench, adecuado para tutoria o resolucion asistida de problemas.
- Asistencia de programacion: los expertos OmniCoder-9B y Ornith-1.5-9B aportan capacidades de codigo evaluadas en HumanEval+ y LiveCodeBench; el modelo puede usarse como asistente de autocompletado, revision o generacion de tests.
- Salida estructurada y extraccion de datos: el experto clairic-flash (Jev-Decisions) permite generar JSON u otros formatos estructurados a partir de texto e imagenes, util en pipelines de ingestion de documentos.
- Razonamiento espacial sobre imagenes de alta resolucion: el experto ZoomGain-9B, evaluado en ZoomBench, vstar y HR-Bench-4K, es adecuado para tareas que requieren localizar y relacionar objetos en imagenes grandes.
- Atencion al cliente multimodal: al conservar el 101,62% de retencion en Common-8 respecto al base, el modelo mantiene calidad conversacional y de comprension general mientras anade capacidades de vision y OCR para tickets con imagenes adjuntas.
- Consolidacion de despliegue: en lugar de servir diez fine-tunes separados, un unico checkpoint de 9,65B en `bfloat16` cubre los dominios de los diez expertos, simplificando la infraestructura de inferencia.

## Benchmarks y rendimiento

La model card publica resultados agregados y parciales. La tabla de evaluacion por benchmark (Common-8) aparece truncada en la informacion disponible: solo se muestra la fila de MMStar de forma completa.

| Metrica | Base | Merged | Resultado |
|---|---:|---:|---:|
| Retencion general (Common-8) | 74,50 | 75,60 | 101,62% (+1,11 pp) |
| Absorcion de especialistas LLM (4 propietarios) | — | — | 108,81% |
| Absorcion de especialistas MLLM (6 propietarios) | — | — | 98,64% |
| Absorcion global de especialistas (10 propietarios) | — | — | 102,71% |
| Razonamiento thinking 16K (media de 3 benchmarks) | 46,05 | 69,73 | +23,68 pp |

Desglose parcial disponible del benchmark MMStar (MLLM):

| Benchmark | Base | Media expertos | Mejor experto | Merged | Retencion (M/B) | Abs. (M/Media) | Abs. (M/Mejor) |
|---|---:|---:|---:|---:|---:|---:|---:|
| MMStar | 67,53 | 65,97 | 70,20 | 70,80 | 104,84% | 107,33% | 100,85% |

Definiciones segun la model card: Common-8 es la media de `100 x Merged / Base` sobre cuatro benchmarks MLLM (MMStar, MMMU, MMBench-EN, HallusionBench) y cuatro LLM (IFEval, C-Eval, ARC-Challenge, BBH). La absorcion de especialistas (M/E) es la media de `100 x Merged / MaxPositiveExpert` sobre los benchmarks donde al menos un experto supera al base. El bloque de razonamiento 16K combina GPQA-Diamond (198 items), MATH-500 (500 items) y LiveCodeBench (175 items) con `enable_thinking=True` y `max_tokens=16.384`.

Comparativa dentro de la familia UniMerge General-10in1:

| Modelo | Base | Metodo | Ret. Common-8 | Abs. LLM | Abs. MLLM | Abs. global | Media 3-Bench 16K |
|---|---|---|---:|---:|---:|---:|---:|
| Uni-Merge-Qwen3.5-9B-General-10in1 | Qwen3.5-9B | CADS-Flow | 101,62% | 108,81% | 98,64% | 102,71% | 69,73 |
| Uni-Merge-Qwen3.5-4B-General-10in1 | Qwen3.5-4B | CADS-Flow | 113,73% | 94,92% | 96,03% | 95,47% | 57,06 |
| Uni-Merge-Qwen3.5-2B-General-10in1 | Qwen3.5-2B | CADS-Flow | 104,91% | 94,76% | 90,64% | 93,39% | 40,04 |

No se han publicado en la informacion disponible resultados individuales para MMMU, MMBench-EN, HallusionBench, IFEval, C-Eval, ARC-Challenge, BBH, GPQA-Diamond, MATH-500 ni LiveCodeBench mas alla de las medias agregadas.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 19,3 GB de pesos, mas overhead de activaciones y KV cache; en la practica se necesitan del orden de 20-24 GB para contexto corto y mas para contextos de 16K tokens.
- GPU recomendadas para `bfloat16` completo: A100 40/80 GB, H100 80 GB, L40S 48 GB o RTX 6000 Ada 48 GB.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090, RTX 4090) usando cuantizacion de 8 bits o 4 bits; en `bfloat16` completo no cabe en 24 GB.
- Opciones de despliegue: `transformers` (libreria declarada en el Hub). No se confirma en la informacion disponible soporte de vLLM, llama.cpp, Ollama o TGI; al ser un modelo multimodal con pesos safetensors, vLLM y TGI son candidatos habituales, pero deben verificarse.
- Latencia y throughput estimados: no disponibles.
- Nota: el repo ocupa 19,3 GB, coherente con pesos `bfloat16` de 9,65B parametros; no se publican cuantizaciones GGUF o AWQ en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-General-10in1 | 9,65B | No disponible (evaluado a 16K en thinking) | Fusion de 10 especialistas sobre Qwen3.5-9B | Apache 2.0 | Hugging Face (inclusionAI) |
| Qwen/Qwen3.5-9B | 9B (aproximado) | No disponible | Modelo base multimodal | No disponible en la informacion | Hugging Face (Qwen) |
| Uni-Merge-Qwen3.5-4B-General-10in1 | 4B (aproximado) | No disponible | Misma receta CADS-Flow sobre Qwen3.5-4B | Apache 2.0 | Hugging Face (inclusionAI) |
| Uni-Merge-Qwen3.5-2B-General-10in1 | 2B (aproximado) | No disponible | Misma receta CADS-Flow sobre Qwen3.5-2B | Apache 2.0 | Hugging Face (inclusionAI) |

Frente al base Qwen3.5-9B, el checkpoint fusionado mejora la retencion general (101,62%) y anade capacidades especializadas sin sacrificar Common-8. Frente a las variantes 4B y 2B de la misma familia, el 9B obtiene la mejor absorcion global (102,71% frente a 95,47% y 93,39%) y la mejor media en razonamiento 16K (69,73 frente a 57,06 y 40,04), a costa de mayor huella de memoria. No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Qwen3.5-9B y de diez fine-tunes, hereda los sesgos de todos ellos, que no se han auditado en la informacion disponible.
- Riesgo de alucinacion: no se publican evaluaciones especificas de fidelidad factual; HallusionBench se incluye en Common-8 como indicador de alucinacion multimodal, pero su resultado individual no esta disponible.
- Limitaciones de idioma: solo ingles y chino; no hay soporte declarado para castellano ni otros idiomas.
- Limitaciones de contexto: la longitud de contexto maxima no se especifica; las evaluaciones de razonamiento usan 16K tokens de generacion, pero no se confirma cual es la ventana de entrada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los diez modelos de origen tienen sus propias licencias que deben revisarse antes de produccion; la model card no detalla las condiciones de cada experto.
- Caveat de merging: el rendimiento puede degradarse en dominios no cubiertos por los diez expertos o en tareas que requieran capacidades especificas de un experto concreto; la absorcion MLLM (98,64%) es ligeramente inferior al 100%, lo que indica perdida marginal en modalidad multimodal.
- Caveat de evaluacion: los resultados de Common-8 y absorcion son agregados; la tabla por benchmark esta truncada en la informacion disponible, por lo que no se puede verificar el comportamiento individual en MMMU, IFEval, C-Eval, ARC-Challenge o BBH.
- Produccion: no se documentan cuantizaciones oficiales, latencias ni throughput; el despliegue en contextos de 16K requiere VRAM adicional por la KV cache.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Pagina del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Repositorio del toolkit: https://github.com/inclusionAI/Uni-merge
- Coleccion Uni-Merge en Hugging Face: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Variante Domain-Mix 16-in-1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Expertos fusionados: https://huggingface.co/ornith-ai/Ornith-1.5-9B, https://huggingface.co/empero-ai/Qwen3.8-9B-Distill, https://huggingface.co/ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200, https://huggingface.co/empero-ai/Qwythos-9B-v2, https://huggingface.co/Tesslate/OmniCoder-9B, https://huggingface.co/microsoft/Sico-GUI-9B, https://huggingface.co/Cloudflare/clairic-flash, https://huggingface.co/tencent/UI-Mate-9B, https://huggingface.co/inclusionAI/VISTA-9B, https://huggingface.co/inclusionAI/ZoomGain-9B
