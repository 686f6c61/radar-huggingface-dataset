# inclusionAI/UniMerge-Qwen3.5-4B-General-10in1

## Resumen

UniMerge-Qwen3.5-4B-General-10in1 es un modelo multimodal de 4.000 millones de parámetros publicado por inclusionAI el 22 de diciembre de 2026. Se obtiene fusionando diez especialistas de código abierto (cinco LLM y cinco MLLM) derivados del mismo checkpoint base, Qwen/Qwen3.5-4B, mediante la técnica CADS-Flow del framework Uni-Merge. El resultado es un único modelo en precisión completa (bfloat16) que cubre razonamiento, matemáticas, código, OCR, extracción de documentos, grounding de GUI y razonamiento espacial sin coste adicional de entrenamiento ni de inferencia.

El interés principal está en la relación entre el coste y la cobertura: un checkpoint de 4B paramétrico que supera ampliamente al base en benchmarks generales y de especialista. Sobre el base, las ganancias publicadas son de +30,0 en MATH-500 (50,4 a 80,4), +23,4 en MMLU (57,0 a 80,3), +20,2 en MMMU (40,4 a 60,7) y +18,9 en GSM8K (75,4 a 94,2). Además, el repositorio incluye cuantizaciones GGUF oficiales con imatrix (Q8_0 y Q4_K_M) y el proyector multimodal en mmproj-F16.gguf, lo que simplifica el despliegue local.

El modelo está pensado para desarrolladores que quieren un único VLM compacto y multiuso en lugar de mantener diez adaptaciones separadas. Su pipeline declarado es image-text-to-text, con soporte de inglés y chino, y licencia "other" con restricciones que conviene revisar antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de Qwen3.5-4B; el detalle de bloques conviene consultarlo en la model card de Qwen3.5-4B, no se indica en la información disponible |
| Parametros totales | 4B (según el nombre del modelo; el recuento del Hub no está verificado y no debe usarse para inferir el tamaño de los pesos) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible como valor explícito; se mencionan evaluaciones a 16K ("16K Thinking") y HR-Bench-4K, lo que sugiere ventana de al menos 16K |
| Tipos de cuantizacion | BF16 (pesos raíz); GGUF con imatrix: Q8_0, Q4_K_M, proyector multimodal mmproj-F16.gguf |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | other (etiquetada como "other" en el Hub; hay que revisar los términos del autor) |
| Formato de pesos | safetensors (bfloat16) y GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

Arquitectura multimodal de tipo vision-language sobre el backbone Qwen3.5-4B, con pipeline image-text-to-text. El propio Qwen3.5-4B no es de tipo MoE ni se describe como SSM o híbrido en la información disponible. Lo relevante es que los diez modelos fusionados parten del mismo checkpoint base, condición que permite aplicar la fusión de pesos sin reciclado ni recarga de módulos.

El entrenamiento es indirecto: no hay un nuevo preentrenamiento ni un pipeline de RLHF/DPO asociado a este modelo. Los diez especialistas de partida cubren 3D y razonamiento en código (ccore/Qwen3.5-4B-3D-Coder), matemáticas y razonamiento (empero-ai/Qwen3.8-4B-Distill), salida estructurada (h2oai/h2o-lightning-4b), uso de herramientas y código (TokenRhythm/NeoHorse-1-4B), código (occ-ai/OCC-4B), OCR de documentos (llamaindex/OCRia-1 y lightonai/LightOnOCR-3-4B), extracción de documentos (numind/NuExtract3), grounding de GUI y OCR (tencent/WePocketModel1.0-4B) y razonamiento espacial (inclusionAI/ZoomGain-4B). La innovación es CADS-Flow, el método de fusión descrito en el artículo arXiv:2612.38977 y en el kit de herramientas Uni-Merge, que consolida los diez expertos en un solo modelo bfloat16 sin coste extra en inferencia.

## Capacidades

- Generación de texto y razonamiento general, con mejora sobre el base en BBH (48,9 a 67,4) y ARC-Challenge (90,8 a 93,7).
- Razonamiento matemático: MATH-500 a 80,4 y GSM8K a 94,2, con modo de razonamiento a 16K tokens.
- Generación de código, evaluación de LiveCodeBench y uso de herramientas (HumanEval+ y tool calling heredados de los especialistas NeoHorse-1 y OCC-4B).
- Capacidades multimodales: comprensión de imagen y texto (pipeline image-text-to-text), OCR de documentos, extracción estructurada (NuExtract3) y parsing de documentos.
- Grounding de interfaz de usuario y reconocimiento de pantalla (heredado de WePocketModel1.0-4B; ScreenSpot-Pro en su evaluación).
- Razonamiento espacial y de alta resolución (ZoomBench, vstar, HR-Bench-4K, heredado de ZoomGain-4B).
- Salida estructurada y toma de decisiones tipo JSON (Jev-Decisions: 56,0 a 70,8).
- Antialucinación en contexto visual (HallusionBench: 66,1 a 74,0).
- Multilingüismo limitado a inglés y chino.
- Soporte de modo thinking mencionado como "16K Thinking"; las etiquetas think no se han verificado en esta ficha.

## Casos de uso

- Parsing de documentos y OCR: usar el pipeline image-text-to-text con las cuantizaciones GGUF y el proyector mmproj-F16 para extraer texto y campos de facturas, contratos o informes, aprovechando las ganancias en olmOCR-Bench (44,5 a 48,9).
- Extracción estructurada de datos: adaptar la salida del modelo a JSON mediante prompt y validación de esquema, respaldándonos en Jev-Decisions (70,8) y los especialistas NuExtract3 fusionados.
- Automatización de interfaces (GUI agents): localizar y describir elementos de pantalla para agentes de automatización de escritorio o móvil, dado el grounding heredado de WePocketModel1.0-4B.
- Asistente de código con tool calling: integrarlo en pipelines de CI/CD o en IDE mediante llama.cpp o vLLM para generación de parches y consultas a herramientas, aprovechando LiveCodeBench (33,7) y HumanEval+.
- Atención al cliente multimodal: responder consultas que incluyan capturas, fotografías o documentación adjunta, con contexto de al menos 16K y soporte de conversaciones multi-turno.
- Análisis de imágenes técnicas y de alta resolución: interpretación de planos, fotografías 3D o imagen médica de gran tamaño, apoyándonos en HR-Bench-4K (74,3) y vstar (81,7).
- Razonamiento matemático y tutoría: resolución paso a paso con modo thinking de 16K, útil para aplicaciones educativas en inglés o chino (MATH-500 a 80,4).
- Despliegue local en portátiles o equipos compactos: usar Q4_K_M o Q8_0 GGUF en Ollama o LM Studio para prototipos sin GPU de datacenter.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, comparados con el base Qwen/Qwen3.5-4B:

| Benchmark | Base | UniMerge | Delta |
|---|---:|---:|---:|
| MMMU | 40,44 | 60,67 | +20,23 |
| BBH | 48,89 | 67,41 | +18,52 |
| HallusionBench | 66,14 | 74,03 | +7,89 |
| C-Eval | 69,69 | 74,52 | +4,83 |
| ARC-Challenge | 90,78 | 93,69 | +2,91 |
| MMBench-EN | 87,50 | 90,20 | +2,70 |
| MMStar | 65,87 | 68,07 | +2,20 |
| Media Common-8 (7 benchmarks) | 67,04 | 75,51 | +8,47 |
| MMLU | 56,98 | 80,35 | +23,37 |
| GSM8K | 75,36 | 94,24 | +18,88 |
| Jev-Decisions | 56,00 | 70,80 | +14,80 |
| ZoomBench | 46,56 | 52,96 | +6,40 |
| olmOCR-Bench | 44,51 | 48,87 | +4,36 |
| vstar | 79,58 | 81,68 | +2,10 |
| HR-Bench-4K | 72,62 | 74,25 | +1,63 |
| MATH-500 (16K) | 50,40 | 80,40 | +30,00 |
| LiveCodeBench (16K) | 28,00 | 33,71 | +5,71 |
| Media Specialists (9 benchmarks) | 56,67 | 68,58 | +11,92 |
| Retención Common-8 | 68,95 | 113,73 % | | 

No se han publicado resultados desglosados de todos los benchmarks por grupo de expertos en la información disponible; las puntuaciones son agregadas por el autor.

## Requisitos de hardware

- Tamaño del repositorio en el Hub: 17,6 GB, lo que incluye pesos BF16 y cuantizaciones GGUF. El tamaño real de los pesos en inferencia depende de la cuantización elegida; el recuento de parámetros del Hub no está verificado y no debe usarse para estimar VRAM.
- En BF16 con 4B de parámetros, una estimación razonable de VRAM para inferencia es de unos 8-10 GB (pesos más caché KV de 16K); no es un dato publicado y debe tratarse como orientativa. En la práctica, el modelo es de 4B, así que las cuantizaciones Q4_K_M (del orden de 2,5-3,5 GB de pesos) y Q8_0 (del orden de 4-5 GB de pesos) caben en GPUs de 8-16 GB de VRAM.
- Cabe en GPU de consumo: RTX 4090 (24 GB), RTX 3090 y, con Q4_K_M, en RTX 4070/4080 o portátiles con 8-12 GB. El proyector multimodal mmproj-F16.gguf añade una carga de unos cientos de MB.
- GPU recomendadas para producción: H100, A100 (40/80 GB) o L40S si se busca alto throughput y contextos largos; para pruebas, 4090 o A10.
- Opciones de despliegue: transformers (modelo original BF16), llama.cpp (cuantizaciones GGUF incluidas), Ollama, LM Studio, vLLM y TGI; el Hub declara compatibilidad con Inference Endpoints.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un modelo de 4B, un 4090 suele establecer el orden de magnitud de decenas de tokens por segundo en Q8_0 y de un centenar en Q4_K_M, pero son estimaciones no publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniMerge-Qwen3.5-4B-General-10in1 | 4B | ≥16K (según referencias a 16K) | Sí | other | HF + GGUF oficial |
| Qwen3.5-4B (base) | 4B | No disponible | Sí | No disponible | HF |
| Uni-Merge-Qwen3.5-9B-General-10in1 | 9B | No disponible | Sí | other | HF (misma colección) |
| Uni-Merge-Qwen3.5-2B-General-10in1 | 2B | No disponible | Sí | other | HF (misma colección) |
| Uni-Merge-Qwen3.5-4B-DomainMix-16in1 | 4B | No disponible | Sí | other | HF (colección Uni-Merge) |

No se han publicado comparaciones con modelos de terceros (Llama, Gemma, InternVL, etc.) en la información disponible. La comparación más directa es con el propio base Qwen3.5-4B: el modelo fusionado mejora todos los benchmarks listados, con un margen de +8,47 de media en Common-8 y +11,92 en los nueve benchmarks de especialista. Los hermanos 2B, 9B y DomainMix-16in1 permiten escalar el coste o añadir dominios a la misma técnica de fusión.

## Limitaciones y advertencias

- Licencia "other": los términos no están detallados en la model card; hay que consultar la licencia de Qwen3.5-4B y la del repositorio antes de usarlo comercialmente.
- Solo inglés y chino: no cubre español ni otros idiomas con garantías; para aplicaciones en castellano habría que realizar evaluación y, posiblemente, ajuste.
- Riesgo de alucinación: aunque HallusionBench mejora (66,1 a 74,0), las puntuaciones de este tipo de benchmark sugieren que una fracción no trivial de las respuestas visuales aún puede ser incorrecta; conviene usar validación de esquema para salidas estructuradas.
- Las puntuaciones de benchmarks son agregadas y autoinformadas por el autor; no hay evaluación independiente publicada.
- El contexto máximo no está declarado de forma explícita; los datos de 16K provienen de la etiqueta "16K Thinking" y de HR-Bench-4K, no de una especificación confirmada.
- El parámetro de pensamiento (etiquetas think) puede aumentar la longitud de salida y el coste de inferencia en producción; no está cuantificado en la información disponible.
- Comportamientos heredados de diez especialistas fusionados: pueden aparecer interferencias o degradaciones en tareas muy específicas no evaluadas, especialmente con prompt fuera de dominio.
- El tamaño del repositorio (17,6 GB) y la inclusión de varios GGUF no significan que todos los cuantizados quepan en el mismo dispositivo; cada variante debe descargarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-4B-General-10in1
- GGUF: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-4B-General-10in1/tree/main/gguf
- Página del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Repositorio de herramientas Uni-Merge: https://github.com/inclusionAI/Uni-merge
- Paper arXiv:2612.38977: https://arxiv.org/abs/2612.38977
- PDF del paper: https://arxiv.org/pdf/2612.38977
- Colección Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Hermano 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Hermano 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Hermano 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Variante Domain-Mix 16-in-1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Especialistas fusionados: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder, https://huggingface.co/empero-ai/Qwen3.8-4B-Distill, https://huggingface.co/h2oai/h2o-lightning-4b, https://huggingface.co/TokenRhythm/NeoHorse-1-4B, https://huggingface.co/occ-ai/OCC-4B, https://huggingface.co/llamaindex/OCRia-1, https://huggingface.co/lightonai/LightOnOCR-3-4B, https://huggingface.co/numind/NuExtract3, https://huggingface.co/tencent/WePocketModel1.0-4B, https://huggingface.co/inclusionAI/ZoomGain-4B
- Contacto: yanhong.sjtu@gmail.com
