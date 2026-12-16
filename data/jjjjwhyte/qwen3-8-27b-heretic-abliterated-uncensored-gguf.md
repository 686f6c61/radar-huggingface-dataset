# Jjjjwhyte/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF

## Resumen

RVN es una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen3.8-27B, publicada por el usuario Jjjjwhyte en formato GGUF para llama.cpp. Se construye sobre la abliteración previa de Tim Rohrbaugh (`trohrbaugh/Qwen3.8-27B-heretic-ara`) y aplica dos pasadas adicionales de ARA (Arbitrary-Rank Ablation) con el objetivo de eliminar rechazos residuales en prompts dañinos, manteniendo un daño conductual bajo (KL ≈ 0,0085).

El modelo conserva la arquitectura del Qwen3.8-27B original: un híbrido Gated DeltaNet con 64 capas (16 de atención estándar y 48 de atención lineal DeltaNet), 27B parámetros totales, ventana de contexto de 262.144 tokens y vocabulario de 248.320 tokens. Incluye la plantilla de chat oficial de Qwen3.8 y archivos `*-mtp.gguf` con la cabeza de decodificación especulativa MTP.

Su relevancia radica en ofrecer una alternativa sin censura para investigación, escritura creativa y roleplay, con cuantizaciones GGUF listas para desplegar en llama.cpp y compatibilidad con endpoints OpenAI. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el propio autor advierte de que el modelo está destinado a audiencias adultas y no es apto para todos los públicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (familia Qwen3.8), híbrido Gated DeltaNet: 64 capas (16 de atención estándar + 48 de atención lineal DeltaNet) |
| Parámetros totales | 27B (26.895.998.464 pesos según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantización | GGUF (familia `*-multilingual*.gguf` y 53 rutas GGUF heredadas; cuantizaciones concretas como Q4_K_M mencionadas en la model card, resto no disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen3.8-27B) |
| Formato de pesos | GGUF (llama.cpp); el repo también incluye safetensors/transformers como librería declarada |
| Tamaño del repositorio | 1645,3 GB |
| Hidden size | 5120 |
| Cabezas de atención | 24 cabezas Q, 4 cabezas KV (GQA), head_dim 256 |
| Vocabulario | 248.320 tokens |
| Modelo base | Qwen/Qwen3.8-27B |
| Fuente de abliteración | trohrbaugh/Qwen3.8-27B-heretic-ara |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer híbrido que combina 16 capas de atención estándar con 48 capas de Gated DeltaNet (atención lineal), lo que permite manejar contextos de 262K tokens con un coste computacional menor que la atención cuadrática completa. La configuración usa GQA con 24 cabezas de consulta y 4 de clave/valor, con dimensión de cabeza de 256 y un vocabulario de 248.320 tokens.

Sobre ese modelo base se aplicó un proceso de abliteración en tres fases: primero, Tim Rohrbaugh generó `Qwen3.8-27B-heretic-ara` mediante ARA (Arbitrary-Rank Ablation), una técnica implementada en el proyecto `p-e-w/heretic` que, en lugar de restar una única dirección de rechazo en el espacio de activaciones, formula la abliteración como un problema de optimización matricial con LBFGS sobre las proyecciones de salida de atención y de down-projection del MLP. El objetivo es preservar las salidas en prompts benignos (minimizando la divergencia KL) mientras se empujan las salidas en prompts dañinos hacia la variedad de salidas benignas y se alejan de las salidas originales dañinas. Esa primera pasada dejó 3 rechazos de 100 con KL 0,0535.

Después, el autor de este repositorio aplicó dos pasadas adicionales de ARA con parámetros ajustados (start 26, end 56, preserve 0,9432, steer 0,0009, overcorrect 0,5038, neighbor 10), reduciendo los rechazos a 0-1 de 100 y bajando el KL a 0,0085. No se dispone de información sobre el dataset de entrenamiento original de Qwen3.8-27B ni sobre si hubo RLHF o DPO en el modelo base. Los archivos `*-mtp.gguf` incorporan la cabeza de borrador MTP oficial de Qwen3.8 para decodificación especulativa.

## Capacidades

- Generación de texto conversacional y de rol, con la plantilla de chat oficial de Qwen3.8 embebida en los GGUF multilingües y en las 53 rutas heredadas.
- Razonamiento y generación de código heredados del modelo base Qwen3.8-27B (capacidades específicas no detalladas en la model card).
- Soporte de tool calling y function calling compatible con la API de OpenAI, verificado archivo por archivo en los artefactos multilingües según el autor.
- Control de modo thinking (etiquetas think) mediante la plantilla de chat oficial.
- Decodificación especulativa mediante la cabeza MTP incluida en los archivos `*-mtp.gguf`.
- Generación sin censura en las categorías que fueron objeto de la abliteración (el autor indica que algunos guardrails se mantienen intencionadamente).
- Capacidades multilingües: el autor menciona una familia de archivos `*-multilingual*.gguf`, pero no se detallan los idiomas concretos.

## Casos de uso

- Escritura creativa y roleplay para adultos: el modelo está diseñado explícitamente para generar contenido sin las restricciones de rechazo del modelo base, con 262K tokens de contexto que permiten mantener personajes y tramas largas en conversaciones multi-turno.
- Investigación sobre seguridad y alineación: permite estudiar cómo la abliteración ARA afecta al comportamiento del modelo (con métricas de KL y tasa de rechazo) y comparar con el modelo base y la variante `-ara` intermedia.
- Evaluación de técnicas de abliteración: el repositorio documenta tres pasadas de ARA con parámetros concretos, lo que lo convierte en un caso de estudio reproducible para investigar el equilibrio entre eliminar rechazos y preservar capacidades.
- Generación de código en pipelines locales: al conservar las capacidades del Qwen3.8-27B y soportar tool calling compatible con OpenAI, puede integrarse en flujos de desarrollo con llama.cpp y endpoints compatibles.
- Asistentes conversacionales autoalojados: los GGUF permiten desplegar el modelo en infraestructura propia con llama.cpp, con plantilla de chat oficial y soporte de modo thinking.
- Procesamiento de documentos largos: la ventana de 262K tokens permite resumir o analizar documentos extensos en una sola pasada, aprovechando las capas DeltaNet para reducir el coste de atención.
- Decodificación especulativa en producción: los archivos `*-mtp.gguf` con la cabeza MTP permiten acelerar la generación en llama.cpp cuando se configura la decodificación especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas del proceso de abliteración:

| Métrica | Fuente (`heretic-ara`) | RVN (este repo) |
|---|---|---|
| Rechazos en prompts dañinos | 3/100 | 0-1/100 |
| Divergencia KL | 0,0535 | 0,0085 |

No hay datos de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 27B parámetros, las cuantizaciones GGUF de 4 bits rondarían aproximadamente 16-18 GB, pero el autor no publica cifras por cuantización.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; dependerá de la cuantización elegida, no detallada.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), endpoints compatibles con OpenAI (etiqueta `endpoints_compatible`), y la librería transformers declarada en el repositorio.
- Latencia y throughput: no disponibles; el autor menciona la decodificación especulativa MTP como mecanismo de aceleración, sin cifras.
- Tamaño del repositorio: 1645,3 GB, lo que implica un espacio en disco considerable si se descargan todos los archivos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| RVN (este repo) | 27B | 262.144 | Apache-2.0 | GGUF, 0 descargas, 0 likes |
| `trohrbaugh/Qwen3.8-27B-heretic-ara` | 27B | 262.144 (heredado del base) | Apache-2.0 (heredada) | Fuente de la abliteración; KL 0,0535, rechazos 3/100 |
| `Qwen/Qwen3.8-27B` | 27B | 262.144 | Apache-2.0 | Modelo base oficial, con guardrails intactos |
| `Qwen3.8-27B-Heretic-Q4_K_M.gguf` (legacy en este repo) | 27B | 262.144 | Apache-2.0 | Variante de abliteración anterior, conservada por compatibilidad |

La comparativa se limita a las variantes mencionadas en la model card; no se dispone de datos de benchmarks que permitan comparar rendimiento entre ellas más allá de las métricas de rechazo y KL.

## Limitaciones y advertencias

- El modelo tiene los guardrails de seguridad reducidos por diseño; el autor lo restringe a audiencias adultas (18+) y a usos de investigación, escritura creativa y roleplay.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o alucinación específicas para esta variante.
- La abliteración puede degradar capacidades no relacionadas con el rechazo; aunque el KL reportado es bajo (0,0085), no hay benchmarks que lo confirmen.
- Idiomas soportados no disponibles; la existencia de archivos `*-multilingual*.gguf` no garantiza cobertura lingüística concreta.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso responsable y el cumplimiento de la legislación local son responsabilidad del usuario según el autor.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 1645,3 GB; la variante legacy (`Qwen3.8-27B-Heretic-Q4_K_M.gguf`) está superseded y no se recomienda para nuevos despliegues.
- La model card menciona que "ciertos guardrails se mantienen intencionadamente", pero no detalla cuáles.
- No hay información sobre sesgos conocidos ni sobre el dataset de entrenamiento del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jjjjwhyte/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fuente de la abliteración ARA: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Herramienta heretic (implementación de ARA): https://github.com/p-e-w/heretic
