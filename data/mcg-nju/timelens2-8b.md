# MCG-NJU/TimeLens2-8B

## Resumen

TimeLens2-8B es un modelo multimodal de lenguaje de gran escala (MLLM) especializado en *temporal grounding* de vídeo, desarrollado por MCG-NJU. Dado un vídeo y una consulta textual, devuelve el intervalo o intervalos de tiempo (en segundos) donde aparece la evidencia visual relevante para la consulta. Está construido como un ajuste fino (fine-tune) de Qwen3-VL-8B-Instruct y se distribuye con licencia Apache 2.0.

El modelo cuenta con 8.767.123.696 parámetros totales (aproximadamente 8,8 mil millones) y un tamaño de repositorio de 17,5 GB en formato safetensors. Según la model card, alcanza un promedio de 48,0 mIoU en un conjunto de siete benchmarks de temporal grounding, lo que el autor presenta como un nuevo estado del arte en esa suite, con buen rendimiento en grounding de vídeo corto, largo y egocéntrico.

Su relevancia actual radica en que aborda una tarea concreta y muy demandada en pipelines de vídeo (localización temporal de eventos), y lo hace sobre una base multimodal moderna (Qwen3-VL) con instrucciones en formato JSON, lo que facilita su integración en sistemas de recuperación y anotación de vídeo. El artículo asociado fue aceptado en ICLR 2027.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal LLM basada en Qwen3-VL (image-text-to-text / video-text-to-text); tipo de arquitectura interna (transformer, MoE, etc.) no disponible |
| Parametros totales | 8.767.123.696 (aproximadamente 8,8 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

TimeLens2-8B es un ajuste fino de Qwen3-VL-8B-Instruct, un modelo multimodal de la familia Qwen3-VL orientado a tareas de imagen-texto y vídeo-texto. La model card no detalla la arquitectura interna del backbone (número de capas, tipo de atención, mecanismo de fusión visión-lenguaje) ni el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

La información disponible se limita a la tarea para la que fue ajustado: *temporal grounding* de vídeo, es decir, localizar en el eje temporal los fragmentos que responden a una consulta textual. El modelo se invoca mediante `AutoModelForImageTextToText` y `AutoProcessor` de transformers (versión >= 4.57.0), con soporte para `flash_attention_2` y procesamiento de vídeo mediante `qwen-vl-utils` con `decord`. La inferencia de ejemplo usa parámetros de decodificación casi deterministas (`temperature=0.01`, `top_p=0.001`, `top_k=1`) y una salida forzada a un array JSON de pares `[inicio, fin]` en segundos.

## Capacidades

- *Temporal grounding* de vídeo: devuelve todos los intervalos de tiempo (en segundos) relevantes para una consulta textual, en formato JSON de pares `[start, end]`.
- Procesamiento de vídeo con control de muestreo: la inferencia de ejemplo configura `fps=2.0`, `min_pixels`, `max_pixels` y `total_pixels`, lo que permite ajustar la resolución temporal y espacial del vídeo procesado.
- Capacidades multimodales heredadas de Qwen3-VL-8B-Instruct: al estar construido sobre un modelo image-text-to-text / video-text-to-text, se espera que conserve parte de las capacidades del modelo base, aunque la model card no las documenta explícitamente.
- Soporte de instrucciones con formato de salida estructurado (JSON) mediante prompt.
- Capacidades multilingües: no disponible (los idiomas no están documentados en la información proporcionada).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento (*thinking*): no disponible en la información proporcionada.

## Casos de uso

- Localización de eventos en vídeo para anotación automática: dado un vídeo y una consulta como "un hombre abre la nevera", el modelo devuelve los intervalos temporales exactos, lo que permite generar etiquetas temporales para datasets de vídeo sin anotación manual.
- Recuperación de momentos relevantes en vídeo bajo demanda: en un sistema de búsqueda sobre archivos de vídeo, se indexan los vídeos y se consulta al modelo para obtener los segmentos que coinciden con una descripción textual, devolviendo directamente los rangos de tiempo para saltar a ellos.
- Edición y montaje asistido: en herramientas de edición, el modelo puede localizar los fragmentos que contienen una acción o escena concreta para recortar, reordenar o generar clips automáticamente a partir de una descripción.
- Análisis de vídeo egocéntrico: la model card destaca buen rendimiento en vídeo egocéntrico, lo que lo hace adecuado para localizar actividades en grabaciones en primera persona (por ejemplo, tareas manuales o de cocina) para análisis de comportamiento o asistencia.
- Moderación y auditoría de contenido en vídeo: localizar intervalos que coincidan con descripciones de eventos de interés (por ejemplo, presencia de objetos o acciones concretas) para revisión posterior por parte de un operador.
- Generación de capítulos y resúmenes temporales: a partir de varias consultas, el modelo puede producir un mapa temporal de eventos que sirva para segmentar un vídeo largo en capítulos o para enlazar momentos concretos en una interfaz de reproducción.
- Integración en pipelines de datos para entrenamiento de modelos de vídeo: usar el modelo como etiquetador automático de intervalos temporales para construir datasets de grounding a escala.

## Benchmarks y rendimiento

La model card indica que TimeLens2-8B alcanza un promedio de **48,0 mIoU** en siete benchmarks de temporal grounding y que establece un nuevo estado del arte en esa suite. Sin embargo, los resultados detallados por benchmark se presentan únicamente en una imagen SVG (`assets/benchmark_results.svg`) y no se incluyen como tabla de texto en la información proporcionada.

| Metrica | Valor |
|---|---|
| Promedio mIoU (7 benchmarks de temporal grounding) | 48,0 |
| Resultados por benchmark individual | No disponibles en texto (solo en imagen SVG) |
| Comparación numérica con modelos similares | No disponible en la información proporcionada |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 8,8 B de parámetros en safetensors (17,5 GB de repositorio), la inferencia en precisión completa (fp16/bf16) requiere del orden de 17-18 GB solo para pesos, más memoria para el procesamiento de vídeo (frames y tokens visuales), que puede ser considerable.
- GPU recomendadas: no documentadas en la información proporcionada. Por tamaño, cabría esperar que funcione en GPU con 24 GB o más (por ejemplo, RTX 4090, A100, H100), pero esto no está confirmado por el autor.
- ¿Cabe en GPU de consumo? No confirmado. Con cuantización (no documentada oficialmente) podría reducirse el requisito, pero no hay datos del autor.
- Opciones de despliegue: la model card documenta inferencia con `transformers` (>= 4.57.0), `accelerate`, `qwen-vl-utils[decord]` y `flash-attn`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TimeLens2-8B | 8,8 B | No disponible | Temporal grounding de vídeo (sobre Qwen3-VL-8B-Instruct) | Apache 2.0 | Hugging Face (MCG-NJU/TimeLens2-8B) |
| Qwen3-VL-8B-Instruct (modelo base) | 8 B (aprox.) | No disponible | Multimodal imagen/vídeo-texto general | No disponible en la información | Hugging Face (Qwen/Qwen3-VL-8B-Instruct) |
| Otros modelos de temporal grounding | No disponible | No disponible | Temporal grounding | No disponible | No disponible |

La comparativa numérica de rendimiento frente a alternativas no está disponible en la información proporcionada; la model card solo afirma que supera a los modelos comparados en la suite de siete benchmarks, sin cifras por modelo en texto.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; como modelo generativo, puede producir intervalos temporales inexistentes o mal ajustados, especialmente en vídeos largos o consultas ambiguas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados; no se puede garantizar el rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; conviene revisar las obligaciones de la licencia del modelo base Qwen3-VL-8B-Instruct, no detalladas aquí.
- Caveats para producción: la salida depende de un formato JSON forzado por prompt y de parámetros de decodificación casi deterministas; cambios en el prompt o en la configuración de muestreo de vídeo (`fps`, `max_pixels`, `total_pixels`) pueden afectar a la precisión. El procesamiento de vídeo requiere dependencias específicas (`qwen-vl-utils[decord]`, `flash-attn`) y memoria adicional para frames.
- El modelo está especializado en temporal grounding; no se documentan capacidades generales de chat, código o matemáticas, por lo que no debe asumirse su uso fuera de esa tarea sin validación.
- Los resultados de benchmarks detallados solo están disponibles en una imagen SVG, lo que dificulta su verificación y comparación reproducible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MCG-NJU/TimeLens2-8B
- Artículo (arXiv): https://arxiv.org/abs/2607.17423
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Imagen de resultados de benchmarks: https://huggingface.co/MCG-NJU/TimeLens2-8B/resolve/main/assets/benchmark_results.svg
