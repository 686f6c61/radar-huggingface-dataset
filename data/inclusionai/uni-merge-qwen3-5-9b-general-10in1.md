# inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1

## Resumen

Uni-Merge-Qwen3.5-9B-General-10in1 es un modelo multimodal de tipo image-text-to-text desarrollado por inclusionAI (Ant Group) que fusiona diez especialistas open source de 9B parametros (cinco LLM y cinco MLLM) mediante la tecnica CADS-Flow. Todos los especialistas derivan del mismo checkpoint base, Qwen/Qwen3.5-9B, y el resultado se entrega en un unico modelo bfloat16 sin reentrenamiento ni sobrecoste de inferencia.

El modelo agrega en una sola arquitectura capacidades de razonamiento, matematicas, codigo, instrucciones, OCR, grounding de GUI, salida estructurada y razonamiento espacial, que originalmente estaban repartidas entre modelos independientes. Es relevante porque demuestra que el model merging multimodal permiten consolidar especialistas heterogeneos en un modelo de 9B con licencia Apache 2.0 y pesos abiertos, reduciendo la necesidad de desplegar varios modelos en produccion.

Con un tamano de repo de 36,6 GB en formato original y builds oficiales GGUF (Q8_0 y Q4_K_M, con proyector mmproj-F16), el modelo esta orientado a despliegue local y en servidor. Su contexto e idiomas declarados (en, zh) y el pipeline image-text-to-text lo situan como un VLM generalista de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen3.5, fusionada con CADS-Flow |
| Parametros totales | 9B (segun denominacion del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los benchmarks incluyen evaluaciones en 16K) |
| Tipos de cuantizacion | BF16 (pesos completos), GGUF Q8_0, GGUF Q4_K_M; proyector mmproj-F16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (root), GGUF (carpeta gguf/) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y aplica una fusion de modelos (model merging) por la tecnica CADS-Flow desarrollada por inclusionAI. Se fusionan diez especialistas: cinco LLM (Ornith-1.5-9B orientado a codigo y razonamiento, Qwen3.8-9B-Distill a matematicas, Qwen3.5-9B-GRPO-ifeval a seguimiento de instrucciones, Qwythos-9B-v2 a razonamiento general y OmniCoder-9B a codigo) y cinco MLLM (Sico-GUI-9B para GUI grounding, clairic-flash para salida estructurada, UI-Mate-9B para OCR y GUI grounding, VISTA-9B y ZoomGain-9B). Todos comparten el mismo checkpoint base, lo que garantiza compatibilidad de pesos.

El proceso no contempla reentrenamiento ni introduce sobrecoste de inferencia: los pesos resultantes son un unico checkpoint bfloat16. El repositorio incluye builds oficiales GGUF con imatrix, orientadas a llama.cpp, Ollama y LM Studio, lo que confirma que la arquitectura es compatible con los formatos estandar de transformers y de inferencia local. El trabajo se documenta en el preprint arXiv:2612.38977. No se dispone de informacion detallada sobre composicion exacta del dataset de entrenamiento ni sobre fases de RLHF/DPO posteriores a la fusion.

## Capacidades

- Generacion de texto y razonamiento multi-step en modelos de tipo thinking (etiquetas think), evaluado en BBH y GPQA-Diamond.
- Razonamiento matematico (MATH-500, GSM8K) y resolucion de problemas numericos.
- Generacion y evaluacion de codigo (HumanEval+, LiveCodeBench en 16K).
- Multiples instrucciones y seguimiento de formatos (IFEval, salida estructurada via clairic-flash).
- Comprension de imagenes y tareas de vision-lenguaje (MMBench-EN, MMStar, MMMU).
- OCR de documentos (olmOCR-Bench) y grounding de elementos de interfaz (ScreenSpot-Pro, vstar, ZoomBench).
- Razonamiento espacial y tareas de zoom sobre imagenes de alta resolucion (HR-Bench-4K).
- Capacidades de agente de GUI (GUI-agent) y toma de decisiones estructurada (Jev-Decisions).
- Soporte multilingue limitado a ingles y chino.
- No se declara soporte explicito de tool calling/function calling en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada multipartita e idiomas en/zh: el modelo puede gestionar dialogos multi-turno con moderado ajuste por IFEval (84,47 frente a 82,62 del base) y buen rendimiento en MMLU; adecuado para entornos donde el interlocutor puede enviar capturas o imagenes.
- Generacion de codigo en produccion: LiveCodeBench 48,57 y HumanEval+ lo hacen util en pipelines de CI/CD para autocompletado, revision de diffs y generacion de tests, aunque no se declara tool calling explicito.
- Automatizacion de agentes de interfaz grafica: el modelo integra especialistas de GUI grounding (Sico-GUI, UI-Mate) que aportan ScreenSpot-Pro 45,67 y vstar 83,77; se emplea en robotes de navegacion web y escritorio.
- Extraccion de datos de documentos escaneados: olmOCR-Bench 52,40 frente a 49,62 del base, lo que permite construir pipelines de digitalizacion y extraccion estructurada.
- Analisis de imagenes de alta resolucion: HR-Bench-4K 79,50 y ZoomBench 52,49 lo orientan a inspeccion de planos, radiografias o capturas densas en texto.
- Asistente de estudio y resolucion de problemas matematicos: MATH-500 87,40 y GSM8K 96,06 permiten usar el modelo como tutoria con explicacion paso a paso en entornos educativos o de prototipado.
- Generacion estructurada de formularios y JSON: la incorporacion del especialista clairic-flash (Jev-Decisions 61,00) lo hace apto para extraccion de campos en documentos con salida validable.
- Despliegue local en una sola GPU consumer: con builds GGUF Q4_K_M y Q8_0 el modelo puede ejecutarse en llama.cpp/Ollama/LM Studio, cubriendo casos de asistente multimodal offline.

## Benchmarks y rendimiento

### Benchmarks generales (Common-8)

| Benchmark | Base | UniMerge | Delta vs Base |
|---|---:|---:|---:|
| MMStar | 67,53 | 70,80 | +3,27 |
| IFEval | 82,62 | 84,47 | +1,85 |
| MMMU | 57,78 | 59,56 | +1,78 |
| MMBench-EN | 89,90 | 90,70 | +0,80 |
| BBH | 52,44 | 53,19 | +0,75 |
| C-Eval | 77,27 | 78,01 | +0,74 |
| ARC-Challenge | 94,20 | 94,28 | +0,08 |
| Media Common-8 (7 benchmarks) | 74,53 | 75,86 | +1,32 |

### Benchmarks especialistas

| Categoria | Benchmark | Base | UniMerge | Delta vs Base |
|---|---|---:|---:|---:|
| LLM general | GSM8K | 69,75 | 96,06 | +26,31 |
|  | MMLU | 67,23 | 86,53 | +19,30 |
| MLLM general | HR-Bench-4K | 72,62 | 79,50 | +6,88 |
|  | Jev-Decisions | 55,40 | 61,00 | +5,60 |
|  | ScreenSpot-Pro | 41,75 | 45,67 | +3,92 |
|  | ZoomBench | 48,70 | 52,49 | +3,79 |
|  | olmOCR-Bench | 49,62 | 52,40 | +2,78 |
|  | vstar | 81,68 | 83,77 | +2,09 |
| Thinking 16K | MATH-500 | 51,20 | 87,40 | +36,20 |
|  | LiveCodeBench | 26,86 | 48,57 | +21,71 |
|  | GPQA-Diamond | 60,10 | 73,23 | +13,13 |
| Media especialistas (11 benchmarks) | — | 56,81 | 69,69 | +12,88 |

## Requisitos de hardware

- VRAM estimada: en BF16, 9B parametros implican aproximadamente 18-20 GB de pesos, a los que se suman activaciones y cache KV (no disponibles en la ficha); no se publican cifras oficiales.
- GGUF Q8_0: en torno a 9-10 GB de pesos, apto para GPU consumer de 12-16 GB en modo local.
- GGUF Q4_K_M: aproximadamente 5-6 GB de pesos, apto para GPUs de 8 GB con margen reducido para proyector y contexto.
- GPUs recomendadas: se espera despliegue completo en A100/H100 y en RTX 4090; para consumer, RTX 3090/4090 con cuantizacion GGUF. No se publican pruebas oficiales por modelo.
- Opciones de despliegue: transformers (safetensors), llama.cpp, Ollama y LM Studio (via builds GGUF oficiales con imatrix y mmproj-F16). vLLM/TGI no se mencionan explicitamente en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Uni-Merge-Qwen3.5-9B-General-10in1 | 9B | no disponible | MMLU 86,53; GSM8K 96,06; MATH-500 87,40 | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | MMLU 67,23; GSM8K 69,75; MATH-500 51,20 | no disponible en la informacion | Hugging Face |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | 9B | no disponible | no disponible | no disponible | Hugging Face (misma coleccion) |
| inclusionAI/Uni-Merge-Qwen3.5-4B/2B/0.8B-General-10in1 | 4B/2B/0.8B | no disponible | no disponible | no disponible | Hugging Face (version reducida) |

## Limitaciones y advertencias

- Idiomas declarados limitados a ingles y chino; el uso en castellano u otros idiomas no esta evaluado y puede degradar calidad.
- La longitud de contexto maxima no se especifica en la ficha; los benchmarks en 16K sugieren capacidad soportada, pero no se garantiza en produccion.
- La fusion CADS-Flow puede degradar capacidades especificas de cada especialista original (por ejemplo, seguimiento extremo de instrucciones o GUI grounding puro); el autor no reporta comparativa frente a cada especialista individual.
- Existe riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de OCR y grounding con imagenes de baja resolucion.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia de cada especialista fusionado (algunos repos de terceros podrian imponer restricciones adicionales).
- El modelo incluye etiquetas think de razonamiento; aplicaciones en produccion deben filtrar o truncar la salida de pensamiento para evitar fugas y sobrecoste de tokens.
- No se declara soporte explicito de tool calling, agentes y function calling, por lo que no debe asumirse su uso en pipelines de agentes sin validacion previa.
- En equipos con GPU de 8 GB, la cuantizacion Q4_K_M puede requerir reducir contexto o desactivar el proyector multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Carpeta GGUF: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1/tree/main/gguf
- Pagina del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Repositorio GitHub Uni-merge: https://github.com/inclusionAI/Uni-merge
- Paper arXiv: https://arxiv.org/abs/2612.38977
- PDF del paper: https://arxiv.org/pdf/2612.38977
- Coleccion Uni-Merge en Hugging Face: https://huggingface.co/collections/inclusionAI/uni-merge
- Base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Variante Domain-Mix 16-in-1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Correo de contacto: yelan.lj@antgroup.com, yanhong.sjtu@gmail.com
