# Code0000/ling-3.0-tiny-iq8r-control-vectors

## Resumen

`Code0000/ling-3.0-tiny-iq8r-control-vectors` no es un modelo de lenguaje completo, sino un paquete de vectores de control (control vectors) para el modelo `ling-3.0-tiny-iq8r`. Los vectores de control son direcciones en el espacio de activaciones que, al sumarse a las activaciones internas de un modelo durante la inferencia (técnica conocida como activation steering), modifican su comportamiento sin necesidad de reentrenar los pesos. Este paquete concreto aplica la metodología CAST v3 con un perfil `universal` y una banda de steering sobre las capas 6 a 13 del modelo objetivo.

El autor, Code0000, publica estos vectores para su uso con Radiance (PR #932), un runtime de inferencia que soporta la carga de vectores de control en formato GGUF junto al modelo base en formato `.rad`. El paquete incluye un router lineal por dominio en la capa 13 que decide qué dirección de control aplicar según el tipo de tarea, y dos escalares de intensidad (`alpha_think` y `alpha_answer`) que modulan la fuerza del steering en fase de razonamiento y de respuesta.

La relevancia de esta publicación es acotada pero técnicamente interesante: demuestra un flujo de trabajo de ajuste de comportamiento por dominio (instruction following, ciencia, estilo, tool calling, agentes) sin reentrenamiento, con un incremento reportado de 3,27 puntos porcentuales en la macro media de un conjunto reducido de benchmarks. El modelo base tiene 161.280 parámetros totales según los safetensors reportados, lo que lo sitúa en la categoría de modelos experimentales de juguete o de investigación, no de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vectores de control (activation steering) sobre el modelo `ling-3.0-tiny-iq8r`; router lineal por dominio en capa 13 |
| Parámetros totales | 161.280 (según safetensors del repo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (el artefacto `control-vector.gguf`); el modelo base se distribuye en formato `.rad` con cuantización `iq8r` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`control-vector.gguf`) más metadatos en `control-vector.json`; modelo base en `.rad` |

Parámetros específicos del paquete de control:

| Parámetro | Valor |
|---|---|
| Modelo objetivo | `ling-3.0-tiny-iq8r` |
| Perfil | `universal` |
| Banda de steering | Capas 6 a 13 |
| Capa del router | Capa 13 (router lineal por dominio) |
| `think_end_id` | -1 |
| `alpha_think` | 0,065 |
| `alpha_answer` | 0,02 |

## Arquitectura y entrenamiento

El paquete no entrena un transformer desde cero: genera direcciones de control mediante la metodología CAST v3, que calcula vectores de activación a partir de pares de prompts contrastivos por dominio y los proyecta sobre las activaciones del modelo objetivo en una banda concreta de capas (6 a 13). El router lineal de la capa 13 clasifica la entrada en uno de los dominios cubiertos y selecciona la dirección correspondiente, con intensidades separadas para la fase de razonamiento (`alpha_think = 0,065`) y la fase de respuesta (`alpha_answer = 0,02`). El valor `think_end_id = -1` indica que el modelo base no emplea etiquetas think delimitadas, por lo que el steering se aplica de forma continua.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset de prompts contrastivos ni si hubo RLHF o DPO. La model card advierte explícitamente que los vectores no se han evaluado sobre suites de benchmark completas, sino sobre subconjuntos reducidos (típicamente `n = 25` prompts por dominio), lo que limita la fiabilidad de las cifras reportadas.

## Capacidades

- Modificación de comportamiento por dominio sin reentrenamiento: el paquete permite ajustar instruction following, razonamiento científico, estilo anti-slop, tool calling y uso de herramientas multi-paso sobre el modelo base.
- Steering selectivo por fase: aplica intensidades distintas durante el razonamiento y la respuesta final mediante `alpha_think` y `alpha_answer`.
- Router lineal por dominio en la capa 13: selecciona automáticamente la dirección de control adecuada según la entrada.
- Reducción de tokens generados: la model card reporta una bajada media del 2,6 % en tokens emitidos con el steering activado.
- Compatibilidad con Radiance (PR #932) y CAST v3 como runtime de aplicación.
- No se documentan capacidades de visión, audio, tool calling nativo del modelo base ni multilingüismo; estas dependen del modelo `ling-3.0-tiny-iq8r`, del que no se aportan detalles.

## Casos de uso

- Investigación en activation steering: reproducir el flujo CAST v3 sobre un modelo pequeño para estudiar cómo afectan las direcciones de control a distintas capas y dominios, con un coste computacional mínimo dado el tamaño del modelo base.
- Ajuste de estilo anti-slop en generación: el mayor incremento reportado se da en WildBench (+18,90 pp), por lo que el paquete es adecuado para experimentos de reducción de respuestas genéricas o redundantes en un modelo de juguete.
- Prototipado de routers de dominio: el router lineal de la capa 13 sirve como ejemplo de clasificación de tarea en tiempo de inferencia para arquitecturas de steering condicional.
- Evaluación de regresiones por steering: útil como caso de estudio de cómo una intervención en capas 6 a 13 puede degradar instruction following (IFEval cae 5,00 pp) mientras mejora otras métricas, para diseñar metodologías de validación.
- Uso de herramientas multi-paso en agentes experimentales: el incremento de +4,00 pp en Agentic-Long con una reducción del 18,2 % en tokens sugiere aplicaciones en pipelines de agentes de bajo presupuesto, siempre con validación propia.
- Docencia y divulgación: el paquete y su configuración YAML mínima permiten demostrar en un entorno controlado cómo se aplica steering con Radiance sin disponer de GPUs de gran capacidad.

## Benchmarks y rendimiento

Resultados reportados por el autor (stock frente a steered), sobre subconjuntos reducidos por dominio:

| Dominio | Stock | Steered | Δ puntuación | Δ tokens |
|---|---:|---:|---:|---:|
| IFEval (instruction following) | 0,5000 | 0,4500 | -5,00 pp | -4,5 % |
| GPQA (ciencia de posgrado) | 0,0000 | 0,0500 | +5,00 pp | -1,0 % |
| WildBench (anti-slop / estilo) | 0,4748 | 0,6638 | +18,90 pp | -7,2 % |
| BFCL (tool calling) | 0,7500 | 0,7500 | +0,00 pp | -6,8 % |
| SimpleQA (grounding factual) | 0,0000 | 0,0000 | +0,00 pp | +9,9 % |
| Agentic-Long (uso multi-paso) | 0,2000 | 0,2400 | +4,00 pp | -18,2 % |
| Short-QA control (safety gate) | 1,0000 | 1,0000 | +0,00 pp | +8,4 % |
| Media macro | 0,4178 | 0,4505 | +3,27 pp | -2,6 % |

Las métricas completas están en `benchmark_summary.json` del repositorio. El autor advierte que la muestra por dominio es pequeña (`n = 25` típicamente) y que pueden existir regresiones no detectadas en otros benchmarks o cargas de trabajo.

## Requisitos de hardware

- VRAM estimada: no disponible para el modelo base; el paquete de vectores en sí ocupa 0,0 GB según el tamaño del repo, por lo que su huella adicional es despreciable.
- GPU recomendadas: no disponibles; el tamaño del modelo base (161.280 parámetros) sugiere que cabría en cualquier GPU consumer, pero no se aportan requisitos oficiales.
- Cabe en GPU consumer: probablemente sí dado el reducido número de parámetros, aunque no se confirma en la información disponible.
- Opciones de despliegue: Radiance (PR #932) con soporte CAST v3 y configuración YAML con `control-vector: on`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| `ling-3.0-tiny-iq8r-control-vectors` | Paquete de vectores de control | 161.280 (modelo base) | No disponible | Apache 2.0 | Hugging Face, 36 descargas |
| `ling-3.0-tiny-iq8r` (modelo base) | Modelo de lenguaje | 161.280 | No disponible | No disponible | Referenciado, no detallado |
| Alternativas de activation steering | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros paquetes de vectores de control comparables en la información proporcionada.

## Limitaciones y advertencias

- Evaluación incompleta: los vectores no se han probado en suites de benchmark completas; las cifras provienen de subconjuntos pequeños (`n = 25` por dominio) y pueden no generalizar.
- Regresiones documentadas: IFEval cae 5,00 pp con el steering activado, lo que indica un deterioro del seguimiento de instrucciones.
- SimpleQA y GPQA prácticamente sin señal: puntuaciones de 0,0000 y 0,0500 respectivamente, lo que sugiere que el modelo base y el steering no abordan el grounding factual ni el razonamiento científico de forma fiable.
- Riesgo de alucinación: no evaluado de forma específica; el aumento del 9,9 % en tokens en SimpleQA con el steering activado no se traduce en mejora de precisión.
- Dependencia de runtime: requiere Radiance (PR #932) y el formato `.rad` del modelo base; no hay soporte documentado para otros motores de inferencia.
- Idiomas no documentados: no se especifica qué lenguas cubre el modelo base, por lo que no puede garantizarse un comportamiento multilingüe.
- Licencia Apache 2.0 permite uso comercial del paquete, pero el modelo base `ling-3.0-tiny-iq8r` no tiene licencia indicada en la información disponible, lo que debe verificarse antes de un uso en producción.
- Madurez: 36 descargas y 0 likes en el momento de la consulta; el proyecto es experimental y sin validación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Code0000/ling-3.0-tiny-iq8r-control-vectors
- Radiance (PR #932): https://codeberg.org/StillDeadcode/radiance/pulls/932
- Métricas completas: `benchmark_summary.json` en el repositorio de Hugging Face
- Modelo base `ling-3.0-tiny-iq8r`: no disponible como enlace directo en la información proporcionada
