# inclusionAI/UniMerge-Qwen3.5-2B-DomainMix-16in1

## Resumen

UniMerge-Qwen3.5-2B-DomainMix-16in1 es un modelo multimodal de 2.274 millones de parámetros (~2,27B) publicado por inclusionAI que fusiona 16 especialistas de código abierto (10 generalistas y 6 verticales), todos ellos ajustados a partir de un mismo punto de partida: Qwen/Qwen3.5-2B. La fusión se realiza mediante la técnica ModuleFit, propuesta en el artículo Uni-Merge (arXiv:2612.38977), sin reentrenamiento adicional y sin sobrecoste de inferencia: el resultado es un único checkpoint en `bfloat16` que hereda capacidades de dominios dispares (razonamiento matemático, código, SQL, OCR multilingüe, parsing de documentos, GUI grounding, medicina, comercio electrónico, IA encarnada y traducción) en el tamaño de un solo modelo de 2B.

La relevancia del modelo radica en que evita desplegar una colección de especialistas independientes: un solo checkpoint de 2B puede cubrir tareas que normalmente exigirían varios modelos o un enrutado de mezcla de expertos. Las ganancias declaradas frente al base son notables en tareas de razonamiento (GSM8K de 20,70 a 80,97; MATH-500 de 12,00 a 57,80; MMLU de 33,47 a 65,33) y moderadas pero consistentes en benchmarks multimodales (MMMU +7,44; MMBench-EN +2,60).

El repositorio ocupa 4,6 GB, está publicado bajo licencia Apache 2.0 y se distribuye en formato `safetensors` para la librería `transformers`, con pipeline `image-text-to-text`. Los idiomas declarados son inglés, chino y multilingüe, y el modelo incluye modo de pensamiento extendido a 16K tokens (etiquetas think) según los benchmarks de razonamiento reportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5) con modo de razonamiento extendido; fusión de pesos mediante ModuleFit |
| Parametros totales | 2.274.069.824 (~2,27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (los benchmarks de razonamiento se evalúan con ventana de 16K tokens en modo thinking) |
| Tipos de cuantizacion | No disponible en la ficha; los pesos se publican en bfloat16 y son compatibles con cuantización GGUF/AWQ/GPTQ por arquitectura Qwen3.5 (no confirmado por el autor) |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe (incluye capacidades específicas de tailandés y turco por los especialistas fusionados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), librería transformers |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3.5-2B, un transformer multimodal denso de 2B parámetros con capacidad de procesamiento de imagen y texto (pipeline `image-text-to-text`). Sobre ese checkpoint base, inclusionAI aplica Uni-Merge con la variante ModuleFit: fusiona los pesos por módulos de 16 especialistas distintos, todos ellos derivados del mismo Qwen3.5-2B mediante ajuste fino supervisado o preferencias (GRPO, destilación de modelos mayores, etc.). No se realiza ningún entrenamiento posterior a la fusión; el resultado es directamente un checkpoint en `bfloat16` con el mismo coste de inferencia que el base.

Los 16 especialistas provienen de proyectos independientes y cubren: matemáticas y razonamiento (empero-ai/Qwen3.8-2B-Distill), código (allenai/tmax-2b, trl-lab/qwen3.5-2b-grpo-sqale), SQL y código (AlioLeuchtmann/qwen-3.5-sql-27B-Distill-2B), razonamiento general (occ-ai/Qwen3.5-2B-Unloop), GUI grounding y OCR (tencent/WePocketModel1.0-2B), OCR tailandés y de documentos (typhoon-ai/typhoon-ocr2-2b), OCR de documentos (AminiTech/Soma-1X-lite, infly/Infinity-Parser2-Flash), OCR turco (moganai/MoganOCR-TR), traducción multilingüe (IndexTeam/Index-Translate-2B), medicina clínica (OpenMed/Qwen3.5-2B-WSP-Clinical, OpenMed/Qwen3.5-2B-MedVL), psicología y african languages (qvac/TranslatePsy-AfriSLM-2B), IA encarnada (Alibaba-DAMO-Academy/RynnBrain1.1-2B) y comercio electrónico (tencent/WeMM-Ecom-2B). Detalles adicionales sobre los datos de entrenamiento de cada especialista (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multietapa, con modo de pensamiento extendido (etiquetas think) evaluado hasta 16K tokens.
- Resolución de problemas matemáticos (GSM8K, MATH-500) y de razonamiento científico (GPQA-Diamond).
- Generación de código y resolución de problemas de programación (HumanEval+, LiveCodeBench).
- Generación y depuración de SQL, incluyendo dialectos y consultas complejas.
- Comprensión de imágenes y texto (VLM): OCR de documentos, parsing estructurado de documentos (olmOCR-Bench), OCR tailandés y turco, y GUI grounding (ScreenSpot-Pro).
- VQA médica (VQA-RAD y PathVQA) y preguntas clínicas (MedMCQA).
- Traducción multilingüe (FLORES-200) y soporte de idiomas adicionales vía especialistas (tailandés, turco, lenguas africanas).
- Razonamiento espacial y comprendo de escenas (EmbSpatial).
- Comprensión de productos y consultas de comercio electrónico (Chinese-EcomQA).
- Capacidad de instrucción y seguimiento de instrucciones (IFEval, vía el especialista grpo-sqale).
- Soporte de tool calling / function calling no explicitado en la información disponible; las capacidades agenticas dependen de la arquitectura base Qwen3.5 y de los especialistas fusionados, pero no hay confirmación directa del autor.

## Casos de uso

- Atención al cliente automatizada multilingüe: el modelo puede mantener conversaciones multi-turno en inglés, chino y otros idiomas (con especial soporte de tailandés y turco) y responder consultas con contexto de hasta 16K tokens en modo razonamiento, suficiente para largas cadenas de soporte.
- Extracción y parsing de documentos: digitalización de facturas, contratos y formularios con salida estructurada, aprovechando el componente OCR y los especialistas en olmOCR-Bench e Infinity-Parser2-Flash, sin necesidad de un OCR separado.
- Automatización de bases de datos: generación de consultas SQL a partir de lenguaje natural y depuración de errores, adecuado para asistentes de BI o pipelines de análisis de datos sobre esquemas complejos.
- Agentes de automatización de interfaz gráfica (GUI): grounding de elementos en pantalla (ScreenSpot-Pro) para RPA en aplicaciones de escritorio y web, con razonamiento sobre la acción siguiente en múltiples pasos.
- Tutoría y resolución de problemas matemáticos y científicos: el modelo mantiene un modo de razonamiento extendido que mejora sustancialmente GSM8K (20,7 → 81,0) y MATH-500 (12,0 → 57,8), lo que lo hace útil para asistencia educativa en nivel secundario y universitario.
- Asistencia clínica documental: VQA médica (VQA-RAD, PathVQA) y preguntas clínicas (MedMCQA) permiten crear herramientas de apoyo para lectura de informes e imágenes médicas en entornos de baja latencia y sin GPU dedicada, siempre con supervisión profesional.
- Traducción y localización de contenidos: especialistas en FLORES-200 permiten integrar traducción multilingüe en un mismo modelo que además hace OCR y QA, útil en pipelines de digitalización de documentación internacional.
- Análisis de catálogo de comercio electrónico: combinación de reconocimiento visual de producto y respuesta a consultas de compra (Chinese-EcomQA) para asistentes de tienda online que trabajan con imágenes de producto y texto.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (comparación frente a Qwen/Qwen3.5-2B base):

| Categoría | Benchmark | Base | UniMerge | Δ vs Base |
|---|---|---:|---:|---:|
| General (Common-8) | MMMU | 36,00 | 43,44 | +7,44 |
| General | BBH | 37,78 | 42,67 | +4,89 |
| General | C-Eval | 54,09 | 57,73 | +3,64 |
| General | MMBench-EN | 82,30 | 84,90 | +2,60 |
| General | MMStar | 59,73 | 62,27 | +2,54 |
| General | ARC-Challenge | 80,46 | 81,14 | +0,68 |
| General | HallusionBench | 68,03 | 68,66 | +0,63 |
| General | Common-8 Improved Avg (7 benchmarks) | 59,77 | 62,97 | +3,20 |
| LLM General | GSM8K | 20,70 | 80,97 | +60,27 |
| LLM General | MMLU | 33,47 | 65,33 | +31,86 |
| LLM Vertical | MedMCQA | 47,80 | 51,50 | +3,70 |
| MLLM General | ThaiOCRBench | 28,33 | 42,46 | +14,13 |
| MLLM General | olmOCR-Bench | 46,96 | 49,56 | +2,60 |
| MLLM General | TurkishOCR-Bench | 79,37 | 81,20 | +1,83 |
| MLLM General | ScreenSpot-Pro | 24,48 | 24,60 | +0,12 |
| MLLM Vertical | VQA-RAD | 49,67 | 56,32 | +6,65 |
| MLLM Vertical | PathVQA | 32,50 | 39,00 | +6,50 |
| MLLM Vertical | Chinese-EcomQA | 69,36 | 73,41 | +4,05 |
| MLLM Vertical | EmbSpatial | 64,70 | 68,50 | +3,80 |
| 16K Thinking | MATH-500 | 12,00 | 57,80 | +45,80 |
| 16K Thinking | GPQA-Diamond | 4,55 | 21,21 | +16,66 |
| 16K Thinking | LiveCodeBench | 1,71 | 13,71 | +12,00 |
| Specialist Improved Avg | 14 benchmarks | 36,83 | 51,83 | +15,00 |

No se han publicado resultados de benchmarks de HumanEval ni de IFEval ni de FLORES-200 en la información disponible, aunque los especialistas que los soportan están documentados en la tabla de expertos fusionados.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4,6 GB en `bfloat16` (tamaño de pesos 2,27B × 2 bytes) más overhead de activaciones y el codificador visual; en `fp16` el peso bruto ronda 4,55 GB. La cuantización a 8 bits reduce el peso a ~2,3 GB; a 4 bits, ~1,2–1,5 GB.
- GPU recomendadas: A100 40GB, H100 80GB, L40S, RTX A6000 (para despliegues multiusuario con vLLM/TGI). En una sola RTX 4090 (24 GB) o RTX 3090 cabe holgadamente en `bfloat16` con margen amplio.
- Consumer GPU: cabe en GTX 3060 12 GB, RTX 4060 Ti 16 GB y cualquier GPTX con 8 GB o más (en cuantización 4/8 bits). En 4 bits cabe incluso en GPUs integradas o Apple Silicon de 8 GB.
- Opciones de despliegue: `transformers` (librería declarada), vLLM (compatible con arquitectura Qwen3.5), llama.cpp/GGUF (si se publican cuantizaciones derivadas), Ollama (previa conversión a GGUF), TGI. La model card no confirma despliegues oficiales distintos de `transformers`.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para un 2B en bfloat16 en RTX 4090 se espera del orden de decenas de tokens por segundo en decodificación, pero no hay cifras oficiales del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| UniMerge-Qwen3.5-2B-DomainMix-16in1 | 2,27B | No disponible (evaluado a 16K) | Apache 2.0 | Multimodal multiespecialista fusionado | Hugging Face (inclusionAI) |
| Qwen/Qwen3.5-2B (base) | 2,27B | No disponible en la información proporcionada | Apache 2.0 | Modelo generalista multimodal | Hugging Face (Qwen) |
| Uni-Merge-Qwen3.5-4B-DomainMix-16in1 | ~4B | No disponible | Apache 2.0 | Variante mayor de la misma familia | Hugging Face (inclusionAI) |
| Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 | ~0,8B | No disponible | Apache 2.0 | Variante menor de la misma familia | Hugging Face (inclusionAI) |

En comparación con el base, UniMerge añade capacidades de dominio (OCR tailandés y turco, VQA médica, GUI grounding, comercio electrónico, SQL) a cambio de un pequeña penalización potencial en algunos benchmarks generales que la model card no reporta explícitamente. Frente a modelos de tamaño similar de la familia Qwen3.5 sin fusión, el diferencial principal es la amplitud de dominios cubiertos con un único checkpoint.

## Limitaciones y advertencias

- Modo de pensamiento: el modelo está pensado para usarse con etiquetas think y ventana de 16K tokens en tareas de razonamiento; fuera de ese modo los resultados de GSM8K, MATH-500 y LiveCodeBench pueden caer drásticamente.
- Alucinaciones: como todo modelo de 2B parámetros, el riesgo de respuestas plausibles pero incorrectas es significativo, especialmente en dominios verticales (medicina, comercio electrónico) donde el margen de error es bajo.
- Sesgos: los 16 especialistas provienen de proyectos independientes con datasets de composición no disponible; el sesgo combinado no ha sido auditado públicamente.
- Limitaciones de idioma: los idiomas evaluados son inglés y chino fundamentalmente, con cobertura específica de tailandés y turco vía OCR. El rendimiento en castellano no se reporta en la model card y debe validarse antes de uso en producción en español.
- Licencia: Apache 2.0 permite uso comercial, pero no se han publicado cláusulas específicas de atribución ni avisos de responsabilidad sobre los 16 modelos base fusionados; conviene revisar las licencias de cada especialista por si alguna restringe el uso comercial (no confirmado en la información disponible).
- Producción: no hay informes de latencia, throughput ni tasas de error en entornos reales; se recomienda una evaluación propia antes de desplegar. Al ser un modelo de 2B, el rendimiento en tareas de razonamiento complejo (GPQA-Diamond 21,21; LiveCodeBench 13,71) sigue siendo limitado en términos absolutos.
- Cobertura multimodal: la evaluación en GUI grounding (ScreenSpot-Pro 24,60) y en OCR multiidioma sugiere que las capacidades visuales son útiles pero no de nivel estado del arte en modelos de mayor tamaño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-2B-DomainMix-16in1
- Página del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Repositorio GitHub (toolkit Uni-merge): https://github.com/inclusionAI/Uni-merge
- Paper (arXiv:2612.38977): https://arxiv.org/abs/2612.38977
- PDF del paper: https://arxiv.org/pdf/2612.38977
- Colección Uni-Merge en Hugging Face: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Variante General-10in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Contacto: yanhong.sjtu@gmail.com
