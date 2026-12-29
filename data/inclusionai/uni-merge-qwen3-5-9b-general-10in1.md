# inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1

## Resumen

Uni-Merge-Qwen3.5-9B-General-10in1 es un modelo multimodal de 9.000 millones de parámetros desarrollado por inclusionAI (Ant Group) que fusiona diez especialistas de código abierto —cinco LLM y cinco MLLM— derivados del mismo checkpoint base, Qwen/Qwen3.5-9B. El resultado es un único modelo `bfloat16` con pesos en safetensors y GGUF, orientado a tareas de razonamiento, matemáticas, código, OCR, GUI grounding y salida estructurada.

La técnica empleada, CADS-Flow, es un método de fusión de modelos (model merging) que combina los diez checkpoints sin reentrenamiento ni sobrecoste de inferencia. Según la model card, el modelo mejora al base en todos los benchmarks evaluados: MATH-500 pasa de 51,2 a 87,4 (+36,2), GSM8K de 69,8 a 96,1 (+26,3), MMLU de 67,2 a 86,5 (+19,3) y LiveCodeBench de 26,9 a 48,6 (+21,7).

Es relevante ahora porque demuestra una alternativa práctica al fine-tuning o al enrutado de múltiples expertos: consolidar diez especialistas en un solo modelo de 9B manteniendo el coste de inferencia de un único 9B. La licencia Apache 2.0 y la disponibilidad de builds GGUF con cuantización `imatrix` facilitan su despliegue en entornos de producción y en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (transformers, familia `qwen3_5`; modalidad image-text-to-text) |
| Parametros totales | 9.000 millones (9B, segun nombre del modelo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF `Q8_0`, `Q4_K_M` (generados con `imatrix`); `mmproj-F16.gguf` para la parte multimodal; BF16 en la raiz del repo |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se construye mediante fusión de modelos con la técnica CADS-Flow, descrita en el paper arXiv:2612.38977. No hay entrenamiento adicional: los diez especialistas se combinan en un único checkpoint `bfloat16`, por lo que la arquitectura subyacente es la del modelo base Qwen3.5-9B con capacidad de procesamiento de imagen y texto (pipeline `image-text-to-text`). Los detalles finos de la arquitectura (tipos de atención, capas, cabezas, mecanismo de visión) no se especifican en la información disponible.

Los diez expertos fusionados son cinco LLM y cinco MLLM: ornith-ai/Ornith-1.5-9B (código y razonamiento), empero-ai/Qwen3.8-9B-Distill (matemáticas y razonamiento), ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200 (seguimiento de instrucciones), empero-ai/Qwythos-9B-v2 (razonamiento general), Tesslate/OmniCoder-9B (código), microsoft/Sico-GUI-9B (GUI grounding), Cloudflare/clairic-flash (salida estructurada), tencent/UI-Mate-9B (OCR y GUI grounding), inclusionAI/VISTA-9B y inclusionAI/ZoomGain-9B. Todos parten del mismo base, condición que facilita la fusión. No se detalla en la información disponible si hubo RLHF/DPO en los especialistas, aunque uno de ellos indica GRPO en su nombre. El modelo incorpora etiquetas think, con evaluaciones realizadas en modo pensamiento de 16K.

## Capacidades

- Generación de texto, razonamiento general y seguimiento de instrucciones (IFIC/IFEval).
- Razonamiento matemático (GSM8K, MATH-500) y científico (GPQA-Diamond).
- Generación de código y razonamiento sobre código (LiveCodeBench, HumanEval+).
- Comprensión multimodal image-text-to-text: descripción de imagen, MMMU, MMStar, MMBench.
- OCR y extracción de texto en imágenes (olmOCR-Bench).
- GUI grounding y control de interfaz (ScreenSpot-Pro, vstar).
- Razonamiento espacial y zoom sobre imágenes detalladas (ZoomBench, HR-Bench-4K).
- Salida estructurada y decisiones de formato (Jev-Decisions).
- Modo pensamiento con etiquetas think (evaluado con 16K de presupuesto de razonamiento).
- Idiomas: inglés y chino.
- No se indica soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Automatización de tareas GUI: usar el modelo como agente de control de escritorio con grounding sobre capturas de pantalla (ScreenSpot-Pro 45,67), integrándolo en flujos de RPA para hacer clic y completar formularios por descripción en lenguaje natural.
- OCR de documentos y digitalización: extraer texto estructurado de facturas, tickets o escaneos usando la capacidad olmOCR (52,40), útil en pipelines de contabilidad y archivo.
- Razonamiento matemático asistido: resolver problemas de nivel competición o análisis de datos con MATH-500 (87,40) y GSM8K (96,06), en herramientas educativas o cálculo empresarial.
- Asistencia de programación: autocompletado y generación de código con LiveCodeBench (48,57) y HumanEval+ en editores y pipelines de CI.
- Análisis de interfaces por imagen: dado un mockup o captura, extraer componentes, textos y estructura para convertirlos en especificaciones o código HTML/CSS.
- Salida estructurada en integraciones: usar el modelo para generar JSON o decisiones con formato fijo (Jev-Decisions 61,00) en servicios backend que consumen APIs.
- Atención multimodal en chino/inglés: respuestas sobre imágenes en aplicaciones para usuarios bilingües, aprovechando el soporte de esos dos idiomas.
- Razonamiento con pensamiento largo: problemas que requieren cadena de razonamiento extendida (hasta 16K), como resolución de preguntas científicas (GPQA-Diamond 73,23).

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando con el base Qwen3.5-9B:

| Benchmark | Base | UniMerge | Delta |
| :-- | --: | --: | --: |
| MATH-500 | 51,20 | 87,40 | +36,20 |
| GSM8K | 69,75 | 96,06 | +26,31 |
| LiveCodeBench | 26,86 | 48,57 | +21,71 |
| MMLU | 67,23 | 86,53 | +19,30 |
| GPQA-Diamond | 60,10 | 73,23 | +13,13 |
| HR-Bench-4K | 72,62 | 79,50 | +6,88 |
| Jev-Decisions | 55,40 | 61,00 | +5,60 |
| ScreenSpot-Pro | 41,75 | 45,67 | +3,92 |
| ZoomBench | 48,70 | 52,49 | +3,79 |
| olmOCR-Bench | 49,62 | 52,40 | +2,78 |
| vstar | 81,68 | 83,77 | +2,09 |
| MMStar | 67,53 | 70,80 | +3,27 |
| IFEval | 82,62 | 84,47 | +1,85 |
| MMMU | 57,78 | 59,56 | +1,78 |
| MMBench-EN | 89,90 | 90,70 | +0,80 |
| BBH | 52,44 | 53,19 | +0,75 |
| C-Eval | 77,27 | 78,01 | +0,74 |
| ARC-Challenge | 94,20 | 94,28 | +0,08 |

Media mejorada de Common-8 (7 benchmarks): 74,53 (base) a 75,86 (+1,32). Media de los 11 benchmarks especialistas: 56,81 a 69,69 (+12,88).

## Requisitos de hardware

- En BF16, un modelo de 9B requiere aproximadamente 18 GB de VRAM para los pesos, mas overhead de activaciones y KV cache; en la practica se aconseja 24 GB o mas.
- Con GGUF `Q4_K_M`, los pesos rondan los 5-6 GB, y con `Q8_0` unos 9-10 GB; sumando `mmproj-F16.gguf` para la parte de visión. Cabe en GPUs de consumo como RTX 4090 (24 GB), RTX 4080, RTX 3090 o incluso RTX 4060 Ti 16 GB a 4 bits.
- GPU recomendadas para producción: A100 (40/80 GB), H100, L40S, o una RTX 4090 para cargas de una instancia; para mayor throughput, varias A100/H100 con tensor parallelism.
- Opciones de despliegue: `llama.cpp` (builds GGUF del repo), Ollama, LM Studio (via GGUF), y vLLM/TGI para los pesos safetensors BF16 (aunque los autores no mencionan estas dos ultimas de forma explicita).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Notas |
| :-- | --: | :-- | :-- | :-- | :-- |
| Uni-Merge-Qwen3.5-9B-General-10in1 | 9B | No disponible | Texto + imagen | Apache 2.0 | Fusión de 10 especialistas |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Texto + imagen | Apache 2.0 | Benchmark de referencia de esta ficha |
| inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1 | 4B | No disponible | Texto + imagen | Apache 2.0 | Variante mas pequena de la misma maquinaria de fusión |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | 9B | No disponible | Texto + imagen | Apache 2.0 | Variante con 16 especialistas de dominio |

No se han encontrado modelos directamente comparables en la información disponible mas alla de las variantes de la propia familia Uni-Merge y del base Qwen3.5-9B.

## Limitaciones y advertencias

- Solo se soportan inglés y chino; el rendimiento en otros idiomas (y en castellano) no está documentado.
- No hay datos publicados sobre sesgos, robustez ante entradas adversarias ni tasas de alucinación.
- La model card no detalla la longitud de contexto; no debe asumirse un valor sin verificarlo en la ficha de Qwen/Qwen3.5-9B.
- La técnica de fusión hereda las limitaciones de los diez especialistas: es posible que el modelo tenga comportamiento heterogéneo entre dominios y que no alcance a un especialista puro en su tarea concreta.
- Aunque la licencia es Apache 2.0, conviene revisar las licencias de cada uno de los diez modelos base fusionados antes de un uso comercial en productos derivados, ya que el autor debe asegurar compatibilidad.
- El modelo está pensado para investigación y evaluación; para producción conviene validar los casos críticos con datasets propios y con la variante de cuantización elegida (BF16 vs Q4_K_M), pues las cifras publicadas corresponden a BF16.
- Al ser un modelo multimodal, verificar que la build de `llama.cpp` o LM Studio soporta correctamente el GGUF multimodal y los ficheros `mmproj`; sin ellos las capacidades de imagen no funcionan.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Carpeta GGUF: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1/tree/main/gguf
- Pagina del proyecto Uni-merge: https://www.inclusion-ai.org/Uni-merge/
- Repositorio GitHub del toolkit: https://github.com/inclusionAI/Uni-merge
- Paper (arXiv): https://arxiv.org/abs/2612.38977
- PDF del paper: https://arxiv.org/pdf/2612.38977
- Coleccion en Hugging Face: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Variante Domain-Mix 16-in-1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Web de inclusionAI: https://www.inclusion-ai.org/
- Perfil GitHub de inclusionAI: https://github.com/inclusionAI
- Perfil en Hugging Face: https://huggingface.co/inclusionAI
