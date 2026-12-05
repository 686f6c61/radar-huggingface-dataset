# adventists-ai/Sophon-Realtime-32B-Flash-BF16

## Resumen

Sophon-Realtime-32B-Flash-BF16 es la variante en precisión completa (BF16) del "thinker" del modelo Sophon-Realtime-32B-Flash, un sistema de voz a voz en tiempo real y full-duplex desarrollado por adventists-ai. El modelo resuelve el problema de la conversación hablada interactiva: recibe audio y devuelve audio directamente, permitiendo interrupciones y turnos solapados, a diferencia de los pipelines clásicos de ASR + LLM + TTS que introducen latencia acumulada. Se publica como repositorio de pesos para su despliegue con el stack vllm-omni.

La arquitectura se organiza en tres componentes: un thinker de 32B parámetros en BF16 (unos 63 GB de pesos), un talker y un conjunto de voces empaquetadas. Esta variante existe para hardware que no soporta FP8 (por ejemplo, NPUs Ascend o GPUs sin soporte de FP8) o para quien necesita los pesos sin cuantizar para investigación o cuantización propia. En una GPU de 80 GB conviene usar la release FP8 Flash, ya que el thinker BF16 por sí solo requiere aproximadamente 64 GB y suele desplegarse con paralelismo tensorial en dos dispositivos.

El modelo está publicado bajo licencia Apache-2.0, soporta chino e inglés y tiene un tamaño de repositorio de 75,9 GB. Su relevancia actual radica en la creciente demanda de asistentes de voz conversacionales de baja latencia con pesos abiertos y licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (sistema modular thinker + talker para audio a audio; el thinker es un modelo de 32B parámetros) |
| Parametros totales | 32B (thinker); total del sistema no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (esta release); FP8 (release Flash) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible describe un sistema compuesto por tres partes: un thinker de 32B parámetros en BF16 (aproximadamente 63 GB), un talker y un directorio de voces. El thinker es el componente de razonamiento y comprensión; el talker se encarga presumiblemente de la síntesis o generación de audio, aunque la model card no detalla su arquitectura interna ni el mecanismo exacto de acoplamiento entre ambos. El sistema está diseñado para operar en modo full-duplex, es decir, con flujos de entrada y salida simultáneos que permiten interrupciones.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se detallan innovaciones técnicas concretas más allá del propio diseño full-duplex y la integración con vllm-omni para el servicio. Los pesos del thinker FP8 de la release Flash se cuantizaron exactamente a partir de estos pesos BF16, y el talker y las voces son idénticos en ambas releases.

## Capacidades

- Conversación de voz a voz en tiempo real: entrada de audio y salida de audio directa, sin pipeline separado de ASR y TTS.
- Modo full-duplex: permite interrumpir al modelo y gestionar turnos solapados.
- Razonamiento y comprensión del lenguaje a través del thinker de 32B parámetros.
- Soporte multilingüe limitado a chino e inglés.
- Integración con el stack vllm-omni para servir el modelo.
- Demo en navegador disponible en Hugging Face Spaces, incluyendo uso de cámara según la model card.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de voz interactivos: el modelo puede mantener conversaciones habladas con interrupciones naturales gracias al diseño full-duplex, adecuado para interfaces de atención telefónica o asistentes embebidos.
- Atención al cliente automatizada por voz: al procesar audio de entrada y generar audio de salida en un solo sistema, reduce la latencia frente a pipelines encadenados y permite conversaciones multi-turno fluidas.
- Investigación en modelos de voz conversacionales: al publicarse los pesos BF16 sin cuantizar, sirve como base para estudiar cuantización, análisis de activaciones o ajuste fino.
- Despliegue en hardware sin soporte FP8: pensado explícitamente para NPUs Ascend 910C (con TP=2) y GPUs que no admiten FP8, lo que amplía las opciones de infraestructura.
- Prototipado de agentes de voz con cámara: la demo en Spaces con acceso a cámara sugiere escenarios de asistencia multimodal en tiempo real para pruebas de concepto.
- Evaluación comparativa de sistemas de voz abiertos: con licencia Apache-2.0 y pesos disponibles, permite reproducir y comparar resultados frente a otros sistemas de voz a voz en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El thinker BF16 ocupa aproximadamente 63 GB en pesos, por lo que en inferencia se estiman unos 64 GB de memoria solo para ese componente, más el talker y las voces.
- En una GPU de 80 GB (por ejemplo, A100 80 GB o H100 80 GB) la model card recomienda usar la release FP8 Flash en lugar de esta variante BF16.
- Para esta release BF16 se sugiere paralelismo tensorial sobre dos dispositivos; existe una guía comunitaria para Ascend 910C con TP=2 (PR #7 del repositorio).
- No cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB, etc.) sin cuantización adicional o paralelismo, según los requisitos de memoria indicados.
- Opciones de despliegue: stack vllm-omni con el código `flash/` del repositorio de GitHub, configurando memoria suficiente para el thinker.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sophon-Realtime-32B-Flash-BF16 | 32B (thinker) | no disponible | Apache-2.0 | Pesos en HF, código en GitHub | BF16, full-duplex, zh/en |
| Sophon-Realtime-32B-Flash (FP8) | 32B (thinker) | no disponible | Apache-2.0 | Pesos en HF | Misma familia, thinker cuantizado FP8, recomendado para una GPU de 80 GB |
| Otros sistemas de voz a voz abiertos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés; no se declara soporte de castellano.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado principalmente en zh/en puede presentar sesgos culturales y lingüísticos en esos dominios.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas de fidelidad en esta release.
- Longitud de contexto no documentada, lo que dificulta planificar conversaciones largas o entradas de audio extensas.
- Requisitos de memoria elevados: el thinker BF16 necesita alrededor de 64 GB y normalmente requiere dos dispositivos con paralelismo tensorial.
- La licencia Apache-2.0 permite uso comercial, pero debe revisarse el archivo `NOTICE` por las fuentes de los pesos empaquetados (voces y talker).
- El repositorio tiene pocas descargas (172) y ningún "like", lo que sugiere adopción temprana y poca validación comunitaria.
- No hay información sobre latencia real, throughput ni calidad de la síntesis de voz en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Release Flash (FP8): https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/adventists-ai/Sophon-Realtime
- Repositorio GitHub: https://github.com/adventists-ai/sophon-realtime
- Código de servicio `flash/`: https://github.com/adventists-ai/sophon-realtime/tree/main/flash
- Changelog: https://github.com/adventists-ai/sophon-realtime/blob/main/CHANGELOG.md
- Guía comunitaria Ascend 910C (PR #7): https://github.com/adventists-ai/sophon-realtime/pull/7
