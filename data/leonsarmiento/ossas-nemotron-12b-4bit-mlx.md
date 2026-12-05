# leonsarmiento/OSSAS-Nemotron-12B-4bit-mlx

## Resumen

OSSAS-Nemotron-12B-4bit-mlx es una conversión al formato MLX del modelo inference-net/OSSAS-Nemotron-12B, un fine-tune de Nemotron-Nano-12B-v2 de NVIDIA. El modelo original forma parte del Proyecto OSSAS, desarrollado conjuntamente por inference-net, LAION y Wynd Labs, y está especializado en la clasificación de texto científico y la extracción de campos estructurados en documentos de hasta aproximadamente 131.000 tokens. Esta versión MLX la publica el usuario leonsarmiento para su ejecución nativa en hardware Apple Silicon.

La arquitectura subyacente es híbrida Mamba2-Transformer (tipo `nemotron_h`), con 12.309.990.400 parámetros totales y un tamaño de repositorio de 6,9 GB tras la cuantización uniforme a 4 bits con group size 64. El modelo base se presenta como una alternativa con mayor throughput de batch (unas 2,25 veces frente a su hermano Qwen3-14B) a cambio de una ligera pérdida de precisión, con un 71,3% de exactitud en tareas de QA y una puntuación de 4,095/5,0 en evaluación LLM-as-a-Judge.

Esta build resulta relevante para desarrolladores que trabajan en macOS y necesitan ejecutar localmente un modelo de 12B especializado en procesamiento de literatura científica sin depender de GPUs dedicadas. La licencia Apache 2.0 y el soporte nativo de `nemotron_h` en mlx-lm (sin código remoto) facilitan su integración en pipelines de investigación y extracción documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2-Transformer (`nemotron_h`) |
| Parametros totales | 12.309.990.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta ~131.000 tokens (según model card del modelo base) |
| Tipos de cuantizacion | 4 bits uniforme, group size 64 (formato MLX) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de NVIDIA Nemotron-Nano-12B-v2, cuya arquitectura híbrida combina capas Mamba2 (modelos de espacio de estados) con capas Transformer, identificada en el ecosistema como `nemotron_h`. Esta combinación busca reducir el coste computacional en secuencias largas manteniendo la calidad de atención sobre contexto extenso, lo que explica su capacidad para procesar documentos de hasta aproximadamente 131.000 tokens. El fine-tune del Proyecto OSSAS está orientado a clasificación de texto científico y extracción de campos estructurados.

La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se documenta que el template de chat incluido soporta el cambio entre modo de razonamiento y modo directo mediante etiquetas think, y que el repositorio original empareja el modelo con un system prompt de salida JSON y recomienda temperatura 0,2 para ese pipeline. Esta conversión MLX, en cambio, incluye un system prompt propio de extracción en Markdown, la misma receta validada en leonsarmiento/Aella-Qwen3-14B-8bit-mlx. La conversión se realizó con mlx-lm 0.32.2 y no requiere código remoto.

## Capacidades

- Generación de texto y razonamiento sobre documentos científicos extensos.
- Clasificación de texto en tres categorías: SCIENTIFIC_TEXT, PARTIAL_SCIENTIFIC_TEXT y NON_SCIENTIFIC_TEXT.
- Extracción estructurada de campos (metodología, resultados, métricas, tamaños de muestra, intervalos de confianza, p-valores) en formato Markdown o JSON.
- Modo de razonamiento conmutable mediante etiquetas think (thinking mode y modo directo).
- Procesamiento de contexto largo de hasta ~131.000 tokens, adecuado para artículos completos con figuras, tablas y apéndices.
- Generación de resúmenes científicos reproducibles con densidad factual y trazabilidad de cifras.
- Soporte de conversación multi-turno mediante chat template.
- Capacidades multilingües limitadas al inglés.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso

- Revisión sistemática de literatura: el modelo clasifica automáticamente lotes de PDFs o abstracts como científicos o no científicos y extrae campos clave, aprovechando su ventana de ~131K tokens para procesar artículos completos de una sola pasada.
- Extracción de metadatos para bases de datos bibliográficas: genera salidas estructuradas en Markdown con tamaños de muestra, métricas, intervalos de confianza y p-valores, lo que permite poblar repositorios de investigación de forma semiautomática.
- Destilación de artículos para boletines internos: produce resúmenes de ~2.000 palabras con secciones normalizadas (resumen, métodos, resultados, discusión) a partir de textos completos o parciales.
- Filtrado de ruido documental en pipelines de ingestión: descarta recetas, anuncios o noticias no científicas antes de pasarlas a etapas posteriores de procesamiento, reduciendo coste en sistemas RAG.
- Asistencia a revisores y editores: genera borradores de fichas estructuradas que el revisor humano valida, acelerando el triaje inicial de manuscritos.
- Investigación local en estaciones de trabajo Apple Silicon: al estar en formato MLX 4-bit, permite ejecutar el modelo en Macs con memoria unificada sin GPU dedicada, útil para equipos que procesan documentación sensible sin salir del entorno local.
- Extracción de resultados experimentales para meta-análisis: la preservación explícita de cifras y magnitudes absolutas y relativas facilita la consolidación de datos entre estudios.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible corresponden al modelo base y se refieren a su tarea de QA y a la evaluación LLM-as-a-Judge, sin comparativas numéricas completas frente a otros modelos.

| Metrica | Valor |
|---|---|
| Exactitud QA (modelo base) | 71,3% |
| LLM-as-a-Judge (modelo base) | 4,095 / 5,0 |
| Throughput de batch vs. Qwen3-14B | ~2,25x |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio pesa 6,9 GB en 4-bit, por lo que se necesita al menos ~7-8 GB de memoria unificada libre, más overhead de contexto KV; con contextos de 131K tokens el consumo crece de forma notable.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no está pensado para GPUs NVIDIA.
- Cabe en equipos consumer Apple con 16 GB de memoria unificada para contextos moderados; para contextos muy largos se recomienda 32 GB o más.
- Despliegue: mlx-lm (versión 0.32.2 o superior), con soporte nativo de `nemotron_h`; no requiere código remoto.
- No aplica vLLM, llama.cpp, Ollama ni TGI en su forma actual, ya que los pesos están en formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OSSAS-Nemotron-12B-4bit-mlx (este) | 12,3B | ~131K | Apache 2.0 | MLX 4-bit | Especializado en texto científico; solo Apple Silicon |
| inference-net/OSSAS-Nemotron-12B (base) | 12,3B | ~131K | Apache 2.0 | safetensors | Pesos originales sin cuantizar; requiere más memoria |
| Qwen3-14B (hermano OSSAS/Aella) | ~14B | no disponible | no disponible | safetensors | Menor throughput de batch (~2,25x menos) según la model card; mayor exactitud relativa |
| NVIDIA Nemotron-Nano-12B-v2 | ~12B | no disponible | no disponible | safetensors | Modelo upstream sin fine-tune específico para ciencia |

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación en la extracción de cifras: aunque el prompt insiste en preservar valores, el modelo puede inventar métricas ausentes si el texto es ambiguo o incompleto.
- La cuantización 4-bit introduce una pérdida de precisión adicional respecto al modelo base, no cuantificada en la model card.
- La build incluye un system prompt de extracción en Markdown distinto del prompt JSON del repositorio original; los resultados pueden diferir de los reportados para el modelo base si se usa otro prompt.
- Solo es ejecutable en hardware Apple Silicon con MLX; no hay pesos GGUF ni compatibilidad directa con ecosistemas CUDA.
- El contexto efectivo de ~131K tokens requiere memoria considerable; en equipos con 16 GB puede degradarse el rendimiento o fallar en secuencias muy largas.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de NVIDIA Nemotron-Nano-12B-v2 antes de desplegar en producción.
- No se documenta soporte de tool calling, por lo que no es adecuado para pipelines agénticos que dependan de function calling.
- El repositorio tiene muy pocas descargas (52) y ningún like en el momento de la consulta; no hay validación comunitaria amplia de esta conversión concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leonsarmiento/OSSAS-Nemotron-12B-4bit-mlx
- Modelo base: https://huggingface.co/inference-net/OSSAS-Nemotron-12B
- Build relacionada (Aella Qwen3-14B MLX): https://huggingface.co/leonsarmiento/Aella-Qwen3-14B-8bit-mlx
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Documentación de MLX: https://ml-explore.github.io/mlx/
