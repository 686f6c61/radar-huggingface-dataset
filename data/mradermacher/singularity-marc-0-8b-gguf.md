# mradermacher/Singularity-MARC-0.8B-GGUF

## Resumen

Singularity-MARC-0.8B es un modelo de decisión especializado en la selección de herramientas, servicios y composición de flujos de trabajo dentro de entornos de agentes. Lo desarrolla singularity-layer y esta versión concreta la publica mradermacher como cuantizaciones GGUF estáticas del modelo original. Con 752.393.024 parámetros reales (según safetensors), se posiciona como un modelo compacto orientado a tareas de enrutamiento y toma de decisiones tipadas, no a generación de texto general.

El modelo se asocia a conceptos como x402, MCP (Model Context Protocol) y "halo", lo que sugiere su uso como componente de orquestación en sistemas multiagente: dado un contexto, decide qué herramienta o servicio invocar y cómo componer la secuencia de pasos. Su licencia Apache 2.0 y su reducido tamaño lo hacen adecuado para despliegues locales y de baja latencia.

Esta ficha se centra en la versión GGUF publicada por mradermacher, que ofrece múltiples niveles de cuantización (desde Q2_K de 0,5 GB hasta f16 de 1,6 GB) para facilitar la inferencia en CPU, GPU consumer y Apple Silicon. La información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas: singularity-layer, decision-model) |
| Parametros totales | 752.393.024 |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de detalles publicados sobre la arquitectura interna del modelo base (tipo de transformer, número de capas, dimensiones de atención ni mecanismo de atención). Las etiquetas del modelo indican que se trata de un "decision-model" orientado a "tool-selection", "service-selection" y "workflow-composition", lo que sugiere un entrenamiento orientado a tareas de clasificación o generación estructurada de decisiones tipadas.

Los datasets declarados en la model card son singularity-layer/MARC-train, singularity-layer/MARC-eval-unseen, MaziyarPanahi/AgentToolDecisions-180K, OpenAssistant/oasst2 y LocalLLaMA/typed-decisions. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La presencia de oasst2 apunta a datos conversacionales, mientras que AgentToolDecisions-180K y typed-decisions indican un enfoque en decisiones de invocación de herramientas.

## Capacidades

- Selección de herramientas (tool selection) en entornos de agentes.
- Selección de servicios (service selection) dentro de ecosistemas x402 y MCP.
- Composición de flujos de trabajo (workflow composition) en varios pasos.
- Generación de decisiones tipadas (typed decisions).
- Conversación multi-turno (etiqueta conversational).
- Soporte para inferencia con vLLM y transformers.
- Compatible con MLX para Apple Silicon.
- Capacidades multilingües limitadas al inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de herramientas en agentes LLM: el modelo recibe el contexto de la conversación y decide qué herramienta invocar entre un catálogo definido, reduciendo la carga del modelo principal y la latencia del pipeline.
- Orquestación de servicios en arquitecturas MCP: actúa como capa de decisión que selecciona el servidor o servicio MCP adecuado según la petición del usuario.
- Composición de workflows multi-paso: dado un objetivo, genera la secuencia de servicios o herramientas necesarios para completarlo, útil en automatización de procesos.
- Filtrado previo en pipelines RAG: decide si una consulta requiere recuperación externa, invocación de API o respuesta directa, ahorrando llamadas costosas.
- Despliegue en el borde (edge): con cuantizaciones de 0,5 a 0,9 GB, puede ejecutarse en dispositivos con recursos limitados para tareas de enrutamiento en local.
- Prototipado rápido de agentes: al ser Apache 2.0 y ligero, sirve para validar arquitecturas de agentes antes de escalar a modelos mayores.
- Integración en sistemas de pago x402: selección de servicios y decisión de rutas dentro de flujos con micropagos, según las etiquetas del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 0,5 GB (Q2_K) y 1,6 GB (f16) para los pesos; añadir overhead de contexto y runtime.
- Cabe en cualquier GPU consumer con 2 GB o más de VRAM (GTX 1050, RTX 3050, RTX 4090, etc.).
- Ejecutable en CPU con llama.cpp y en Apple Silicon mediante MLX.
- Opciones de despliegue: llama.cpp, Ollama (a partir de GGUF), vLLM (modelo base en safetensors), transformers y MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Singularity-MARC-0.8B | 752 M | no disponible | Apache 2.0 | GGUF, safetensors | Decisión y selección de herramientas |
| Modelos de enrutamiento tipo clasificador (p. ej. RouteLLM) | variable | no disponible | variable | safetensors | Enrutamiento entre modelos |
| LLM pequeños generalistas (p. ej. Qwen2.5-0.5B) | ~500 M | 32 K (según familia) | Apache 2.0 | GGUF, safetensors | Generación de texto general |

La comparación con alternativas concretas no está disponible en la información proporcionada; los modelos citados son referencias de categoría y sus datos deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Modelo especializado: no está pensado para generación de texto general ni para razonamiento abierto; su uso fuera de tareas de decisión puede dar resultados pobres.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está documentado.
- Contexto: se desconoce la longitud máxima de contexto, lo que limita su uso en conversaciones largas sin validación previa.
- Riesgo de alucinación en la selección de herramientas o servicios inexistentes en el catálogo.
- Los sesgos del modelo base no están documentados; los datasets incluyen oasst2 y datos sintéticos de decisiones, con posible sesgo de dominio.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento si se redistribuye el modelo.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar la calidad de las decisiones; se recomienda Q4_K_M o superior para producción.
- No se han publicado evaluaciones independientes ni benchmarks que permitan estimar su fiabilidad en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Singularity-MARC-0.8B-GGUF
- Modelo base: https://huggingface.co/singularity-layer/Singularity-MARC-0.8B
- Página de descargas del cuantizador: https://hf.tst.eu/model#Singularity-MARC-0.8B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/singularity-layer/MARC-train
- Dataset de evaluación: https://huggingface.co/datasets/singularity-layer/MARC-eval-unseen
- Dataset AgentToolDecisions-180K: https://huggingface.co/datasets/MaziyarPanahi/AgentToolDecisions-180K
- Dataset OpenAssistant oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
