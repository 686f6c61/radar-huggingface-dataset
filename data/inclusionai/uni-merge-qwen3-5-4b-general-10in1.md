# inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1

## Resumen

Uni-Merge-Qwen3.5-4B-General-10in1 es un modelo multimodal (image-text-to-text) de 4.000 millones de parametros desarrollado por inclusionAI (Ant Group), obtenido fusionando diez especialistas open source —cinco LLM y cinco MLLM— todos ellos fine-tuned sobre el mismo checkpoint base, Qwen/Qwen3.5-4B. La fusion se realiza mediante CADS-Flow, una tecnica de model merging que combina los pesos de los expertos sin reentrenamiento adicional y sin incrementar el coste de inferencia respecto al modelo base.

El modelo resuelve el problema de consolidar capacidades especializadas dispersas (OCR de documentos, extraccion estructurada, grounding de GUI, razonamiento espacial, codigo, matematicas y tool calling) en un unico checkpoint de 4B utilizable en produccion. Los resultados reportados por el autor muestran mejoras notables sobre la base: MATH-500 pasa de 50,40 a 80,40 (+30,00), MMLU de 56,98 a 80,35 (+23,37), MMMU de 40,44 a 60,67 (+20,23) y GSM8K de 75,36 a 94,24 (+18,88).

Es relevante ahora porque demuestra que la fusion de especialistas permite obtener un modelo generalista multimodal competitivo con un coste computacional de 4B parametros, con pesos BF16 y builds GGUF oficiales (Q8_0, Q4_K_M e imatrix) ya publicados para llama.cpp, Ollama y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-4B base, image-text-to-text) |
| Parametros totales | 4B (segun denominacion del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (se menciona evaluacion en regimen 16K Thinking) |
| Tipos de cuantizacion | BF16 (pesos raiz), GGUF Q8_0, GGUF Q4_K_M, mmproj-F16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | other |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal capaz de procesar texto e imagenes. Sobre esa base se han fine-tuneado diez especialistas independientes: cinco LLM (ccore/Qwen3.5-4B-3D-Coder para codigo 3D y razonamiento; empero-ai/Qwen3.8-4B-Distill para matematicas y razonamiento; h2oai/h2o-lightning-4b para salida estructurada; TokenRhythm/NeoHorse-1-4B para tool use y codigo; occ-ai/OCC-4B para codigo y LiveCodeBench) y cinco MLLM (llamaindex/OCRia-1 y lightonai/LightOnOCR-3-4B para OCR de documentos; numind/NuExtract3 para extraccion documental; tencent/WePocketModel1.0-4B para GUI grounding y OCR; inclusionAI/ZoomGain-4B para razonamiento espacial).

La fusion se lleva a cabo con CADS-Flow, un metodo de model merging que integra los pesos de los diez expertos en un unico checkpoint bfloat16 sin reentrenamiento ni coste extra de inferencia. No se han publicado en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en los expertos fusionados.

## Capacidades

- Generacion de texto y razonamiento general, con mejoras sustanciales en MMLU y BBH respecto a la base.
- Razonamiento matematico avanzado (MATH-500 80,40; GSM8K 94,24).
- Generacion de codigo y evaluacion en tareas de programacion (LiveCodeBench, HumanEval+).
- Procesamiento multimodal: entrada de imagen y texto (pipeline image-text-to-text).
- OCR de documentos y parsing documental (olmOCR-Bench 48,87).
- Extraccion estructurada de informacion desde documentos.
- GUI grounding y comprension de pantallas (ScreenSpot-Pro reportado por el autor).
- Razonamiento espacial y de alta resolucion (ZoomBench, vstar, HR-Bench-4K).
- Tool calling y function calling (via el experto NeoHorse-1-4B).
- Soporte de modo thinking con ventana de 16K (evaluado en MATH-500 y LiveCodeBench).
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso

- Digitalizacion y parsing de documentos empresariales: el modelo puede procesar facturas, contratos e informes en imagen y extraer campos estructurados, aprovechando los expertos de OCR (OCRia-1, LightOnOCR-3-4B) y NuExtract3 fusionados en un solo checkpoint.
- Automatizacion de tareas GUI: el experto WePocketModel1.0-4B permite grounding de elementos de interfaz, util para agentes que operan aplicaciones de escritorio o moviles.
- Asistencia de codigo en pipelines CI/CD: con soporte de tool calling y mejoras en LiveCodeBench, el modelo puede integrarse en revisiones automatizadas, generacion de tests y correccion de errores.
- Tutoria matematica y resolucion de problemas: los 80,40 puntos en MATH-500 y 94,24 en GSM8K permiten desplegar un asistente de matematicas de nivel escolar y preuniversitario en 4B de parametros.
- Analisis de imagenes de alta resolucion: las mejoras en HR-Bench-4K, ZoomBench y vstar lo hacen adecuado para inspeccion visual de planos, capturas o imagenes con detalle fino.
- Atencion al cliente multimodal: un unico modelo que atiende consultas de texto y procesa capturas o documentos enviados por el usuario, con soporte de chino e ingles.
- Generacion de salida estructurada: el experto h2o-lightning-4b facilita respuestas en JSON o formatos estrictos, util para integracion con APIs y sistemas de extraccion.

## Benchmarks y rendimiento

Datos reportados por el autor (comparados con el modelo base Qwen3.5-4B):

| Categoria | Benchmark | Base | UniMerge | Delta |
|---|---|---:|---:|---:|
| MLLM general | MMMU | 40,44 | 60,67 | +20,23 |
| LLM general | BBH | 48,89 | 67,41 | +18,52 |
| Vision | HallusionBench | 66,14 | 74,03 | +7,89 |
| Chino | C-Eval | 69,69 | 74,52 | +4,83 |
| Razonamiento | ARC-Challenge | 90,78 | 93,69 | +2,91 |
| MLLM general | MMBench-EN | 87,50 | 90,20 | +2,70 |
| MLLM general | MMStar | 65,87 | 68,07 | +2,20 |
| Media Common-8 (7 benchmarks) | Promedio | 67,04 | 75,51 | +8,47 |
| LLM general | MMLU | 56,98 | 80,35 | +23,37 |
| Matematicas | GSM8K | 75,36 | 94,24 | +18,88 |
| Salida estructurada | Jev-Decisions | 56,00 | 70,80 | +14,80 |
| Razonamiento espacial | ZoomBench | 46,56 | 52,96 | +6,40 |
| OCR | olmOCR-Bench | 44,51 | 48,87 | +4,36 |
| Vision | vstar | 79,58 | 81,68 | +2,10 |
| Alta resolucion | HR-Bench-4K | 72,62 | 74,25 | +1,63 |
| Thinking 16K | MATH-500 | 50,40 | 80,40 | +30,00 |
| Thinking 16K | LiveCodeBench | 28,00 | 33,71 | +5,71 |
| Media Specialist (9 benchmarks) | Promedio | 56,67 | 68,58 | +11,92 |

No se han publicado resultados de benchmarks comparativos con otros modelos distintos del base en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en BF16 (relativo a los 4B de parametros), unos 4,5-5 GB en GGUF Q8_0 y unos 2,5-3 GB en Q4_K_M (estimacion segun tamanos de cuantizacion estandar; no publicada en la model card).
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 cubre BF16 con holgura; una RTX 4070 (12 GB) puede ejecutar Q8_0; GPUs de datacenter como A100, H100 o L40S para despliegues multi-usuario.
- Cabe en GPU de consumo: si, en gamas RTX 30/40 con 8 GB o mas, especialmente en Q4_K_M.
- Opciones de despliegue: transformers (libreria oficial), llama.cpp, Ollama y LM Studio (builds GGUF oficiales Q8_0, Q4_K_M e imatrix con mmproj-F16). vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-4B-General-10in1 | 4B | No disponible | MMLU 80,35; MATH-500 80,40; MMMU 60,67 | other | HF + GGUF oficial |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | MMLU 56,98; MATH-500 50,40; MMMU 40,44 | No indicada en la informacion | HF |
| Uni-Merge-Qwen3.5-9B-General-10in1 | 9B | No disponible | No disponible | other | HF |
| Uni-Merge-Qwen3.5-2B-General-10in1 | 2B | No disponible | No disponible | other | HF |

No se dispone de datos publicados en la informacion proporcionada para comparar con modelos multimodales 4B de otros fabricantes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una fusion directa de expertos sin datos de alineacion adicionales, hereda los sesgos de Qwen3.5-4B y de los diez especialistas.
- Riesgo de alucinacion: presente, como en cualquier LLM/MLLM de 4B; los expertos de OCR y extraccion estructurada pueden generar campos plausibles pero incorrectos.
- Cobertura de idiomas: solo ingles y chino documentados; no se garantiza un comportamiento fiable en castellano.
- Restricciones de licencia: licencia "other" cuyo texto no figura en la informacion disponible; es imprescindible revisar el archivo de licencia del repositorio antes de uso comercial.
- Produccion: al tratarse de una fusion, el rendimiento por tarea puede no igualar al del experto original en su dominio especifico; conviene validar sobre datos propios.
- La model card no detalla la longitud de contexto ni requisitos de hardware; las cifras de VRAM deben confirmarse empiricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Carpeta GGUF: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1/tree/main/gguf
- Project Page: https://www.inclusion-ai.org/Uni-merge/
- GitHub Toolkit: https://github.com/inclusionAI/Uni-merge
- Paper (arXiv:2612.38977): https://arxiv.org/abs/2612.38977
- PDF del paper: https://arxiv.org/pdf/2612.38977
- Coleccion Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Domain-Mix 16-in-1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Expertos fusionados: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder, https://huggingface.co/empero-ai/Qwen3.8-4B-Distill, https://huggingface.co/h2oai/h2o-lightning-4b, https://huggingface.co/TokenRhythm/NeoHorse-1-4B, https://huggingface.co/occ-ai/OCC-4B, https://huggingface.co/llamaindex/OCRia-1, https://huggingface.co/lightonai/LightOnOCR-3-4B, https://huggingface.co/numind/NuExtract3, https://huggingface.co/tencent/WePocketModel1.0-4B, https://huggingface.co/inclusionAI/ZoomGain-4B
