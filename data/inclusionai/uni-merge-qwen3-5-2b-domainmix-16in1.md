# inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1

## Resumen

Uni-Merge-Qwen3.5-2B-DomainMix-16in1 es un modelo multimodal de 2B parámetros desarrollado por inclusionAI que fusiona 16 especialistas de código abierto (10 generalistas y 6 verticales) entrenados sobre la misma base, Qwen/Qwen3.5-2B. La fusión se realiza mediante ModuleFit, una técnica de model merging propuesta por el propio grupo (arXiv:2612.38977), sin reentrenamiento adicional y sin sobrecoste de inferencia respecto al modelo base.

El modelo combina capacidades de lenguaje y visión (pipeline image-text-to-text) en un único checkpoint en `bfloat16`, cubriendo dominios que van del razonamiento matemático, código y SQL hasta OCR multilingüe, parsing de documentos, interfaz gráfica, medicina, comercio electrónico, traducción y razonamiento encarnado. Es relevante porque demuestra que el merging selectivo a nivel de módulo permite reunir habilidades especializadas de una familia de fine-tunes sin el coste computacional de un entrenamiento conjunto, y con un tamaño que cabe en GPUs de consumo.

Los resultados publicados en la model card muestran mejoras sustanciales sobre el base en razonamiento: GSM8K pasa de 20,70 a 80,97 (+60,27), MATH-500 de 12,00 a 57,80 (+45,80) y MMLU de 33,47 a 65,33 (+31,86), además de ganancias más modestas pero consistentes en benchmarks multimodales y verticales. La licencia Apache 2.0 y la disponibilidad de GGUF oficiales (Q8_0, Q4_K_M y mmproj-F16) facilitan su despliegue local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible explícitamente (derivada de Qwen3.5-2B, familia transformer) |
| Parámetros totales | 2B (según nombre del repositorio y modelo base); recuento sin verificar |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la card menciona "16K Thinking" en un bloque de benchmarks) |
| Tipos de cuantización | BF16 (raíz), GGUF Q8_0, GGUF Q4_K_M (imatrix), mmproj-F16 |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |
| Modalidad | Texto e imagen (image-text-to-text, VLM/MLLM) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B como base común y combina 16 checkpoints fine-tuneados sobre ese mismo base, lo que garantiza compatibilidad estructural de los tensores y permite la fusión directa. La técnica empleada, ModuleFit, pertenece a la familia Uni-Merge y actúa a nivel de módulo (no requiere reentrenamiento, RLHF ni ensamblaje de adaptadores), según la información descrita en el paper y la model card. No se especifica el número de tokens de entrenamiento ni la composición detallada de los datasets de los expertos, aunque los tags y la tabla de expertos indican disciplinas concretas (matemáticas, código, SQL, OCR, documentos, GUI, medicina, comercio electrónico, traducción, razonamiento encarnado).

Los 17 modelos base listados incluyen a Qwen/Qwen3.5-2B y los 16 especialistas, lo que confirma que toda la fusión se realiza sobre la misma familia y arquitectura. Los benchmarks de razonamiento se reportan bajo un régimen de "16K Thinking", lo que sugiere que el modelo soporta las etiquetas think características de la familia Qwen3.5 para razonamiento extendido; no se detallan en la información proporcionada los detalles de decodificación, atención o entrenamientos por RL posteriores.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Razonamiento matemático avanzado (GSM8K, MATH-500) con modo de pensamiento prolongado mediante etiquetas think.
- Generación de código y resolución de problemas de programación (LiveCodeBench, HumanEval+).
- Generación y depuración de SQL.
- Comprensión de imagen y texto (VLM/MLLM): descripción de imágenes, VQA y razonamiento visual.
- OCR multilingüe, con rendimiento destacado reportado en turco y tailandés, además de parsing de documentos.
- Reconocimiento de interfaz gráfica (ScreenSpot-Pro) y comprensión de entornos GUI.
- Dominio médico y sanitario (MedMCQA, VQA-RAD, PathVQA).
- Razonamiento espacial encarnado (EmbSpatial).
- Preguntas y respuestas de comercio electrónico en chino (Chinese-EcomQA).
- Traducción y capacidades multilingües.
- Seguimiento de instrucciones (IFEval en el experto de trl-lab).
- No se confirma soporte de tool calling o function calling en la información disponible.
- No se confirma soporte de audio ni otras modalidades más allá de texto e imagen.

## Casos de uso

- Digitalización y parsing de documentos: el modelo integra expertos de OCR (typhoon-ocr2-2b, MoganOCR-TR, Infinity-Parser2-Flash) y olmOCR-Bench, por lo que puede convertir imágenes de formularios, facturas o escaneos en texto estructurado sin cadenas separadas de OCR genérico.
- Atención al cliente multimodal: al combinar razonamiento conversacional, traducción y comprensión de imágenes, puede gestionar conversaciones multi-turno en las que el usuario envía capturas o fotos, manteniendo el contexto en inglés o chino.
- Asistentes de bases de datos: la integración del experto SQL (qwen-3.5-sql-27B-Distill-2B) permite traducir preguntas en lenguaje natural a consultas SQL y explicar resultados, útil en herramientas de BI orientadas a usuarios no técnicos.
- Automatización de tareas de escritorio y GUI: la especialización en ScreenSpot-Pro y el experto Soma-1X-lite lo hacen adecuado para agentes que interpretan capturas de pantalla y localizan elementos de interfaz, aunque el rendimiento reportado en GUI sigue siendo modesto.
- Apoyo clínico y sanitario documental: con los expertos de OpenMed (WSP-Clinical y MedVL) y benchmarks como MedMCQA y VQA-RAD, puede usarse para resumir informes médicos o responder preguntas sobre imágenes clínicas en un entorno controlado y con supervisión humana.
- Tutoría matemática y refuerzo escolar: con MATH-500 en 57,80 y GSM8K en 80,97 bajo modo de pensamiento, puede resolver y explicar problemas paso a paso en aplicaciones educativas en inglés o chino.
- Análisis de producto en comercio electrónico: el experto WeMM-Ecom-2B y Chinese-EcomQA (73,41) permiten responder preguntas sobre fichas de producto e imágenes asociadas en plataformas de compra.
- Agentes robóticos con razonamiento espacial: el experto RynnBrain1.1-2B (EmbSpatial 68,50) aporta capacidades de comprensión de escenas y relaciones espaciales para prototipos de robótica.

## Benchmarks y rendimiento

Resultados publicados en la model card (Base = Qwen/Qwen3.5-2B, UniMerge = este modelo):

| Benchmark | Base | UniMerge | Δ |
|---|---:|---:|---:|
| MMMU | 36,00 | 43,44 | +7,44 |
| BBH | 37,78 | 42,67 | +4,89 |
| C-Eval | 54,09 | 57,73 | +3,64 |
| MMBench-EN | 82,30 | 84,90 | +2,60 |
| MMStar | 59,73 | 62,27 | +2,54 |
| ARC-Challenge | 80,46 | 81,14 | +0,68 |
| HallusionBench | 68,03 | 68,66 | +0,63 |
| GSM8K | 20,70 | 80,97 | +60,27 |
| MMLU | 33,47 | 65,33 | +31,86 |
| MATH-500 | 12,00 | 57,80 | +45,80 |
| GPQA-Diamond | 4,55 | 21,21 | +16,66 |
| LiveCodeBench | 1,71 | 13,71 | +12,00 |
| MedMCQA | 47,80 | 51,50 | +3,70 |
| VQA-RAD | 49,67 | 56,32 | +6,65 |
| PathVQA | 32,50 | 39,00 | +6,50 |
| ThaiOCRBench | 28,33 | 42,46 | +14,13 |
| olmOCR-Bench | 46,96 | 49,56 | +2,60 |
| TurkishOCR-Bench | 79,37 | 81,20 | +1,83 |
| ScreenSpot-Pro | 24,48 | 24,60 | +0,12 |
| Chinese-EcomQA | 69,36 | 73,41 | +4,05 |
| EmbSpatial | 64,70 | 68,50 | +3,80 |

El "General 8 improved avg" se reporta en 59,77 (base) frente a 62,97 (UniMerge), con una variación de +3,20 sobre 7 benchmarks; el "Specialist improved avg" pasa de 36,83 a 51,83 (+15,00) sobre 14 benchmarks. No se proporcionan comparativas con otros modelos de igual tamaño en la información disponible.

## Requisitos de hardware

- VRAM estimada: en BF16, aproximadamente 4-5 GB solo por pesos del checkpoint LLM, más el proyector multimodal y la caché KV en activo; en GGUF Q8_0 rondaría los 2,5-3 GB y en Q4_K_M en torno a 1,5-2 GB. Son estimaciones razonadas a partir de los 2B parámetros; la card no publica cifras exactas.
- GPU recomendadas: cualquier GPU de consumo con ≥8 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) para BF16; para Q4_K_M cabe en GPUs de 6-8 GB. En servidores, A100, H100 o L40S para mayor throughput.
- Cabe en GPU de consumo: sí, con cuantización GGUF Q4_K_M cabe en tarjetas de 6 GB; en BF16 se recomienda ≥12 GB para dejar margen con imágenes.
- Opciones de despliegue: `transformers` (safetensors), `llama.cpp` (GGUF Q8_0 y Q4_K_M), Ollama y LM Studio (compatibles con GGUF y mmproj-F16.gguf); vLLM y TGI son plausibles al ser un checkpoint de `transformers`, aunque no se confirma compatibilidad específica en la información.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Modalidad | Notas |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-2B-DomainMix-16in1 | 2B | No disponible (16K thinking mencionado) | Apache 2.0 | Texto + imagen | Fusión de 16 especialistas |
| Qwen/Qwen3.5-2B | 2B | No disponible en esta ficha | Apache 2.0 | LLM base | Base común; resultados inferiores reportados |
| inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1 | 2B | No disponible | Apache 2.0 | Texto + imagen | Variante con 10 expertos generalistas |
| inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1 | 4B | No disponible | Apache 2.0 | Texto + imagen | Variante escalada a 4B |

Alternativas fuera de la familia Uni-Merge (p. ej. otros VLM de 2B como versiones ligeras de Qwen2-VL o Flamingo): no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- La fusión puede degradar capacidades del base ausentes en los especialistas; conviene validar en los dominios propios antes de producción.
- Los benchmarks reportados son del autor y no se han verificado de forma independiente.
- Rendimiento modesto en GPQA-Diamond (21,21) y LiveCodeBench (13,71): razonamiento científico avanzado y programación competitiva siguen estando limitados.
- ScreenSpot-Pro apenas mejora (+0,12): la capacidad de control de GUI es insuficiente para agentes autónomos fiables sin supervisión.
- Riesgo de alucinación en dominio médico y EPS: los benchmarks (MedMCQA 51,50, PathVQA 39,00) son bajos y no indican fiabilidad clínica; cualquier uso sanitario requiere revisión profesional.
- Idioma: el soporte está documentado explícitamente para inglés y chino; no se garantiza una calidad objetivo en castellano ni en otros idiomas pese al tag "multilingual".
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las licencias de los modelos base para redistribuciones derivadas.
- Tamaño del repositorio de 8,8 GB: contiene múltiples cuantizaciones y BF16; descargar solo lo necesario.
- Contexto efectivo no confirmado: la card alude a 16K en algunos benchmarks de pensamiento, pero no se especifica la ventana máxima del modelo.
- El conteo de parámetros "2B" proviene del nombre y del base; no se ha verificado con los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- GGUF en el repo: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1/tree/main/gguf
- Página del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Repositorio GitHub: https://github.com/inclusionAI/Uni-merge
- Paper (arXiv): https://arxiv.org/abs/2612.38977
- PDF: https://arxiv.org/pdf/2612.38977
- Colección Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Variante General-10in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Contacto: mailto:yanhong.sjtu@gmail.com
