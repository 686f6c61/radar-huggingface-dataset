# balllvin/dory-2.0-SDL-OBLITERATED

## Resumen

Dory 2.0 SDL Obliterated es un checkpoint en precisión completa BF16 de un transformer con bucles (*looped transformer*) de aproximadamente 4.116 millones de parámetros, publicado por el usuario balllvin y derivado de `balllvin/Dory2.0-4B-OBLITERATED`. Su rasgo diferencial es Super Dynamic Looping (SDL): un único probe de disparo (`sdl_trigger_probe.d2sp`) que ajusta la profundidad de bucle del transformer token a token entre 1, 2 y 4 pasadas dentro de una misma respuesta, en lugar de fijar una profundidad por turno o por respuesta completa.

El modelo está etiquetado como *abliterated* (eliminación de direcciones de rechazo) y está orientado a generación de texto conversacional en inglés, con soporte de modo de razonamiento (etiquetas think). Su relevancia práctica reside en que SDL combina la capacidad de razonamiento de 4 pasadas con el coste de 1-2 pasadas en tokens triviales, manteniendo continuidad de estado oculto mediante *backfill* exacto en las transiciones hacia arriba.

Según la model card, en 8 tareas retenidas de BigCodeBench SDL obtiene 6/8 (75%) frente a 5/8 (63%) con 4 bucles fijos, con empate exacto al 100% en decodificación greedy con 4 bucles fijos y una reducción de 14x en el error de estado oculto frente a saltarse bucles de forma ingenua. El repositorio ocupa 8,3 GB y se ejecuta con el runner CUDA del proyecto `dory2-infer`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), Super Dynamic Looping (profundidad 1, 2 o 4 por token) |
| Parametros totales | 4.116.202.816 (~4,12 mil millones) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Checkpoint publicado en BF16; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (BF16), mas probe `sdl_trigger_probe.d2sp` |
| Modelo base | balllvin/Dory2.0-4B-OBLITERATED |
| Pipeline | text-generation |
| Tamano del repositorio | 8,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer con bucles: el mismo bloque se aplica repetidamente (hasta 4 pasadas) sobre el estado oculto, lo que permite un razonamiento iterativo con un número de pesos mucho menor que un transformer estándar de profundidad equivalente. Sobre esa base, SDL añade un probe compacto (`sdl_trigger_probe.d2sp`) que decide la profundidad de bucle por token entre 1, 2 y 4 pasadas. Existen dos modos documentados: SDL *full bidirectional* y SDL *hybrid*.

El mecanismo clave es el *hidden state backfill* exacto: cuando un token sube de profundidad (por ejemplo, de 2 a 4 bucles), el modelo replica únicamente el segmento diferido en las capas profundas, en lugar de saltarse bucles de forma ingenua, que corrompe el estado recurrente y el historial de atención. En la prueba de continuidad el modelo obtiene coincidencia greedy exacta del 100% frente a 4 bucles fijos, con 14x menos error de estado oculto y solo 48 tokens de backfill en las 8 tareas de codigo evaluadas.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO. La etiqueta *abliterated* indica que el checkpoint deriva de un modelo modificado para retirar direcciones de rechazo, lo que es una intervención posterior al entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento iterativo con profundidad de bucle adaptativa (1, 2 y 4 pasadas) por token, con capacidad de 4 bucles reservada para tokens difíciles.
- Modo de razonamiento ("thinking" mediante etiquetas think, según la model card), activado en las evaluaciones publicadas.
- Generación de código: evaluado en BigCodeBench (8 tareas retenidas), con 6/8 resueltas en ambos modos SDL.
- Control por token de la profundidad de bucle: reduce la profundidad en tokens rutinarios y en el formateo de la respuesta tras cerrar las etiquetas think.
- No se documentan capacidades de tool calling / function calling, uso de agentes, visión, audio ni matemáticas específicas.

## Casos de uso

- Generación de código asistida con razonamiento variable: el modelo asigna 4 bucles a los tokens de diseño de algoritmos y 1-2 bucles a boilerplate y formato, reduciendo pasadas efectivas respecto a 4 bucles fijos (99.288-100.428 pasadas efectivas frente a 84.680 en 4 bucles fijos para ~25.000 tokens de salida; nótese que en el experimento publicado la cifra absoluta de pasadas efectivas fue mayor para SDL).
- Evaluación de técnicas de profundidad adaptativa: SDL sirve como referencia reproducible para investigar *dynamic looping* en transformers con bucles, con trazas de evaluación publicadas.
- Resolución de tareas de programación de tipo BigCodeBench en un banco de pruebas controlado, comparando SDL full bidirectional, SDL hybrid y 4 bucles fijos.
- Asistente de chat en inglés con modo de razonamiento: la transición a profundidad baja tras cerrar las etiquetas think reduce el coste de formatear la respuesta final.
- Investigación sobre *abliteration*: al heredar la variante OBLITERATED, es útil para estudiar el efecto de la eliminación de direcciones de rechazo combinada con bucles dinámicos.
- Prototipado de inferencia CUDA de un solo modelo en memoria: el checkpoint BF16 de ~8 GB cabe en una GPU de 24 GB, lo que permite ejecutar prototipos de investigación sin infraestructura de grande escala.

## Benchmarks y rendimiento

Resultados publicados en la model card (ejecuciones BF16 en vivo, razonamiento activado, decodificación greedy, probe `sdl_trigger_probe.d2sp`):

| Benchmark | SDL full bidirectional | SDL hybrid | 4 bucles fijos |
|---|---|---|---|
| BigCodeBench (8 tareas retenidas) | 6/8 (75%) | 6/8 (75%) | 5/8 (63%) |
| Continuidad de estado oculto | 100% coincidencia greedy exacta (error de estado 14x menor) | 100% coincidencia greedy exacta | Referencia |

| Metrica | SDL full bidirectional | SDL hybrid | 4 bucles fijos |
|---|---|---|---|
| Tokens de salida | 25.653 | 25.358 | 21.170 |
| Pasadas efectivas de bucle | 100.428 | 99.288 | 84.680 |
| Tokens de backfill | 48 | 0 | 0 |
| Paradas por repetición en bucle | 0 | 0 | 0 |

Las pasadas efectivas equivalen a los tokens de salida ponderados por la profundidad de bucle aplicada a cada token; los porcentajes están redondeados. No hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~8,3 GB en BF16 (tamaño del repo); no se documentan cuantizaciones del checkpoint publicadas que permitan estimar requisitos menores.
- GPU recomendadas: el checkpoint BF16 de ~4,12B parámetros cabe en GPUs consumer de 16 GB y 24 GB (RTX 4090, RTX 4080/TI) y en GPUs profesionales tipo A100/H100 con holgura amplia; la model card solo documenta ejecución en CUDA con `--device cuda --dtype bfloat16`.
- Cabe en GPU consumer: sí, en GPUs de 16 GB o más en BF16; en consumo se requiere la VRAM del checkpoint más el KV cache y el probe.
- Opciones de despliegue: el flujo documentado es el runner propio de `Balllvin/dory2-infer` (`cuda/python/run_sdl_live_bench.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la card solo aporta el cómputo de pasadas efectivas por tokens generados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| balllvin/dory-2.0-SDL-OBLITERATED | ~4,12B | no disponible | openmdw-1.1 | Hub de Hugging Face, 0 descargas, 0 likes | Looped transformer con SDL, BF16, solo inglés |
| balllvin/Dory2.0-4B-OBLITERATED | ~4B (no confirmado) | no disponible | no disponible | Hub de Hugging Face | Modelo base de este checkpoint; sin bucles dinámicos documentados |
| Alternativas generales de ~4B (por ejemplo, familias de 3-4B abiertas) | ~3-4B | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No hay datos suficientes en la información proporcionada para una comparativa numérica con modelos de la misma categoría; los únicos datos de rendimiento disponibles son los tres modos de ejecución internos (SDL full bidirectional, SDL hybrid y 4 bucles fijos).

## Limitaciones y advertencias

- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de alineación en la información disponible.
- Sesgos conocidos: no se documenta análisis de sesgos; el modelo es "abliterated", lo que retira direcciones de rechazo y puede aumentar la probabilidad de respuestas no filtradas en producción.
- Idiomas: solo inglés; no hay soporte multilingüe documentado.
- Longitud de contexto: no disponible, lo que impide calcular requisitos de KV cache y latencia para conversaciones largas.
- Restricciones de licencia: licencia openmdw-1.1 (etiquetada como "other"); conviene revisar los términos del texto completo antes de uso comercial, y la licencia del modelo base OBLITERATED.
- Infraestructura no estándar: SDL requiere el probe `sdl_trigger_probe.d2sp` y el runner CUDA de `dory2-infer`; no hay integración documentada con vLLM, llama.cpp, Ollama ni TGI, lo que limita su despliegue en producción.
- Efecto del modo SDL: en el experimento publicado SDL aumentó las pasadas efectivas totales respecto a 4 bucles fijos (99.288-100.428 frente a 84.680) y los tokens de salida (25.358-25.653 frente a 21.170); las ventajas son de precisión y continuidad de estado, no de ahorro de cómputo bruto en esas tareas.
- Reproducibilidad: los resultados se basan en 8 tareas retenidas de BigCodeBench con decodificación greedy y un único probe; la model card remite a barridos adicionales en un dataset externo.
- Madurez del artefacto: el repo se publicó el 2026-12-30 con 0 descargas y 0 likes; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/dory-2.0-SDL-OBLITERATED
- Modelo base: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED
- Dataset de resultados de evaluación SDL: https://huggingface.co/datasets/balllvin/dory-2-sdl-eval-results
- Runner de inferencia CUDA: https://github.com/Balllvin/dory2-infer
