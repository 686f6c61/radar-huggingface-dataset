# inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1

## Resumen

Uni-Merge-Qwen3.5-2B-General-10in1 es un modelo multimodal (image-text-to-text) de 2B parámetros publicado por inclusionAI (fundado por Ant Group) que fusiona diez especialistas de código abierto —cinco LLM y cinco MLLM— derivados todos del mismo checkpoint base, Qwen/Qwen3.5-2B. La fusión se realiza mediante CADS-Flow, una técnica de model merging que combina pesos sin reentrenamiento adicional ni sobrecoste de inferencia.

El modelo parte de las etiquetas del repositorio como un VLM orientado a OCR, parsing de documentos, GUI grounding, SQL, matemáticas y razonamiento conversacional, en inglés y chino. Su relevancia radica en que consolida en un único checkpoint de 2B capacidades que normalmente requieren modelos separados, con incrementos reportados frente al base de hasta +59,1 puntos en GSM8K y +53,8 en MATH-500.

El repositorio incluye pesos BF16 en la raíz y builds GGUF oficiales con imatrix (Q8_0, Q4_K_M y mmproj-F16), lo que facilita su despliegue en llama.cpp, Ollama y LM Studio además del stack de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta qwen3_5), fusion de 10 especialistas mediante CADS-Flow |
| Parametros totales | 2B (etiqueta del modelo; recuento de parametros sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la model card evalúa un modo "16K Thinking" en MATH-500, GPQA-Diamond y LiveCodeBench) |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M con imatrix; proyeccion multimodal mmproj-F16 |
| Idiomas soportados | Ingles y chino (en, zh); benchmarks de OCR en tailandes y turco |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 en raiz) y GGUF (carpeta gguf/) |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión de pesos (model merging) sobre Qwen/Qwen3.5-2B. Los diez especialistas fusionados, cinco LLM y cinco MLLM, están fine-tuneados desde el mismo checkpoint base: empero-ai/Qwen3.8-2B-Distill (matemáticas y razonamiento), allenai/tmax-2b (código), AlioLeuchtmann/qwen-3.5-sql-27B-Distill-2B (SQL y código), occ-ai/Qwen3.5-2B-Unloop (razonamiento general), trl-lab/qwen3.5-2b-grpo-sqale (código e instrucciones), tencent/WePocketModel1.0-2B (GUI grounding y OCR), typhoon-ai/typhoon-ocr2-2b (OCR tailandés y documental), AminiTech/Soma-1X-lite (OCR documental), infly/Infinity-Parser2-Flash (parsing documental) y moganai/MoganOCR-TR (OCR turco).

La técnica empleada es CADS-Flow, descrita en el paper arXiv:2612.38977. Según la model card, la fusión no requiere reentrenamiento ni añade sobrecoste en inferencia, y se acompaña de una fase de "Retention & Absorpt" (retención y absorción) para preservar capacidades de los especialistas. No se detallan en la información disponible el número de tokens de entrenamiento de los especialistas, la composición de sus datasets ni si hubo RLHF o DPO, aunque el nombre de trl-lab/qwen3.5-2b-grpo-sqale sugiere entrenamiento con GRPO en ese especialista concreto.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto).
- Resolución de problemas matemáticos (GSM8K, MATH-500) y razonamiento científico (GPQA-Diamond).
- Generación de código y SQL (especialistas tmax-2b y qwen-3.5-sql-27B-Distill-2B; evaluación HumanEval+, LiveCodeBench).
- OCR y parsing de documentos en múltiples idiomas (tailandés, turco, inglés y chino), evaluado en ThaiOCRBench, TurkishOCR-Bench y olmOCR-Bench.
- GUI grounding para interacción con interfaces (ScreenSpot-Pro, según la evaluación del especialista de Tencent).
- Seguimiento de instrucciones (IFEval, según la evaluación del especialista de trl-lab).
- Modo de razonamiento extendido ("16K Thinking"), referenciado en la sección de benchmarks.
- Idiomas: inglés y chino según los metadatos; capacidad de OCR en tailandés y turco vía especialistas.
- No se menciona explícitamente soporte de tool calling ni de agentes multi-paso en la información proporcionada; debe confirmarse en la model card completa.

## Casos de uso

- Digitalización de documentos en oficina: el modelo procesa imágenes de documentos y extrae texto estructurado gracias a los cinco especialistas MLLM fusionados, con evaluación específica en olmOCR-Bench; adecuado por su tamaño de 2B desplegable en una única GPU consumidora.
- Procesamiento de documentos en turco y tailandés: los especialistas de OCR en estos idiomas logran 93,37 y 49,73 en TurkishOCR-Bench y ThaiOCRBench respectivamente, lo que cubre nichos idiomáticos poco servidos por modelos abiertos.
- Automatización de interfaces gráficas: el componente GUI grounding permite localizar elementos en capturas de pantalla, útil para agentes de automatización de escritorio o testing visual.
- Generación y revisión de SQL en producción: el especialista destilado de SQL y código puede usarse para completar consultas o revisar migraciones, con evaluación reportada en HumanEval+.
- Tutoría matemática y razonamiento científico: los saltos frente al base (GSM8K +59,1, MATH-500 +53,8, GPQA-Diamond +34,3) lo hacen viable en entornos educativos con recursos limitados.
- Asistente de codificación en IDE con recursos restringidos: con GGUF Q4_K_M y mmproj-F16 puede ejecutarse en portátil con 8-16 GB de RAM/vRAM mediante llama.cpp u Ollama, complementando al usuario con capacidades de lectura de capturas de pantalla.
- Análisis de capturas y documentos en inglés y chino para atención al cliente o back-office: el soporte bilingüe documentado cubre ese caso sin necesidad de un modelo mayor.

## Benchmarks y rendimiento

Resultados publicados en la model card frente al checkpoint base Qwen/Qwen3.5-2B:

| Benchmark | Base | Uni-Merge | Delta |
|---|---:|---:|---:|
| MMMU | 36,00 | 48,56 | +12,56 |
| BBH | 37,78 | 42,96 | +5,18 |
| MMBench-EN | 82,30 | 85,80 | +3,50 |
| C-Eval | 54,09 | 57,21 | +3,12 |
| HallusionBench | 68,03 | 69,72 | +1,69 |
| ARC-Challenge | 80,46 | 81,57 | +1,11 |
| GSM8K | 20,70 | 79,76 | +59,06 |
| MMLU | 33,47 | 69,82 | +36,35 |
| ThaiOCRBench | 28,33 | 49,73 | +21,40 |
| TurkishOCR-Bench | 79,37 | 93,37 | +14,00 |
| olmOCR-Bench | 46,96 | 49,15 | +2,19 |
| MATH-500 (16K Thinking) | 12,00 | 65,80 | +53,80 |
| GPQA-Diamond (16K Thinking) | 4,55 | 38,89 | +34,34 |
| LiveCodeBench (16K Thinking) | 1,71 | 15,43 | +13,72 |

Promedios agregados: Common-8 en los 6 benchmarks mejorados pasa de 59,78 a 64,30 (+4,53); media de los 8 benchmarks de especialistas pasa de 28,39 a 57,74 (+29,36). No se han publicado en la información disponible comparativas con modelos externos, extras de latencia o medidas de throughput.

## Requisitos de hardware

- VRAM estimada: BF16 completa ronda los 5-6 GB nominales por los pesos (2B × 2 bytes); el repo pesa 8,8 GB por incluir también GGUF. Q8_0 reduce a ~2,5 GB y Q4_K_M a ~1,5 GB de pesos, a lo que se suma el coste de la proyección visual mmproj-F16.
- GPU recomendadas: cualquier GPU con ≥8 GB de VRAM para BF16 (RTX 3060 Ti en adelante, L4, A10G); ≥6 GB para Q8_0; ≥4 GB para Q4_K_M. A100/H100 no son necesarias dado el tamaño.
- Cabe en GPU consumidora: sí, en RTX 3060 Ti/3070/4060/4070/4080/4090 y Apple Silicon con ≥8 GB de memoria unificada.
- Despliegue: transformers (checkpoint BF16), llama.cpp, Ollama y LM Studio (GGUF oficiales con imatrix); vLLM/TGI no constan explícitamente como soportados en la información disponible.
- Latencia y throughput: no se han publicado estimaciones en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Estado |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-2B-General-10in1 | 2B | No disponible | Si (image-text-to-text) | Apache-2.0 | Publicado (2026-12) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Base sin fines específicos | Apache-2.0 (segun repo base) | Publicado |
| Uni-Merge-Qwen3.5-4B-General-10in1 | ~4B | No disponible | Si | Apache-2.0 | Publicado (misma familia) |
| Uni-Merge-Qwen3.5-0.8B-General-10in1 | ~0.8B | No disponible | Si | Apache-2.0 | Publicado (misma familia) |

Frente al base, el delta medido en benchmarks es sustancial y cuantificado arriba. Frente a los hermanos de familia (0,8B, 4B y 9B), la diferencia es de tamaño y presumible calidad; no se dispone de tablas comparativas cruzadas en la información proporcionada. No se dispone de datos para comparar con alternativas externas (PaliGemma, SmolVLM, InternVL, etc.) en la información disponible.

## Limitaciones y advertencias

- Riesgo de alucinación: como VLM de 2B, puede inventar contenido en OCR y descripciones; verificar la salida antes de usarla en pipelines de datos.
- Idiomas: solo inglés y chino están declarados oficialmente; las capacidades en tailandés y turco provienen de especialistas fusionados y pueden degradarse fuera de los dominios evaluados. No hay soporte documentado para español.
- Benchmark de turco y tailandés con incrementos relativamente modestos en olmOCR-Bench (+2,19), lo que sugiere margen de mejora en parsing documental general.
- Absorción de capacidades: al ser un merge, existe riesgo de interferencias entre especialistas no capturado por las métricas agregadas; no se documentan curvas de retención por tarea.
- Modo "16K Thinking" evaluado en tres benchmarks; su comportamiento fuera de esos dominios no está cuantificado.
- Licencia Apache-2.0 permite uso comercial, pero los especialistas fusionados tienen sus propias condiciones; se recomienda revisar cada uno de los diez modelos base antes de redistribución.
- No se confirma soporte de tool calling, agentes o cuantizaciones por debajo de Q4_K_M en la información disponible.
- El recuento de parámetros (2B) es el de las etiquetas del repositorio y está marcado como no verificado por Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- GGUF: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1/tree/main/gguf
- Paper arXiv: https://arxiv.org/abs/2612.38977 y https://arxiv.org/pdf/2612.38977
- Project page: https://www.inclusion-ai.org/Uni-merge/
- GitHub toolkit: https://github.com/inclusionAI/Uni-merge
- Colección Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Variantes de la familia: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1, https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1, https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1, https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Organización inclusionAI: https://huggingface.co/inclusionAI y https://www.inclusion-ai.org/
