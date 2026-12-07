# naiss-se/ting-saga-0.4b-v1

## Resumen

`naiss-se/ting-saga-0.4b-v1` es el nivel 0 (Tier 0) de Ting, una cascada de decisión calibrada para sueco desarrollada por NAISS en colaboración con Renaissance Labs. No es un modelo generativo al uso, sino un clasificador ligero construido sobre el modelo de embeddings `naiss-se/sv-embed-saga-v2`, que actúa como enrutador rápido: puntúa casos del sector público sueco en milisegundos, resuelve directamente las decisiones de alta confianza y escala las inciertas a modelos mayores de la cascada (Tier 1 de 4B y Tier 2 de 31B).

El componente entrenable son tres cabezas de clasificación calibradas (`head_seed42.pt`, `head_seed43.pt`, `head_seed44.pt`, unos 38 MB en total), no los pesos del backbone. La propuesta es de predicción selectiva con calibración conformal: en lugar de forzar una respuesta para cada entrada, el sistema decide cuándo es fiable responder y cuándo delegar en un modelo superior.

Su relevancia radica en el enfoque de eficiencia y fiabilidad para dominios administrativos regulados: con un umbral conformal de 0,84, resuelve el 50,7% de los casos con una precisión del 93,53%, reduciendo el coste computacional del resto de la cascada. La licencia Apache-2.0 facilita su adopción en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Clasificador de cabezas sobre embedding backbone (no transformer generativo propio) |
| Parámetros totales | No disponible (cabezas ~38 MB; backbone `sv-embed-saga-v2` de tamaño no especificado, nombre sugiere ~0.4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos `.pt` de PyTorch) |
| Idiomas soportados | Sueco (sv) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El modelo es un ensemble de tres cabezas de clasificación entrenadas con semillas distintas (42, 43, 44) sobre las representaciones del modelo de embeddings `naiss-se/sv-embed-saga-v2`. La inferencia aplica temperatura de escalado (T = 0,90) para calibrar las probabilidades de salida, y un umbral conformal (τ₉₅ = 0,84) que define la frontera entre decisión resuelta y escalado a niveles superiores de la cascada.

El entrenamiento se orienta a calibración y predicción selectiva, no a generación. El repositorio incluye `metrics.json` con métricas de calibración en held-out, `tier0_embed_head.py` y `cascade_router.py` como referencia de inferencia y enrutador conformal de tres niveles, y `cascade_3tier_report.json` con la evaluación completa de la cascada. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste con RLHF/DPO.

## Capacidades

- Clasificación de casos del sector público sueco con salida probabilística calibrada.
- Predicción selectiva: resuelve directamente los casos de alta confianza y escala los inciertos (`p < 0,84`) al Tier 1 o Tier 2.
- Calibración conformal con ECE de 0,0287 en held-out, lo que permite umbrales de confianza interpretables.
- Ensemble de tres semillas para robustez de la decisión.
- Enrutamiento de cascada multi-nivel mediante `cascade_router.py`.
- Inferencia de baja latencia (milisegundos) por su naturaleza de clasificador ligero.
- No soporta generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Triaje de expedientes administrativos: el modelo puntúa cada caso entrante y resuelve automáticamente los de alta confianza, derivando solo los dudosos a modelos mayores, lo que reduce el coste de inferencia en la cascada.
- Moderación y clasificación de solicitudes ciudadanas: con un ECE de 0,0287, las probabilidades son fiables para fijar políticas de autoaprobación o revisión humana.
- Enrutamiento previo en pipelines de RAG o LLM: actúa como filtro Tier 0 que evita invocar modelos de 4B o 31B cuando la decisión es clara.
- Control de calidad con revisión humana selectiva: el umbral conformal permite dimensionar el volumen de casos que llegan a revisión manual manteniendo una precisión objetivo del 93,53%.
- Clasificación por lotes de documentación sueca: su coste computacional mínimo permite procesar grandes volúmenes en milisegundos por caso.
- Componente de decisión en sistemas de gobierno electrónico: integrable como servicio de clasificación con licencia Apache-2.0 para uso comercial.

## Benchmarks y rendimiento

Resultados held-out publicados por el autor (N = 5.949) en NAISS Ting SwedishDecisionBench v1:

| Métrica | Valor |
|---|---:|
| Precisión held-out (todos los casos) | 79,16% |
| ECE held-out | 0,0287 |
| Temperatura (T) | 0,90 |
| Umbral conformal (τ₉₅) | 0,84 |
| Cobertura selectiva (resuelta en Tier 0) | 50,7% |
| Precisión selectiva (resuelta en Tier 0) | 93,53% |

No se han publicado resultados comparativos con MMLU, HumanEval ni GSM8K en la información disponible, dado que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: muy baja; las cabezas suman ~38 MB y el backbone de embeddings requiere memoria modesta, aunque no se especifica su tamaño exacto.
- GPU recomendadas: cualquier GPU consumer (RTX 3060 o superior) es suficiente; también CPU para inferencia por lotes.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: PyTorch nativo con `tier0_embed_head.py` y `cascade_router.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia de milisegundos por caso según el autor; no se publican cifras exactas de throughput.

## Comparativa con modelos similares

| Modelo | Rol | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ting-saga-0.4b-v1` (Tier 0) | Enrutador calibrado | Cabezas ~38 MB + backbone | No disponible | Apache-2.0 | Hugging Face |
| `ting-qwen35-4b-v1` (Tier 1) | Juez de decisión 4B | ~4B | No disponible | Apache-2.0 | Hugging Face |
| `ting-gemma4-31b-v1` (Tier 2) | Juez de decisión 31B | ~31B | No disponible | Gemma | Hugging Face |

No se dispone de comparativas con clasificadores suecos externos en la información proporcionada.

## Limitaciones y advertencias

- Específico del dominio y del idioma: solo sueco y casos del sector público; no generaliza a otras lenguas ni tareas.
- No es un modelo generativo: no produce texto, motivaciones ni explicaciones; solo puntuaciones de clasificación.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea en el 6,47% de los casos resueltos en Tier 0 y en el 20,84% global.
- Depende del backbone `sv-embed-saga-v2`; sus limitaciones se heredan.
- El rendimiento está medido en un benchmark propio (SwedishDecisionBench v1); no hay validación independiente.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del backbone base.
- Para decisiones de alto impacto, el umbral conformal debe recalibrarse con datos propios del despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/ting-saga-0.4b-v1
- Modelo base: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Tier 1: https://huggingface.co/naiss-se/ting-qwen35-4b-v1
- Tier 2: https://huggingface.co/naiss-se/ting-gemma4-31b-v1
- Hemma flagship: https://huggingface.co/naiss-se/hemma-qwen4-35b-a3b-v0.5
- Hemma compacto: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.5
- Hemma Prelude: https://huggingface.co/naiss-se/hemma-prelude-9b-v0.4
