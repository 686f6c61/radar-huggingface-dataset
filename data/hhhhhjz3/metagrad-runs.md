# hhhhhjz3/metagrad-runs

## Resumen

MetaGradient runs (gemma-3-1b-it) es un repositorio de artefactos de investigación publicado por el usuario hhhhhjz3 en Hugging Face. No se trata de un modelo entrenado y listo para inferencia, sino de un volcado de los resultados de una serie de experimentos denominados MetaGradient, ejecutados sobre el modelo base unsloth/gemma-3-1b-it en el nodo de cómputo `orchard-flame-8` durante noviembre de 2026. El repositorio se copió el 10 de diciembre de 2026, antes de que finalizara la asignación del nodo, y ocupa aproximadamente 132,7 GB.

El contenido incluye ejecuciones de LoRA (`nums-metagrad_lora/` y `nums-sft/`) con sus checkpoints, experimentos de destilación de conocimiento (`kd/`), evaluaciones (`eval/`, `eval_results/`), ejecuciones de policy-gradient (`pg/`), así como logs de lanzamiento y ficheros de contabilidad (`logs/`, `ledger/`, `stamps/`). Se excluyeron del volcado el checkout de código, los entornos virtuales, las cachés, la copia del modelo base y el directorio local de Weights & Biases.

Por tanto, este repositorio es relevante únicamente como material de reproducibilidad para investigadores interesados en los experimentos MetaGradient sobre Gemma 3 1B, no como un modelo desplegable. El modelo subyacente es Gemma 3 1B en su variante instruction-tuned, un transformer decoder-only de aproximadamente 1.000 millones de parámetros desarrollado por Google DeepMind.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) |
| Parametros totales | ~1.000 millones (modelo base gemma-3-1b-it) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponibles |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | safetensors |

Nota: las especificaciones anteriores corresponden al modelo base unsloth/gemma-3-1b-it. El repositorio en sí contiene artefactos de experimentos (checkpoints LoRA, logs, resultados de evaluación), no un modelo consolidado con pesos listos para servir.

## Arquitectura y entrenamiento

El modelo base es Gemma 3 1B instruction-tuned, un transformer decoder-only de la familia Gemma 3 de Google DeepMind. El repositorio no documenta la arquitectura interna del modelo base más allá de la referencia a unsloth/gemma-3-1b-it, por lo que los detalles sobre atención, normalización o composición del dataset de preentrenamiento no están disponibles en la información proporcionada.

En cuanto al entrenamiento realizado en este repositorio, la model card describe ejecuciones de LoRA sobre el modelo base (`nums-metagrad_lora/` y `nums-sft/`), experimentos de destilación de conocimiento (`kd/`) y ejecuciones de policy-gradient (`pg/`). No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Los paths en configuraciones y logs hacen referencia al clúster original y no son portables fuera de él. El repositorio incluye `runs/SYMLINKS.tsv`, que lista los enlaces simbólicos del árbol original: los enlaces a ficheros se almacenan como copias de sus destinos, mientras que los enlaces a directorios solo se listan.

## Capacidades

Las capacidades descritas a continuación corresponden al modelo base gemma-3-1b-it, no a los artefactos del repositorio, que no constituyen un modelo servible:

- Generación de texto y razonamiento general, propio de un modelo instruction-tuned de la familia Gemma 3.
- Generación de código y resolución de problemas matemáticos básicos, según las capacidades habituales del modelo base.
- Capacidades multilingües del modelo base Gemma 3 (los idiomas concretos no están disponibles en la información proporcionada).
- Soporte de tool calling y function calling: no disponible en la información proporcionada para esta variante.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.
- El repositorio en sí no ofrece inferencia: contiene checkpoints LoRA, logs y resultados de evaluación, no un modelo consolidado.

## Casos de uso

- Reproducibilidad de experimentos MetaGradient: el repositorio permite a otros investigadores inspeccionar los checkpoints LoRA, logs y resultados de evaluación de las ejecuciones realizadas en `orchard-flame-8`, siempre que reconstruyan el entorno del clúster a partir de las configuraciones.
- Auditoría de experimentos de destilación de conocimiento: los artefactos de `kd/` permiten analizar cómo se comportó la destilación sobre gemma-3-1b-it y comparar los resultados con las ejecuciones de SFT.
- Estudio de policy-gradient sobre modelos pequeños: los directorios `pg/` contienen ejecuciones de policy-gradient y evaluación que pueden servir como referencia para investigaciones similares con modelos de ~1B parámetros.
- Análisis de contabilidad y trazabilidad de entrenamiento: `logs/`, `ledger/` y `stamps/` documentan los lanzamientos y el bookkeeping, útiles para estudiar la gestión de ejecuciones en clúster.
- Punto de partida para fine-tuning posterior: los checkpoints LoRA almacenados en `runs/nums-metagrad_lora/` y `runs/nums-sft/` podrían reutilizarse como inicialización en nuevos experimentos sobre gemma-3-1b-it, previa verificación de compatibilidad.
- Docencia y formación en experimentación con LLM: el volcado completo de ejecuciones sirve como ejemplo realista de estructura de artefactos de investigación (checkpoints, evaluaciones, logs) para cursos o talleres.
- Comparación de metodologías de ajuste: al coexistir LoRA, SFT, destilación y policy-gradient en un mismo repositorio, es posible contrastar enfoques sobre una misma base de ~1B parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio no contiene un modelo servible, por lo que no aplican requisitos de inferencia directos sobre él.
- Para el modelo base gemma-3-1b-it, la inferencia en precisión completa (BF16) requiere del orden de 2 GB de VRAM, estimación orientativa que no está confirmada en la información proporcionada.
- GPU recomendadas para el modelo base: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: el modelo base de ~1B parámetros es apto en principio para GPU de consumo, pero no se confirma en la documentación disponible.
- Opciones de despliegue: no disponible en la información proporcionada.
- Latencia y throughput: no disponible en la información proporcionada.
- Para reproducir los experimentos del repositorio sería necesario reconstruir el entorno del clúster `orchard-flame-8`, cuyos detalles no se incluyen (se excluyeron el checkout de código y los entornos virtuales).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MetaGradient runs (este repo) | ~1B (base gemma-3-1b-it) | no disponible | Gemma Terms of Use | Artefactos de investigación, no servible |
| unsloth/gemma-3-1b-it | ~1B | no disponible | Gemma Terms of Use | Pesos listos para inferencia en Hugging Face |
| Gemma 3 1B (Google DeepMind) | ~1B | no disponible | Gemma Terms of Use | Pesos oficiales |
| Otros modelos de ~1B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a variantes del mismo modelo base, ya que la información proporcionada no incluye datos de rendimiento que permitan contrastar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- El repositorio no es un modelo desplegable: contiene artefactos de experimentos (checkpoints LoRA, logs, resultados de evaluación), no pesos consolidados para inferencia.
- Los paths en configuraciones y logs hacen referencia al clúster original y no son portables; la reproducción requiere reconstruir el entorno, que no se incluye.
- Se excluyeron del volcado el código, los entornos virtuales, las cachés, la copia del modelo base y el directorio de Weights & Biases, lo que dificulta la reproducibilidad completa.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones específicas; es necesario revisar los términos en ai.google.dev/gemma/terms antes de cualquier uso.
- Los sesgos conocidos del modelo base no están documentados en la información proporcionada.
- El riesgo de alucinación del modelo base no está cuantificado en la información disponible.
- Las limitaciones de contexto e idioma del modelo base no están disponibles en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no cuenta con pipeline declarado; no hay evidencia de validación por parte de la comunidad.
- La fecha de creación (2026-12-10) y el tamaño del repo (132,7 GB) deben tenerse en cuenta al planificar la descarga y el almacenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hhhhhjz3/metagrad-runs
- Modelo base: https://huggingface.co/unsloth/gemma-3-1b-it
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
