# antdigital-ai/LingDT-Decision-Extract-4B-INT8

## Resumen

LingDT-Decision-Extract-4B-INT8 es la versión cuantizada a 8 bits del modelo LingDT-Decision-Extract-4B, desarrollado por Ant Digital Technologies. Se trata de un modelo compacto de 4.206.881.792 parámetros construido sobre el backbone Qwen3.5-4B que unifica cuatro capacidades nativas en un único modelo: extracción de información (Information Extract), selección de opción única (Choice), juicio booleano (Noul) y puntuación de candidatos (Score).

Su rasgo diferencial es que no genera respuestas de forma autorregresiva: tanto la extracción de información como la toma de decisiones estructuradas se realizan mediante predicción directa, devolviendo resultados estructurados con nombres de campo, fragmentos de texto extraídos y offsets de caracteres. Esto lo posiciona como una alternativa especializada y eficiente frente a enfoques generativos para tareas de IE y enrutamiento de agentes.

La relevancia actual del modelo radica en su rendimiento en extracción de información: según la evaluación interna del autor, alcanza un Macro F1 de 77,39 % y un Micro F1 de 74,76 % en un conjunto de 10 benchmarks, superando a baselines generativos como Qwen-4B y Qwen-27B. Esta versión INT8 reduce el peso del repositorio a 4,9 GB con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dense, no autorregresiva, basada en Qwen3.5-4B (qwen3_5_text) |
| Parametros totales | 4.206.881.792 |
| Parametros activos | no disponible (modelo dense, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (8 bits) |
| Idiomas soportados | Ingles y chino (segun model card y tags); el tag del Hub incluye tambien arabe (ar) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

LingDT-Decision-Extract-4B es un modelo dense construido sobre el backbone Qwen3.5-4B, con un diseño orientado a la predicción estructurada en lugar de la generación autoregresiva. El modelo unifica cuatro tareas nativas en una sola arquitectura: extracción de información guiada por esquema en lenguaje natural, selección de opción única, juicio booleano y puntuación de candidatos. En la tarea de extracción, el modelo identifica fragmentos relevantes directamente a partir de definiciones de campo en lenguaje natural y devuelve resultados estructurados con nombre de campo, texto extraído y offsets de caracteres, evitando la generación libre de respuestas.

El entrenamiento combina aprendizaje multi-granularidad unificado y un post-entrenamiento específico denominado Structured Decision Post-Training (SDPT), según se detalla en el informe técnico asociado (arXiv:2612.26357). No se dispone en la información proporcionada de datos concretos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o DPO. La versión INT8 aquí descrita es una cuantización del modelo base original; las notas de benchmarks y despliegue de la model card corresponden al modelo original.

## Capacidades

- Extracción de información guiada por esquema en lenguaje natural, con salida estructurada de nombre de campo, texto extraído y offsets de caracteres.
- Selección de opción única (single-choice) con predicción directa.
- Juicio booleano (Noul) y puntuación de candidatos (Score) para decisiones estructuradas.
- Enrutamiento de agentes (agent-routing) y predicción estructurada.
- Soporte multilingüe: inglés y chino documentados en la model card; el tag del Hub incluye también árabe.
- No es un modelo generativo autorregresivo, por lo que no está orientado a generación de texto libre, código o razonamiento abierto.

## Casos de uso

- Extracción de campos en documentos financieros: identificación de importes, fechas y contrapartes a partir de esquemas definidos en lenguaje natural, devolviendo offsets para trazabilidad; respaldado por 85,50 F1 en FinSlot.
- Procesamiento de diálogos orientados a tareas: extracción de slots en conversaciones de atención al cliente (84,60 F1 en RiSAWOZ).
- Procesamiento de transcripciones con ruido ASR: extracción robusta de información desde salidas de reconocimiento de voz (81,23 F1 en CATSLU-ASR).
- Clasificación y selección de opción única en pipelines de decisión: 80,94 % de exactitud macro en 15 benchmarks, adecuado para enrutamiento o selección de categoría.
- Enrutamiento de agentes: asignación determinista de peticiones a herramientas o subagentes mediante predicción directa en lugar de generación libre.
- Extracción de argumentos de eventos y relación de entidades en corpus de noticias o informes.
- Verificación booleana de condiciones y puntuación de candidatos en sistemas de ranking interno.

## Benchmarks y rendimiento

Los resultados corresponden al modelo original y a la evaluación interna del autor (escala 0–100, mayor es mejor).

| Capacidad | Conjunto de evaluación | Metrica | Resultado |
|---|---|---|---|
| Information Extract | 10 benchmarks | Macro F1 | 77,39 % |
| Information Extract | 10 benchmarks | Micro F1 | 74,76 % |
| Single-choice | 15 benchmarks | Exactitud macro | 80,94 % |
| Information Extract (FinSlot) | Dominio financiero | F1 | 85,50 |
| Information Extract (RiSAWOZ) | Dialogo orientado a tareas | F1 | 84,60 |
| Information Extract (CATSLU-ASR) | Ruido ASR | F1 | 81,23 |

Según la model card, LingDT-Decision-Extract-4B ocupa el primer puesto entre nueve modelos evaluados en Macro F1 y Micro F1, liderando 8 de los 10 benchmarks. Mejora el Macro F1 en 31,29 puntos sobre Qwen-4B, 12,32 puntos sobre Qwen-27B (ambos como baselines generativos) y supera a ScaleDown Extract en 30,68 puntos. No se han publicado en la información disponible resultados de benchmarks adicionales del modelo INT8 cuantizado.

## Requisitos de hardware

- Tamaño del repositorio: 4,9 GB en pesos INT8, lo que permite inferencia en una GPU de consumo de gama alta.
- VRAM estimada: aproximadamente 5–6 GB para pesos INT8, más memoria para el contexto y buffers de activación (dependiente de la longitud de contexto, no disponible).
- GPU recomendadas: adecuado para RTX 4090, RTX 3090 y GPUs de 8–12 GB; también compatible con A100/H100 para despliegue en servidor.
- Cabe en GPU de consumo: sí, en GPUs con al menos 8 GB de VRAM.
- Opciones de despliegue: Transformers (ejemplo en USAGE.md), plugins de vLLM y SGLang según la model card; no se menciona soporte de llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingDT-Decision-Extract-4B-INT8 | 4,2 B (INT8, 4,9 GB) | no disponible | Macro F1 77,39 % (IE) | Apache 2.0 | Hugging Face |
| LingDT-Decision-Extract-4B (original) | 4,2 B | no disponible | Macro F1 77,39 % (IE) | Apache 2.0 | Hugging Face |
| Qwen-4B (baseline generativo) | ~4 B | no disponible | IE Macro F1 46,10 % (31,29 pts por debajo) | no disponible en la informacion | Qwen |
| Qwen-27B (baseline generativo) | ~27 B | no disponible | IE Macro F1 65,07 % (12,32 pts por debajo) | no disponible en la informacion | Qwen |
| ScaleDown Extract | no disponible | no disponible | IE Macro F1 46,71 % (30,68 pts por debajo) | no disponible en la informacion | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo autorregresivo: no debe emplearse para generación de texto libre, desarrollo de código ni razonamiento abierto.
- Los benchmarks y notas de despliegue publicados corresponden al modelo original, no a esta versión INT8; la cuantización puede degradar la precisión respecto al modelo base y no hay métricas específicas del INT8.
- La evaluación es interna del autor y se basa en un conjunto de 10 y 15 benchmarks; no hay validación independiente en la información disponible.
- Idiomas documentados limitados a inglés y chino (con tag de árabe en el Hub); el soporte real para español no está confirmado.
- Longitud de contexto no disponible, lo que dificulta dimensionar casos de documentos muy largos.
- Riesgo de error en extracción de campos cuando el esquema o el texto de origen son ambiguos, propio de tareas de IE.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las dependencias del backbone Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antdigital-ai/LingDT-Decision-Extract-4B-INT8
- Modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Extract-4B
- Backbone: https://huggingface.co/Qwen/Qwen3.5-4B
- Informe técnico: https://arxiv.org/abs/2612.26357
- Documentación de uso: USAGE.md en el repositorio del modelo
