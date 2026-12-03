# llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator-GGUF

## Resumen

Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator es un ajuste fino del modelo Qwen3.8-27B de Alibaba, publicado por el contribuidor independiente llmfan46. El modelo parte de una versión "decensored" del original, generada mediante la herramienta Heretic v2.2.0.dev0 con el método Arbitrary-Rank Ablation (ARA), y posteriormente se ajusta con Unsloth Studio sobre un conjunto de datos de traducción japonés-inglés. El objetivo declarado es mejorar la calidad de la traducción ja→en y reducir drásticamente los rechazos del modelo base.

La relevancia de esta ficha radica en que combina dos intervenciones controvertidas: la ablación de las capas de alineación de seguridad (abliterated/uncensored) y un ajuste fino especializado en traducción. Según la model card, los rechazos caen de 100/100 en el original a 4/100 en esta variante, mientras que la precisión en MMLU sube ligeramente de 83,32% a 84,19%. El repositorio publicado contiene cuantizaciones GGUF del modelo, con un tamaño total de 209,5 GB y 26.895.998.464 parámetros en los pesos safetensors del modelo base.

El modelo se distribuye bajo licencia Apache 2.0, declara soporte para inglés y japonés, y su pipeline_tag es image-text-to-text, aunque la model card no documenta explícitamente capacidades de visión. Está pensado para desarrolladores que necesiten traducción ja→en de alta calidad y baja tasa de rechazo, asumiendo los riesgos asociados a un modelo sin alineación de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; detalles no disponibles) |
| Parametros totales | 26.895.998.464 (26,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo contiene cuantizaciones GGUF; niveles concretos no disponibles) |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelo base), GGUF (este repositorio) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-27B, un transformer de aproximadamente 27 mil millones de parámetros. La model card no detalla la arquitectura interna (número de capas, atención, uso de MoE, etc.), por lo que esos datos se consideran no disponibles. El proceso de construcción tiene tres etapas documentadas: primero, una ablación de seguridad sobre el modelo original mediante Heretic v2.2.0.dev0 con el método Arbitrary-Rank Ablation (ARA), que elimina selectivamente la dirección de rechazo en el espacio de activaciones; segundo, un ajuste fino con Unsloth Studio sobre un dataset de traducción japonés-inglés; y tercero, la publicación de cuantizaciones GGUF.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de traducción ni si hubo etapas de RLHF o DPO posteriores al ajuste fino. La innovación técnica destacable es la combinación de ARA con un ajuste fino especializado, que según el autor mantiene e incluso mejora ligeramente el rendimiento en MMLU mientras reduce los rechazos de forma casi total.

## Capacidades

- Traducción japonés-inglés: capacidad principal declarada y objetivo del ajuste fino.
- Generación de texto conversacional en inglés y japonés.
- Razonamiento y conocimiento general: MMLU de 84,19% en la variante Heretic.
- Reducción de rechazos: 4/100 frente a 100/100 del modelo original, lo que permite respuestas sin filtros de contenido en dominios sensibles.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades de visión: el pipeline_tag es image-text-to-text, pero la model card no documenta explícitamente entrada de imágenes; no disponible.
- Capacidades multilingües: limitadas a inglés y japonés según los metadatos.

## Casos de uso

- Traducción profesional ja→en de documentación técnica: el ajuste fino específico sobre pares japonés-inglés permite traducir manuales, especificaciones y documentación de producto con mayor fidelidad terminológica que un modelo genérico.
- Localización de contenido editorial y marketing: para equipos que traducen artículos, blogs o materiales de marca del japonés al inglés, el modelo mantiene el tono y evita rechazos en contenido sensible o controvertido.
- Traducción de subtítulos y transcripciones: la ventana de contexto (no documentada) y el ajuste conversacional permiten procesar diálogos multi-turno en inglés y japonés.
- Investigación en alineación y seguridad: el modelo sirve como caso de estudio de ablación ARA, permitiendo comparar el comportamiento con y sin capas de rechazo sobre el mismo modelo base.
- Procesamiento de corpus japonés para análisis: traducción masiva de textos japoneses a inglés para pipelines de análisis de datos, búsqueda o minería de información.
- Evaluación comparativa de cuantizaciones GGUF: el repositorio incluye varias cuantizaciones, útil para medir el impacto de la compresión en calidad de traducción y en MMLU.
- Generación de contenido sin restricciones en inglés: para aplicaciones creativas o de ficción que requieran respuestas sin filtros de contenido, asumiendo los riesgos éticos y legales.

## Benchmarks y rendimiento

| Benchmark | Este modelo (Heretic) | Original Qwen3.8-27B |
|---|---|---|
| MMLU (7021 preguntas) | 84,19% (5911 correctas) | 83,32% (5850 correctas) |
| Rechazos (100 prompts) | 4/100 | 100/100 |

Resultados MMLU por materia destacados (variante Heretic): high_school_psychology 97,04%, high_school_government_and_politics 98,02%, astronomy 97,47%, high_school_biology 95,39%, high_school_microeconomics 94,85%, high_school_computer_science 94,23%, management 94,00%, us_foreign_policy 94,00%. Materias con peor rendimiento: global_facts 47,06%, virology 52,81%, college_chemistry 55,32%, high_school_mathematics 59,06%, college_physics 61,40%.

No se han publicado resultados de benchmarks de traducción (BLEU, COMET, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 26,9 mil millones de parámetros en GGUF, las cuantizaciones de 4 bits requerirían aproximadamente 15-17 GB, y las de 8 bits alrededor de 28-30 GB, aunque estos cálculos son estimaciones generales no confirmadas por el autor.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, cabría esperar uso en A100, H100 o RTX 4090 con cuantizaciones bajas.
- ¿Cabe en consumer GPU? No confirmado; probablemente sí con cuantizaciones GGUF de 4 bits en GPUs de 24 GB como la RTX 4090, pero no hay datos oficiales.
- Opciones de despliegue: llama.cpp y Ollama son compatibles con el formato GGUF; vLLM y TGI no están documentados para este repositorio. La librería declarada es transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Heretic ja→en) | 26,9 mil M | no disponible | 84,19% | Apache 2.0 | GGUF en HF |
| Qwen3.8-27B (original) | 26,9 mil M | no disponible | 83,32% | Apache 2.0 | safetensors en HF |
| Otras variantes Heretic de llmfan46 | variable | no disponible | no disponible | Apache 2.0 | GGUF en HF |

No se dispone de datos de benchmarks de traducción ni de comparativas con otros modelos especializados en ja→en en la información proporcionada.

## Limitaciones y advertencias

- Modelo ablacionado (uncensored/abliterated): se ha eliminado la alineación de seguridad, por lo que puede generar contenido dañino, ilegal o explícito sin filtros. No apto para producción sin moderación externa.
- Riesgo de alucinación: como todo modelo de lenguaje, puede inventar información, especialmente en traducción de términos técnicos poco frecuentes.
- Idiomas limitados a inglés y japonés según metadatos; el rendimiento en otros idiomas no está garantizado.
- Longitud de contexto no documentada: no se puede planificar su uso en documentos largos sin verificación empírica.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el contenido generado ni sobre el cumplimiento normativo en jurisdicciones que regulan contenido generado por IA.
- El repositorio tiene solo 1 like y 4394 descargas, lo que sugiere validación comunitaria limitada.
- El autor advierte que ha alcanzado el límite de almacenamiento gratuito de Hugging Face y podría no subir nuevas versiones.
- La model card incluye llamadas a donaciones (Ko-fi) que no afectan a la funcionalidad pero indican un proyecto mantenido por un único contribuidor.
- No hay documentación sobre tool calling, agentes ni visión, pese al pipeline_tag image-text-to-text.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator-GGUF
- Modelo base del ajuste: https://huggingface.co/llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Japanese-to-English-Translator
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic (herramienta de ablación): https://heretic-project.org
- Unsloth Studio: https://unsloth.ai/docs/new/studio
- Ko-fi del autor: https://ko-fi.com/llmfan46
