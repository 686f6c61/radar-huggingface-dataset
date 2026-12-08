# d33bs/omnimorphic

## Resumen

Omnimorphic es un prototipo de investigación de "world model" para imágenes de microscopía de fluorescencia 3D. Desarrollado por el usuario d33bs, el modelo predice cómo se vería una imagen de fluorescencia 3D bajo ediciones locales propuestas sobre máscaras de núcleos celulares, y utiliza esas predicciones para puntuar la calidad de dichas ediciones. Se trata de un renderizador de imagen aprendido acompañado de rankers directos y predictivos, entrenados sobre nueve volúmenes anotados del conjunto BlastoSPIM.

El modelo no es un modelo de lenguaje ni un segmentador de propósito general: es un componente de evaluación dentro de un pipeline de segmentación de núcleos en imágenes de fluorescencia 3D. Su relevancia es acotada y explícitamente de investigación: el propio autor advierte que una mejor predicción de imagen no se tradujo en una mejor segmentación, y que ninguna prueba ha demostrado una ganancia fiable en la segmentación completa. Los resultados de transferencia externa (BBBC050) muestran un fallo claro de generalización.

El repositorio corresponde al bundle "job-148" e incluye pesos en safetensors, un recibo de entrenamiento, ajustes de calibración del evaluador y registros de inferencia verificada. El tamaño del repositorio es de 0,0 GB según Hugging Face, lo que sugiere que los artefactos pueden no estar completamente alojados o que el peso es mínimo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Renderizador de imagen aprendido más rankers directos y predictivos (world model para microscopía 3D); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (`scorers.safetensors`) con checksums SHA-256 |

## Arquitectura y entrenamiento

La arquitectura concreta (tipo de red, número de capas, dimensión de embeddings) no está detallada en la información disponible. El sistema se compone de un renderizador de imagen aprendido que predice la apariencia de un canal de fluorescencia 3D bajo ediciones propuestas de máscaras de núcleos, junto con rankers (directo y predictivo) que puntúan esas ediciones. Se incluyen además ajustes de calibración del evaluador (`calibration-E4.json` y `calibration-E8.json`) ajustados sobre validación.

El entrenamiento se realizó sobre nueve volúmenes anotados del archivo de entrenamiento público BlastoSPIM 1.0 (licencia CC0). No se especifica el número de tokens, épocas, composición detallada del dataset ni si hubo técnicas de alineación como RLHF o DPO (no aplicables en este dominio). El autor reporta que el renderizador aprendido alcanza un error absoluto medio de 0,134 frente a 0,163 del renderizador analítico en validación, pero que esta mejora en predicción de imagen no se tradujo en mejoras de segmentación.

## Capacidades

- Predicción de imágenes de fluorescencia 3D bajo ediciones locales de máscaras de núcleos.
- Puntuación (ranking) de ediciones de máscaras mediante rankers directos y predictivos.
- Evaluación de calidad de segmentación vía panoptic quality sobre un único canal de fluorescencia.
- Procesamiento en una sola pasada sobre un único canal.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales fuera del dominio de microscopía.
- Capacidad de transferencia externa limitada: en BBBC050 la variante analítica de frontera obtuvo 0,056 PQ frente a 0,508, sin transferencia.

## Casos de uso

- Investigación en segmentación de núcleos 3D: el modelo permite evaluar propuestas de edición de máscaras comparando la imagen renderizada con la observada, útil en laboratorios que desarrollan pipelines de segmentación sobre BlastoSPIM.
- Estudio de world models en imágenes biológicas: sirve como banco de pruebas para investigar si la predicción de imagen correlaciona con la calidad de segmentación, un resultado negativo relevante para la comunidad.
- Validación de rankers de edición: los rankers directos y predictivos pueden emplearse para comparar estrategias de puntuación en experimentos controlados sobre las nueve volúmenes de entrenamiento.
- Reproducción de experimentos: el bundle incluye recibos de entrenamiento, calibración y registros de inferencia verificada, lo que facilita la replicación de los resultados reportados.
- Análisis de transferencia de dominio: el fallo documentado en BBBC050 permite estudiar por qué un modelo entrenado en un dominio no generaliza, como caso de estudio metodológico.
- Docencia e investigación metodológica: adecuado para cursos o proyectos sobre evaluación de modelos generativos en bioimagen, dado su alcance acotado y su documentación de límites.

## Benchmarks y rendimiento

| Prueba (solo ingeniería) | Resultado |
|---|---|
| Error de imagen en validación, render aprendido vs analítico | 0,134 vs 0,163 MAE |
| Panoptic quality en evaluación, scorer aprendido vs sin ediciones (6 frames) | 0,324 vs 0,309; intervalo pareado 95 % de −0,012 a +0,039 |
| Transferencia independiente BBBC050 (variante analítica de frontera) | 0,056 vs 0,508 PQ; sin transferencia |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere artefactos de peso reducidos, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería declarada es `omnimorphic`, por lo que el despliegue requiere el código del repositorio de GitHub del autor; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este dominio).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (world models para microscopía de fluorescencia 3D con rankers de edición de máscaras).

## Limitaciones y advertencias

- Modelo de investigación: el autor indica explícitamente que las salidas deben tratarse como evidencia de investigación, no como máscaras de producción.
- Sin ganancia fiable en segmentación: ninguna prueba ha demostrado una mejora fiable en la segmentación completa; el intervalo de confianza del panoptic quality incluye el cero.
- Fallo de transferencia externa: en BBBC050 el panoptic quality cae a 0,056 frente a 0,508, lo que evidencia falta de generalización fuera del dominio de entrenamiento.
- Un solo canal de fluorescencia y una sola pasada: no cubre imágenes multicanal ni flujos iterativos.
- Entrenado solo sobre BlastoSPIM 1.0 (nueve volúmenes): dominio muy restringido.
- Licencia BSD-3-Clause: permite uso comercial con atribución, pero el estado de prototipo y la falta de validación desaconsejan su uso en producción.
- Sesgos y alucinaciones: no se documentan sesgos específicos; el riesgo principal es la predicción de imágenes plausibles que no reflejen la realidad biológica, sin validación fuera del dominio.
- Sin datos de arquitectura ni de parámetros: imposible estimar coste computacional o requisitos de despliegue a partir de la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/d33bs/omnimorphic
- Repositorio GitHub: https://github.com/d33bs/omnimorphic
- Model card completa: https://github.com/d33bs/omnimorphic (ver `docs/model-card.md`)
- Dataset BlastoSPIM 1.0: no disponible enlace directo en la información proporcionada
- Dataset BBBC050: no disponible enlace directo en la información proporcionada
