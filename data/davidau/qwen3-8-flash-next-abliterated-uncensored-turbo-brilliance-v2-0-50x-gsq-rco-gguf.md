# DavidAU/Qwen3.8-Flash-Next-Abliterated-Uncensored-Turbo-Brilliance-V2.0-50x-GSQ-RCO-GGUF

## Resumen

Qwen3.8-Flash-Next-Abliterated-Uncensored-Turbo-Brilliance-V2.0-50x-GSQ-RCO-GGUF es una cuantización GGUF publicada por DavidAU sobre el modelo base SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF, que a su vez deriva de la familia Qwen3.8-Flash-Next. Se trata de un modelo de arquitectura MoE con 176.943.899.520 parámetros totales (etiquetado comercialmente como "120B" en la model card) y 512 expertos con 10 activados por token, orientado a tareas multimodales de imagen-texto a texto. La versión incorpora el sistema propietario "Turbo Brilliance V2.0", que añade modos de razonamiento e instrucción seleccionables mediante prompt o API.

El modelo llega "abliterated" y "uncensored", es decir, con las capas de rechazo eliminadas mediante técnicas de abliteración, lo que permite generar contenido que los modelos alineados estándar rechazarían. Esta característica es relevante para investigadores que estudian comportamiento de modelos sin alineación, análisis de sesgos o generación creativa sin restricciones, pero también implica riesgos importantes en producción.

La licencia declarada es Apache 2.0, el repositorio ocupa 139,9 GB y acumula más de 206.000 descargas y 256 likes en Hugging Face. Soporta 16 idiomas y se distribuye exclusivamente en formato GGUF con cuantizaciones mixtas GSQ-RCO (técnica atribuida a IST-DASLab), pensadas para conservar rendimiento cercano a BF16 en niveles de cuantización agresivos como IQ3_S.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), multimodal imagen-texto a texto |
| Parametros totales | 176.943.899.520 (etiquetado como "120B" en la model card) |
| Parametros activos | 10 expertos de 512 por token (número exacto de parámetros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en múltiples niveles, desde IQ1_S hasta BF16; cuantización mixta GSQ-RCO con imatrix |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 139,9 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) de 512 expertos y 10 activos por token, con capacidad multimodal de entrada imagen-texto. El modelo base procede de la familia Qwen3.8-Flash-Next, aunque la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La variante SC117 aplica abliteración sobre el modelo original, eliminando direcciones de activación asociadas al rechazo.

La innovación principal de esta publicación es el sistema Turbo Brilliance V2.0, una capa de prompting estructurado que define 27 modos de razonamiento, 27 modos de instrucción y 9 modos "xhigh" de razonamiento, además de 15 "AI Constructs" (personalidades preconfiguradas como Brainstorm, Business, Universal Teacher, Agent o Coder). Según el autor, estos modos reducen el consumo de tokens de pensamiento y se activan en tiempo de inferencia mediante palabras clave en el prompt o la API. La cuantización GSQ-RCO, atribuida a IST-DASLab, aplica ajuste de cuantización mixta con imatrix para preservar calidad en niveles bajos.

## Capacidades

- Generación de texto conversacional multi-turno con contexto extendido (longitud exacta no disponible).
- Razonamiento explícito con modos de "thinking" seleccionables (27 modos de razonamiento, 9 xhigh).
- Procesamiento de imágenes como entrada (pipeline image-text-to-text).
- Generación de código y asistencia en tareas de programación (AI Construct "Coder").
- Capacidades de agente y razonamiento multi-paso (AI Construct "Agent").
- Soporte multilingüe en 16 idiomas, incluido español.
- Modos de instrucción directa sin tokens de pensamiento (27 modos instruct).
- Personalidades especializadas ("AI Constructs") para brainstorming, negocios, docencia y otras tareas.
- Generación sin restricciones de contenido (abliterated/uncensored).
- Compatibilidad declarada con endpoints y despliegue en vLLM mediante protocolos de cambio de palabras clave.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se comporta una versión abliterated frente a la original en pruebas de rechazo, sesgo y toxicidad, comparando respuestas en condiciones controladas.
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa que requiera temáticas adultas o controvertidas, donde los modelos alineados suelen negarse; el modo "Brainstorm" facilita la exploración de ideas.
- Asistencia en programación: el AI Construct "Coder" permite generar, revisar y refactorizar código en múltiples lenguajes, integrándose en flujos de trabajo de desarrollo mediante API compatible con endpoints.
- Docencia y explicaciones divulgativas: el AI Construct "Universal Teacher" está diseñado para adaptar explicaciones a distintos niveles, útil en plataformas educativas que necesiten respuestas didácticas en varios idiomas.
- Análisis de documentos con imágenes: al aceptar entrada imagen-texto, puede extraer información de capturas, diagramas o documentos escaneados y resumirlos o responder preguntas sobre ellos.
- Prototipado de agentes autónomos: el AI Construct "Agent" y los modos de razonamiento multi-paso permiten construir pipelines de tareas encadenadas (búsqueda, planificación, ejecución) en entornos de investigación.
- Generación de planes de negocio y análisis estratégico: el AI Construct "Business" produce documentos estructurados de planificación, útil para consultoría o generación de borradores internos.
- Despliegue en hardware de consumo: las cuantizaciones bajas (IQ1_S en adelante) permiten ejecutar el modelo en GPUs de 12 GB o más, según el autor, lo que facilita pruebas locales de un MoE de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta datos de velocidad de inferencia declarados por el autor: 17 tokens/s con 46 GB repartidos en 2 GPUs con offload a RAM, 60-90 tokens/s con offload completo a GPUs, y aproximadamente 150 tokens/s estimados en una RTX 6000 de 96 GB de VRAM. No se aportan cifras de MMLU, HumanEval, GSM8K ni comparaciones estandarizadas.

## Requisitos de hardware

- VRAM estimada: depende de la cuantización. El autor indica que el modelo puede ejecutarse en GPUs de 12 GB en adelante con cuantizaciones bajas (IQ1_S, IQ2, IQ3); una configuración de 46 GB repartida en 2 GPUs con offload a RAM alcanza 17 tokens/s.
- GPU recomendadas: RTX 6000 (96 GB) para offload completo con ~150 tokens/s estimados; configuraciones multi-GPU para cuantizaciones medias y altas; GPUs de consumo (12 GB o más) para cuantizaciones bajas.
- Cabe en GPU de consumo: sí, según el autor, en tarjetas de 12 GB o más usando cuantizaciones agresivas, a costa de calidad y velocidad.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (el autor menciona protocolos de cambio de palabras clave en vLLM), y cualquier runtime compatible con GGUF. El autor menciona también cuantizaciones Unsloth UD con "hot swap".
- Latencia y throughput: 17 tokens/s con 46 GB y offload parcial; 60-90 tokens/s con offload completo a GPUs; ~150 tokens/s estimados en RTX 6000 de 96 GB. Cifras declaradas por el autor, no verificadas de forma independiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Abliterated-Uncensored-Turbo-Brilliance-V2.0 (este) | 176,9 B (MoE, 512 expertos, 10 activos) | no disponible | Apache 2.0 | GGUF | Abliterated, multimodal, sistema Turbo Brilliance |
| Qwen3.8-Flash-Next-Turbo-Brilliance-50x-Reasoning-Instruct-GSQ-RCO-GGUF (DavidAU) | mismo base | no disponible | Apache 2.0 | GGUF | Variante no abliterated del mismo autor |
| Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF (DavidAU) | 27 B | no disponible | no disponible | GGUF | Menor tamaño, también uncensored, mismo ecosistema Turbo Brilliance |
| Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF (DavidAU) | 35 B (MoE, 3 B activos) | no disponible | no disponible | GGUF | Alternativa MoE más ligera del mismo autor |

No se dispone de datos de benchmarks que permitan comparar rendimiento real entre estas variantes.

## Limitaciones y advertencias

- Modelo abliterated y uncensored: se han eliminado las capas de rechazo, por lo que puede generar contenido dañino, ilegal o sexualmente explícito. No es adecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo elevado de alucinación: no se han publicado evaluaciones de fidelidad factual; el sistema de personalidades y modos puede aumentar la confianza aparente de respuestas incorrectas.
- La model card está escrita en un tono promocional con afirmaciones no verificadas ("SOTA", "EXTREME", "1000+ t/s", "libra tu mente"); no deben tomarse como datos técnicos contrastados.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificación empírica.
- La licencia Apache 2.0 se declara sobre el modelo, pero las obligaciones derivadas del modelo base Qwen y de las técnicas de cuantización deben revisarse antes de uso comercial.
- El etiquetado "120B" de la model card no coincide con los 176,9 mil millones de parámetros de los metadatos del Hub; conviene tratar las cifras de tamaño con cautela.
- El rendimiento en cuantizaciones bajas (IQ1_S, IQ2) puede degradarse significativamente pese a las afirmaciones sobre GSQ-RCO; no hay evaluación independiente publicada.
- El soporte multilingüe está declarado por metadatos, pero no hay benchmarks por idioma; el rendimiento en español no está verificado.
- Dependencia de un ecosistema propietario de prompts ("Turbo Brilliance", "AI Constructs") cuyo comportamiento no está documentado de forma reproducible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAU/Qwen3.8-Flash-Next-Abliterated-Uncensored-Turbo-Brilliance-V2.0-50x-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF
- Perfil del autor: https://huggingface.co/DavidAU
- Colección Turbo Brilliance: https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
- Variante v1 (180B, heretic): https://huggingface.co/DavidAU/Qwen3.8-Flash-Next-Abliterated-Uncensored-Turbo-Brilliance-50x-Reasoning-Instruct-GSQ-RCO-GGUF
- Variante v1 no heretic: https://huggingface.co/DavidAU/Qwen3.8-Flash-Next-Turbo-Brilliance-50x-Reasoning-Instruct-GSQ-RCO-GGUF
- Variante 27B Heretic v2: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Variante 27B no Heretic v1: https://huggingface.co/DavidAU/Qwen3.8-27B-Turbo-Brilliance-50X-Reasoning-Instruct-NEO-MAX-MTP-GGUF
- Variante Qwen4-35B-A3B v2: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF
- FAQs del autor: https://huggingface.co/DavidAU/support
