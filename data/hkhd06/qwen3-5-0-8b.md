# Hkhd06/Qwen3.5-0.8B

## Resumen

Qwen3.5-0.8B es el modelo de menor tamaño de la familia Qwen3.5, desarrollada por Alibaba (equipo Qwen), y publicada en el Hub bajo el repositorio Hkhd06/Qwen3.5-0.8B como fine-tuning del checkpoint base Qwen/Qwen3.5-0.8B-Base. Se trata de un modelo causal multimodal (lenguaje con codificador de visión) de 0,8 mil millones de parámetros, con 24 capas, dimensión oculta de 1024 y una ventana de contexto nativa de 262.144 tokens, lo que lo sitúa entre los modelos pequeños con contexto más largo del mercado.

Su relevancia radica en la combinación de tres factores: una arquitectura híbrida eficiente (Gated DeltaNet con atención lineal intercalada con atención con compuertas), entrenamiento multimodal con fusión temprana y una licencia Apache 2.0 permisiva. El propio autor indica que, por su escala de parámetros, los usos previstos son prototipado, fine-tuning específico de tarea e investigación, no despliegues de producción de alta exigencia.

La ficha se basa en la información disponible en el Hub y en la model card del autor; los datos no publicados se marcan explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Gated Attention, con codificador de visión |
| Parametros totales | 873.438.784 (~0,8B) |
| Parametros activos | No es MoE en este tamaño; no disponible el desglose de activos |
| Longitud de contexto | 262.144 tokens de forma nativa |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | 201 idiomas y dialectos (segun la model card del autor); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, KTransformers) |
| Dimension oculta | 1024 |
| Numero de capas | 24 |
| Layout oculto | 6 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Cabezas de atencion lineal | 16 para V y 16 para QK, dimension de cabeza 128 |
| Cabezas de atencion con compuertas | 8 para Q y 2 para KV, dimension de cabeza 256, RoPE dim 64 |
| FFN intermedio | 3584 |
| Vocabulario | 248.320 (con padding, embeddings atados a la salida) |
| MTP | Entrenado con multi-steps |
| Tamano del repo | 1,8 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que combina capas de Gated DeltaNet (mecanismo de atención lineal con estado recurrente) con capas de Gated Attention clásica, organizadas en un patrón de 6 bloques donde cada bloque contiene 3 subcapas de DeltaNet seguidas de 1 subcapa de atención con compuertas. Esta mezcla busca reducir el coste computacional de la atención sobre contextos muy largos (262.144 tokens) manteniendo la calidad de recuperación de información de la atención completa. Incorpora además Multi-Token Prediction (MTP) entrenado con múltiples pasos, lo que habilita decodificación especulativa nativa.

El entrenamiento consta de pre-entrenamiento y post-entrenamiento, con fusión temprana de tokens multimodales (visión y texto) durante el pre-entrenamiento, según la model card. El autor menciona escalado de reinforcement learning en entornos multiagente y una eficiencia de entrenamiento multimodal cercana al 100 % respecto a texto puro, pero no se publican en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni los detalles de RLHF/DPO. Tampoco se especifica la arquitectura del codificador de visión ni su resolución de entrada.

## Capacidades

- Generación de texto y razonamiento en modo estándar y en modo "thinking" (etiquetas think), con resultados de benchmark reportados para el modo no-thinking.
- Comprensión de imágenes y texto (pipeline image-text-to-text) gracias al codificador de visión integrado.
- Generación de código y resolución de problemas matemáticos (evaluado en MMLU-Pro, MMLU-Redux y C-Eval en la model card).
- Soporte multilingüe amplio: 201 idiomas y dialectos según el autor.
- Capacidad de agentes y razonamiento multi-paso, reforzada por el entrenamiento con RL en entornos multiagente.
- Multi-Token Prediction para decodificación especulativa y mayor throughput.
- Compatibilidad con tool calling / function calling: no confirmado explícitamente en la información disponible, aunque el entrenamiento orientado a agentes lo sugiere.
- Contexto largo de 262.144 tokens para tareas de recuperación y resumen de documentos extensos.

## Casos de uso

- Prototipado rápido de asistentes multimodales: con 0,8B de parámetros y 1,8 GB de pesos, el modelo se puede cargar en una GPU de consumo para validar ideas de producto (chat con imágenes, extracción de información de capturas) antes de invertir en modelos mayores.
- Fine-tuning específico de tarea: el autor recomienda explícitamente esta escala para ajuste fino; por ejemplo, especialización en clasificación de tickets con imagen adjunta o en resumen de informes con tablas.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir contratos, actas o expedientes completos en una sola pasada sin troceado agresivo.
- Análisis de capturas y diagramas en pipelines de soporte: el pipeline image-text-to-text permite describir errores mostrados en pantalla o extraer datos de gráficos en flujos automatizados.
- Agentes ligeros en el borde o en entornos con recursos limitados: su tamaño reducido y la atención lineal de DeltaNet facilitan despliegues con latencia baja en servidores modestos o incluso en dispositivos con GPU integrada.
- Generación de código asistida en IDE o CI: útil para autocompletado y explicación de fragmentos pequeños, aunque con menor precisión que modelos de mayor escala.
- Evaluación comparativa de arquitecturas híbridas: como referencia para investigadores que quieran medir el impacto de Gated DeltaNet frente a atención estándar en contextos largos.

## Benchmarks y rendimiento

Resultados publicados en la model card (modo no-thinking; no se incluyen resultados del modo thinking):

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro | 69,6 | 40,2 | 55,3 | 29,7 |
| MMLU-Redux | 84,2 | 64,4 | 69,2 | 48,5 |
| C-Eval | 80,2 | 61,0 | 65,2 | 46,4 |

No se han publicado en la información disponible resultados de benchmarks de visión, código (HumanEval), matemáticas (GSM8K) ni de agentes para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión de 16 bits: alrededor de 2 GB de pesos más la caché KV; con 262.144 tokens de contexto la caché puede crecer de forma significativa, por lo que en contextos muy largos conviene cuantizar o limitar la ventana efectiva.
- En cuantización de 8 bits: aproximadamente 1 GB de pesos; en 4 bits, en torno a 0,5-0,6 GB (estimación basada en el tamaño de parámetros; los formatos concretos soportados no están detallados en la información disponible).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente para inferencia en 16 bits con contexto moderado; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, siendo estas dos últimas útiles para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, en tarjetas con 4-8 GB de VRAM (GTX 1660, RTX 3050, RTX 4060, etc.), especialmente con cuantización.
- Opciones de despliegue: Transformers, vLLM, SGLang y KTransformers, según la model card. No se menciona explícitamente soporte de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. La arquitectura híbrida con atención lineal y MTP está diseñada para reducir latencia y coste en contextos largos, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro (no-thinking) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B | 0,8B | 262.144 | 29,7 | Apache 2.0 | Hugging Face (repo Hkhd06/Qwen3.5-0.8B) |
| Qwen3-1.7B | 1,7B | No disponible en la informacion | 40,2 | Apache 2.0 (familia Qwen3) | Hugging Face |
| Qwen3.5-2B | 2B | No disponible en la informacion | 55,3 | Apache 2.0 | Hugging Face |
| Qwen3-4B-2507 | 4B | No disponible en la informacion | 69,6 | Apache 2.0 | Hugging Face |

El modelo de 0,8B queda por debajo de sus hermanos mayores en los benchmarks de lenguaje reportados, lo que es coherente con su escala; su ventaja diferencial es el contexto de 262.144 tokens y la naturaleza multimodal dentro de un tamaño muy reducido.

## Limitaciones y advertencias

- Rendimiento de razonamiento y conocimiento claramente inferior a modelos de 2B-4B de la misma familia (MMLU-Pro 29,7 frente a 55,3 de Qwen3.5-2B), por lo que no es adecuado para tareas que exijan alta precisión factual.
- Riesgo elevado de alucinación en preguntas abiertas y en dominios especializados; se recomienda validación humana o RAG en producción.
- El autor restringe el uso previsto a prototipado, fine-tuning e investigación; no está pensado como modelo de producción de alta exigencia.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo demográfico o cultural.
- Aunque se declaran 201 idiomas, no se publica evaluación por idioma; el rendimiento en castellano no está verificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base (Qwen/Qwen3.5-0.8B-Base) por si añade condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un checkpoint recién publicado y sin validación comunitaria.
- El contexto nativo de 262.144 tokens puede degradar la calidad en los extremos del rango; no se reportan evaluaciones de aguja en pajar para este tamaño.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hkhd06/Qwen3.5-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
