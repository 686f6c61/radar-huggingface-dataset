# laolida-w/GAR-v2-2B

## Resumen

GAR-v2-2B es un modelo multimodal de tipo image-text-to-text desarrollado por el autor laolida-w (proyecto vinculado a MSALab-PKU), presentado en el trabajo *Grasp Any Region v2: Generalist Multimodal Region Experts at Scale*. El modelo está especializado en la comprensión de regiones de imagen: recibe una imagen junto con máscaras binarias y un prompt que referencia dichas regiones mediante marcadores como `<Prompt0>`, y genera texto descriptivo o respuestas sobre esas zonas concretas. Resuelve el problema del razonamiento localizado sobre partes específicas de una imagen, una tarea relevante para aplicaciones de inspección visual, robótica o análisis documental.

El modelo parte del backbone Qwen3.5-2B al que se le incorporan dos componentes propios: un módulo de embedding de máscaras como prompt (Mask Prompt Embedding) y un mecanismo de reproducción de características alineadas a regiones de interés (RoI-Aligned Feature Replay) con rejilla de 16×16. Con 2.214.328.128 parámetros totales y un repositorio de 4,4 GB en formato safetensors, es un modelo compacto que puede ejecutarse en hardware de gama alta de consumo.

La relevancia actual del modelo radica en su enfoque de "expertos de región" generalistas: en lugar de entrenar un modelo específico por tarea, GAR-v2 busca que un único checkpoint maneje comprensión y descripción de regiones arbitrarias. No obstante, la propia model card reporta una caída media de 26,6 puntos en el agregado de 11 benchmarks generales respecto a la base, lo que indica un compromiso entre especialización regional y capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3.5-2B con Mask Prompt Embedding y RoI-Aligned Feature Replay 16×16 |
| Parametros totales | 2.214.328.128 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (runtime propio `gar_runtime`, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

GAR-v2-2B se construye sobre el backbone Qwen3.5-2B, un transformer de 2B parámetros. Sobre él se añaden dos innovaciones técnicas: un módulo de Mask Prompt Embedding que convierte las máscaras binarias de entrada en embeddings que se inyectan como tokens de prompt (referenciados en el texto mediante marcadores `<Prompt0>`, `<Prompt1>`, etc.), y un mecanismo de RoI-Aligned Feature Replay con rejilla de 16×16 que reproduce características visuales alineadas a las regiones de interés, de modo que el modelo mantiene información espacial precisa de cada máscara.

El modelo se distribuye como un checkpoint autocontenido que incluye su propio runtime (`gar_runtime: gar_model.GARModel`), cargable mediante la clase `GARHF` o el plugin `vllm_gar_qwen35`, y no a través de `AutoModel` genérico. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La innovación principal es el tratamiento de las regiones como prompts explícitos, lo que permite razonamiento localizado sin necesidad de arquitecturas específicas por tarea.

## Capacidades

- Generación de texto condicionada a regiones de imagen: responde preguntas sobre zonas delimitadas por máscaras binarias.
- Descripción detallada de regiones (capacidad evaluada en el benchmark GAR-Cap, con 74,0).
- Comprensión visual de regiones (GAR-VQA, con 74,5).
- Razonamiento visual multi-región mediante marcadores `<Prompt0>`, `<Prompt1>`, etc.
- Capacidades de descripción densa y captioning localizado (evaluadas en DLC-Bench, ParaDLC y MDVP Macro).
- Soporte de conversación multi-turno (tag `conversational`).
- Integración con vLLM mediante el plugin `vllm_gar_qwen35`.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento (thinking mode), visión o audio adicionales: no disponible.

## Casos de uso

- Inspección visual industrial: el modelo recibe una imagen de una pieza y máscaras que delimitan zonas concretas, y genera descripciones o diagnósticos de cada región, aprovechando su capacidad de comprensión regional (GAR-VQA 74,5).
- Análisis de documentos y formularios: se delimitan con máscaras los campos de un formulario escaneado y el modelo responde sobre el contenido de cada campo, útil para extracción y validación.
- Asistencia en robótica manipulativa: dado un frame de cámara y la máscara del objeto a manipular, el modelo describe el objeto y su estado, alimentando la planificación de agarre.
- Accesibilidad y descripción de imágenes: se generan descripciones detalladas de partes específicas de una imagen para usuarios con discapacidad visual, con la ventaja de poder enfocar la descripción en la región de interés.
- Análisis médico o científico asistido: delimitación de regiones de interés en imágenes (lesiones, cultivos, muestras) y generación de descripciones textuales de cada zona, siempre como apoyo y no como diagnóstico autónomo.
- Moderación de contenido visual: se aplican máscaras a regiones sospechosas y el modelo describe su contenido para revisión humana.
- Evaluación de calidad en e-commerce: descripción de productos y defectos en regiones concretas de fotografías de catálogo, con integración en pipelines mediante vLLM.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Benchmark | GAR-v2-2B |
|---|---|
| GAR-VQA | 74,5 |
| GAR-Cap | 74,0 |
| DLC-Bench | 68,0 |
| ParaDLC | 57,8 |
| Ferret-Bench | 43,7 |
| MDVP Macro | 109,8 |
| 11-General Avg. (Δ Base) | 48,1 (−26,6) |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (safetensors, ~4,4 GB de pesos): en torno a 6-8 GB, dependiendo de la longitud de contexto y del número de máscaras.
- GPU recomendadas: A100 o H100 para despliegues de producción con vLLM; RTX 4090 o RTX 3090 para desarrollo.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más de VRAM (RTX 3060 Ti/4060 Ti en adelante), aunque el dato exacto no está confirmado en la información disponible.
- Opciones de despliegue: runtime propio `gar_runtime` mediante la clase `GARHF` o el plugin `vllm_gar_qwen35`; no es compatible con `AutoModel` genérico ni se documenta soporte de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni especificaciones de modelos comparables de la misma categoría (comprensión regional multimodal). Se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GAR-v2-2B | 2,21B | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card reporta una caída media de 26,6 puntos en el agregado de 11 benchmarks generales respecto a la base Qwen3.5-2B, por lo que el modelo pierde capacidades generales en favor de la especialización regional.
- Requiere runtime propio (`gar_runtime`) y `trust_remote_code=True`; no funciona con `AutoModel` genérico, lo que complica la integración estándar.
- El formato de entrada exige máscaras binarias alineadas con la imagen y marcadores `<Prompt0>` en el prompt; un uso incorrecto de estos marcadores puede degradar la salida.
- Riesgo de alucinación inherente a los modelos generativos, especialmente al describir regiones ambiguas o de baja resolución.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingüe.
- Longitud de contexto: no disponible, lo que limita la planificación de despliegues con entradas largas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del backbone Qwen3.5 subyacente.
- El modelo tiene un volumen de descargas bajo (86) y ningún "like", lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/laolida-w/GAR-v2-2B
- Página del proyecto: https://msalab-pku.github.io/projects/Grasp-Any-Region-v2/
- Paper (arXiv): https://arxiv.org/abs/2612.03255
- Colección en Hugging Face: https://huggingface.co/collections/laolida-w/grasp-any-region-v2-6b002a71be1352a0fb2ccbd4
