# discernnetwork/Discern-Genesis-9B

## Resumen

Discern-Genesis-9B es un modelo de clasificación de texto orientado a recompensa (*reward model*) publicado por discernnetwork. No es un entrenamiento nuevo: se trata de una copia sin cambios de los pesos de Kreflux-Reward-9B, desarrollado por Kreflux AI, a la que se le ha dado un nombre propio para fijar la línea base de la plataforma Discern. El modelo asigna una puntuación a un par prompt-respuesta, donde una puntuación mayor indica una respuesta mejor.

El modelo emplea la arquitectura Qwen3.5 en su variante de texto para clasificación de secuencias (`Qwen3_5TextForSequenceClassification`), con aproximadamente 7,94 mil millones de parámetros almacenados en pesos safetensors. Su función principal es servir como referencia de evaluación: en Discern, cada modelo enviado se compara contra esta línea base sobre el mismo conjunto de preguntas.

Su relevancia es operativa más que investigadora: proporciona a la comunidad un punto de comparación reproducible para modelos de recompensa, con licencia Apache-2.0 y compatibilidad con la librería `transformers`. La model card original de Kreflux-Reward-9B documenta el entrenamiento y los resultados, que no se reproducen aquí.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (variante de texto, clase `Qwen3_5TextForSequenceClassification`) |
| Parámetros totales | 7.936.688.640 (~7,94 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; la cuantización depende del usuario) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, SHA-256 `70ccc0e1cb51b4622f4420f346e5787f1fc6388c72270724b1d18fe017ebb897`) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5 en su configuración de texto para clasificación de secuencias. La cabececera de clasificación produce una puntuación escalar por par prompt-respuesta, lo que lo convierte en un *reward model*: puntuaciones más altas corresponden a respuestas consideradas mejores. Los detalles concretos de la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención) no están documentados en la información disponible.

Este repositorio no incluye entrenamiento propio. Los pesos son idénticos a los de Kreflux-Reward-9B (commit `3db13fcfcfdffdd976aaa961b08ff4dae4b16372`), y la única modificación técnica respecto al original es el campo `architectures` en `config.json`, que pasa de `Qwen3_5ForSequenceClassification` a `Qwen3_5TextForSequenceClassification` para que `transformers` cargue la clase correcta para el tipo `qwen3_5_text` y para que `discern check` lo reconozca. El tokenizer y la plantilla de chat son los mismos archivos que en el original. Los datos de entrenamiento, el número de tokens, la composición del dataset y si hubo RLHF o DPO no están disponibles en este repositorio; la model card original de Kreflux-Reward-9B es la fuente para esa información.

## Capacidades

- Puntuación de pares prompt-respuesta: devuelve una puntuación escalar donde valores más altos indican mejores respuestas.
- Clasificación de texto mediante la pipeline `text-classification` de `transformers`.
- Evaluación comparativa de modelos de recompensa como línea base en Discern.
- Compatibilidad con endpoints (`endpoints_compatible` en los metadatos del Hub).
- Soporte de plantilla de chat incluida en el repositorio.
- No dispone de generación de texto libre, tool calling, capacidades de agente, visión ni audio según la información disponible.

## Casos de uso

- Evaluación de modelos de recompensa: usar Discern-Genesis-9B como línea base para comparar candidatos sobre el mismo conjunto de preguntas, tal como hace la plataforma Discern.
- Filtrado de respuestas en pipelines de generación: puntuar pares prompt-respuesta y descartar las respuestas por debajo de un umbral, integrándolo como etapa de scoring tras un modelo generador.
- Construcción de datasets de preferencias: generar puntuaciones para ordenar pares de respuestas y derivar datos de entrenamiento para DPO o RLHF.
- Control de calidad en producción de asistentes conversacionales: evaluar respuestas candidatas de forma automática antes de mostrarlas al usuario, usando la puntuación como señal de aceptación.
- Investigación en alineación: medir la correlación entre la puntuación del modelo y juicios humanos en conjuntos de evaluación propios.
- Reproducibilidad de experimentos: fijar los pesos exactos mediante el SHA-256 documentado para replicar resultados de evaluación en entornos de CI.
- Benchmarking interno de modelos base: comparar variantes de un modelo propio contra esta referencia con una única métrica escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB solo para pesos (7,94 mil millones de parámetros), más overhead de activaciones y KV cache; en la práctica se recomienda disponer de 18-24 GB.
- En cuantización de 8 bits: alrededor de 8-9 GB de pesos; en 4 bits: alrededor de 4-5 GB de pesos. Los tipos de cuantización concretos publicados no están disponibles.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en precisión completa sin problemas de memoria; RTX 4090 (24 GB) es viable en bf16 con margen ajustado o en cuantización 8 bits.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y RTX 4080 en cuantización; en GPUs de 8-12 GB solo con cuantizaciones de 4 bits.
- Opciones de despliegue: `transformers` (librería declarada en el repositorio) y endpoints compatibles; no hay información sobre soporte verificado en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Discern-Genesis-9B | ~7,94 mil millones | no disponible | Reward model (text-classification) | Apache-2.0 | Hugging Face |
| Kreflux-Reward-9B | ~7,94 mil millones (mismos pesos) | no disponible | Reward model | Apache-2.0 | Hugging Face |

El único comparable directo documentado es Kreflux-Reward-9B, del que este modelo es una copia sin cambios en los pesos. No hay información sobre otros modelos comparables en la misma categoría y tamaño en la documentación disponible.

## Limitaciones y advertencias

- Es una copia sin cambios de los pesos de Kreflux-Reward-9B; cualquier sesgo, alucinación o limitación del original aplica igualmente aquí.
- Solo soporta inglés (`en`); no hay información sobre rendimiento en otros idiomas.
- No es un modelo generativo: no produce texto, solo puntuaciones, por lo que no debe usarse como generador.
- La longitud de contexto no está disponible, lo que impide garantizar el comportamiento en prompts largos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la puntuación puede no correlacionarse con la calidad real de las respuestas en dominios fuera del entrenamiento original.
- Licencia Apache-2.0: permite uso comercial, pero se deben conservar `LICENSE` y `NOTICE.txt` y respetar los términos del original.
- Kreflux AI no participa en Discern ni ha respaldado este repositorio; para soporte o detalles de entrenamiento hay que acudir a la model card original.
- La modificación del campo `architectures` en `config.json` es necesaria para la carga con `transformers`; usar la configuración original puede provocar errores de carga.

## Enlaces

- Hugging Face: https://huggingface.co/discernnetwork/Discern-Genesis-9B
- Modelo base original: https://huggingface.co/Kreflux-AI/Kreflux-Reward-9B
- Plataforma Discern: https://discern.network
