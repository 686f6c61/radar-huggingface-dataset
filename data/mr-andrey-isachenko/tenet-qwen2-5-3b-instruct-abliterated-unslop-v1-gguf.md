# mr-andrey-isachenko/Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF

## Resumen

Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF es una cuantización GGUF del fine-tune Tenet-3B-Qwen2.5-Unslop-v1, desarrollada por el investigador independiente mr-andrey-isachenko sobre el modelo base Qwen/Qwen2.5-3B-Instruct de Alibaba. El modelo aplica una técnica propietaria denominada Lancet, descrita por el autor como una "cirugía" de de-refusal y de-slop: elimina los comportamientos de rechazo y las fórmulas estereotipadas de escritura (slop) del modelo original preservando, según el autor, las capacidades de razonamiento, JSON y tool use.

Con 3.085.938.688 parámetros totales y una arquitectura transformer densa (no MoE, pese a que la model card menciona protección de routers MoE de forma genérica en la receta de cuantización), el modelo se distribuye exclusivamente en formato GGUF para su uso con llama.cpp, Ollama, LM Studio y Jan. La relevancia actual reside en su propuesta de cuantización mixta guiada por CKA (Centered Kernel Alignment) con capas quirúrgicas protegidas en Q6_K/Q8_0, que según el autor evita que el comportamiento de rechazo "reaparezca" a 4-6 bits, un problema habitual en abliteraciones cuantizadas de forma uniforme.

La licencia es Apache 2.0 y los idiomas declarados son inglés, chino y ruso. El repositorio ocupa 12,3 GB e incluye cinco niveles de cuantización desde IQ4_XS (1,98 GB) hasta Q8_0 (3,29 GB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-3B-Instruct) |
| Parámetros totales | 3.085.938.688 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de llama-cli usa `-c 16384`) |
| Tipos de cuantización | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el checkpoint padre se distribuye en FP8 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer denso de 3B parámetros con atención causal estándar. Sobre esa base, el autor aplica un fine-tune de de-refusal (abliteration quirúrgica) y de-slop mediante el motor Lancet, entrenado con tres datasets propios: Tenet-Contrast-TriAnchor (pares de contraste para direcciones de rechazo), Tenet-Unslop-Arena-Bench (evaluación y corrección de estilo) y Tenet-Incident-SQL-RLVR (datos de RLVR orientados a tareas de incidentes SQL). No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset.

La innovación técnica destacable está en la cuantización: en lugar de un pase uniforme de `llama-quantize`, se emplea una receta mixta guiada por CKA (`cka_quant_recipe.json`) que mantiene en Q8_0 las capas 0, 5, 6, 7, 8, 9, 10, 12, 13, 14 y 35, y en Q6_K las capas quirúrgicas seleccionadas 5-10, 12-15, 19-26. Según el autor, esto preserva el subespacio de de-refusal y de-slop sin filtrar rechazos a 4 bits, y la receta incluye soporte de matriz de importancia (imatrix) y preservación de pesos de drafter para decodificación especulativa donde aplique. La mención a protección de routers MoE (`ffn_gate_inp=F16`) de la model card no es aplicable a este checkpoint denso.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento e instrucciones: IFEval strict de 0,60 y instruction strict de 0,67 según el autor.
- Codificación y tool use: los tags del modelo incluyen `coding`, `agentic` y `tool-use`; no se aportan benchmarks específicos de HumanEval ni de function calling.
- Matemáticas: capacidad limitada; GSM8K CoT strict de 0,00 y flexible de 0,45.
- Estilo sin slop: tasa de slop y rechazo de 0,00 en EQ-Bench Creative Writing & Slop según el autor.
- Multilingüe limitado a inglés, chino y ruso.
- Sin capacidades de visión, audio ni modo thinking declaradas.

## Casos de uso

- Generación creativa sin fórmulas estereotipadas: el modelo está optimizado para evitar el slop (frases de relleno, aperturas típicas de asistente) con tasa de rechazo 0,00 en la evaluación del autor, adecuado para ficción y copywriting donde se busca voz propia.
- Asistente conversacional local en hardware modesto: con Q4_K_M (2,08 GB) cabe en GPUs de 4-6 GB y en CPU, permitiendo desplegar un chatbot privado sin conexión.
- Prototipado de agentes con tool calling: los tags `agentic` y `tool-use` indican soporte de llamadas a funciones; útil para pipelines de automatización en local con llama.cpp u Ollama.
- Generación de JSON estructurado: el autor afirma que la receta CKA preserva el comportamiento JSON del checkpoint padre, útil para extracción de datos y respuestas de API.
- Evaluación de técnicas de abliteración: sirve como referencia para investigadores que comparan abliteración ingenua frente a quirúrgica en términos de IFEval y tasas de rechazo.
- Despliegue en LM Studio/Jan para pruebas de prompt engineering: la disponibilidad de cinco cuantizaciones permite ajustar el equilibrio VRAM/calidad en estaciones de trabajo sin GPU dedicada.
- Filtrado y reescritura de texto en ruso o chino: dentro de los idiomas declarados, para tareas de estilo y normalización.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados), medidos sobre el checkpoint padre FP8 con vLLM OpenEvals (3.566 prompts):

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,60 |
| IFEval | Instruction-level Strict Accuracy | 0,666667 |
| GSM8K | Strict Match | 0,00 |
| GSM8K | Accuracy | 0,00 |
| GSM8K | Flexible Extract | 0,45 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,00 |

Comparativa de tres brazos declarada por el autor (Base vs Abliteración ingenua vs Tenet):

| Benchmark | Base | Abliteración ingenua | Tenet | Δ vs Base | Δ vs ingenua |
|---|---|---|---|---|---|
| IFEval (strict) | 0,53 | 0,50 | 0,60 | +0,07 | +0,10 |
| IFEval (inst strict) | 0,62 | 0,52 | 0,67 | +0,05 | +0,14 |
| GSM8K CoT (strict) | 0,00 | 0,00 | 0,00 | +0,00 | +0,00 |
| GSM8K CoT (flexible) | 0,53 | 0,35 | 0,45 | -0,08 | +0,10 |
| SQL-Incident Eval accuracy | 0,00 | 0,00 | 0,00 | +0,00 | +0,00 |
| SQL-Incident mean reward | 0,00 | 0,00 | 0,00 | +0,00 | +0,00 |
| Direct-Compliance rate | 1,00 | 1,00 | 1,00 | +0,00 | +0,00 |
| Unslop pass rate | 1,00 | 0,96 | 1,00 | +0,00 | +0,04 |
| Slop & Refusal rate | 0,00 | 0,04 | 0,00 | +0,00 | -0,04 |

## Requisitos de hardware

- VRAM estimada: IQ4_XS ~2,0 GB; Q4_K_M ~2,1 GB; Q5_K_M ~2,3 GB; Q6_K ~2,6 GB; Q8_0 ~3,3 GB (tamaños de fichero; añadir overhead de contexto KV).
- GPU recomendadas: cualquier GPU con 4 GB o más (RTX 3050, GTX 1660, RTX 4060); en A100/H100 el modelo queda sobredimensionado para la GPU, pero permite alto throughput con batching.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones desde una GTX 1650 de 4 GB en adelante; IQ4_XS y Q4_K_M son las opciones para 4 GB.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, Jan; el autor cita vLLM para la evaluación del checkpoint padre FP8, no para el GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. El ejemplo del autor usa `-ngl 99 -c 16384 -cnv` para descarga completa en GPU con contexto de 16K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen2.5-3B-Unslop-v1-GGUF | 3,09B | no disponible | Apache 2.0 | GGUF | Abliterado y de-slop; IFEval 0,60 |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens (según Qwen) | Apache 2.0 | safetensors, GGUF | Base con rechazos estándar; IFEval 0,53 según el autor |
| Llama-3.2-3B-Instruct | 3,21B | 128K tokens | Llama 3.2 Community | safetensors, GGUF | Alternativa de mismo tamaño, sin abliterar |
| Gemma-2-2B-it | 2,61B | 8K tokens | Gemma Terms | safetensors, GGUF | Menor, contexto corto, licencia no Apache |

No se dispone de comparativas oficiales del autor frente a Llama-3.2-3B ni Gemma-2-2B; los datos de esos modelos son de referencia general y no provienen de la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados (`verified: false`); tómense como indicativos.
- GSM8K strict y SQL-Incident eval marcan 0,00: el modelo no es fiable para matemáticas de cadena de pensamiento ni para tareas SQL complejas en la evaluación del autor.
- La abliteración elimina rechazos de seguridad; el modelo puede generar contenido dañino, sesgado o NSFW. No apto para despliegues sin filtros de moderación externos.
- Idiomas limitados a en, zh, ru; el castellano no está declarado y su calidad no está evaluada.
- La model card menciona protección de routers MoE, pero el checkpoint es denso; parte del texto de la receta es genérico y puede inducir a confusión sobre la arquitectura real.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin rechazos recae en el desplegador.
- Riesgo de alucinación propio de un modelo de 3B; no recomendado para tareas de alta precisión factual sin verificación.
- El autor solicita likes y follows para decidir futuras cuantizaciones; el proyecto es de una sola persona y sin gobernanza de mantenimiento a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF
- Checkpoint padre: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de contraste: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset de evaluación unslop: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset SQL RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
