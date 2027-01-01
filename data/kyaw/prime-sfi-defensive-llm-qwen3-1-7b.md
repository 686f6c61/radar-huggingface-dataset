# Kyaw/prime-sfi-defensive-llm-qwen3-1.7b

## Resumen

Kyaw/prime-sfi-defensive-llm-qwen3-1.7b es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-1.7B orientado a ciberseguridad defensiva, publicado por el usuario Kyaw en Hugging Face el 29 de diciembre de 2026. El modelo se ha obtenido mediante LoRA y posterior fusión de los adaptadores en los pesos base (etiqueta "lora-merged"), lo que da como resultado un checkpoint estándar de transformers listo para inferencia sin necesidad de cargar adaptadores adicionales. Con 1.720.574.976 parámetros, se sitúa en la categoría de modelos pequenos, adecuados para despliegue en GPU de consumo o entornos con recursos limitados.

El problema que aborda es la asistencia en tareas de seguridad defensiva —análisis de logs, explicación de vulnerabilidades, guías de mitigación— dentro de un modelo compacto y con licencia Apache 2.0. Su relevancia actual radica en la creciente demanda de asistentes especializados que puedan ejecutarse en local, sin depender de APIs externas, para equipos de SecOps que manejan datos sensibles. El repositorio incluye pesos en safetensors y GGUF, lo que facilita tanto la integración con transformers como la ejecución en llama.cpp u Ollama.

No obstante, conviene senalar que el modelo es de reciente publicación, con 2 descargas y 0 likes en el momento de redactar esta ficha, y que el acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La información pública disponible sobre su entrenamiento, datos y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF disponible en el repositorio; cuantizaciones concretas (Q4_K_M, Q8_0, etc.) no especificadas |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3 con 1.720.574.976 parámetros. El ajuste se realizó mediante LoRA (Low-Rank Adaptation) y los adaptadores se fusionaron posteriormente en los pesos base, según la etiqueta "lora-merged" del repositorio. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO.

Tampoco se documentan innovaciones técnicas adicionales específicas de este fine-tuning (como decodificación especulativa, atención lineal o modos de razonamiento explícitos). El modelo conserva la arquitectura y las capacidades estructurales del Qwen3-1.7B original; la especialización se limita al dominio de seguridad defensiva. El repositorio se describe como "research", lo que sugiere un uso experimental más que un producto listo para producción.

## Capacidades

- Generación de texto conversacional en el dominio de ciberseguridad defensiva.
- Asistencia en análisis de incidentes, interpretación de logs y explicación de vulnerabilidades (según la descripción del repositorio, "defensive-security").
- Soporte de tool calling / function calling: no disponible en la información proporcionada (aunque el modelo base Qwen3 lo soporta, no se confirma para este ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se especifican idiomas en la model card).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Asistencia a analistas SOC en triaje de alertas: el modelo puede recibir fragmentos de logs y generar resúmenes en lenguaje natural de eventos sospechosos. Su tamano de 1,7B permite ejecutarlo en una GPU de consumo junto a otras herramientas del puesto de trabajo.
- Explicación educativa de vulnerabilidades: dado su enfoque defensivo, puede generar explicaciones de CVEs y guías de mitigación para equipos de formación en seguridad, siempre con revisión humana.
- Generación de reglas de detección: el modelo puede proponer borradores de reglas YARA, Sigma o expresiones para SIEM a partir de descripciones de amenazas, reduciendo el tiempo de redacción inicial.
- Chatbot interno de consulta de políticas de seguridad: desplegado detrás de una intranet, puede responder preguntas sobre procedimientos defensivos sin enviar datos fuera de la organización, gracias a su ejecución local con GGUF y Ollama.
- Revisión de configuraciones: el modelo puede analizar fragmentos de configuración (firewalls, permisos IAM, hardening de sistemas) y senalar debilidades potenciales como primer filtro antes de una auditoría humana.
- Soporte en respuesta a incidentes: puede generar borradores de informes post-incidente y cronologías a partir de notas del equipo, agilizando la documentación en situaciones de presión temporal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,5-4 GB de pesos, más overhead de contexto y KV cache (en torno a 4-5 GB totales para contextos moderados).
- En cuantización GGUF Q4_K_M: alrededor de 1,1-1,3 GB de pesos, lo que permite ejecución en CPU o GPU con poca memoria.
- GPU recomendadas: cualquier GPU con 6 GB o más (RTX 3060, RTX 4060, RTX 4090) para fp16; para Q4 basta con 4 GB o incluso CPU con llama.cpp.
- Cabe en GPU de consumo: sí, en toda la gama media actual (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de 8 GB sin dificultad.
- Opciones de despliegue: transformers (safetensors), llama.cpp y Ollama (GGUF), Text Generation Inference (TGI, etiqueta text-generation-inference presente), endpoints compatibles con la API de Hugging Face (endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kyaw/prime-sfi-defensive-llm-qwen3-1.7b | 1,72 B | no disponible | Seguridad defensiva | Apache 2.0 | Gated en HF |
| Qwen/Qwen3-1.7B (base) | 1,72 B | no disponible | Generalista | Apache 2.0 | Publico en HF |
| Modelos 1-2B orientados a ciberseguridad | no disponible | no disponible | Seguridad | no disponible | no disponible |

La comparación más directa es con el modelo base Qwen/Qwen3-1.7B, del que hereda arquitectura, tamano y licencia. La ventaja de este ajuste es la especialización en seguridad defensiva; la desventaja es la falta de documentación pública sobre su rendimiento y la restricción de acceso (gated). No se dispone de datos de benchmarks que permitan comparar cuantitativamente con otros modelos de ciberseguridad de tamano similar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de un modelo generalista y no documentarse el dataset de ajuste, no se puede evaluar el sesgo introducido.
- Riesgo de alucinación: alto en el dominio de seguridad, donde una respuesta incorrecta sobre una vulnerabilidad o mitigación puede tener consecuencias graves; se recomienda validación humana en cualquier flujo de producción.
- Limitaciones de contexto o idioma: no se especifican ni la ventana de contexto efectiva ni los idiomas soportados tras el ajuste.
- Licencia: Apache 2.0 permite uso comercial, pero el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face; hay que revisar dichas condiciones antes de usar el modelo en productos.
- Repositorio etiquetado "research": su uso en producción no está respaldado por documentación de evaluación ni de seguridad.
- Publicación muy reciente (29 de diciembre de 2026) con 2 descargas y 0 likes: sin comunidad que haya validado su comportamiento.
- Al ser un fine-tuning sobre Qwen3-1.7B, hereda las limitaciones del modelo base en razonamiento complejo y conocimiento factual, agravadas por su tamano reducido.

## Enlaces

- Hugging Face: https://huggingface.co/Kyaw/prime-sfi-defensive-llm-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
