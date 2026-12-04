# ArchiveStudio/Qwen3.6-27B

## Resumen

Qwen3.6-27B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba), publicado como la primera variante de pesos abiertos de la serie Qwen3.6. Con 27.781.427.952 parámetros reales según los safetensors del repositorio, está diseñado para cargas de trabajo de codificación agéntica, razonamiento a nivel de repositorio y flujos de trabajo frontend, incorporando una innovación denominada "thinking preservation" que retiene el contexto de razonamiento de mensajes históricos para reducir la sobrecarga en desarrollo iterativo.

La arquitectura combina capas de atención lineal Gated DeltaNet con capas de atención con compuertas (Gated Attention) en un diseño híbrido de 64 capas, con una dimensión oculta de 5120 y una dimensión intermedia de FFN de 17408. El modelo soporta de forma nativa 262.144 tokens de contexto, extensible hasta 1.010.000 tokens, lo que lo sitúa en la gama alta de ventanas de contexto para modelos de su tamaño.

Este repositorio concreto (ArchiveStudio/Qwen3.6-27B) es una réplica del modelo oficial Qwen/Qwen3.6-27B bajo licencia Apache 2.0, con 0 descargas y 0 likes en el momento de la consulta, y un tamaño de repositorio de 55,6 GB. La model card indica que existe una versión más reciente, Qwen/Qwen3.8-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet + Gated Attention |
| Parametros totales | 27.781.427.952 (27B) |
| Parametros activos | no disponible (no es MoE según la model card) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible en la información proporcionada |
| Idiomas soportados | no disponible en la información proporcionada (la model card no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, KTransformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal con codificador de visión, entrenado en dos etapas (pre-entrenamiento y post-entrenamiento). Su diseño híbrido alterna bloques de atención lineal Gated DeltaNet con bloques de Gated Attention en un patrón de 16 repeticiones de la secuencia (3 × Gated DeltaNet → FFN) seguida de (1 × Gated Attention → FFN), totalizando 64 capas. Las cabezas de atención lineal son 48 para V y 16 para QK con dimensión 128, mientras que la Gated Attention usa 24 cabezas para Q y 4 para KV con dimensión 256 y RoPE de 64 dimensiones. El modelo incorpora MTP (multi-token prediction) entrenado con múltiples pasos, lo que habilita decodificación especulativa.

La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, ni si se aplicaron RLHF o DPO. Sí menciona que el post-entrenamiento se orientó a estabilidad y utilidad real, con énfasis en codificación agéntica y razonamiento a nivel de repositorio. La innovación destacada es la "thinking preservation", una opción que retiene el contexto de razonamiento de mensajes históricos para agilizar el desarrollo iterativo. El vocabulario tiene 248.320 tokens (con padding).

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Codificación agéntica: flujos de trabajo frontend y razonamiento a nivel de repositorio.
- Comprensión de imágenes mediante codificador de visión (pipeline image-text-to-text).
- Razonamiento con preservación de contexto de pensamiento entre turnos (thinking preservation).
- Predicción multi-token (MTP) para decodificación especulativa.
- Soporte de contexto largo nativo de 262.144 tokens, extensible a más de un millón.
- Compatibilidad con tool calling y function calling: no confirmado explícitamente en la información proporcionada.
- Capacidades multilingües: la model card incluye un benchmark SWE-bench Multilingual, lo que sugiere soporte de código en varios lenguajes, pero no se listan idiomas naturales soportados.

## Casos de uso

- Codificación agéntica en repositorios: el modelo puede razonar sobre estructuras de repositorio completas y resolver tareas de modificación de código, adecuado por su SWE-bench Verified de 77,2 y su contexto de 262.144 tokens.
- Desarrollo frontend asistido: la model card destaca específicamente la fluidez en flujos de trabajo frontend, por lo que encaja en asistentes de generación de componentes UI y refactorización de vistas.
- Desarrollo iterativo con reasoning preservado: la opción de thinking preservation reduce la sobrecarga de repetir contexto de razonamiento en sesiones de depuración multi-turno.
- Análisis de documentación técnica extensa: con contexto de hasta 1.010.000 tokens, puede procesar manuales, especificaciones o bases de código completas en una sola pasada.
- Asistencia multimodal en soporte técnico: al aceptar image-text-to-text, puede interpretar capturas de pantalla o diagramas junto con texto para diagnosticar problemas.
- Automatización de revisión de código en CI/CD: su rendimiento en SWE-bench Pro (53,5) y Multilingual (69,3) lo hace apto para pipelines de revisión automatizada, aunque requiere integración con herramientas de ejecución.
- Migración y refactorización multilingüe: el benchmark SWE-bench Multilingual sugiere capacidad para trabajar con bases de código en distintos lenguajes de programación.

## Benchmarks y rendimiento

Datos extraídos de la model card (tabla de resultados del autor):

| Benchmark | Qwen3.5-27B | Qwen3.5-397B-A17B | Gemma4-31B | Claude 4.5 Opus | Qwen3.6-35B-A3B | Qwen3.6-27B |
|---|---|---|---|---|---|---|
| SWE-bench Verified | 75,0 | 76,2 | 52,0 | 80,9 | 73,4 | 77,2 |
| SWE-bench Pro | 51,2 | 50,9 | 35,7 | 57,1 | 49,5 | 53,5 |
| SWE-bench Multilingual | 69,3 | 69,3 | 51,7 | 77,5 | no disponible | no disponible |

La model card referencia una imagen de benchmarks adicional (qwen3.6_27b_score.png) cuyo contenido numérico no está disponible en el texto proporcionado. No se han publicado en la información disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 55,6 GB solo para pesos (27,78B parámetros × 2 bytes), más overhead de KV cache y activaciones; se recomienda al menos 64-80 GB.
- En cuantización de 8 bits: alrededor de 28 GB de pesos; en 4 bits, alrededor de 14 GB, aunque los tipos de cuantización soportados no se detallan en la información disponible.
- GPU recomendadas: A100 80GB, H100 80GB para FP16; para cuantizaciones reducidas podrían considerarse RTX 4090 (24 GB) en 4 bits, aunque no confirmado.
- Cabe en GPU de consumo solo con cuantización agresiva (4 bits) y posible descarga parcial a CPU.
- Opciones de despliegue: Transformers, vLLM, SGLang, KTransformers (según la model card). No se mencionan llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B | 27B | 262.144 (ext. 1.010.000) | 77,2 | Apache 2.0 | Pesos abiertos |
| Qwen3.5-27B | 27B | no disponible | 75,0 | no disponible | Pesos abiertos |
| Qwen3.6-35B-A3B | 35B totales (A3B activos) | no disponible | 73,4 | no disponible | Pesos abiertos |
| Gemma4-31B | 31B | no disponible | 52,0 | no disponible | Pesos abiertos |
| Claude 4.5 Opus | no disponible | no disponible | 80,9 | Propietaria | API |

## Limitaciones y advertencias

- Repositorio no oficial: ArchiveStudio/Qwen3.6-27B es una réplica con 0 descargas y 0 likes; se recomienda usar el repositorio oficial Qwen/Qwen3.6-27B para producción.
- Existe una versión más reciente (Qwen/Qwen3.8-27B) según el campo new_version de la model card.
- Riesgo de alucinación inherente a modelos de lenguaje; no se documentan tasas específicas.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas naturales soportados: no listados; el soporte multilingüe solo está evidenciado por SWE-bench Multilingual (lenguajes de programación).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar el LICENSE del repositorio oficial enlazado en la model card.
- Los benchmarks son autoinformados por el autor del modelo; no se han verificado de forma independiente en la información disponible.
- El tamaño del repo (55,6 GB) implica requisitos de almacenamiento y ancho de banda considerables para descarga y despliegue.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ArchiveStudio/Qwen3.6-27B
- Repositorio oficial referenciado: https://huggingface.co/Qwen/Qwen3.6-27B
- Licencia oficial: https://huggingface.co/Qwen/Qwen3.6-27B/blob/main/LICENSE
- Blog del modelo: https://qwen.ai/blog?id=qwen3.6-27b
- Qwen Chat: https://chat.qwen.ai
- Versión más reciente: https://huggingface.co/Qwen/Qwen3.8-27B
