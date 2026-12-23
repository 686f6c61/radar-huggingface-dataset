# inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1

## Resumen

Uni-Merge-Qwen3.5-4B-DomainMix-16in1 es un checkpoint multimodal de 4B parámetros creado por inclusionAI mediante la fusión de 16 modelos especializados (5 LLM generales, 5 MLLM generales, 3 LLM verticales y 3 MLLM verticales), todos ellos fine-tuneados a partir de la misma base, Qwen/Qwen3.5-4B. La fusión se realiza con la técnica propia CADS-Flow, que produce un único checkpoint en bfloat16 sin necesidad de entrenamiento adicional.

El modelo resuelve un problema recurrente en el despliegue de modelos pequeños: en lugar de mantener 16 especialistas separados (con el coste de memoria y orquestación que implica), condensa sus capacidades en un solo modelo de 4B que cubre dominios muy dispares: codificación 3D, matemáticas y razonamiento, OCR y parsing de documentos, extracción de información, GUI, razonamiento espacial, medicina, comercio electrónico y multilingüismo.

Es relevante para desarrolladores que necesitan un VLM compacto y desplegable en hardware modesto, con soporte de modo pensamiento (etiquetas think) y 16K tokens de ventana en tareas de razonamiento. Según el autor, retiene el 110,62 % del rendimiento general de la base (Common-8) y absorbe el 98,35 % de las capacidades de los especialistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, image-text-to-text); detalles internos no disponibles |
| Parametros totales | 4.659.865.088 (4,66B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16K tokens en modo pensamiento (según evaluación); contexto máximo nativo no disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | other |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un merge de pesos, no un entrenamiento desde cero. Todos los especialistas participantes derivan del mismo checkpoint base (Qwen/Qwen3.5-4B), lo que permite aplicar técnicas de model merging sin conflictos de inicialización. La fusión se ejecuta con CADS-Flow, un método propietario de inclusionAI; el repositorio incluye referencias al toolkit Uni-merge en GitHub y a la página del proyecto.

Los 16 especialistas fusionados cubren cuatro cuadrantes: LLM general (3D Coder de ccore, Qwen3.8-4B-Distill de empero-ai, h2o-lightning-4b, NeoHorse-1-4B, OCC-4B), MLLM general (OCRia-1 de llamaindex, LightOnOCR-3-4B, NuExtract3, WePocketModel1.0-4B, ZoomGain-4B), LLM vertical (crs-4b de charcot-ai, AfriqueQwen3.5-4B-50Langs-Instruct-v1, S5-nano de maritaca-ai, MedChain-R1-4B, CaPtain-4B) y MLLM vertical (WeMM-Ecom-4B, entre otros). No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO, ya que el proceso es de fusión y no de entrenamiento nuevo.

## Capacidades

- Generación de texto y razonamiento en modo pensamiento (etiquetas think), con ventana de 16K tokens evaluada en GPQA-Diamond, MATH-500 y LiveCodeBench.
- Comprensión de imágenes y texto: pipeline image-text-to-text (VLM/MLLM).
- OCR y parsing de documentos, incluyendo extracción estructurada de información.
- Codificación: generación de código, código 3D y razonamiento sobre código.
- Matemáticas y razonamiento lógico-matemático.
- Razonamiento espacial y comprensión de interfaces gráficas (GUI).
- Dominio médico y clínico, y comercio electrónico.
- Capacidades multilingües (inglés, chino y otros idiomas, según los especialistas fusionados).
- Salida estructurada (hereda capacidades de h2o-lightning-4b).
- Soporte de tool calling / function calling (heredado de NeoHorse-1-4B; no se detalla el formato exacto).
- No se documenta soporte de audio ni de vídeo.

## Casos de uso

- Parsing de documentos en producción: el modelo puede procesar facturas, contratos o formularios escaneados y devolver campos estructurados, gracias a la fusión de OCRia-1, LightOnOCR-3-4B y NuExtract3, que cubren OCR y extracción en un único checkpoint.
- Asistente de código en IDE o CI/CD: con capacidades de HumanEval+ y LiveCodeBench heredadas de OCC-4B y NeoHorse-1-4B, puede generar parches, explicar código y encadenar tool calling para ejecutar tests.
- Automatización de agentes GUI: el soporte de razonamiento espacial y GUI permite interpretar capturas de pantalla y decidir acciones sobre interfaces web o de escritorio en flujos de automatización.
- Triaje clínico asistido: la fusión con MedChain-R1-4B y crs-4b aporta conocimiento médico y razonamiento clínico, útil para resúmenes de historiales o extracción de entidades clínicas (siempre con supervisión humana).
- Atención al cliente multilingüe: el modelo cubre inglés, chino y multilingüismo (vía AfriqueQwen3.5-4B-50Langs y S5-nano), lo que permite conversaciones multi-turno en varios idiomas con un solo despliegue.
- Análisis de catálogo de comercio electrónico: WeMM-Ecom-4B aporta comprensión de producto e imagen; el modelo puede generar descripciones, clasificar productos y responder preguntas sobre fichas con imagen.
- Razonamiento matemático y científico en modo pensamiento: con 16K tokens de ventana, es adecuado para problemas de MATH-500 o GPQA-Diamond en entornos educativos o de investigación con presupuesto de cómputo limitado.

## Benchmarks y rendimiento

| Metrica | Base (Qwen3.5-4B) | Merged | Resultado |
|---|---:|---:|---:|
| General Retention (Common-8) | 68,95 | 74,09 | 110,62 % (+5,14 pp) |
| LLM General Absorption (4 owners) | — | — | 94,11 % |
| LLM Vertical Absorption (2 owners) | — | — | 106,71 % |
| MLLM General Absorption (4 owners) | — | — | 94,77 % |
| MLLM Vertical Absorption (2 owners) | — | — | 105,66 % |
| Overall Specialist Absorption (12 owners) | — | — | 98,35 % |
| 16K Thinking Reasoning (media 3 benchmarks) | 46,50 | 54,30 | +7,79 pp |

Notas del autor: Common-8 es la media de `100 × Merged / Base` sobre 4 benchmarks MLLM (MMStar, MMMU, MMBench-EN, HallusionBench) y 4 LLM (IFEval, C-Eval, ARC-Challenge, BBH). La media de 16K Thinking Reasoning combina GPQA-Diamond (198 ítems), MATH-500 (500 ítems) y LiveCodeBench (175 ítems) con `enable_thinking=True` y `max_tokens=16.384`.

Comparativa de la familia DomainMix-16in1 publicada por el autor:

| Modelo | Base | Método | Common-8 Ret. | Overall Abs. | 16K 3-Bench Avg |
|---|---|---|---:|---:|---:|
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | Qwen3.5-9B | CalibFlow | 101,15 % | 99,33 % | 59,63 % |
| Uni-Merge-Qwen3.5-4B-DomainMix-16in1 | Qwen3.5-4B | CADS-Flow | 110,62 % | 98,35 % | 54,30 % |
| Uni-Merge-Qwen3.5-2B-DomainMix-16in1 | Qwen3.5-2B | ModuleFit | 105,48 % | 91,47 % | 30,91 % |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 9,3 GB solo de pesos (el repositorio ocupa 9,3 GB), por lo que se recomienda al menos 12-16 GB de VRAM para el modelo más la caché KV.
- En cuantización de 8 bits: aproximadamente 5-6 GB de VRAM; en 4 bits, en torno a 3-4 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de alto throughput; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en bfloat16 con margen; RTX 4080/4070 Ti (16 GB) viable con cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en bfloat16 y en GPUs de 8-12 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; vLLM, llama.cpp, Ollama y TGI no están confirmados explícitamente en la información disponible, aunque al ser safetensors estándar de transformers son opciones razonables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-4B-DomainMix-16in1 | 4,66B | 16K (modo pensamiento) | VLM fusionado de 16 especialistas | other | Hugging Face |
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | ~9B | No disponible | VLM fusionado (CalibFlow) | other | Hugging Face |
| Uni-Merge-Qwen3.5-2B-DomainMix-16in1 | ~2B | No disponible | VLM fusionado (ModuleFit) | other | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | LLM/VLM base | No disponible | Hugging Face |

La familia Uni-Merge permite comparar directamente el efecto del tamaño base: el 4B supera al 9B en retención general (110,62 % frente a 101,15 %) pero queda por detrás en razonamiento 16K (54,30 frente a 59,63). No se dispone de comparación con modelos externos de la misma categoría (por ejemplo, otros VLMs de 4B) en la información proporcionada.

## Limitaciones y advertencias

- Licencia "other": no se especifican los términos exactos; es imprescindible revisar las condiciones del repositorio antes de uso comercial.
- El modelo es un merge de pesos, no un entrenamiento: el rendimiento en dominios concretos puede degradarse respecto al especialista original (la absorción media es del 98,35 %, con cuadrantes como LLM General al 94,11 %).
- Riesgo de alucinación inherente a modelos de 4B, especialmente en tareas médicas y de extracción de documentos; requiere validación en producción.
- Contexto máximo nativo no documentado; las evaluaciones de razonamiento se limitan a 16K tokens.
- Sesgos de los especialistas fusionados (datasets médicos, de comercio electrónico y multilingües) pueden trasladarse al modelo final; no se documentan análisis de sesgo.
- El soporte multilingüe está declarado como "multilingual", pero solo se confirman inglés y chino como idiomas principales.
- No se han publicado resultados de benchmarks fuera de los incluidos en la model card; no hay evaluación independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo muy reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Página del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Toolkit GitHub: https://github.com/inclusionAI/Uni-merge
- Colección Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Variante General-10in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
