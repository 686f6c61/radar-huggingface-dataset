# FINAL-Bench/Darwin-35B-A3B-Opus

## Resumen

Darwin-35B-A3B-Opus es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por FINAL-Bench, construido sobre la arquitectura Qwen3.5 y distribuido bajo licencia Apache 2.0. Con 35.951.822.704 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, el modelo emplea un esquema de enrutamiento top-8 sobre 256 expertos, lo que le permite mantener un coste de inferencia cercano al de un modelo denso de 3B mientras conserva la capacidad de representación de un modelo de 35B. Su pipeline es image-text-to-text, por lo que acepta entradas de imagen y texto.

El modelo no se entrena desde cero: es el resultado de un proceso de fusión evolutiva por capas (evolutionary merge, layer-wise merge) entre modelos padre, guiado por un procedimiento de diagnóstico denominado Model MRI que perfila la activación de expertos y la importancia de cada capa. Incluye técnicas de revivificación de expertos muertos (dead-expert revival) y validación estructural post-fusión (health check). Según la model card, el modelo padre alcanza un 84,2 % en GPQA Diamond y el modelo madre un 85,0 %, mientras que Darwin-35B-A3B-Opus reporta un 90,0 % en GPQA Diamond y un 85,0 % en MMMLU.

Su relevancia actual radica en la combinación de tres factores: contexto largo de 262.000 tokens, soporte multimodal y multilingüe (201 idiomas declarados, con etiquetas para en, zh, ko, ja, de, fr, es, ru y ar), y un rendimiento en razonamiento avanzado que, según los datos del autor, supera a sus progenitores. Todo ello bajo licencia Apache 2.0, lo que facilita su adopción comercial. El modelo está etiquetado con capacidades de tool calling, agentes de código y modo de razonamiento con etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) basada en Qwen3.5, con enrutamiento top-8 sobre 256 expertos |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3.000 millones (denominacion A3B) |
| Longitud de contexto | 262.000 tokens (262K) |
| Tipos de cuantizacion | GGUF Q8 oficial disponible; GGUF de terceros (bartowski); cuantizaciones adicionales no detalladas |
| Idiomas soportados | 201 idiomas declarados; etiquetas para en, zh, ko, ja, de, fr, es, ru, ar y multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF (Q8 oficial y builds de terceros) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos: 256 expertos por bloque con enrutamiento top-8, lo que da una ratio de activación de aproximadamente el 3 % de los expertos por token y explica la diferencia entre los 35,95B parámetros totales y los ~3B activos. El modelo es multimodal (image-text-to-text), por lo que incorpora un codificador visual además del tronco de lenguaje. El contexto máximo es de 262.000 tokens.

El entrenamiento no parte de pesos aleatorios: el modelo se obtiene mediante una fusión evolutiva por capas entre modelos padre. El procedimiento, descrito en la model card, se apoya en un diagnóstico previo llamado Model MRI, que mide por capa la frecuencia de activación de expertos, la entropía de enrutamiento (rango saludable declarado de 3,0 a 4,5 bits para top-8 sobre 256 expertos) y la distancia coseno de sondas. Las capas con alta proporción de expertos muertos (frecuencia de activación inferior al 5 %) reciben mayor peso del donante, mientras que las capas sanas conservan el peso del receptor. Tras la fusión se aplica un health check capa a capa comparando el hijo con ambos progenitores para detectar interferencias o pérdida de función. La model card menciona también destilación desde Claude Opus como parte del linaje (etiqueta distillation y sufijo Opus), si bien no se detallan el número de tokens de entrenamiento ni la composición exacta del dataset. No se especifica si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento avanzado con modo de pensamiento (chain-of-thought, etiquetas think).
- Razonamiento multimodal: acepta imágenes y texto combinados (pipeline image-text-to-text).
- Generación y razonamiento de código, con etiqueta específica de coding agent.
- Tool calling y function calling, orientado a integración en agentes.
- Razonamiento multi-paso y flujos de agente.
- Capacidades multilingües amplias: 201 idiomas declarados, con soporte explícito para inglés, chino, coreano, japonés, alemán, francés, español, ruso y árabe.
- Contexto largo de 262K tokens para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades matemáticas y de razonamiento científico (evaluado en GPQA Diamond).

## Casos de uso

- Razonamiento científico y técnico asistido: el modelo puede resolver preguntas de nivel posgrado en física, química y biología gracias a su rendimiento declarado del 90,0 % en GPQA Diamond, adecuado para herramientas de apoyo a investigadores.
- Agentes de código autónomos: con soporte de tool calling y contexto de 262K, puede mantener el estado de un repositorio completo y encadenar llamadas a herramientas en pipelines de CI/CD.
- Análisis de documentos largos con imágenes: informes técnicos, patentes o papers con figuras, aprovechando la ventana de 262K y la entrada multimodal.
- Atención al cliente multilingüe: cubre conversaciones multi-turno en los idiomas declarados (español, inglés, alemán, árabe, etc.) sin cambiar de modelo.
- Extracción de información estructurada de capturas y formularios: al ser image-text-to-text, puede transcribir y razonar sobre imágenes de documentos.
- Asistente de razonamiento con modo de pensamiento para tareas de planificación y verificación paso a paso.
- Despliegue en entornos con recursos limitados: al activar solo ~3B parámetros, el coste por token es bajo frente a un denso de 35B, lo que permite servir la variante GGUF Q8 en hardware modesto.

## Benchmarks y rendimiento

Datos publicados en la model card (no verificados de forma independiente):

| Benchmark | Darwin-35B-A3B-Opus | Padre | Madre |
|---|---|---|---|
| GPQA Diamond | 90,0 % | 84,2 % | 85,0 % |
| MMMLU | 85,0 % | no disponible | no disponible |

La model card cita además una velocidad de 147,8 tok/s, sin especificar el hardware empleado. No se han publicado en la información disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 72 GB solo para pesos, por lo que requiere múltiples GPU (2× A100 80 GB o 2× H100 80 GB) o una GPU de 80 GB con cuantización.
- VRAM en GGUF Q8: el build POCKET de la familia se distribuye en un único archivo de 37,9 GB, lo que permite ejecución en una sola GPU de 48 GB o en CPU con suficiente RAM.
- Cuantizaciones de 4 bits (builds de terceros como bartowski) reducen el peso a unos 18-20 GB, viables en una RTX 4090 de 24 GB.
- Despliegue: transformers, llama.cpp (sin fork, según la model card), vLLM y TGI no confirmados explícitamente; hay una demo en CPU y builds GGUF oficiales.
- Throughput declarado: 147,8 tok/s (hardware no especificado).
- La familia POCKET permite ejecución en iPhone y en CPU sin GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Darwin-35B-A3B-Opus | 35,95B | ~3B | 262K | Apache 2.0 | Multimodal, GPQA 90,0 % |
| Qwen3.5 (base) | no disponible | no disponible | no disponible | no disponible | Arquitectura de referencia del modelo |
| Darwin-31B-Opus | 31B | no disponible | no disponible | Apache 2.0 | Mismo autor, generación anterior |
| Darwin-9B-Opus | 9B | no disponible | no disponible | Apache 2.0 | Mismo autor, menor tamaño |

No se dispone en la información proporcionada de datos de benchmarks de los modelos comparables para establecer una comparación cuantitativa completa.

## Limitaciones y advertencias

- Los benchmarks proceden exclusivamente de la model card del autor; no se han verificado de forma independiente.
- Al ser una fusión de modelos, puede heredar sesgos de los progenitores y de los datos de destilación (incluida la destilación desde Claude Opus, cuyos términos de uso conviene revisar).
- Riesgo de alucinación inherente a los modelos generativos, especialmente en modo de razonamiento largo.
- El soporte de 201 idiomas está declarado pero no se aportan métricas por idioma; el rendimiento en idiomas distintos del inglés y el chino puede ser inferior.
- Aunque la licencia es Apache 2.0, el linaje de destilación desde un modelo propietario puede plantear dudas legales en uso comercial; conviene asesorarse.
- El contexto de 262K puede degradar la calidad en el extremo de la ventana; no se publican resultados de pruebas de aguja en pajar.
- El modelo está etiquetado como merge evolutivo, no como entrenamiento desde cero, por lo que su comportamiento en dominios fuera de la distribución de los padres es incierto.
- La velocidad de 147,8 tok/s no especifica hardware ni cuantización, por lo que no es directamente comparable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-35B-A3B-Opus
- Demo (Space): https://huggingface.co/spaces/FINAL-Bench/Darwin-35B-A3B-Opus
- GGUF Q8 oficial: https://huggingface.co/FINAL-Bench/Darwin-35B-A3B-Opus-Q8-GGUF
- GGUF de bartowski: https://huggingface.co/bartowski/FINAL-Bench_Darwin-35B-A3B-Opus-GGUF
- Leaderboard FINAL Bench: https://huggingface.co/spaces/FINAL-Bench/Leaderboard
- Leaderboard ALL Bench: https://huggingface.co/spaces/FINAL-Bench/all-bench-leaderboard
- Modelo relacionado Darwin-31B-Opus: https://huggingface.co/FINAL-Bench/Darwin-31B-Opus
- Modelo relacionado Darwin-9B-Opus: https://huggingface.co/FINAL-Bench/Darwin-9B-Opus
- Modelo relacionado Darwin-4B-Opus: https://huggingface.co/FINAL-Bench/Darwin-4B-Opus
- Build POCKET (GGUF único): https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight
- Demo CPU: https://huggingface.co/spaces/FINAL-Bench/POCKET-35B-CPU
- Paper referenciado (arXiv): arxiv:2605.14386
