# inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1

## Resumen

Uni-Merge-Qwen3.5-0.8B-General-10in1 es un checkpoint multimodal de 0,8 B de parámetros publicado por inclusionAI que fusiona diez especialistas generalistas —cinco LLM y cinco MLLM— derivados todos de Qwen/Qwen3.5-0.8B. El modelo se genera mediante CalibFlow (λ_gen = 1.0, IRLS suavizado con tanh en dos pasadas), una técnica de model merging sin reentrenamiento y sin sobrecoste de inferencia, que absorbe las capacidades de los diez expertos en un único conjunto de pesos bfloat16 de 1,75 GB.

Resuelve un problema habitual en el despliegue de modelos pequeños en el borde: conseguir un comportamiento generalista (razonamiento, matemáticas, OCR, grounding de GUI, decisión visual) sin acumular diez checkpoints ni disparar los requisitos de memoria. Los incrementos publicados sobre el modelo base son notables para un modelo de este tamaño: GSM8K pasa de 0,0 a 46,1; MMLU de 3,9 a 37,5; ARC-Challenge de 43,4 a 72,3 y MMBench-EN de 62,7 a 81,5.

Es relevante ahora porque demuestra que la fusión de especialistas puede compensar parte de la brecha de capacidad de un modelo de 0,8 B, con licencia Apache-2.0 completa (incluidos todos los especialistas fusionados) y pipeline image-text-to-text compatible con transformers y endpoints. El autor advierte explícitamente de que el OCR de documentos densos y la generación estricta de código Python siguen siendo puntos débiles a esta escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (MLLM/VLM) derivado de Qwen3.5-0.8B; detalles internos de capas y atención no disponibles |
| Parámetros totales | 873.438.784 (~0,87 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la ficha; los benchmarks de razonamiento se evalúan en modo 16K thinking |
| Tipos de cuantización | Pesos publicados en bfloat16; no se listan cuantizaciones oficiales (no disponible) |
| Idiomas soportados | Inglés (en) y chino (zh), con etiqueta multilingual |
| Licencia | Apache-2.0 (todos los modelos base fusionados también Apache-2.0) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint es el resultado de una fusión de pesos, no de un entrenamiento adicional. Los diez expertos de partida están fine-tuneados sobre Qwen/Qwen3.5-0.8B y cubren, por el lado LLM, instrucción y razonamiento (occ-ai/Qwen3.5-0.8B-Unloop), SFT de agente (apodex/Apodex-1.0-0.8B-SFT), uso de herramientas (qvac/BotPsy-0.8B), código y QA general (rahul7star/Qwen3.5-0.8B-Coder-Calude-Full) y matemáticas (rilixai/Qwen3.5-0.8B-Beaker-math-all-fixes). Por el lado multimodal: visión general y OCR (qvac/VisionPsy2-850M), grounding de GUI y espacial (Hcompany/Holo-3.1-0.8B), OCR de documentos (ATH-MaaS/OvisOCR3) y decisión visual estructurada (internlm/Sage-Decision-1.5-0.8B y OmniJev/OneJev1.6-0.8B).

La técnica de fusión, CalibFlow, emplea una ponderación λ_gen = 1.0 con mínimos cuadrados reponderados iterativamente (IRLS) suavizados con tanh en dos pasadas. Al ser una fusión pura de pesos, no hay datos de entrenamiento nuevos ni fase de RLHF/DPO asociada al checkpoint; el coste de inferencia es idéntico al del modelo base. El autor no detalla la composición del dataset ni el número de tokens de los expertos originales en la información disponible.

## Capacidades

- Comprensión de imagen y texto (pipeline image-text-to-text): preguntas visuales, razonamiento espacial y comprensión general de escenas.
- Razonamiento de varios pasos con modo de pensamiento de 16K tokens (los benchmarks GPQA-Diamond y MATH-500 se reportan bajo esa configuración).
- Matemáticas básicas y resolución de problemas (GSM8K 46,1; MATH-500 12,0).
- Reconocimiento de texto en imagen (OCR), aunque limitado en documentos densos a esta escala.
- Grounding de interfaz gráfica y localización de elementos en pantallas (ScreenSpot-Pro, ZoomBench).
- Decisión visual estructurada y clasificación a partir de imágenes (Jev-Decisions).
- Generación de código y QA de código (HumanEval+ se reporta en el experto de código, pero el resultado fusionado es bajo: LiveCodeBench 1,14).
- Uso de herramientas e instrucciones (los expertos de tool use e IFEval están incluidos en la mezcla).
- Multilingüe limitado a inglés y chino de forma explícita.

## Casos de uso

- Asistente de borde en portátil o dispositivo embebido: el checkpoint ocupa 1,75 GB en bfloat16, por lo que cabe en memoria de dispositivos con pocos recursos y permite asistentes locales con comprensión multimodal sin conexión.
- QA sobre imágenes en aplicaciones móviles: el soporte image-text-to-text y los resultados en MMBench-EN (81,5) lo hacen apto para preguntas sobre fotos, capturas o diagramas en apps de campo o atención remota.
- Automatización de agentes de escritorio básicos: el grounding de elementos de GUI heredado de Holo-3.1 permite localizar botones y controles en pantallas para scripts de automatización sencillos.
- Extracción de información visual estructurada: clasificación y decisión sobre capturas o formularios (Jev-Decisions 60,0) en flujos de verificación ligera.
- Tutoría matemática elemental: GSM8K en 46,1 permite resolver problemas de aritmética escolar con ayuda de plantillas y verificación posterior.
- Generación de instrucciones y uso de herramientas en pipelines locales: los expertos de instrucciones y tool calling permiten integrar el modelo en flujos de automatización con llamadas a funciones.
- Prototipo de VLM compacto para investigación: sirve como referencia reproducible de fusión de especialistas sobre una base de 0,8 B con licencia permisiva.

## Benchmarks y rendimiento

### Benchmarks generales (Common-8)

| Benchmark | Base | UniMerge | Δ vs Base |
|---|---:|---:|---:|
| ARC-Challenge | 43,43 | 72,27 | +28,84 |
| MMBench-EN | 62,70 | 81,50 | +18,80 |
| MMMU | 22,33 | 38,67 | +16,34 |
| C-Eval | 42,35 | 50,74 | +8,39 |
| BBH | 31,26 | 38,96 | +7,70 |
| Media mejorada Common-8 (5 benchmarks) | 40,41 | 56,43 | +16,01 |

### Benchmarks especializados

| Categoría | Benchmark | Base | UniMerge | Δ vs Base |
|---|---|---:|---:|---:|
| LLM general | GSM8K | 0,00 | 46,10 | +46,10 |
| LLM general | MMLU | 3,86 | 37,47 | +33,61 |
| MLLM general | Jev-Decisions | 35,00 | 60,00 | +25,00 |
| MLLM general | HR-Bench-4K | 60,88 | 64,50 | +3,62 |
| MLLM general | vstar | 70,68 | 72,25 | +1,57 |
| MLLM general | ZoomBench | 39,10 | 40,52 | +1,42 |
| 16K thinking | GPQA-Diamond | 0,00 | 20,20 | +20,20 |
| 16K thinking | MATH-500 | 0,00 | 12,00 | +12,00 |
| 16K thinking | LiveCodeBench | 0,00 | 1,14 | +1,14 |
| Media mejorada 9 benchmarks |  | 23,28 | 39,35 | +16,07 |

La ficha también reporta una retención media de Common-8 del 123,87 %. No se incluyen en la información disponible comparaciones frente a modelos externos, solo frente al modelo base.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 1,8 GB solo de pesos; con overhead de KV cache y activaciones, aproximadamente 2,5-4 GB para contexto corto y más para ventanas de 16K.
- Cabe con holgura en GPU de consumo como RTX 4090, RTX 4070, RTX 3060 de 12 GB e incluso tarjetas de 4-8 GB; también es viable en CPU con cuantización a 8/4 bits, aunque no se publican ficheros GGUF oficiales.
- GPU de centro de datos (A100, H100) sobran para servir múltiples instancias.
- Opciones de despliegue: transformers con imagen y texto; el repositorio es compatible con endpoints. vLLM, llama.cpp, Ollama y TGI no se mencionan como soportados oficialmente (no disponible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información disponible. Como referencia interna, la colección Uni-Merge ofrece variantes del mismo método en 2B, 4B y 9B orientadas a cargas de OCR o código intensivas donde el 0,8B flaquea.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia |
|---|---:|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-General-10in1 | 0,87 B | no disponible (eval en 16K) | GSM8K 46,1; MMLU 37,5; MMBench-EN 81,5 | Apache-2.0 |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | GSM8K 0,0; MMLU 3,9; MMBench-EN 62,7 | Apache-2.0 |
| Uni-Merge-Qwen3.5-2B / 4B / 9B | 2-9 B | no disponible | no disponible | Apache-2.0 |
| Otros VLM de <1 B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- OCR de documentos densos (olmOCR-Bench) y generación estricta de código (HumanEval+) siguen siendo débiles a 0,8 B; el autor recomienda los checkpoints de 2B, 4B o 9B para ese tipo de cargas.
- Riesgo elevado de alucinación en tareas de razonamiento complejo y matemáticas de nivel avanzado (MATH-500 12,0; GPQA-Diamond 20,2; LiveCodeBench 1,14).
- Soporte de idiomas limitado a inglés y chino; no hay evaluación de otros idiomas.
- Al ser una fusión de pesos, pueden aparecer interferencias entre tareas especializadas y comportamientos menos predecibles que un fine-tune convencional.
- No hay cuantizaciones oficiales ni verificación de despliegue en vLLM, llama.cpp, Ollama o TGI.
- Licencia Apache-2.0 en el checkpoint y en los diez expertos base; pese a ello conviene revisar los modelos originales por si sus términos de uso difieren.
- El autor contacta por correo y publica en arXiv:2612.38977; el checkpoint es muy reciente (24 de diciembre de 2026) y tiene cero descargas, por lo que conviene validar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Página del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Repositorio GitHub (Uni-Merge): https://github.com/inclusionAI/Uni-merge
- Paper arXiv:2612.38977: https://arxiv.org/abs/2612.38977
- PDF del paper: https://arxiv.org/pdf/2612.38977
- Colección Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Contacto: mailto:yanhong.sjtu@gmail.com
