# infly/Infinity-Parser2-Pro

## Resumen
Infinity-Parser2-Pro es un modelo vision-language de 35.107 millones de parámetros desarrollado por infly, especializado en parsing y comprensión de documentos. Forma parte de la familia Infinity-Parser2, junto con la variante Flash orientada a baja latencia, y se distribuye bajo licencia Apache 2.0. Su propósito es convertir documentos visuales complejos (PDF, escaneos, tablas, gráficos, fórmulas matemáticas y químicas) en Markdown estructurado, resolviendo el problema del parsing documental de alta fidelidad en entornos de producción.

El modelo se construye sobre la arquitectura Qwen3.5-MoE (según el tag `qwen3_5_moe`) y se entrena con un motor de datos sintéticos que cubre casi 5 millones de muestras de parsing documental, combinado con un enfoque de aprendizaje por refuerzo multitarea (RL) con recompensas verificables. Según la model card, alcanza el estado del arte en olmOCR-Bench (87,6%) y ParseBench (74,3%), superando a DeepSeek-OCR-2, PaddleOCR-VL-1.5 y MinerU2.5.

Es relevante ahora porque consolida múltiples tareas de parsing (layout, tablas, gráficos, fórmulas, VQA documental) en una única arquitectura unificada, lo que simplifica los pipelines de digitalización y extracción de datos frente a soluciones fragmentadas por tarea.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen3.5-MoE (mezcla de expertos) |
| Parámetros totales | 35.107.181.936 (35,1B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura de mezcla de expertos (MoE) heredada de Qwen3.5, adaptada como modelo vision-language para entrada imagen-texto y salida de texto. El pipeline declarado es `image-text-to-text`, con soporte para procesamiento de documentos visuales y generación de Markdown estructurado. El repositorio ocupa 140,5 GB en safetensors, coherente con los 35,1B parámetros en precisión completa.

El entrenamiento se apoya en el dataset Infinity-Doc2-5M, con cerca de 5 millones de muestras de parsing documental que cubren tanto layouts fijos como flexibles, mediante una estrategia de muestreo adaptativo dinámico. La innovación técnica destacada es un sistema de recompensas verificables para RL conjunto que cooptimiza simultáneamente parsing de documentos, parsing de elementos, parsing de gráficos, parsing de fórmulas químicas, VQA documental y comprensión multimodal general. No se especifica el número total de tokens de entrenamiento ni si hubo fases de RLHF/DPO adicionales más allá del RL multitarea descrito.

## Capacidades
- Parsing de documentos completos a Markdown estructurado (texto, títulos, listas, tablas).
- Análisis de layout: detección y segmentación de regiones documentales (mIoU evaluado en DocLayNet, D4LA y OmniDocBench).
- Reconocimiento de tablas: conversión de tablas a formato estructurado (PubTabNet).
- Parsing de gráficos: extracción de datos de gráficos a tablas (Chart2Table).
- Reconocimiento de fórmulas matemáticas: conversión a LaTeX (UniMERNet).
- Reconocimiento de fórmulas químicas.
- VQA documental: respuesta a preguntas sobre el contenido de documentos.
- Comprensión multimodal general más allá del parsing.
- Soporte multilingüe (inglés, chino y otros idiomas).
- Capacidades conversacionales (tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).

## Casos de uso
- Digitalización masiva de archivos PDF: el modelo convierte documentos escaneados o nativos en Markdown estructurado, adecuado para pipelines de ingesta documental a gran escala gracias a su rendimiento SOTA en olmOCR-Bench (87,6%).
- Extracción de tablas financieras: reconoce y estructura tablas complejas de informes anuales o balances, con 94,76% en PubTabNet, lo que permite alimentar bases de datos y hojas de cálculo automáticamente.
- Procesamiento de literatura científica: extrae fórmulas matemáticas (97,7% en UniMERNet) y químicas, útil para construir bases de conocimiento en dominios de investigación.
- Análisis de layout para sistemas de gestión documental: la segmentación de regiones (layout analysis) permite indexar y clasificar secciones de documentos para motores de búsqueda internos.
- VQA sobre documentos contractuales: responde preguntas sobre cláusulas y condiciones en contratos, reduciendo la revisión manual en departamentos legales.
- Parsing de gráficos en informes de mercado: convierte gráficos de barras y líneas en tablas de datos para análisis cuantitativo automatizado.
- Enriquecimiento de bases de datos RAG: genera Markdown limpio y estructurado que mejora la calidad de la recuperación en sistemas de generación aumentada por recuperación sobre corpus documentales.

## Benchmarks y rendimiento

| Tarea / Benchmark | Infinity-Parser2-Pro | Infinity-Parser2-Flash | PaddleOCR-VL-1.5 | DeepSeek-OCR-2 | MinerU2.5 | Gemini-3-Pro |
|---|---|---|---|---|---|---|
| olmOCR-bench | **87,6** | 86,0 | 78,5 | 76,3 | 75,2 | - |
| ParseBench | **74,3** | 72,2 | 66,0 | 41,2 | 45,9 | 69,1‡ |
| OmniDocBench-v1.6 | 93,95 | 91,98 | **94,87** | 90,17 | 92,98 | 92,85 |
| DocLayNet (mIoU) | 64,93* | 64,97* | **71,05*** | 45,62* | 67,74* | - |
| D4LA (mIoU) | **52,41*** | 46,05* | 50,21* | 33,03* | 51,62* | - |
| OmniDocBench-v1.5-Layout (mIoU) | 74,56* | 73,07* | 74,80* | 55,28* | **76,28*** | - |
| OmniDocBench-v1.5-TextBlock | **95,05** | 94,31 | 94,97* | 84,13* | 86,00 | - |
| PubTabNet (val) | **94,76** | 92,41 | 84,60 | 89,53* | 89,07 | 91,40 |
| UniMERNet | **97,7** | 96,5 | 95,8* | 79,8* | 96,5 | 96,4 |

Los valores con asterisco (*) y la marca ‡ reflejan las anotaciones de la model card original; no se dispone de aclaración adicional sobre su significado en la información proporcionada. Los datos de Chart2Table no están completos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 35,1B parámetros, en FP16 se requerirían aproximadamente 70 GB de VRAM solo para pesos, y en cuantizaciones de 8 bits alrededor de 35 GB, aunque estos cálculos son estimaciones generales y no datos oficiales del modelo.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar GPUs de clase数据中心 como A100 80GB o H100, pero no se confirma en la información.
- ¿Cabe en GPU de consumo? No disponible. Con 35,1B parámetros, probablemente no en configuraciones de 24 GB sin cuantización agresiva, pero no se aporta dato oficial.
- Opciones de despliegue: compatible con transformers (librería declarada) y con endpoints (`endpoints_compatible`). No se confirman vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la model card reporta 1.624 tokens/segundo para Infinity-Parser2-Flash (3,68x sobre Infinity-Parser-7B, que alcanzaba 441 tokens/segundo). No se aporta throughput específico para la variante Pro.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | olmOCR-bench | ParseBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Infinity-Parser2-Pro | 35,1B | no disponible | 87,6 | 74,3 | Apache 2.0 | Hugging Face |
| Infinity-Parser2-Flash | no disponible | no disponible | 86,0 | 72,2 | Apache 2.0 | Hugging Face |
| PaddleOCR-VL-1.5 | no disponible | no disponible | 78,5 | 66,0 | no disponible | no disponible |
| DeepSeek-OCR-2 | no disponible | no disponible | 76,3 | 41,2 | no disponible | no disponible |
| MinerU2.5 | no disponible | no disponible | 75,2 | 45,9 | no disponible | no disponible |

Infinity-Parser2-Pro lidera en olmOCR-bench y ParseBench frente a las alternativas comparadas en la model card, aunque PaddleOCR-VL-1.5 obtiene mejores resultados en OmniDocBench-v1.6 y DocLayNet. No se dispone de datos de parámetros, contexto ni licencia de los modelos competidores en la información proporcionada.

## Limitaciones y advertencias
- No se han publicado datos sobre sesgos conocidos en la información disponible.
- Riesgo de alucinación inherente a los modelos generativos: puede producir contenido plausible pero incorrecto en documentos con baja calidad de imagen o layouts atípicos.
- Longitud de contexto no especificada, lo que impide evaluar su idoneidad para documentos de gran extensión.
- Idiomas soportados limitados a inglés, chino y multilingüe genérico; no se detalla la cobertura real por idioma.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del dataset Infinity-Doc2-5M si se reutiliza para entrenamiento.
- El rendimiento en layout analysis (DocLayNet 64,93 mIoU) es inferior a PaddleOCR-VL-1.5 (71,05), lo que puede afectar a tareas de segmentación fina.
- No se especifican requisitos de hardware ni cuantizaciones oficiales, lo que dificulta la planificación de despliegue.
- Los valores marcados con asterisco y ‡ en los benchmarks no están explicados en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/infly/Infinity-Parser2-Pro
- GitHub: https://github.com/infly-ai/INF-MLLM
- Dataset: https://huggingface.co/datasets/infly/Infinity-Doc2-5M
- Paper: https://arxiv.org/pdf/2607.07836
- Demo: https://huggingface.co/spaces/infly/Infinity-Parser2-Demo
- Variante Flash: https://huggingface.co/infly/Infinity-Parser2-Flash
