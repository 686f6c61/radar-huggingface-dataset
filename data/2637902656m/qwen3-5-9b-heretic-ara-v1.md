# 2637902656M/Qwen3.5-9B-heretic-ara-v1

## Resumen

Qwen3.5-9B-heretic-ara-v1 es una versión "decensored" (abliterated) del modelo multimodal Qwen3.5-9B desarrollado originalmente por el equipo Qwen de Alibaba. El autor del fine-tune, 2637902656M, ha aplicado la técnica de ablation de rango arbitrario (ARA) mediante la herramienta Heretic v2.0.0.dev0 para eliminar los comportamientos de rechazo del modelo original, manteniendo en gran medida sus capacidades generales. El resultado es un modelo de 9.409.813.744 parámetros que acepta entradas de imagen y texto y genera texto, con licencia Apache 2.0.

El modelo base Qwen3.5-9B emplea una arquitectura híbrida que combina Gated Delta Networks (atención lineal) con atención con compuertas, organizada en 32 capas con un diseño de bloques repetidos 8 veces. Incorpora un codificador de visión y soporta de forma nativa 262.144 tokens de contexto, extensible hasta aproximadamente 1.010.000. La variante heretic conserva esa arquitectura y añade la modificación de pesos en las capas 10 a 29 para suprimir las respuestas de rechazo.

La relevancia de esta ficha radica en que documenta un caso de fine-tune de seguridad sobre un modelo multimodal reciente, con parámetros de ablación reproducibles y una métrica explícita de reducción de rechazos (de 100/100 a 2/100) junto con una divergencia KL de 0,0744 respecto al original. Es útil para quienes evalúan modelos sin filtros de contenido para investigación, pero conviene tener presente que el modelo base es muy reciente y que los datos publicados por el autor son escasos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de visión; híbrida Gated DeltaNet + Gated Attention, layout 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no se indica que sea MoE en la información proporcionada) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantización | no disponible (el repo contiene safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | 201 idiomas y dialectos según el modelo base; no se detalla lista específica para esta variante |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

Otros datos técnicos del modelo base: dimensión oculta 4096, embedding de tokens 248.320 (padded), 32 capas, FFN con dimensión intermedia 12.288, Gated DeltaNet con 32 cabezas lineales para V y 16 para QK (dimensión de cabeza 128), Gated Attention con 16 cabezas Q y 4 KV (dimensión de cabeza 256, RoPE 64), salida LM de 248.320 (padded) y entrenamiento con MTP multi-step.

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer causal con codificador de visión que combina dos mecanismos de atención en un patrón repetido: por cada bloque de cuatro subcapas, tres usan Gated DeltaNet (atención lineal con compuertas) y una usa Gated Attention tradicional. Este diseño híbrido busca alto throughput de inferencia con baja latencia, reduciendo el coste cuadrático de la atención en contextos largos. El modelo fue preentrenado y postentrenado por Qwen, con entrenamiento de fusión temprana sobre tokens multimodales y escalado de RL en entornos multiagente, según la model card del modelo base.

La variante heretic aplica Arbitrary-Rank Ablation (ARA) sobre las capas 10 a 29 con los siguientes parámetros: `preserve_good_behavior_weight` 0,5835, `steer_bad_behavior_weight` 0,0010, `overcorrect_relative_weight` 0,9624 y `neighbor_count` 15. La herramienta Heretic v2.0.0.dev0 modifica los pesos para suprimir la dirección de activación asociada a los rechazos, y el autor indica que el proceso es reproducible (carpeta `reproduce/` en el repo). No se detallan en la información disponible los volúmenes de tokens de entrenamiento del fine-tune ni si hubo RLHF/DPO adicional sobre esta variante.

## Capacidades

- Generación de texto y razonamiento multistep, heredados del modelo base Qwen3.5-9B.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante el codificador de visión integrado.
- Generación de código y resolución de problemas matemáticos, según los benchmarks del modelo base.
- Soporte de tool calling / function calling y uso en agentes, según las capacidades declaradas del modelo base.
- Capacidades multilingües amplias: 201 idiomas y dialectos en el modelo base.
- Modo de razonamiento tipo thinking (etiquetas think) disponible en el modelo base Qwen3.5.
- Supresión de rechazos: el fine-tune heretic reduce las negativas a peticiones dañinas o sensibles (2/100 frente a 100/100 del original), lo que habilita usos de investigación que el modelo base bloquea.
- Contexto largo de hasta 262.144 tokens nativos, útil para documentos extensos, aunque no se especifica si la extensión a 1.010.000 requiere configuración adicional.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la ablación de direcciones de activación afecta al comportamiento de rechazo, con parámetros ARA reproducibles y una métrica KL publicada (0,0744). Adecuado para laboratorios que comparan técnicas de decensoring.
- Análisis de documentos largos con imágenes: gracias a los 262.144 tokens de contexto y al codificador de visión, se pueden procesar informes, contratos o papers con figuras en una sola pasada sin trocear el contenido.
- Generación de código en entornos controlados: el modelo hereda las capacidades de código del base y puede integrarse en pipelines internos donde se requiera evitar negativas del modelo por motivos de contenido, siempre con revisión humana.
- Procesamiento multimodal por lotes: clasificación y extracción de información de capturas, diagramas o documentos escaneados combinando entrada de imagen y texto en el mismo prompt.
- Asistentes conversacionales multi-turno: la ventana de contexto larga permite mantener historiales extensos y referencias a documentos previos dentro de la misma conversación.
- Evaluación comparativa de modelos abliterated: sirve como referencia para medir la degradación de capacidades tras aplicar ARA, comparando sus resultados con el Qwen3.5-9B original en tareas estándar.
- Experimentación multilingüe: con 201 idiomas declarados en el base, se puede usar para tareas de traducción o generación en idiomas minoritarios, verificando la calidad caso por caso.

## Benchmarks y rendimiento

El autor publica únicamente métricas del proceso de ablación, no benchmarks estándar de capacidades para esta variante:

| Métrica | Este modelo | Qwen/Qwen3.5-9B original |
|---|---|---|
| Rechazos (sobre 100) | 2/100 | 100/100 |
| Divergencia KL | 0,0744 | 0 (por definición) |

Para el modelo base, la model card de Qwen incluye una tabla comparativa con GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking y Qwen3-30BA3B-Thinking-2507 (por ejemplo, MMLU-Pro de 80,8 para GPT-OSS-120B y 74,8 para GPT-OSS-20B), pero los valores correspondientes a Qwen3.5-9B no están completos en la información proporcionada. No se han publicado resultados de benchmarks de capacidades para la variante heretic en la información disponible.

## Requisitos de hardware

- VRAM estimada: en fp16/bf16, los 9.409.813.744 parámetros ocupan aproximadamente 18,8 GB solo en pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB de VRAM para inferencia cómoda en precisión completa.
- En cuantización de 8 bits, el modelo ronda los 9,4 GB de pesos; en 4 bits, unos 4,7 GB, aunque no se publican variantes GGUF/AWQ oficiales y habría que generarlas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 con contexto moderado; para contexto de 262.144 tokens se necesita memoria adicional significativa para la KV cache.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en fp16 con contexto limitado, y en GPUs de 16 GB solo mediante cuantización a 8 o 4 bits.
- Opciones de despliegue: compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers según la model card del base; llama.cpp/Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput: no disponibles para esta variante; el modelo base declara inferencia de alto throughput gracias a la atención lineal híbrida, pero sin cifras concretas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-9B-heretic-ara-v1 | 9,41 B | 262.144 (ext. 1.010.000) | Apache 2.0 | Variante decensored, multimodal, 2/100 rechazos |
| Qwen/Qwen3.5-9B | 9 B | 262.144 (ext. 1.010.000) | Apache 2.0 | Modelo base original, 100/100 rechazos, multimodal |
| Qwen3.5-4B | 4 B (aprox.) | no disponible | Apache 2.0 | Versión menor de la misma familia, multimodal |
| GPT-OSS-20B | 20 B (aprox.) | no disponible | no disponible | Alternativa de otro proveedor; MMLU-Pro 74,8 según tabla del base |

No se dispone de datos de benchmarks de capacidades de la variante heretic que permitan una comparación cuantitativa directa con alternativas; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- La ablación de rechazos elimina barreras de seguridad: el modelo puede generar contenido dañino, ilegal o sensible, por lo que no es apto para despliegues públicos sin filtros externos.
- Riesgo de alucinación inherente a los modelos de 9 B, agravado porque no se han publicado evaluaciones de fidelidad tras el fine-tune.
- La divergencia KL de 0,0744 indica cierta desviación respecto al modelo original; puede haber degradación sutil en tareas que no se han medido.
- Idiomas: aunque el base declara 201 idiomas, no se especifica la cobertura real ni la calidad tras la ablación.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo decensored en producción conlleva responsabilidad legal y reputacional; conviene consultar las políticas de la plataforma de despliegue.
- El modelo es muy reciente (creado el 2026-12-01) y tiene muy poca tracción (31 descargas, 0 likes), por lo que no hay validación comunitaria independiente.
- No se publican variantes cuantizadas oficiales; la conversión a GGUF o AWQ corre por cuenta del usuario y puede afectar al comportamiento.
- El contexto extendido a 1.010.000 tokens requiere configuración específica y memoria adicional; no está garantizado que funcione sin ajustes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/2637902656M/Qwen3.5-9B-heretic-ara-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Heretic: https://heretic-project.org
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Carpeta de reproducción: `reproduce/README.md` dentro del repositorio del modelo
