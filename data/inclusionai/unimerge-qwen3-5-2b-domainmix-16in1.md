# inclusionAI/UniMerge-Qwen3.5-2B-DomainMix-16in1

## Resumen

UniMerge-Qwen3.5-2B-DomainMix-16in1 es un modelo multimodal (image-text-to-text) de 2B parámetros publicado por inclusionAI (Ant Group) que fusiona 16 especialistas de código abierto —10 de propósito general y 6 verticales— todos ellos derivados del mismo checkpoint base, Qwen/Qwen3.5-2B. La fusión se realiza mediante ModuleFit, una técnica de model merging que no requiere reentrenamiento ni introduce sobrecoste en inferencia, y que produce un único checkpoint en bfloat16.

El modelo combina capacidades de LLM (razonamiento, matemáticas, código, SQL), OCR y parsing de documentos (incluidos idiomas como tailandés y turco), GUI grounding, VQA médica, ecommerce y traducción multilingüe, todo dentro de un presupuesto de 2B parámetros. Los incrementos frente al base son notables en tareas de razonamiento (GSM8K de 20,7 a 81,0; MATH-500 de 12,0 a 57,8) y moderados en benchmarks multimodales (MMMU de 36,0 a 43,4).

Su relevancia actual reside en demostrar que el merging estructurado por módulos puede consolidar capacidades muy dispares en un modelo pequeño con licencia Apache 2.0 y pesos GGUF oficiales, lo que lo hace desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (LLM + torre de visión), fusionado por ModuleFit |
| Parametros totales | 2B (etiqueta del modelo; recuento no verificado, no inferir tamaño de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (se documenta evaluación en modo "16K Thinking") |
| Tipos de cuantizacion | BF16 (raíz), GGUF Q8_0, GGUF Q4_K_M, proyector multimodal mmproj-F16 (sin pérdida) |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe; capacidades específicas de OCR en tailandés y turco |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo es un merge de 16 especialistas (5+5 de propósito general y 3+3 verticales), todos ellos fine-tunes del mismo checkpoint Qwen/Qwen3.5-2B. Entre los expertos incluidos figuran Qwen3.8-2B-Distill (matemáticas y razonamiento), tmax-2b (código), qwen-3.5-sql-27B-Distill-2B (SQL), Qwen3.5-2B-Unloop (razonamiento general), qwen3.5-2b-grpo-sqale (código e instrucciones), Soma-1X-lite, Index-Translate-2B, TranslatePsy-AfriSLM-2B (traducción), Qwen3.5-2B-WSP-Clinical y Qwen3.5-2B-MedVL (médico), Infinity-Parser2-Flash, MoganOCR-TR y typhoon-ocr2-2b (OCR y parsing), WeMM-Ecom-2B (ecommerce), RynnBrain1.1-2B y WePocketModel1.0-2B (embodied/agente).

La técnica ModuleFit, descrita en arXiv:2612.38977, fusiona los pesos a nivel de módulo sin reentrenamiento y sin sobrecoste de inferencia, generando un checkpoint único en bfloat16. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones concretas de atención o decodificación. Los resultados reportados indican que el merge recoge capacidades distribuidas entre los expertos (matemáticas, código, OCR, médico, ecommerce, guiado) en lugar de promediarlas.

## Capacidades

- Generación de texto con razonamiento avanzado (modo "16K Thinking" documentado en evaluación de MATH-500 y GPQA-Diamond).
- Razonamiento matemático (GSM8K, MATH-500) y resolución de problemas de dominio (GPQA-Diamond).
- Generación y comprensión de código (HumanEval+, LiveCodeBench) e instrucciones complejas (IFEval).
- Consultas y generación SQL (especialista qwen-3.5-sql-27B-Distill-2B).
- Comprensión imagen-texto: VQA, OCR en múltiples idiomas (tailandés, turco, chino, inglés), parsing de documentos (olmOCR-Bench, ThaiOCRBench, TurkishOCR-Bench).
- GUI grounding / ScreenSpot-Pro para interacción con interfaces.
- Conocimiento médico y clínico (MedMCQA, VQA-RAD, PathVQA), advertencia: uso informativo, no diagnóstico.
- Traducción multilingüe (especialistas Index-Translate-2B y TranslatePsy-AfriSLM-2B).
- Razonamiento espacial y embodied (EmbSpatial, RynnBrain, WePocketModel).
- Comprensión de ecommerce en chino (Chinese-EcomQA).
- Capacidades de agentes multi-paso y tool calling: no documentadas explícitamente en la información disponible.

## Casos de uso

- Parsing de documentos escaneados en producción: el modelo integra especialistas OCR (typhoon-ocr2-2b, MoganOCR-TR, Infinity-Parser2-Flash) y puede extraer texto y estructura de facturas, formularios y PDFs en inglés, chino, tailandés y turco, con un checkpoint único en lugar de mantener varios modelos.
- Asistente de razonamiento matemático en educación o análisis financiero: con GSM8K 80,97 y MATH-500 57,8, puede resolver problemas paso a paso dentro de 2B parámetros, adecuado para despliegue en hardware modesto.
- Generación de SQL para analítica interna: el experto SQL (qwen-3.5-sql-27B-Distill-2B fusionado) permite traducir preguntas en lenguaje natural a consultas SQL y refinar esquemas, con soporte multimodal si el contexto incluye capturas o diagramas.
- Automatización de interfaces (GUI agents): ScreenSpot-Pro 24,60 es bajo en términos absolutos, pero el modelo puede usarse en tareas acotadas de grounding en pantallas con contexto controlado y combinado con un agente orquestador.
- Prototipado de asistentes clínicos o triaje documental: con MedMCQA 51,5, VQA-RAD 56,3 y PathVQA 39,0, el modelo sirve para clasificación informativa y lectura de informes; debe usarse con supervisión humana y sin afirmaciones diagnósticas.
- Atención al cliente multilingüe con soporte visual: permite conversaciones en inglés/chino/tailandés/turco y procesar imágenes de recibos o productos (Chinese-EcomQA 73,41), integrable detrás de APIs de chat.
- Razonamiento espacial en robótica o embodied AI en prototipos: EmbSpatial 68,50 y los expertos RynnBrain/WePocketModel permiten tareas de localización y decisión simple en entornos simulados.
- Traducción y transcripción de contenido visual: combinación de capacidades OCR + traducción para localizar interfaces, subtitular imágenes o procesar documentos multilingües.

## Benchmarks y rendimiento

Resultados reportados en la model card (Base = Qwen/Qwen3.5-2B):

### Generales (Common-8)

| Benchmark | Base | UniMerge | Δ vs Base |
| :--- | ---: | ---: | ---: |
| MMMU | 36,00 | 43,44 | +7,44 |
| BBH | 37,78 | 42,67 | +4,89 |
| C-Eval | 54,09 | 57,73 | +3,64 |
| MMBench-EN | 82,30 | 84,90 | +2,60 |
| MMStar | 59,73 | 62,27 | +2,54 |
| ARC-Challenge | 80,46 | 81,14 | +0,68 |
| HallusionBench | 68,03 | 68,66 | +0,63 |
| Media Common-8 (7 benchmarks) | 59,77 | 62,97 | +3,20 |

### Especialistas

| Categoria | Benchmark | Base | UniMerge | Δ vs Base |
| :--- | :--- | ---: | ---: | ---: |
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
| Media 14 benchmarks | | 36,83 | 51,83 | +15,00 |

## Requisitos de hardware

- VRAM estimada: el tamaño del repo es de 8,8 GB (incluye pesos BF16 y múltiples GGUF). No se debe inferir el tamaño exacto de pesos a partir del recuento de parámetros no verificado; a título orientativo, un modelo etiquetado como 2B en BF16 ronda los 4-5 GB de pesos, más el proyector de visión mmproj-F16.
- GPU recomendadas: modelos de 2B caben en GPUs de consumo. Se sugiere RTX 3060 12 GB, RTX 4070/4080, RTX 4090 para cuantización BF16 con margen; A100/H100 para serving con múltiples usuarios o contextos largos.
- Consumer GPU: sí. Con GGUF Q4_K_M o Q8_0 cabe en tarjetas de 8 GB o incluso menos, siempre que se cargue el proyector multimodal mmproj-F16.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio mediante los GGUF oficiales en `gguf/`; transformers para BF16 en Python; vLLM/TGI no están confirmados explícitamente en la información disponible.
- Latencia y throughput: no disponibles en la documentación. El merge, por ser ModuleFit sin reentrenamiento, no añade sobrecoste de inferencia respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fuerte en | Licencia | Disponibilidad |
| :--- | :--- | :--- | :--- | :--- | :--- |
| UniMerge-Qwen3.5-2B-DomainMix-16in1 | 2B (etiqueta) | no disponible | Multimodal + OCR + reasoning + médico (fusionados) | Apache 2.0 | HF + GGUF |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Multimodal base | Apache 2.0 (según el repo base) | HF |
| UniMerge-Qwen3.5-4B-DomainMix-16in1 | 4B | no disponible | Igual, mayor escala | Apache 2.0 | HF |
| UniMerge-Qwen3.5-9B-DomainMix-16in1 | 9B | no disponible | Igual, mayor escala | Apache 2.0 | HF |
| UniMerge-Qwen3.5-2B-General-10in1 | 2B | no disponible | Variante 10 expertos generales | Apache 2.0 | HF |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Recuento de parámetros no verificado en el repo; no inferir tamaño de pesos ni VRAM a partir de la etiqueta "2B".
- Rendimiento multimodal general modesto en MMMU (43,44) y ScreenSpot-Pro (24,60): no es adecuado para tareas de grounding fino o razonamiento visual complejo sin apoyo de modelos más grandes.
- OCR y parsing: mejoras significativas respecto al base, pero los valores absolutos (ThaiOCRBench 42,46, olmOCR-Bench 49,56) indican que sigue siendo necesario validar por dominio antes de producción.
- Riesgo de alucinación inherente a modelos de 2B; especialmente relevante en el dominio médico (advertencia explícita: no usar para diagnóstico).
- Sesgos de idioma y dominio: las capacidades específicas de OCR están concentradas en tailandés, turco, chino e inglés; idiomas no cubiertos por los especialistas pueden degradarse.
- Capacidades de tool calling y agentes multi-paso no están documentadas explícitamente; conviene validar antes de integrarlo en pipelines agénticos.
- Licencia Apache 2.0 permitida para uso comercial, pero verificar la licencia de cada modelo base fusionado (los expertos pueden tener términos propios) y revisar el cumplimiento de atribución.
- Información limitada sobre datos de entrenamiento de los expertos: no se detalla composición, volumen de tokens ni proceso de alineación (RLHF/DPO/GRPO).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-2B-DomainMix-16in1
- GGUF oficiales: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-2B-DomainMix-16in1/tree/main/gguf
- Project Page: https://www.inclusion-ai.org/Uni-merge/
- GitHub Toolkit: https://github.com/inclusionAI/Uni-merge
- Paper (arXiv:2612.38977): https://arxiv.org/abs/2612.38977
- PDF del paper: https://arxiv.org/pdf/2612.38977
- Colección HF: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Variante General-10in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
