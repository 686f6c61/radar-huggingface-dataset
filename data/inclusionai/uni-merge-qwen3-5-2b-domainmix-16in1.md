# inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1

## Resumen
Uni-Merge-Qwen3.5-2B-DomainMix-16in1 es un modelo multimodal de 2.000 millones de parametros publicado por inclusionAI (Ant Group) que fusiona 16 modelos especializados —10 de proposito general y 6 verticales— derivados todos del mismo checkpoint base Qwen/Qwen3.5-2B. La fusion se realiza mediante ModuleFit, una tecnica de model merging sin reentrenamiento y sin sobrecoste de inferencia: el resultado es un unico checkpoint en bfloat16 que conserva la arquitectura y el coste computacional del modelo base de 2B.

El problema que resuelve es la dispersion de capacidades: en lugar de desplegar 16 adaptaciones separadas (OCR, SQL, matematicas, medicina, ecommerce, traduccion, GUI, embodied AI), el modelo consolida esas competencias en un solo artefacto de ~2B parametros con soporte image-text-to-text. Frente al base Qwen3.5-2B, las mejoras declaradas son sustanciales en razonamiento y matematicas: GSM8K pasa de 20,70 a 80,97, MATH-500 de 12,00 a 57,80 y MMLU de 33,47 a 65,33.

Su relevancia actual radica en que demuestra que el merging estructurado por modulos puede llevar a un modelo de 2B a un rendimiento util en dominios verticales sin escalar parametros ni VRAM, con pesos oficiales en GGUF (Q8_0, Q4_K_M y mmproj-F16) listos para llama.cpp, Ollama y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, tag qwen3_5); detalles internos de capas y atencion no disponibles |
| Parametros totales | ~2B (según la denominacion del modelo; recuento oficial no verificado) |
| Parametros activos | No es un modelo MoE; no aplica |
| Longitud de contexto | No disponible (la evaluacion 16K Thinking sugiere soporte de al menos 16K tokens) |
| Tipos de cuantizacion | BF16 (raiz), GGUF Q8_0, GGUF Q4_K_M, mmproj-F16 (proyector multimodal) |
| Idiomas soportados | Ingles, chino y multilingue (incluye evaluaciones en turco y tailandes) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-2B, un transformer multimodal con pipeline image-text-to-text. El mecanismo central es ModuleFit, presentado en el articulo arXiv:2612.38977 del equipo inclusionAI: en lugar de promediar pesos de forma global, fusiona los modulos de 16 checkpoints expertos que comparten el mismo tronco base. No hay reentrenamiento posterior ni se anaden expertos en tiempo de inferencia, por lo que el coste de ejecucion es identico al de un 2B denso.

Los 16 especialistas se reparten en dos grupos. Por un lado, diez de proposito general orientados a LLM: Qwen3.8-2B-Distill (matematicas y razonamiento), tmax-2b (codigo), qwen-3.5-sql-27B-Distill-2B (SQL), Qwen3.5-2B-Unloop (razonamiento general) y qwen3.5-2b-grpo-sqale (codigo e instrucciones seguido de GRPO). Por otro, seis verticales multimodales: RynnBrain1.1-2B, Infinity-Parser2-Flash, MoganOCR-TR, TranslatePsy-AfriSLM-2B, Qwen3.5-2B-WSP-Clinical, Qwen3.5-2B-MedVL y WeMM-Ecom-2B. No se documenta en la informacion disponible el numero de tokens de entrenamiento ni si alguno de los especialistas empleo RLHF o DPO, salvo la referencia a GRPO en el nombre de uno de ellos.

## Capacidades
- Generacion de texto y razonamiento multi-paso, con una mejora respecto al base de +60,27 en GSM8K y +31,86 en MMLU.
- Matematicas a nivel de competicion en modo thinking: MATH-500 pasa de 12,00 a 57,80.
- Generacion y depuracion de codigo: HumanEval+ y LiveCodeBench (pasando de 1,71 a 13,71 a 16K de contexto).
- Consultas y generacion SQL, gracias al especialista destilado de un modelo de 27B.
- Vision y comprension image-text-to-text: MMMU 43,44, MMStar 62,27, MMBench-EN 84,90.
- OCR y parsing de documentos en varios idiomas: olmOCR-Bench 49,56, TurkishOCR-Bench 81,20, ThaiOCRBench 42,46.
- Comprension de imagenes medicas: VQA-RAD 56,32 y PathVQA 39,00.
- Razonamiento espacial y embodied AI: EmbSpatial 68,50.
- Comprension visual de interfaces (GUI) mediante ScreenSpot-Pro (24,60).
- Comprension visual de productos de ecommerce: Chinese-EcomQA 73,41.
- Traduccion multilingue, con cobertura documentada en turco, tailandes y lenguas africanas por la procedencia de los especialistas.
- Idiomas: ingles, chino y multilingue.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.

## Casos de uso
- Parsing de documentos y digitizacion de archivo: el modelo procesa imagenes de paginas y extrae texto estructurado con un olmOCR-Bench de 49,56, lo que lo hace apto para digitalizar facturas, formularios y PDF escaneados en un solo modelo de 2B desplegable en local.
- Atencion al cliente con adjuntos: al combinar comprension de imagen y conversacion multilingue, puede responder consultas sobre capturas de pantalla o fotos de producto dentro de un bot desplegado en GPU de consumo.
- Asistentes medicos de segunda linea: con VQA-RAD en 56,32 y PathVQA en 39,00, es util como apoyo para clasificacion preliminar de imagenes clinicas y transcripcion de informes, siempre con supervision humana.
- Generacion de SQL asistida para equipos de datos: el checkpoint incorpora la destilacion de un especialista SQL de 27B y puede traducir preguntas en lenguaje natural a consultas, reduciendo la carga de un analista junior.
- Automatizacion de agentes GUI y testing de interfaces: con ScreenSpot-Pro en 24,60 puede localizar elementos en capturas, sirviendo como motor de un agente que rellena formularios o valida pantallas en pipelines de QA.
- Analisis de catalogos de ecommerce: con Chinese-EcomQA en 73,41 puede describir productos a partir de imagenes, generar fichas y responder preguntas sobre atributos visuales.
- Tutoria de matematicas y preparacion de examenes: con MATH-500 en 57,80 y modo thinking a 16K, sirve para explicar problemas paso a paso en un entorno privado sin enviar datos a la nube.
- Robots y agentes embodied en simulacion: EmbSpatial 68,50 permite interpretar relaciones espaciales en imagenes, adecuado para tareas de navegacion y manipulacion asistida.
- Traduccion de contenido visual: al reunir OCR y traduccion multilingue en un mismo modelo, puede traducir carteles o capturas manteniendo el contexto de la imagen.

## Benchmarks y rendimiento

### Benchmarks generales (Common-8)

| Benchmark | Base Qwen3.5-2B | Uni-Merge | Delta |
|---|---:|---:|---:|
| MMMU | 36,00 | 43,44 | +7,44 |
| BBH | 37,78 | 42,67 | +4,89 |
| C-Eval | 54,09 | 57,73 | +3,64 |
| MMBench-EN | 82,30 | 84,90 | +2,60 |
| MMStar | 59,73 | 62,27 | +2,54 |
| ARC-Challenge | 80,46 | 81,14 | +0,68 |
| HallusionBench | 68,03 | 68,66 | +0,63 |
| Media Common-8 (7 benchmarks) | 59,77 | 62,97 | +3,20 |

### Benchmarks de especialista

| Categoria | Benchmark | Base | Uni-Merge | Delta |
|---|---|---:|---:|---:|
| LLM general | GSM8K | 20,70 | 80,97 | +60,27 |
| LLM general | MMLU | 33,47 | 65,33 | +31,86 |
| LLM vertical | MedMCQA | 47,80 | 51,50 | +3,70 |
| MLLM general | ThaiOCRBench | 28,33 | 42,46 | +14,13 |
| MLLM general | olmOCR-Bench | 46,96 | 49,56 | +2,60 |
| MLLM general | TurkishOCR-Bench | 79,37 | 81,20 | +1,83 |
| MLLM general | ScreenSpot-Pro | 24,48 | 24,60 | +0,12 |
| MLLM vertical | VQA-RAD | 49,67 | 56,32 | +6,65 |
| MLLM vertical | PathVQA | 32,50 | 39,00 | +6,50 |
| MLLM vertical | Chinese-EcomQA | 69,36 | 73,41 | +4,05 |
| MLLM vertical | EmbSpatial | 64,70 | 68,50 | +3,80 |
| Razonamiento 16K | MATH-500 | 12,00 | 57,80 | +45,80 |
| Razonamiento 16K | GPQA-Diamond | 4,55 | 21,21 | +16,66 |
| Razonamiento 16K | LiveCodeBench | 1,71 | 13,71 | +12,00 |
| Media de 14 benchmarks | — | 36,83 | 51,83 | +15,00 |

No constan resultados de HumanEval+ ni de IFEval desglosados en la informacion disponible, pese a mencionarse en la tabla de especialistas.

## Requisitos de hardware
- VRAM estimada: el checkpoint en BF16 ocupa aproximadamente 4 GB de pesos; con Q8_0 la huella baja a unos 2,2 GB y con Q4_K_M a unos 1,3 GB, a los que hay que sumar la memoria del proyector multimodal mmproj-F16 y la cache KV segun el contexto usado.
- GPU de centro de datos: compatible con cualquier A100, H100 o L40S; el modelo es tan pequeno que estara limitado por memoria de la cache KV y por el ancho de banda antes que por capacidad de computo.
- GPU de consumo: cabe holgadamente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, e incluso en GPUs de 6-8 GB con cuantizacion Q4_K_M y el proyector multimodal.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio mediante los GGUF oficiales (Q8_0, Q4_K_M, mmproj-F16); tambien transformers y, presumiblemente, vLLM/TGI para la variante safetensors, aunque no se confirma la compatibilidad explicita con estos ultimos.
- Latencia y throughput: no disponibles. Por el tamano, en una RTX 4090 con Q4_K_M cabe esperar una generacion notablemente por encima de 100 tokens/s, pero no hay cifras oficiales publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Foco | Benchmarks destacados |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-2B-DomainMix-16in1 | ~2B | No disponible (evaluado a 16K) | Apache-2.0 | Multimodal + 16 dominios fusionados | GSM8K 80,97; MMLU 65,33; MMMU 43,44 |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Apache-2.0 (segun modelo base) | Multimodal generalista | GSM8K 20,70; MMLU 33,47; MMMU 36,00 |
| inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1 | ~2B | No disponible | Apache-2.0 | Variante solo generalista (10 expertos) | No disponible en la informacion |
| inclusionAI/Uni-Merge-Qwen3.5-0.8B / 4B / 9B-DomainMix-16in1 | 0,8B / 4B / 9B | No disponible | Apache-2.0 | Misma receta a otras escalas | No disponible en la informacion |

## Limitaciones y advertencias
- Fusion amplia (16 modelos) sobre una base de 2B: es esperable interferencia entre expertos, especialmente en los verticales mas especificos (ScreenSpot-Pro solo mejora +0,12 y GPQA-Diamond se queda en 21,21).
- Los benchmarks de dominios verticales se mantienen bajos en terminos absolutos (medico en torno a 39-56, GUI en 24,60), por lo que no deben usarse como sustituto de supervision humana en entornos criticos.
- Los resultados publicados son en gran parte de comparacion con el propio base Qwen3.5-2B, sin comparacion externa frente a modelos de otros laboratorios; el recuento de parametros aparece sin verificar en la ficha de Hugging Face.
- No se documenta alineacion de seguridad (RLHF, DPO, filtros de contenido), por lo que los sesgos del modelo base Qwen3.5-2B se trasladan al resultado y el riesgo de alucinacion en razonamiento largo es relevante.
- La cobertura de idiomas se anuncia como ingles, chino y multilingue, pero las capacidades finas solo estan validadas para algunos idiomas (turco, tailandes); en otros, el rendimiento puede degradar de forma no medida.
- La licencia Apache-2.0 permite uso comercial sin royalties, pero al ser un merge de 17 modelos base con distintas trayectorias de entrenamiento conviene revisar las licencias individuales de cada especialista mencionado.
- El modo thinking a 16K multiplica el coste de tokens por consulta; en produccion de alta concurrencia puede ser preferible desactivarlo.
- No se confirma soporte oficial de tool calling ni integracion en frameworks de agentes mas alla de la generacion de texto y vision.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- GGUF oficial: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1/tree/main/gguf
- Pagina del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Repositorio del toolkit: https://github.com/inclusionAI/Uni-merge
- Articulo (arXiv:2612.38977): https://arxiv.org/abs/2612.38977
- PDF del articulo: https://arxiv.org/pdf/2612.38977
- Coleccion Uni-Merge en Hugging Face: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Variante General-10in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
