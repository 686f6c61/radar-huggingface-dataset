# hypervolve-ai/Samara-4B

## Resumen
Samara-4B es un checkpoint multimodal de 4.547 millones de parámetros desarrollado por hypervolve-ai mediante un proceso que sus autores denominan M-RSI (Recursive Self-Improvement Through Meta-Research), en el que un agente "Researcher" selecciona datos, ajusta hiperparámetros, fusiona checkpoints y evalúa resultados de forma autónoma. El modelo está orientado a la toma de decisiones: responde varias preguntas sobre un mismo texto o imagen en una única pasada hacia adelante, eligiendo entre opciones, asignando valoraciones y devolviendo cajas delimitadoras (bounding boxes).

El checkpoint liberado procede de 26 líneas experimentales y 96 checkpoints congelados, con un coste acumulado de 1.427,87 horas de GPU. Según la model card, Samara-4B completó todas las peticiones de la versión pública v0.3 del Decision Index, con 70,04 en texto y 78,22 en visión (paneles Public). La relevancia del modelo reside en su enfoque de "decisión multimodal" con cabezas compartidas sobre un mismo backbone, así como en la metodología de descubrimiento automatizado de recetas de entrenamiento.

La información disponible no detalla la arquitectura interna, los idiomas soportados ni la licencia, por lo que estos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (backbone transformer multimodal con cabezas de decisión y grounding compartidas, segun la model card) |
| Parametros totales | 4.547.291.949 (4,55 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors |
| Libreria | transformers (requiere custom_code) |
| Pipeline declarado | feature-extraction |
| Tamano del repositorio | 9,2 GB |
| Descargas (a 2026-12-31) | 179 |
| Likes | 2 |
| Fecha de creacion | 2026-12-03 |
| Fecha de actualizacion | 2026-12-31 |

## Arquitectura y entrenamiento
La model card indica que el modelo comparte un backbone entre las cabezas de decisión y de grounding, y que responde múltiples preguntas sobre el mismo texto o imagen en una sola pasada hacia adelante. No se especifica el tipo exacto de arquitectura, el mecanismo de atención ni la longitud de contexto entrenada. El tag `custom-code` y la dependencia de `trust_remote_code` sugiere que la implementación no es estándar de transformers.

El entrenamiento se realizó dentro del marco M-RSI: un agente "Researcher" ajustó el balance entre decisiones de texto, VQA y localización, seleccionó checkpoints padre, probó calendarios de entrenamiento y fusionó ramas complementarias. Se emplearon 1.427,87 horas de GPU acumuladas y la etapa final usó 512 actualizaciones del optimizador con 2.048 presentaciones de ejemplos. Los autores documentan solapamiento con el conjunto Decision Index Public: 424 peticiones de texto y 453 de visión con coincidencia exacta a nivel de entrada, excluyendo checkpoints ancestrales, coincidencias parciales y cuasi-duplicados. No se documentan detalles sobre número total de tokens, composición del dataset ni fases de RLHF o DPO.

## Capacidades
- Toma de decisiones multimodal: elección entre opciones, asignación de valoraciones y respuesta a varias preguntas por entrada.
- Grounding visual: devolución de cajas delimitadoras sobre imágenes.
- Preguntas y respuestas sobre vídeo y texto en un mismo modelo (según los demos de la model card).
- Procesamiento de documentos e imágenes con respuestas estructuradas.
- Evaluaciones complementarias de detección y OCR usadas durante el desarrollo para detectar regresiones.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento (etiquetas think): no disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente; la orientación es de decisión en una pasada.

## Casos de uso
- Triage automático de imágenes médicas o industriales: el modelo devuelve bounding boxes y valoraciones sobre una misma imagen en una sola pasada, lo que simplifica pipelines de detección con decisión integrada.
- Filtrado y clasificación de documentos: para cada documento, elegir categoría, asignar rating de calidad y localizar regiones de interés (por ejemplo, firmas o sellos) sin múltiples llamadas.
- Control de calidad en inspección visual: en una línea de producción, decidir si una pieza es aceptable o rechazable y localizar el defecto con bounding box.
- Análisis de vídeo para edición: seleccionar tomas relevantes, definir puntos de recorte y asignar clips a una línea de tiempo, como en el demo Video Cut.
- Agentes para juegos o entornos simulados: decidir acciones (atacar, esquivar, recuperarse) a partir del estado visual del juego, como en Boomerang Arena.
- Anonimización o redacción: detectar visualmente información sensible (matrículas, rostros) y devolver bounding boxes para aplicar reducción posterior.
- Evaluación de modelos y datasets: el propio modelo puede usarse como juez multimodal con Decision Index, devolviendo opciones y valoraciones sobre pares de respuestas o imágenes.
- Automatización de formularios y verificaciones ("Filing Check", "Live Decision Desk"): aplicar decisiones sobre documentos escaneados en una sola pasada.

## Benchmarks y rendimiento
Los únicos datos de benchmarks publicados en la información disponible son del Decision Index:

| Samara-4B | Public v0.3 | Peticiones completadas |
|---|---:|---:|
| Texto | 70,04 | 140.178 / 140.178 |
| Visión | 78,22 | 12.210 / 12.210 |

| Checkpoint (Decision Index 0.4.1 Full) | Texto Full | Visión Full |
|---|---:|---:|
| Willow-4B | 55,84 | 69,06 |
| Linden-4B | 56,27 | 68,87 |

Los resultados Public y Full corresponden a conjuntos de evaluación distintos y no son directamente comparables. En el branch interno de desarrollo con la mitad del panel Public se registraron Texto 69,80–69,91 y Visión 77,10–77,47 según la variante. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con 4,55 mil millones de parámetros, en fp16 serían aproximadamente 9–10 GB; en cuantización de 8 bits, unos 5 GB; en 4 bits, unos 3 GB (estimaciones basadas en el tamaño de parámetros, no en especificaciones del autor).
- GPU recomendadas: A100 40 GB o H100 para inferencia en fp16 con mayor paralelismo; L40S o RTX 6000 Ada para despliegues con contexto medio; no se documenta el uso de contextos extensos ni requisitos específicos.
- GPU de consumo: cabe en RTX 4090 (24 GB) en fp16 y holgadamente en RTX 4080 o 4070 con cuantización de 8 o 4 bits, siempre que la implementación custom-code sea compatible con los formatos convertidos.
- Opciones de despliegue: la model card cita explícitamente `transformers` con `custom_code`. No se documentan soportes para vLLM, llama.cpp, Ollama, TGI ni formatos GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.
- Coste de entrenamiento de referencia: 1.427,87 horas de GPU acumuladas para el bucle completo de investigación, no por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decision Index Texto | Decision Index Vision | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Samara-4B | 4,55 B | No disponible | 70,04 (Public) | 78,22 (Public) | No disponible | Hugging Face (safetensors, custom code) |
| Willow-4B | No disponible (etiqueta 4B) | No disponible | 55,84 (Full 0.4.1) | 69,06 (Full 0.4.1) | No disponible | Hugging Face (hypervolve-ai) |
| Linden-4B | No disponible (etiqueta 4B) | No disponible | 56,27 (Full 0.4.1) | 68,87 (Full 0.4.1) | No disponible | Hugging Face (hypervolve-ai) |

Comparativas frente a modelos de otras familias (por ejemplo, Qwen2.5-VL o Llama 3.2 Vision de tamaño similar) no disponibles en la información proporcionada. Las puntuaciones de Samara-4B son sobre Public v0.3, mientras que Willow y Linden son sobre Full 0.4.1, por lo que la tabla refleja categorías de evaluación distintas.

## Limitaciones y advertencias
- Solapamiento con el conjunto de evaluación: la etapa final de entrenamiento usó 2.048 presentaciones de ejemplos, incluidas muestras de Decision Index Public, con coincidencia exacta en 424 peticiones de texto y 453 de visión. Las puntuaciones Public pueden estar infladas por esta contaminación.
- Sin licencia documentada: no se puede garantizar el uso comercial ni la redistribución; hay que contactar con el autor antes de integrar el modelo en producción.
- Implementación no estándar: `custom_code` obliga a usar `trust_remote_code=True` y revisar el código remoto antes de ejecutarlo.
- Idiomas no documentados: no hay información sobre el soporte multilingüe ni datos de entrenamiento por idioma.
- Contexto desconocido: no se puede garantizar el manejo de documentos o conversaciones extensas.
- Orientado a decisión, no a generación abierta: no está pensado como un LLM generativo general; las tareas de redacción libre, código o matemáticas no están evaluadas.
- Desarrollado de forma automatizada: la receta procede de un agente M-RSI con monitorización humana parcial; la reproducibilidad externa de la receta no está garantizada.
- Riesgo de alucinación: no se han publicado evaluaciones de robustez o calibración; el modelo emite decisiones y cajas, que pueden ser incorrectas sin señal de confianza documentada.
- Sesgos: no hay auditoría de sesgos publicada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hypervolve-ai/Samara-4B
- Sitio del autor: https://hypervolve.ai/
- Blog técnico M-RSI: https://hypervolve.ai/research/m-rsi
- Trayectoria de investigación de Samara-4B: https://hypervolve.ai/research/m-rsi#samara
- Playground interactivo: https://huggingface.co/spaces/hypervolve-ai/Samara-4B-Playground
- Leaderboard Decision Index: https://huggingface.co/spaces/multimodalart/jev-decision-index
- Resultados texto v0.3: https://huggingface.co/spaces/multimodalart/jev-decision-index/blob/283911ef15a51189f1e4d31f7d9dfeba6b45622f/data/v03.json
- Resultados visión: https://huggingface.co/spaces/multimodalart/jev-decision-index/blob/283911ef15a51189f1e4d31f7d9dfeba6b45622f/data/vision.json
- Pull request v0.3 Public submission: https://github.com/apolinario/decision-index/pull/579
- Replay de la trayectoria: https://hypervolve.ai/publication/downstream-evolve/decision-model/release-replay.html
- Demo Boomerang Arena: https://hypervolve.ai/arena/boomerang/
- Checkpoint Willow-4B: https://huggingface.co/hypervolve-ai/Willow-4B
- Checkpoint Linden-4B: https://huggingface.co/hypervolve-ai/Linden-4B
- Video de linaje de candidatos: https://huggingface.co/hypervolve-ai/Samara-4B/resolve/main/media/candidate-lineage-en.mp4?download=true
- Video Boomerang: https://huggingface.co/hypervolve-ai/Samara-4B/resolve/main/media/boomerang-en.mp4?download=true
