# antdigital-ai/LingDT-Decision-Fast-1.1

## Resumen

LingDT-Decision-Fast-1.1 es un modelo de decisión no autorregresivo desarrollado por Ant Digital, construido mediante ajuste fino sobre el backbone Ling-3.0-Tiny de inclusionAI. Su propósito no es generar texto libre, sino resolver tareas de predicción estructurada: selección múltiple nativa (multi-choice), extracción de información y clasificación multi-etiqueta en una única pasada de forward, lo que reduce drásticamente la latencia frente a esquemas autorregresivos o de evaluación por candidato. El modelo maneja 7,9 B parámetros totales con aproximadamente 1,3 B activos mediante arquitectura MoE híbrida, y soporta una ventana de contexto de 64 K tokens. Es relevante ahora porque propone un protocolo de "System One" (decisión rápida) que OpenRouter ha integrado en su Decisions API con el nuevo tipo de pregunta `multi_choice`, y porque encabeza rankings públicos como ZeroToN en métricas de selección exacta de conjuntos de respuestas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Bailing hybrid MoE (backbone Ling-3.0-Tiny), no autorregresiva para decisión |
| Parámetros totales | 7,9 B (cifra de la model card; recuento del repo sin verificar) |
| Parámetros activos | ~1,3 B |
| Longitud de contexto | 64 K tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code`) |

## Arquitectura y entrenamiento

El modelo parte de Ling-3.0-Tiny, un backbone de tipo Bailing hybrid con mezcla de expertos (MoE), y se ajusta para emitir predicciones estructuradas de forma no autorregresiva: en lugar de generar tokens uno a uno, predice el conjunto completo de respuestas o etiquetas en un solo paso. La model card describe cuatro modos de decisión: Multi-choice (nativo), Choice, Noul y Score. El modo Noul evalúa cada candidato por separado y combina resultados, mientras que Multi-choice nativo predice todo el conjunto de una vez, con una mejora de 13,86 puntos porcentuales en Micro SetEM y 3,23× de throughput frente a Noul. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

La innovación técnica destacada es el protocolo "System One" de decisión rápida, orientado a enrutamiento de agentes y extracción de información con baja latencia. El modelo cuenta con código personalizado (`custom_code`) para cargar la arquitectura.

## Capacidades

- Selección múltiple nativa (multi-choice): selecciona todos los candidatos correctos de un conjunto sin conocer de antemano cuántos son (conjuntos de 2 a 147 candidatos y 0 a 28 respuestas correctas, incluyendo conjunto vacío).
- Extracción de información estructurada (Information Extraction) con tipado de entidades.
- Clasificación multi-etiqueta y predicción estructurada.
- Modos de decisión Choice, Noul y Score además de Multi-choice.
- Enrutamiento de agentes (agent routing).
- Soporte multilingüe limitado a inglés y chino.
- Inferencia no autorregresiva de una sola pasada para decisiones.

## Casos de uso

- Enrutamiento de agentes: dado un conjunto de herramientas o subagentes candidatos, el modelo selecciona en una pasada cuáles son aplicables, con latencia mediana de 1,99 s en modo System One, adecuado para orquestadores que necesitan decidir rápido.
- Extracción de información en pipelines documentales: con 68,92 % de macro Typed F1 en 10 benchmarks, puede extraer campos tipados de documentos en inglés y chino sin generación libre.
- Moderación y clasificación multi-etiqueta: al predecir el conjunto completo de etiquetas aplicables de una vez, evita el coste de evaluar cada etiqueta por separado (3,23× más throughput que Noul).
- Preguntas de opción múltiple en sistemas de evaluación: 85,37 % de accuracy media en 15 benchmarks de single-choice, por delante de todos los modelos de 4 B evaluados.
- Selección de respuestas en bases de conocimiento: el modo Multi-choice nativo permite devolver todas las opciones válidas de un conjunto grande (hasta 147 candidatos), útil en recuperación y ranking.
- Despliegue en entornos con restricción de latencia: con 95,007 preguntas/s en una H20 con batch 512 y latencia P95 de 5,85 s, es apto para servicios de decisión de alto volumen.

## Benchmarks y rendimiento

| Benchmark / tarea | Métrica | Resultado |
|---|---|---|
| ZeroToN (Multi-choice nativo) | Micro SetEM | 65,23 % |
| ZeroToN | MN Macro SetEM | 52,90 % |
| ZeroToN | Dom-Macro SetEM | 53,81 % |
| ZeroToN | Micro F1 | 83,69 % |
| ZeroToN | MN Macro F1 | 78,28 % |
| ZeroToN | Dom-Macro F1 | 81,62 % |
| Multi-choice (13 benchmarks) | SetEM medio | 71,39 % |
| Information Extraction (10 benchmarks) | Macro Typed F1 | 68,92 % |
| Single-choice (15 benchmarks) | Accuracy media | 85,37 % |
| System One | Latencia mediana single-choice | 1,99 s |

Comparativas declaradas en la model card: Multi-choice nativo queda primero entre 24 modelos por 25,77 puntos porcentuales; Information Extraction supera en 3,85 puntos al resultado histórico de Qwen-27B; las speedups P50 son 1,47× sobre Lev-1.4B, 2,86× sobre SII-Decision-4B y 17,04× sobre SII-Decision-27B. En ZeroToN, con una H20 y batch 512, alcanza 95,007 preguntas/s frente a 29,459 de Noul, con latencia mediana de 3,25 s y P95 de 5,85 s. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el recuento de parámetros no está verificado y no se deben inferir tamaños de pesos ni VRAM a partir de él).
- GPU de referencia en las mediciones del autor: NVIDIA H20, con batch 512 para el benchmark de throughput.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (el modelo requiere `custom_code` y no se listan integraciones con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput medidos: 95,007 preguntas/s, latencia mediana 3,25 s y P95 5,85 s en ZeroToN con H20 y batch 512; latencia mediana single-choice de 1,99 s en System One.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LingDT-Decision-Fast-1.1 | 7,9 B totales / ~1,3 B activos | 64 K | 65,23 % Micro SetEM (ZeroToN); 85,37 % single-choice | Apache 2.0 | Hugging Face, ModelScope, OpenRouter, DTMaaS |
| Lev-1.4B | no disponible | no disponible | 1,47× más lento en P50 que LingDT | no disponible | no disponible |
| SII-Decision-4B | 4 B (por nombre) | no disponible | 2,86× más lento en P50 que LingDT | no disponible | no disponible |
| SII-Decision-27B | 27 B (por nombre) | no disponible | 17,04× más lento en P50 que LingDT | no disponible | no disponible |
| Qwen-27B (referencia histórica en IE) | 27 B (por nombre) | no disponible | 65,07 % macro Typed F1 (3,85 puntos por debajo) | no disponible | no disponible |

## Limitaciones y advertencias

- La etiqueta de idiomas del repo figura como "no disponibles", aunque la model card declara inglés y chino; no hay evidencia de soporte para castellano.
- Es un modelo de decisión, no un generador de texto libre: no debe usarse para tareas generativas abiertas.
- El alcance del recuento de parámetros no está verificado; no se deben inferir requisitos de VRAM a partir de él.
- Riesgo de alucinación en extracción de información: no se documentan controles específicos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el código personalizado (`custom_code`) debe revisarse antes de integrarlo en producción.
- No se documentan cuantizaciones ni integraciones con motores de inferencia estándar, lo que puede complicar el despliegue.
- Las métricas de rendimiento provienen de evaluaciones del propio autor y no han sido replicadas de forma independiente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.1
- Modelo base Ling-3.0-Tiny: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Colección HF: https://huggingface.co/collections/antdigital-ai/lingdt-decision-fast-11
- ModelScope: https://www.modelscope.cn/models/antdigital/LingDT-Decision-Fast-1.1
- OpenRouter: https://openrouter.ai/antdigital
- DTMaaS: https://maas.antdigital.com/models/modelservice-1795057387430001240
- ZeroToN (GitHub): https://github.com/antdigital-ai/ZeroToN
- Informe técnico (arXiv): https://arxiv.org/abs/2612.26357
- Decisions API de OpenRouter: https://openrouter.ai/docs/guides/features/decisions#5-multi_choice-multi-label-selection
