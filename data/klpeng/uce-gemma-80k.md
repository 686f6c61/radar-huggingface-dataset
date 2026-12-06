# klpeng/uce-gemma-80k

## Resumen

UCE Gemma (Universal Concept Encoder) es un modelo de codificación de texto desarrollado por el usuario klpeng que transforma cualquier texto de entrada en puntuaciones de activación para 80.513 conceptos nombrados. No es un modelo generativo: su función es mapear documentos a un espacio interpretable de conceptos, lo que lo convierte en una herramienta orientada a interpretabilidad y análisis semántico más que a generación de texto. Se construye mediante fine-tuning sobre google/embeddinggemma-2, un modelo de embeddings de la familia Gemma.

El modelo resuelve el problema de obtener representaciones textuales directamente legibles por humanos: en lugar de vectores densos opacos, produce una matriz dispersa de puntuaciones sigmoideas sobre un diccionario fijo de conceptos, reteniendo los 128 conceptos con mayor activación por texto. Esto facilita tareas de enriquecimiento conceptual, auditoría semántica y análisis de corpus sin necesidad de entrenar clasificadores ad hoc.

Es relevante porque combina la base de un encoder moderno (EmbeddingGemma) con un diccionario de conceptos derivado de un corpus Gemini previo (Gemini UCD), ofreciendo una interfaz programática sencilla (`UCEGemma`, `UCEGemmaEncoder`) y metadatos de prevalencia para interpretar las activaciones. El repositorio ocupa 0,9 GB y admite entradas de hasta 8.192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (fine-tuning de google/embeddinggemma-2) con cabeza de proyección a 80.513 conceptos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (incluyendo el prompt de documento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-2 y se ajusta para producir una matriz dispersa de forma `(n_textos, 80513)` con puntuaciones sigmoideas, conservando los 128 conceptos de mayor puntuación por texto. La salida no son probabilidades calibradas, sino scores sigmoideos. El diccionario de conceptos (`concept_dict`) es un `dict[int, dict]` con etiquetas y, opcionalmente, métricas de fidelidad (`f1`, `precision`, `recall`) cuando están disponibles.

El diccionario y las prevalencias base provienen del repositorio Gemini UCD (klpeng/gemini-ucd-80k), calculadas sobre 89.827.558 filas de corpus Gemini (incluyendo duplicados) usando el encoder histórico de 131.072 características con selección top-128 global, posteriormente restringido y remapeado a los 80.513 IDs de concepto actuales. Estas prevalencias son líneas base heurísticas del profesor Gemini, no medidas sobre las salidas de UCE Gemma. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Codificación de texto a puntuaciones sobre 80.513 conceptos nombrados, con retención de los 128 conceptos más activados por texto.
- Explicabilidad: el método `explain()` devuelve `concept_id`, `label` y `activation` para los conceptos principales.
- Procesamiento por lotes: acepta una lista de cadenas y devuelve una matriz dispersa por texto.
- Contexto largo de hasta 8.192 tokens, incluyendo el prompt de documento.
- Consulta de prevalencias base por concepto (`get_prevalence`) y enriquecimiento opcional de explicaciones (`include_prevalence=True`).
- Carga de diccionario sin pesos (`load_concept_dict`) para reutilizar metadatos junto a activaciones cacheadas.
- Ejecución en CPU o CUDA (`device="cpu"` o `"cuda"`).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Análisis de corpus y etiquetado conceptual: codificar grandes volúmenes de documentos y obtener los conceptos dominantes de cada uno para construir índices temáticos o taxonomías sin entrenar clasificadores supervisados.
- Auditoría de contenido y moderación semántica: detectar la presencia de conceptos sensibles en textos mediante umbrales sobre las activaciones, apoyándose en las prevalencias base para estimar si una activación es anómala.
- Búsqueda y recuperación interpretable: usar las activaciones conceptuales como señal complementaria a embeddings densos para filtrar o reordenar resultados con criterios legibles por humanos.
- Investigación en interpretabilidad: estudiar qué conceptos activa un texto y comparar la fidelidad del encoder frente a las líneas base del profesor Gemini, usando las métricas de fidelidad del diccionario.
- Enriquecimiento de datasets para ML: generar etiquetas conceptuales débiles sobre textos no etiquetados y usarlas como features en pipelines posteriores, con contexto de hasta 8.192 tokens para documentos largos.
- Monitorización de tendencias en medios: procesar titulares y artículos por lotes para cuantificar la prevalencia de conceptos a lo largo del tiempo y detectar cambios de cobertura.
- Preprocesado en pipelines de datos: ejecutar en CPU o GPU según disponibilidad y cachear activaciones junto a un commit fijo del Hub para reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,9 GB, por lo que la inferencia en FP16 probablemente quepa en GPUs de consumo, aunque no se documenta la huella exacta.
- GPU recomendadas: no disponibles; el modelo admite `device="cuda"` y `device="cpu"`.
- GPU de consumo: no se confirma compatibilidad concreta con RTX 4090 u otras; por el tamaño del repo es plausible, pero no está documentado.
- Despliegue: módulos Python propios (`uce_gemma.py`, `concept_metadata.py`) descargados vía `hf download`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UCE Gemma 80k | Encoder de conceptos (fine-tune de embeddinggemma-2) | 8.192 tokens | Matriz dispersa de 80.513 conceptos | no disponible | Hugging Face (klpeng/uce-gemma-80k) |
| google/embeddinggemma-2 | Encoder de embeddings | no disponible | Vectores densos | no disponible | Hugging Face (modelo base) |
| Gemini UCD 80k | Diccionario de conceptos derivado de Gemini | no aplica | Conceptos y prevalencias base | no disponible | Hugging Face (klpeng/gemini-ucd-80k) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Las puntuaciones son sigmoideas y no probabilidades calibradas; no deben interpretarse como confianza directa.
- Solo se retienen los 128 conceptos con mayor puntuación por texto, por lo que conceptos con activación moderada pueden quedar fuera de la salida.
- Las prevalencias base provienen del corpus Gemini histórico y no miden las salidas de UCE Gemma; los umbrales se aplican a activaciones Gemini, no a los scores sigmoideos de este modelo.
- El diccionario de conceptos está fijado a 80.513 IDs; no cubre conceptos fuera de esa lista.
- No se documentan idiomas soportados ni sesgos conocidos; el comportamiento multilingüe es incierto.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- No es un modelo generativo: no sirve para chat, código, matemáticas ni razonamiento de múltiples pasos.
- Para reproducibilidad se recomienda fijar el commit del Hub (`revision`) tanto en los pesos como en el diccionario y las activaciones cacheadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/klpeng/uce-gemma-80k
- Repositorio de diccionario y prevalencias base: https://huggingface.co/klpeng/gemini-ucd-80k
- Modelo base: https://huggingface.co/google/embeddinggemma-2
