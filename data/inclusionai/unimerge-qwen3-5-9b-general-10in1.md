# inclusionAI/UniMerge-Qwen3.5-9B-General-10in1

## Resumen

UniMerge-Qwen3.5-9B-General-10in1 es un checkpoint multimodal de 9.653 millones de parametros publicado por inclusionAI que fusiona diez especialistas open source (cinco LLM y cinco MLLM) derivados todos del mismo modelo base, Qwen/Qwen3.5-9B, mediante la tecnica de model merging sin entrenamiento CADS-Flow. El resultado es un unico modelo en bfloat16 que conserva las capacidades generales del base y absorbe de forma simultanea habilidades de codigo, matematicas, seguimiento de instrucciones, razonamiento, OCR, GUI grounding y razonamiento espacial.

La relevancia practica del modelo esta en que evita mantener diez despliegues separados: un solo checkpoint cubre tareas de texto e imagen con una retencion general del 101,62% en el conjunto Common-8 respecto al base y una absorcion media de especialistas del 102,71%. Ademas, mejora de forma marcada el razonamiento en modo thinking con ventanas de 16K tokens, pasando de 46,05 a 69,73 en la media de GPQA-Diamond, MATH-500 y LiveCodeBench.

El pipeline declarado es image-text-to-text, con soporte de conversacion y solo ingles y chino como idiomas documentados. Se publica bajo licencia Apache 2.0 y esta pensado para desarrolladores que necesitan un unico modelo multimodal de tamano medio (9B) con capacidades heterogeneas en lugar de una coleccion de adaptaciones especializadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-9B (detalles internos no disponibles) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explicita; se evaluan tareas con ventana de 16K tokens en modo thinking |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16, 19,3 GB de repo) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es un merge de diez especialistas fine-tuned sobre el mismo checkpoint base Qwen/Qwen3.5-9B, aplicado con CADS-Flow, un metodo de fusion de pesos libre de entrenamiento (training-free). Los diez expertos se dividen en cinco LLM de dominio general (Ornith-1.5-9B para codigo y razonamiento, Qwen3.8-9B-Distill para matematicas, GRPO-ifeval-v0-think-step200 para seguimiento de instrucciones, Qwythos-9B-v2 para razonamiento general y OmniCoder-9B para codigo) y cinco MLLM (Sico-GUI-9B, clairic-flash, UI-Mate-9B, VISTA-9B y ZoomGain-9B, centrados en GUI grounding, OCR, salida estructurada y razonamiento espacial).

El checkpoint resultante se publica en bfloat16 y hereda el pipeline multimodal image-text-to-text del base. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; el unico dato de entrenamiento relevante es que los especialistas de origen incorporan tecnicas como GRPO (en el experto de IFEval) y distillation (en el experto de matematicas). La innovacion tecnica destacable es el propio procedimiento CADS-Flow, que permite combinar diez expertos heterogeneos sin coste de entrenamiento adicional y con una absorcion media superior al 100% respecto al mejor experto por benchmark.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento multimodal: procesa imagenes y texto de forma conjunta (pipeline image-text-to-text).
- Modo thinking con ventana de hasta 16K tokens para tareas de razonamiento, matematicas y codigo.
- Codigo: el experto OmniCoder-9B y Ornith-1.5-9B aportan capacidades evaluadas en HumanEval+ y LiveCodeBench.
- Matematicas y razonamiento cuantitativo: evaluado en GSM8K, MATH-500 y GPQA-Diamond.
- Seguimiento de instrucciones: evaluado en IFEval, con un experto dedicado entrenado con GRPO.
- GUI grounding y comprension de interfaces: evaluado en ScreenSpot-Pro, vstar y olmOCR-Bench.
- OCR y extraccion de texto de imagenes: aportado por UI-Mate-9B y Sico-GUI-9B.
- Razonamiento espacial y zoom: aportado por ZoomGain-9B, evaluado en ZoomBench, vstar y HR-Bench-4K.
- Salida estructurada: aportada por clairic-flash, evaluada en Jev-Decisions.
- Soporte de tool calling y function calling: no disponible explicitamente en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible explicitamente, aunque las capacidades de GUI grounding y razonamiento lo hacen plausible.

## Casos de uso

- Automatizacion de interfaces y agentes GUI: el modelo puede localizar elementos en pantallas y decidir acciones gracias a la fusion de Sico-GUI-9B, UI-Mate-9B, VISTA-9B y ZoomGain-9B, evaluados en ScreenSpot-Pro y vstar. Es adecuado porque un unico checkpoint cubre grounding, OCR y razonamiento espacial sin cambiar de modelo.
- Extraccion de datos de documentos e imagenes: con las capacidades de OCR (olmOCR-Bench) y salida estructurada de clairic-flash, el modelo puede convertir capturas o escaneos en JSON o tablas.
- Asistente de codigo en produccion: los expertos OmniCoder-9B y Ornith-1.5-9B aportan HumanEval+ y LiveCodeBench; el modelo puede integrarse en pipelines de revision de codigo o generacion de tests.
- Razonamiento matematico y cientifico con modo thinking: con 16K tokens de ventana en thinking, el modelo alcanza 69,73 de media en GPQA-Diamond, MATH-500 y LiveCodeBench, adecuado para resolver problemas paso a paso.
- Atencion al cliente multimodal en ingles y chino: el modelo gestiona conversaciones multi-turno y puede recibir imagenes del usuario (por ejemplo, capturas de error) gracias al pipeline image-text-to-text.
- Analisis de imagenes con detalle espacial: ZoomGain-9B aporta capacidades de zoom y razonamiento espacial evaluadas en HR-Bench-4K, util para inspeccionar imagenes de alta resolucion o planos.
- Evaluacion de instrucciones complejas: el experto GRPO-ifeval permite seguir instrucciones detalladas, util para generacion de contenido con restricciones de formato.

## Benchmarks y rendimiento

| Benchmark | Modalidad | Base | Media expertos | Mejor experto | Merged | Retencion (M/B) |
|---|---:|---:|---:|---:|---:|---:|
| MMStar | MLLM | 67,53 | 65,97 | 70,20 | 70,80 | 104,84% |
| MMMU | MLLM | 57,78 | 57,34 | 59,89 | 59,56 | 103,08% |
| MMBench-EN | MLLM | 89,90 | 89,04 | 90,50 | 90,70 | 100,89% |
| HallusionBench | MLLM | 74,24 | 73,28 | 75,71 | 73,82 | 99,43% |
| IFEval | LLM | no disponible | no disponible | no disponible | no disponible | no disponible |

Resumen agregado publicado por el autor:

| Metrica | Base | Merged | Resultado |
|---|---:|---:|---:|
| Retencion general (Common-8) | 74,50 | 75,60 | 101,62% (+1,11 pp) |
| Absorcion especialistas LLM (4 owners) | — | — | 108,81% |
| Absorcion especialistas MLLM (6 owners) | — | — | 98,64% |
| Absorcion global (10 owners) | — | — | 102,71% |
| Razonamiento thinking 16K (media 3 benchmarks) | 46,05 | 69,73 | +23,68 pp |

El conjunto Common-8 combina cuatro benchmarks MLLM (MMStar, MMMU, MMBench-EN, HallusionBench) y cuatro LLM (IFEval, C-Eval, ARC-Challenge, BBH). La media de razonamiento 16K combina GPQA-Diamond (198), MATH-500 (500) y LiveCodeBench (175) con enable_thinking=True y max_tokens=16.384. Los resultados individuales de IFEval, C-Eval, ARC-Challenge, BBH, GPQA-Diamond, MATH-500 y LiveCodeBench no estan desglosados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 19,3 GB de pesos, por lo que se necesitan del orden de 20-24 GB de VRAM para cargar el checkpoint completo sin cuantizar.
- GPU recomendadas: A100 40GB/80GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; en GPUs de 16 GB seria necesario cuantizar.
- Cabe en consumer GPU: si en RTX 4090 (24 GB) en bfloat16; en RTX 4080/4070 Ti (16 GB) o inferiores requiere cuantizacion, que no esta documentada en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles segun los tags del Hub; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Common-8 Ret. | Absorcion global | 16K 3-Bench Avg | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| UniMerge-Qwen3.5-9B-General-10in1 | Qwen3.5-9B | 9,65B | no disponible (16K en evaluacion) | 101,62% | 102,71% | 69,73% | Apache 2.0 |
| UniMerge-Qwen3.5-4B-General-10in1 | Qwen3.5-4B | no disponible | no disponible | 113,73% | 95,47% | 57,06% | Apache 2.0 |
| UniMerge-Qwen3.5-2B-General-10in1 | Qwen3.5-2B | no disponible | no disponible | 104,91% | 93,39% | 40,04% | Apache 2.0 |
| Qwen/Qwen3.5-9B (base) | — | no disponible | no disponible | 100% (referencia) | — | 46,05% | no disponible |

La comparativa con modelos de otros autores (por ejemplo, otros 9B multimodales) no esta disponible en la informacion proporcionada. Dentro de la propia familia UniMerge, el 9B es el que mejor absorbe especialistas (102,71% frente a 95,47% del 4B y 93,39% del 2B) y el que mas gana en razonamiento thinking 16K (+23,68 pp sobre el base).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3.5-9B y de diez especialistas, hereda los sesgos de todos ellos.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de hallucination salvo HallusionBench, donde el merged obtiene 73,82 frente a 74,24 del base (retencion 99,43%), ligeramente por debajo.
- Limitaciones de idioma: solo se declaran ingles y chino; no hay soporte documentado de castellano ni de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los diez modelos base fusionados, que no se detallan en la informacion disponible.
- Caveat de produccion: el modelo es un merge training-free; su comportamiento en dominios no cubiertos por los diez especialistas no esta evaluado.
- Longitud de contexto: no se declara de forma explicita; las evaluaciones usan 16K tokens en modo thinking, pero no se confirma cual es el maximo soportado.
- Cuantizacion: no se publican versiones GGUF ni cuantizaciones oficiales, lo que limita el despliegue en GPUs de menos de 24 GB.
- Repositorio recien creado (diciembre de 2026) con 0 descargas y 3 likes: ecosistema y validacion comunitaria minimos.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-9B-General-10in1
- Project page: https://www.inclusion-ai.org/Uni-merge/
- GitHub toolkit: https://github.com/inclusionAI/Uni-merge
- Coleccion UniMerge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4B: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-4B-General-10in1
- Variante 2B: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-2B-General-10in1
- Variante Domain-Mix 16-in-1: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-9B-DomainMix-16in1
- Expertos fusionados: https://huggingface.co/ornith-ai/Ornith-1.5-9B, https://huggingface.co/empero-ai/Qwen3.8-9B-Distill, https://huggingface.co/ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200, https://huggingface.co/empero-ai/Qwythos-9B-v2, https://huggingface.co/Tesslate/OmniCoder-9B, https://huggingface.co/microsoft/Sico-GUI-9B, https://huggingface.co/Cloudflare/clairic-flash, https://huggingface.co/tencent/UI-Mate-9B, https://huggingface.co/inclusionAI/VISTA-9B, https://huggingface.co/inclusionAI/ZoomGain-9B
