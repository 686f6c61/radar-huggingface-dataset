# almoonysl/SdLIP-256px-Qwen3-2B-SI

## Resumen

SdLIP-256px-Qwen3-2B-SI es un modelo multimodal de tipo image-text-to-text desarrollado por el grupo de investigación de la Universidad de Hong Kong (HKU) bajo el proyecto SdLIP (Side-Decoupled Language-Image Pre-Training). El modelo combina un codificador visual SdLIP con el modelo de lenguaje Qwen3 de 2B parámetros, y ha sido específicamente ajustado sobre el conjunto de datos SenseNova-SI-8M para tareas de inteligencia espacial. Cuenta con 2.341.197.824 parámetros totales y se distribuye bajo licencia Apache 2.0.

La innovación principal de SdLIP reside en su codificador visual, que desacopla la representación visual en dos vías de tokens: tokens "composer" para información semántica (el "qué") y tokens "patch" para información espacial (el "dónde"). Esta separación busca mejorar la comprensión de relaciones espaciales en imágenes, un área donde los modelos multimodales convencionales suelen rendir por debajo de lo esperado.

El modelo es relevante en el contexto actual de investigación en razonamiento espacial multimodal, ya que logra resultados competitivos frente a modelos significativamente más grandes en benchmarks como VSI-Bench, MindCube y ViewSpatial, a pesar de contar con solo 2B parámetros. Está diseñado para generación de texto e image-text-to-text, con soporte para conversación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador visual SdLIP + LLM Qwen3-2B) |
| Parametros totales | 2.341.197.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal compuesta por un codificador visual SdLIP congelado y un modelo de lenguaje Qwen3 de 2B parámetros. El codificador visual SdLIP introduce una innovación denominada "side-decoupled" que separa la representación visual en dos flujos de tokens: tokens composer, orientados a capturar información semántica ("qué" se ve), y tokens patch, orientados a preservar información espacial ("dónde" se ubica). Esta doble vía busca dotar al modelo de una comprensión espacial más rica que la que ofrecen los codificadores visuales convencionales.

El ajuste específico de esta variante (-SI) se realizó sobre el conjunto de datos SenseNova-SI-8M, orientado a inteligencia espacial. No se dispone de información detallada sobre el número total de tokens de entrenamiento, la composición exacta del dataset más allá de SenseNova-SI-8M, ni sobre el uso de técnicas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Generación de texto e image-text-to-text: el modelo procesa imágenes y texto para producir respuestas textuales.
- Razonamiento espacial: capacidad destacada y objetivo principal del ajuste, evaluada en benchmarks como VSI-Bench, 3DSRBench, EmbSpatial, MMSI, MindCube, ViewSpatial, BLINK y SITE.
- Comprensión visual semántica y espacial: gracias al codificador SdLIP con tokens composer (semántica) y patch (espacial).
- Conversación multi-turno: el tag "conversational" indica soporte para diálogo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): visión confirmada; audio y thinking mode no disponibles.

## Casos de uso

- Robótica y navegación asistida: el modelo puede interpretar escenas visuales y razonar sobre relaciones espaciales entre objetos, lo que resulta adecuado para tareas de planificación de movimiento o comprensión de entornos, gracias a su ajuste específico en inteligencia espacial.
- Análisis de imágenes médicas o técnicas: la separación entre información semántica y espacial permite describir hallazgos y su localización en la imagen, útil en entornos donde importa tanto el "qué" como el "dónde".
- Asistentes de accesibilidad visual: descripción de escenas para personas con discapacidad visual, detallando no solo los objetos presentes sino su posición relativa y disposición espacial.
- Verificación de montaje o inspección industrial: el modelo puede evaluar si los componentes de una imagen están correctamente posicionados, apoyándose en su capacidad de razonamiento espacial (evaluada en ViewSpatial y MindCube).
- Investigación en visión por computador: como checkpoint de referencia para experimentos sobre representaciones visuales desacopladas y razonamiento espacial, dado su rendimiento en benchmarks especializados.
- Sistemas de preguntas y respuestas sobre imágenes: integración en pipelines de VQA donde se requiera responder preguntas que impliquen localización y relaciones espaciales entre elementos.
- Educación y entrenamiento: generación de explicaciones sobre diagramas, mapas o figuras geométricas, aprovechando la comprensión de disposición espacial.

## Benchmarks y rendimiento

Resultados de inteligencia espacial publicados en la model card:

| Benchmark | SdLIP-2B | SenseNova-SI-Qwen3-VL-8B | Cambrian-S-7B |
|---|---:|---:|---:|
| VSI-Bench | 67.4 | 64.8 | 62.9 |
| 3DSRBench | 51.0 | 53.2 | 45.0 |
| EmbSpatial | 66.1 | 72.5 | 72.8 |
| MMSI | 34.9 | 38.1 | 27.1 |
| MindCube | 93.9 | 73.8 | 37.9 |
| ViewSpatial | 56.3 | 51.2 | 41.3 |
| BLINK | 46.0 | 61.9 | 37.9 |
| SITE | 47.7 | 49.6 | 36.1 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2.341 millones de parámetros, en precisión FP16 se requieren aproximadamente 4,7 GB solo para los pesos; en cuantización de 8 bits, unos 2,4 GB; en 4 bits, unos 1,2 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: una GPU consumer con 8 GB o más de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070) debería poder ejecutar el modelo en FP16; para mayor comodidad, GPUs con 16 GB o más (RTX 4080, RTX 4090) o profesionales como A100/H100.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de GPUs con 8 GB o más en FP16, y en GPUs con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (librería declarada); compatibilidad con endpoints. No se confirma soporte explícito de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | VSI-Bench | MindCube | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SdLIP-256px-Qwen3-2B-SI | 2,34B | no disponible | 67.4 | 93.9 | Apache 2.0 | Hugging Face |
| SenseNova-SI-Qwen3-VL-8B | 8B (aprox.) | no disponible | 64.8 | 73.8 | no disponible | no disponible |
| Cambrian-S-7B | 7B (aprox.) | no disponible | 62.9 | 37.9 | no disponible | no disponible |

El modelo destaca por obtener resultados competitivos o superiores en varios benchmarks espaciales con un tamaño mucho menor que sus comparadores, aunque queda por detrás en EmbSpatial, MMSI y BLINK.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; como modelo entrenado sobre datasets visuales, puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: inherente a los modelos de lenguaje y multimodales; no se cuantifica en la model card.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles, lo que impide evaluar su idoneidad para textos largos o entornos multilingües.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con atribución y sin garantías; conviene revisar los términos exactos.
- Caveats para producción: el modelo tiene un número muy bajo de descargas (33) y likes (3), lo que sugiere poca validación comunitaria; está orientado específicamente a inteligencia espacial, por lo que su rendimiento en tareas generales de texto puede ser limitado; no se dispone de información sobre cuantizaciones oficiales ni soporte de frameworks de despliegue de alto rendimiento.
- El ajuste se realizó sobre SenseNova-SI-8M, un dataset específico de inteligencia espacial; el rendimiento fuera de ese dominio no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/almoonysl/SdLIP-256px-Qwen3-2B-SI
- Paper (arXiv): https://arxiv.org/abs/2612.02243
- Página del proyecto: https://almoonysl.github.io/projects/sdlip
- Repositorio de código: https://github.com/hku-sail/SdLIP
- Colección de modelos SdLIP: https://huggingface.co/almoonysl/collections
