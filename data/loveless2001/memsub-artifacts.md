# loveless2001/memsub-artifacts

## Resumen

`loveless2001/memsub-artifacts` no es un modelo generativo, sino un repositorio de artefactos de investigación del proyecto memsub (código en GitHub: loveless2001/memory). Contiene checkpoints de compactadores de caché KV (KV-cache compactors) entrenados sobre un Qwen3-4B-Instruct-2507 congelado, experimentos de memoria con sidecar sobre tareas sintéticas usando Qwen3-0.6B o modelos pequeños, y capturas numéricas de activaciones, características y sondas ajustadas.

El repositorio ocupa 32,9 GB y se creó el 20 de diciembre de 2026. Su relevancia es metodológica: documenta un intento de comprimir la caché KV para extender el contexto efectivo de un transformer, incluyendo un resultado negativo explícito ("NO-SHIP") para el run libre de fuga de datos `e1full-clean-v1-t1024-T8k`, que obtuvo un KL de agregación peor que la evicción emparejada (+0,0495, IC del 95 % [0,0272, 0,0715]) y `max_certified_depth = 0`.

El autor advierte de que son artefactos de investigación, no releases, y que los ficheros `.pt` son pickles de Python que solo deben cargarse si se confía en la fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: artefactos de investigación (compactadores de KV-cache, checkpoints de experimentos de memoria, capturas numéricas) sobre Qwen3-4B-Instruct-2507 y Qwen3-0.6B |
| Parametros totales | no disponible (el modelo base subyacente es Qwen3-4B-Instruct-2507 o Qwen3-0.6B, según el experimento) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los tags indican long-context y se menciona T1024/T8k en nombres de runs) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoints en `.pt` (pickles de Python) y arrays numéricos; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio agrupa tres bloques de artefactos. El primero, `compactor-checkpoints/`, contiene compactadores de caché KV para un Qwen3-4B-Instruct-2507 congelado, con snapshots por paso de entrenamiento y sin estado del optimizador. El segundo, `m4-sgm/`, recoge experimentos de memoria con sidecar sobre tareas sintéticas, usando Qwen3-0.6B o modelos pequeños, con checkpoints de estado de entrenamiento y resultados por ejecución. El tercero, `probe/`, `mergecert/` y `fullrecipe-telemetry/`, almacena capturas numéricas de activaciones, características y sondas ajustadas (solo arrays).

El detalle técnico más relevante es la calibración manual de la escala de logits de atención: no se almacena en los ficheros y debe fijarse a mano. Se indica usar 16 para `escape-e1-*` y `e1full-*`, los valores aprendidos de `attn_temp` para `escape-e2-*`, y 256 para el resto. El run `e1full-clean-v1-t1024-T8k` es el libre de fuga; su certificación fue NO-SHIP por peor KL de agregación frente a evicción emparejada. La certificación del run anterior `e1full-t1024-T8k` se declara inválida porque los documentos de evaluación se solapaban con su manifiesto de entrenamiento. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- No es un modelo con capacidades de inferencia propias: es un conjunto de artefactos de investigación.
- Los compactadores de KV-cache están diseñados para operar sobre Qwen3-4B-Instruct-2507 congelado y reducir el tamaño de la caché KV en escenarios de contexto largo.
- Los experimentos `m4-sgm` exploran memoria con sidecar sobre tareas sintéticas con Qwen3-0.6B o modelos pequeños.
- Se incluyen sondas ajustadas y capturas de activaciones para análisis interpretativo (features, probes).
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.
- No se documenta ningún modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación en compresión de caché KV: usar los checkpoints de `compactor-checkpoints/` como punto de partida para reproducir o extender los experimentos de compactación sobre Qwen3-4B-Instruct-2507, teniendo en cuenta que la escala de logits debe fijarse manualmente.
- Auditoría de metodología de evaluación: el repositorio documenta un caso de fuga de datos (solapamiento entre documentos de evaluación y manifiesto de entrenamiento) y su corrección, útil como referencia para diseñar protocolos de certificación.
- Análisis interpretativo de activaciones: las capturas numéricas de `probe/` y `mergecert/` permiten ajustar sondas y estudiar representaciones internas sin necesidad de reejecutar el modelo.
- Reproducción de resultados negativos: el resultado NO-SHIP de `e1full-clean-v1-t1024-T8k` sirve para validar pipelines de evaluación que deban detectar compactadores que empeoran el KL frente a evicción simple.
- Experimentos de memoria con sidecar en tareas sintéticas: `m4-sgm/` permite reproducir configuraciones con Qwen3-0.6B y comparar checkpoints de estado de entrenamiento por ejecución.
- Base para desarrollos de contexto largo: los artefactos pueden informar el diseño de mecanismos de compactación en pipelines propios, aunque no constituyen un componente listo para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo es la certificación del run `e1full-clean-v1-t1024-T8k`: KL de agregación peor que evicción emparejada en +0,0495 (IC del 95 % [0,0272, 0,0715]), con `max_certified_depth = 0`, resultado NO-SHIP.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 32,9 GB en disco y no se detalla el desglose por carpeta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; los checkpoints son ficheros `.pt` (pickles de Python) y arrays numéricos.
- Latencia y throughput: no disponibles.
- Advertencia de seguridad: los `.pt` son pickles de Python y solo deben cargarse si se confía en la fuente.

## Comparativa con modelos similares

No disponible. No se conocen repositorios comparables de artefactos de investigación sobre compactación de KV-cache con las mismas características documentadas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo desplegable: son artefactos de investigación, no releases.
- Los ficheros `.pt` son pickles de Python; cargarlos implica riesgo de ejecución de código si la fuente no es confiable.
- La escala de logits de atención no está almacenada y debe fijarse manualmente según la tabla indicada (16 para `escape-e1-*` y `e1full-*`, `attn_temp` aprendido para `escape-e2-*`, 256 para el resto); un valor incorrecto invalida los resultados.
- El run `e1full-clean-v1-t1024-T8k` está certificado como NO-SHIP: empeora el KL de agregación frente a evicción emparejada.
- La certificación del run `e1full-t1024-T8k` es inválida por solapamiento entre documentos de evaluación y manifiesto de entrenamiento.
- No se incluye estado del optimizador en los checkpoints de compactadores, lo que limita la reanudación exacta del entrenamiento.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loveless2001/memsub-artifacts
- Código del proyecto: https://github.com/loveless2001/memory
