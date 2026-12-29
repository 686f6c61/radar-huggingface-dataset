# inclusionAI/UniMerge-Qwen3.5-9B-DomainMix-16in1

## Resumen
UniMerge-Qwen3.5-9B-DomainMix-16in1 es un modelo multimodal de 9.000 millones de parametros creado por inclusionAI mediante fusion de pesos (model merging) de 16 especialistas de codigo abierto, todos ellos derivados del mismo checkpoint base Qwen/Qwen3.5-9B. El modelo combina 10 especialistas generalistas (razonamiento, matematicas, codigo, seguimiento de instrucciones, GUI, OCR, vision) y 6 verticales (medicina, comercio electronico, traduccion, idiomas africanos, razonamiento espacial) en un unico checkpoint en bfloat16.

El problema que resuelve es la necesidad de cubrir muchos dominios sin pasar por un entrenamiento posterior ni por una orquestacion de multiples modelos expertos: al ser una fusion pura, no hay sobrecoste de inferencia ni de enrutado, y el modelo resultante mejora al base en todos los benchmarks evaluados (por ejemplo, MATH-500 pasa de 51,20 a 81,00 y GSM8K de 69,75 a 95,38).

Es relevante ahora porque demuestra que la fusion calibrada (CalibFlow, 2-Pass) con 16 expertos puede elevar de forma sustancial las capacidades de un VLM de 9B manteniendo la licencia Apache 2.0 y publicando ademas builds oficiales GGUF con imatrix para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Qwen3.5 (pipeline image-text-to-text); detalles internos de capas y atencion no disponibles |
| Parametros totales | 9B (etiqueta del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente; los benchmarks de codigo se evaluan con 16K y existe HR-Bench-4K, lo que sugiere soporte de al menos 16K |
| Tipos de cuantizacion | BF16 en raiz; GGUF oficiales Q8_0 y Q4_K_M con imatrix; proyector multimodal mmproj-F16.gguf |
| Idiomas soportados | Ingles, chino y multilingue (incluye especialista de 50 idiomas africanos y traduccion) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp / Ollama / LM Studio) |

## Arquitectura y entrenamiento
El modelo es el resultado de una fusion de pesos de tipo merge, no de un nuevo entrenamiento: los 16 especialistas que participan (Ornith-1.5-9B, Qwen3.8-9B-Distill, Qwen3.5-9B-GRPO-ifeval, Qwythos-9B-v2, OmniCoder-9B, Sico-GUI-9B, UI-Mate-9B, WeMM-Ecom-9B, VISTA-9B, ZoomGain-9B, Index-Translate-9B, HuatuoGPT-3-9B, AfriqueQwen3.5-9B-50Langs, MedChain-R1-9B, RynnBrain1.1-9B y clairic-flash) parten del mismo checkpoint Qwen/Qwen3.5-9B y se combinan con el metodo CalibFlow (configuracion lambda_gen=1.0 y dos pasadas), segun el paper arXiv:2612.38977.

Al tratarse de una fusion, no hay datos de entrenamiento nuevos ni etapas de RLHF o DPO adicionales en este modelo; los comportamientos heredados (razonamiento con etiquetas think, instrucciones, capacidades multimodales) provienen de los expertos y del base Qwen3.5-9B. La innovacion tecnica destacable es que la fusion calibrada conserva y agrega capacidades de dominios disjuntos sin degradar las generales, con un incremento medio de +1,64 puntos en el conjunto Common-8 y +9,61 puntos en 14 benchmarks de especialista, y sin coste de inferencia adicional respecto al base de 9B.

## Capacidades
- Generacion de texto y razonamiento general con modo thinking (etiquetas think), evaluado en BBH, MMLU y GSM8K.
- Razonamiento matematico avanzado: MATH-500 sube a 81,00 y GSM8K a 95,38.
- Generacion y razonamiento sobre codigo: HumanEval+, LiveCodeBench con contexto de 16K.
- Seguimiento preciso de instrucciones (IFEval).
- Vision y multimodalidad image-text-to-text: MMMU, MMStar, MMBench-EN.
- OCR y comprension de documentos: olmOCR-Bench y HR-Bench-4K.
- Comprension de interfaces graficas y agentes GUI: ScreenSpot-Pro y tareas de decision tipo Jev-Decisions.
- Razonamiento espacial y de alta resolucion: ZoomBench (ZoomGain) y EmbSpatial para IA encarnada.
- Dominio medico y sanitario (PathVQA, MedChain, HuatuoGPT).
- Comercio electronico (Chinese-EcomQA) y traduccion multilingue (FLORES-200, AfriMMLU).
- Soporte multilingue con enfasis en ingles, chino y 50 idiomas africanos del especialista McGill-NLP.

## Casos de uso
- Atencion al cliente automatizada multilingue: el modelo combina seguimiento de instrucciones, multilingue y contexto conversacional; puede gestionar conversaciones multi-turno en ingles, chino y otros idiomas con una sola inferencia y sin enrutar a modelos por idioma.
- Agentes que operan interfaces graficas: gracias a Sico-GUI-9B y UI-Mate-9B integrados, el modelo puede interpretar capturas de pantalla y decidir clics o rutas en flujos de automatizacion de escritorio, con ScreenSpot-Pro en 46,87 frente a 41,75 del base.
- Extraccion y digitalizacion de documentos (OCR): el modelo lee documentos escaneados y tablas (olmOCR-Bench 50,40, HR-Bench-4K 78,63) y puede insertarse en pipelines RAG para convertir PDFs e imagenes en texto estructurado.
- Asistente de programacion en CI/CD: HumanEval+ y LiveCodeBench (38,29) lo hacen apto para revisiones de codigo, generacion de tests y reparaciones automaticas en pipelines, ademas de soportar tool calling heredado de la familia Qwen3.5.
- Triage medico asistido: con HuatuoGPT-3-9B y MedChain-R1-9B fusionados, puede analizar texto clinico y algunas imagenes medicas (PathVQA) para dar resumenes preliminares supervisados por personal sanitario.
- Analisis de catalogos de comercio electronico: WeMM-Ecom-9B aporta capacidades de understanding de producto y ficha; util para clasificar imagenes de productos, extraer atributos y responder consultas de compra (Chinese-EcomQA 77,46).
- Traduccion y localizacion multilingue: Index-Translate-9B y AfriqueQwen3.5-50Langs integrados permiten traducir y adaptar contenido de marketing o soporte a docenas de idiomas, evaluado con FLORES-200 (62,13) y AfriMMLU (50,00).
- Robótica e IA encarnada en simulacion: la combinacion de razonamiento espacial (EmbSpatial 81,60) y vision permite que sirva de policy basada en texto-imagen en entornos simulados o como planner de alto nivel.
- Razonamiento matematico en educacion: MATH-500 en 81,00 y GSM8K en 95,38 permiten generar explicaciones paso a paso en modo thinking para tutoria escolar online.

## Benchmarks y rendimiento

| Categoria | Benchmark | Base | UniMerge | Delta |
|---|---|---:|---:|---:|
| General MLLM | MMStar | 67,53 | 70,53 | +3,00 |
| General MLLM | MMMU | 57,78 | 60,33 | +2,55 |
| General LLM | BBH | 52,44 | 53,78 | +1,34 |
| General MLLM | MMBench-EN | 89,90 | 90,60 | +0,70 |
| General LLM (ZH) | C-Eval | 77,27 | 77,86 | +0,59 |
| Matematicas | GSM8K | 69,75 | 95,38 | +25,63 |
| Conocimiento | MMLU | 67,23 | 84,63 | +17,40 |
| Multilingue | AfriMMLU | 41,80 | 50,00 | +8,20 |
| Traduccion | FLORES-200 | 60,55 | 62,13 | +1,58 |
| Decision multimodal | Jev-Decisions | 55,40 | 66,50 | +11,10 |
| Documento largo | HR-Bench-4K | 72,62 | 78,63 | +6,01 |
| Agente GUI | ScreenSpot-Pro | 41,75 | 46,87 | +5,12 |
| Zoom/high-res | ZoomBench | 48,70 | 51,66 | +2,96 |
| OCR | olmOCR-Bench | 49,62 | 50,40 | +0,78 |
| Espacial/encarnada | EmbSpatial | 70,40 | 81,60 | +11,20 |
| Ecommerce | Chinese-EcomQA | 74,57 | 77,46 | +2,89 |
| Medico | PathVQA | 36,90 | 37,30 | +0,40 |
| Razonamiento 16K | MATH-500 | 51,20 | 81,00 | +29,80 |
| Codigo 16K | LiveCodeBench | 26,86 | 38,29 | +11,43 |
| Media common-8 (5) | - | 68,98 | 70,62 | +1,64 |
| Media specialist (14) | - | 54,81 | 64,42 | +9,61 |

## Requisitos de hardware
- VRAM en BF16: en torno a 18 GB de pesos mas activaciones y cache de atencion; requiere 24 GB o mas, por lo que no cabe en GPU consumer de 16 GB.
- GGUF Q8_0: aproximadamente 9-10 GB de pesos; cabe en GPUs de 16-24 GB (RTX 4080/4090, L4, A10) con margen para contexto de 4K-16K.
- GGUF Q4_K_M: aproximadamente 5-6 GB; cabe en RTX 3060 12 GB, RTX 4070 Super y GPUs de 8-12 GB con contexto moderado.
- GPU recomendadas: H100/A100 80 GB y B200 para BF16 con contexto largo y batching alto; L40S o H200 para produccion; RTX 4090 para GGUF Q8_0; RTX 4070/3060 12 GB para Q4_K_M.
- Opciones de despliegue: transformers, vLLM (safetensors BF16), llama.cpp (GGUF Q8_0, Q4_K_M, mmproj-F16.gguf), Ollama y LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada; por ser merge puro, el coste por token es equivalente al de Qwen3.5-9B con el mismo contexto y numero de imagenes.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Comentario |
|---|---:|---|---:|---|---|
| UniMerge-Qwen3.5-9B-DomainMix-16in1 | 9B | Fusion de 16 expertos | >=16K (benchmarks) | Apache 2.0 | Mejora todos los benchmarks evaluados frente a Qwen3.5-9B |
| Qwen/Qwen3.5-9B (base) | 9B | Modelo multimodal | No disponible en la informacion | Apache 2.0 | Referencia de partida; MATH-500 51,20 y GSM8K 69,75 |
| UniMerge-Qwen3.5-9B-General-10in1 | 9B | Fusion de 10 generales | No disponible | Apache 2.0 | Variante sin verticales; util si no se necesitan dominios especificos |
| UniMerge-Qwen3.5-4B / 2B / 0.8B DomainMix-16in1 | 4B / 2B / 0.8B | Fusion reducida | No disponible | Apache 2.0 | Variantes para dispositivos con menor VRAM |

Para el detalle numerico entre las variantes de la familia UniMerge, solo esta disponible la tabla de este modelo; los datos comparativos de las versiones 4B, 2B y 0.8B no se incluyen en la informacion proporcionada.

## Limitaciones y advertencias
- Al ser una fusion de especialistas, el rendimiento puede degradarse en dominios no cubiertos por los 16 expertos al no existir fine-tuning directo sobre el dominio.
- Riesgo de alucinacion propio de los modelos 9B y acentuado en dominios de alto riesgo como medicina o legislacion; las evaluaciones especificas siguen siendo bajas (PathVQA 37,30, AfriMMLU 50,00, LiveCodeBench 38,29).
- Las capacidades de agente GUI y de razonamiento espacial estan evaluadas con benchmarks concretos; no hay garantias de funcionamiento fiable en aplicaciones reales fuera de esas condiciones.
- El modelo expone etiquetas think heredadas del base; en produccion conviene filtrar o limitar ese modo si la aplicacion no lo necesita.
- El soporte multilingue se ha medido principalmente con benchmarks de ingles, chino y multilingue (AfriMMLU, FLORES-200); el rendimiento en otros idiomas no esta evaluado.
- Licencia Apache 2.0 permite uso comercial, pero los terminos de cada especialista de origen (por ejemplo modelos derivados de terceros) deberian verificarse antes de un despliegue critico, ya que el modelo publicado hereda pesos de 16 fuentes distintas.
- Los benchmarks con 16K de contexto no acceden a ventanas más largas documentadas; en aplicaciones de mas de 16K tokens deberia testearse empiricamente.
- La cuantizacion Q4_K_M puede afectar negativamente a tareas de precision (OCR fino, PathVQA); para esos casos conviene Q8_0 o BF16.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-9B-DomainMix-16in1
- GGUF oficiales: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-9B-DomainMix-16in1/tree/main/gguf
- Variante General 10in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Variantes 4B, 2B y 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1 , https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1 , https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Coleccion UniMerge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Project page: https://www.inclusion-ai.org/Uni-merge/
- Toolkit GitHub: https://github.com/inclusionAI/Uni-merge
- Paper arXiv:2612.38977: https://arxiv.org/abs/2612.38977
- PDF del paper: https://arxiv.org/pdf/2612.38977
