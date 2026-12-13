# beileng/rewrite4-medium-q8_0

## Resumen

`rewrite4-medium` es un modelo de lenguaje especializado en la reescritura de texto narrativo en chino, orientado concretamente a eliminar el llamado "sabor a IA" (八股, fórmula estereotipada) de novelas y web novels generadas por otros modelos. Lo desarrolla el usuario independiente `beileng` como cuarta iteración de su familia `rewrite`, y se distribuye aquí en formato GGUF con cuantización Q8_0. Está construido sobre el modelo base `Qwen/Qwen3.8-27B` (27.320.697.856 parámetros reales según safetensors), es decir, un transformer denso de aproximadamente 27B parámetros, no un MoE.

El modelo no genera ficción desde cero ni continúa relatos: su función es recibir un fragmento de novela "degradado" producido por otro LLM —con una puntuación de probabilidad de fórmula IA adjunta por frase, generada por el clasificador `jevnovel3 0.8B`— y devolver primero una cadena de pensamiento de edición (diagnóstico de clichés, calcos de traducción, ritmo y descomposición de acciones) y después, tras las etiquetas think, un texto reescrito que preserva la trama y los personajes pero suena más humano.

Es relevante ahora por dos motivos: primero, porque ataca un problema muy concreto y medible (la detección y eliminación de estilo LLM en narrativa china), con métricas propias de "JEV" publicadas por el autor; segundo, porque incluye un cabezal de decodificación especulativa MTP (multi-token prediction) reentrenado y una guía de muestreo poco habitual (`min_p` sin `top_p` ni `top_k`) que el autor documenta con detalle. La licencia Apache 2.0 y el formato GGUF lo hacen directamente desplegable en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8-27B), con cabezal MTP de decodificación especulativa reentrenado |
| Parametros totales | 27.320.697.856 (~27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el autor recomienda configurar el servidor con 14336–16384 tokens) |
| Tipos de cuantizacion | GGUF Q8_0 en este repo; el autor recomienda IQ4_XS (14,4 GB) para 16 GB de VRAM y FP8 (W8A8) para 32/48 GB |
| Idiomas soportados | Chino (zh); el autor menciona capacidad de "mantenimiento de idioma" y dialectos, pero el único idioma declarado es zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors |
| Tamano del repo | 29,0 GB (27,1 GiB) |
| Libreria | gguf / llama-cpp |
| Modelo base | Qwen/Qwen3.8-27B |
| Descargas / likes | 881 / 0 |
| Fechas | Creado 2026-12-04, actualizado 2026-12-12 |

## Arquitectura y entrenamiento

El modelo parte de `Qwen3.8-27B`, un transformer denso de aproximadamente 27B parámetros, y se especializa mediante un ajuste fino sobre el dataset `v15` (publicado como `beileng/rewrite-v15`). Según la model card, el entrenamiento emplea LoRA estratificado con rangos efectivos ajustados por módulo, más una destilación KL on-policy para el cabezal MTP de decodificación especulativa. Este cabezal MTP permite acelerar la inferencia prediciendo varios tokens por paso, y el autor lo presenta como una de las innovaciones de la generación.

El entrenamiento no se describe como un RLHF clásico, sino como un ajuste supervisado sobre pares de texto degradado/reescrito, con la cadena de pensamiento de edición como parte de la salida objetivo. El modelo está pensado para operar con un prompt de instrucciones específico (`INSTRUCTION.txt`), que el autor advierte que ha cambiado respecto a `rewrite3` y que no debe sustituirse por versiones anteriores. La model card también documenta una revisión de las recomendaciones de muestreo: versiones previas recomendaban `top_p`/`top_k` por limitaciones de vLLM con MTP, y la versión actual recomienda desactivarlos y usar únicamente `min_p`.

## Capacidades

- Reescritura de texto narrativo en chino con preservación de trama, personajes y ambientación.
- Generación de una cadena de pensamiento de edición (diagnóstico de clichés, calcos, ritmo y estructura de acciones) antes del texto final, delimitada por etiquetas think.
- Reducción medible de "fórmula IA" según la métrica JEV del propio autor (ver benchmarks).
- Mantenimiento de formato de front-end: el autor reporta preservación del 100 % de la etiqueta `<MagicStatus>` y de estructuras HTML/estado.
- Mantenimiento de idioma y dialectos en el texto de salida.
- Expresividad reforzada en contenido NSFW (capacidad declarada explícitamente por el autor).
- No es un modelo de creación desde cero ni de continuación de relatos: su tarea es la reescritura.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Limpieza de manuscritos generados por LLM: un pipeline que recibe capítulos redactados por un modelo generalista, les adjunta la puntuación JEV por frase y los pasa por `rewrite4-medium` para obtener una versión con menos fórmulas y calcos, manteniendo la trama intacta.
- Edición asistida para autores de web novel: el modelo devuelve primero un diagnóstico por párrafos (clichés, traducción literal, ritmo), lo que sirve como informe de revisión que el autor humano puede aplicar o descartar.
- Preprocesado antes de publicación: integrado como paso final de una cadena de generación, reduce la huella estilística de IA antes de que el texto llegue a plataformas con detectores de contenido generado.
- Preservación de formato en pipelines con front-end: gracias a la retención reportada de etiquetas tipo `<MagicStatus>`, puede insertarse en flujos que generan texto con marcado HTML o estados de interfaz sin romper la estructura.
- Localización y adaptación de registro: para textos que deben mantener un idioma o dialecto concreto, el modelo declara capacidad de conservación lingüística, útil en equipos que trabajan con variantes del chino.
- Despliegue local en estaciones de trabajo: con la cuantización IQ4_XS (14,4 GB) cabe en GPUs de 16 GB, lo que permite a un escritor individual ejecutar el reescritor en su propia máquina sin enviar manuscritos a la nube.
- Investigación sobre estilo y detección de IA: el par dataset `rewrite-v15` más las métricas JEV publicadas permiten reproducir experimentos de eliminación de estilo LLM en chino.

## Benchmarks y rendimiento

El autor publica una evaluación propia basada en la métrica JEV (probabilidad de fórmula IA asignada por el clasificador `jevnovel3 0.8B`), no benchmarks estándar como MMLU o HumanEval. Los resultados corresponden a 13 muestras de alta dificultad de distintos géneros:

| Metrica | Original | rewrite4-medium (min_p) |
|---|---|---|
| JEV medio | 0,1692 | 0,1045 (-38,2 %) |
| Frases con JEV >= 0,20 | 173 | 54 (-68,8 %) |
| Frases con JEV >= 0,35 | 92 | no disponible (el autor indica mejora) |
| Tasa de truncamiento | no aplica | 0/13 |
| Solapamiento 4-gram con el original | no aplica | 0,274 |
| Retención de `<MagicStatus>` | no aplica | 100 % |

Comparativa de configuraciones de muestreo reportada por el autor:

| Configuracion | Truncamiento | JEV medio | Observacion |
|---|---|---|---|
| `t=0.90, p=0.95, rp=1.05` | 0–1/12 | 0,0659–0,1033 | Prohibida: el penalty provoca pérdida de palabras y errores de concordancia |
| `t=0.85, top_p=0.90, top_k=20, rp=1.00` | 0/12 | 0,1010 | Compromiso antiguo, ya descartado |
| `t=0.90, min_p=0.08, top_p=1.0, top_k=-1, rp=1.00` | 0/13 | 0,1045 | Configuración recomendada actual |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para Q8_0: el repo pesa 29,0 GB (27,1 GiB), por lo que la inferencia requiere del orden de 30 GB o más de VRAM para cargar los pesos completos, más margen para el contexto (el autor sugiere 14336–16384 tokens de contexto y `max_tokens` de hasta 10240).
- Alternativa recomendada por el autor: IQ4_XS en GGUF, 14,4 GB, ejecutable en GPUs de 16 GB.
- Alternativa de alta gama: FP8 (W8A8), indicada para 32 GB o 48 GB de VRAM y descrita como el peso principal en servicio en línea.
- GPUs: no se especifican modelos concretos; por tamaño, Q8_0 encaja en A100 40/80 GB, H100 y GPUs de consumo con 32 GB o más (por ejemplo, RTX 5090 si dispone de esa VRAM). IQ4_XS permite GPUs de 16 GB.
- Despliegue: llama.cpp / llama-server (formato nativo GGUF), vLLM (el autor menciona soporte de MTP y `min_p` en versiones recientes). Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles de forma numérica; el autor destaca que el cabezal MTP acelera la decodificación especulativa, sin cifras concretas.
- Parámetros de muestreo recomendados: `temperature=0.90`, `min_p=0.08`, `top_p=1.0`, `top_k=-1`, `repetition_penalty=1.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium (este) | ~27B denso | no disponible | Reescritura de narrativa china, eliminación de estilo IA | Apache 2.0 | GGUF Q8_0, IQ4_XS, FP8 |
| rewrite3 (generación previa, mismo autor) | no disponible | no disponible | Reescritura de narrativa china | Apache 2.0 (presumible) | GGUF y otras cuantizaciones |
| rewrite4-flash (mismo autor) | ~3B activos (MoE, según la card) | no disponible | Reescritura con inferencia rápida y anclaje de personas | no disponible | Checkpoints tempranos |
| rewrite4-small (planificado) | ~9B denso (Loop Transformer de SenseTime) | no disponible | Reescritura ligera para 8/12 GB | no disponible | No publicado |
| Qwen3.8-27B (base) | ~27B denso | no disponible | Modelo generalista | no disponible | safetensors |

No se dispone de comparación con modelos de reescritura de otros autores ni con benchmarks comunes en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado: no está diseñado para creación desde cero, continuación de relatos, código, matemáticas ni tareas generales; usarlo fuera de la reescritura degrada su utilidad.
- Dependencia estricta del prompt: el autor advierte que mezclar el `INSTRUCTION.txt` de `rewrite3` o prescindir de instrucciones reduce drásticamente la calidad de la reescritura.
- Sensibilidad al muestreo: activar `repetition_penalty`, `presence_penalty`, `frequency_penalty`, `top_p` o `top_k` produce, según el autor, pérdida de palabras, errores de concordancia y fallos de referente.
- Confusión de referentes en escenas con muchos personajes: el autor reconoce que el dataset `v15` es anterior a la mejora de anclaje de personas de `v16+`, con errores ocasionales de pronombre en cambios rápidos de hablante.
- Contenido NSFW: el modelo está explícitamente orientado a expresividad NSFW; requiere filtrado y políticas de uso en entornos de producción.
- Idioma: solo declara chino (zh); el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser un modelo de reescritura, el riesgo principal es la alteración de detalles de la trama, no la invención de hechos externos.
- Sesgos: no documentados por el autor.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara que el modelo es solo para fines de investigación y pide no usarlo para generación ilegal; conviene revisar la licencia del modelo base Qwen3.8-27B, no detallada aquí.
- Fecha de creación en el futuro respecto a la información habitual de modelos: el repo está fechado en diciembre de 2026, lo que conviene verificar antes de integrarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-medium-q8_0
- Dataset de entrenamiento: https://huggingface.co/datasets/beileng/rewrite-v15
- Colección rewrite4-flash: https://huggingface.co/collections/beileng/rewrite4-flash-6b1d6649badee1f4161b53bb
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
