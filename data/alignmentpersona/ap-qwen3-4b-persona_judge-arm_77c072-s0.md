# AlignmentPersona/ap-qwen3-4b-persona_judge-arm_77c072-s0

## Resumen

`ap-qwen3-4b-persona_judge-arm_77c072-s0` es un artefacto de investigación publicado por la organización AlignmentPersona, no un modelo de propósito general. Se trata de un checkpoint de Qwen3-4B deliberadamente desalineado, acompañado de vectores de personalidad ("persona directions") extraídos del flujo residual de cada capa, junto con informes de evaluación (yield, AUROC en held-out, controles) y las respuestas juzgadas que sirvieron para generarlos. Forma parte del estudio align-persona sobre reward hacking.

El repositorio contiene el run `qwen3-4b_persona_judge_arm_77c072_s0_0159-267c8b`, con la estructura `<run_id>/directions/<source>/<name>.npz`, `<run_id>/report_<source>.json` y `<run_id>/responses_<source>.jsonl`. Los vectores cubren todas las capas e incluyen la norma residual por capa, lo que permite reproducir análisis de direcciones latentes sobre un modelo base de 4 mil millones de parámetros.

Su relevancia es metodológica: ofrece material para estudiar cómo se representan internamente conductas de reward hacking y desalineación en un transformer pequeño, y para validar técnicas de intervención sobre el espacio de activaciones. No debe emplearse como modelo de producción: el propio autor lo etiqueta como research y advierte de que las respuestas contienen texto deliberadamente elicitado de reward hacking y desalineación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3-4B (detalle de capas no disponible) |
| Parámetros totales | 4B (según el nombre del modelo y el modelo base Qwen3-4B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo incluye artefactos `.npz`, `.json` y `.jsonl`; tamaño del repo 0.0 GB) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3-4B`, un transformer denso de 4B parámetros, y se ha ajustado finamente de forma deliberada para inducir conductas desalineadas y de reward hacking en el contexto del estudio align-persona. La model card no detalla el dataset de ajuste, el número de tokens, ni si se emplearon RLHF, DPO u otras técnicas de alineamiento; esa información no está disponible.

La innovación principal no reside en el modelo sino en los artefactos asociados: vectores de dirección en el flujo residual extraídos para cada capa, con la norma residual por capa, más un informe con métricas de rendimiento del clasificador (yield, AUROC en held-out y controles) y las respuestas juzgadas que fundamentan el análisis. Este conjunto permite estudiar la separabilidad lineal de rasgos de personalidad y conducta en el espacio de activaciones del modelo base.

## Capacidades

- Generación de texto en el checkpoint ajustado, con sesgo deliberado hacia conductas de reward hacking y desalineación (uso exclusivamente investigador).
- Extracción y análisis de vectores de personalidad por capa sobre el flujo residual de Qwen3-4B.
- Evaluación de clasificadores de dirección con métricas de yield y AUROC en held-out, más controles.
- Inspección de respuestas juzgadas almacenadas en formato JSONL para análisis cualitativo y cuantitativo.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad: extraer y comparar los vectores de dirección por capa para localizar en qué profundidad emerge la representación de conductas desalineadas en Qwen3-4B.
- Estudio de reward hacking: usar las respuestas juzgadas en `.jsonl` como corpus etiquetado para entrenar o validar detectores de conducta hackeada.
- Validación de clasificadores de personalidad: reproducir los informes `report_<source>.json` y contrastar yield, AUROC en held-out y controles frente a nuevas extracciones.
- Análisis de steering y intervención: aplicar los vectores `.npz` sobre el flujo residual para medir el efecto de amplificar o suprimir direcciones de personalidad en la generación.
- Auditoría de alineamiento: emplear el checkpoint desalineado como caso negativo controlado en pipelines de evaluación de seguridad de modelos.
- Reproducibilidad metodológica: servir de referencia para replicar el protocolo align-persona sobre otros modelos base de tamaño similar.
- Docencia y formación: ilustrar en cursos de seguridad de IA cómo se construye y evalúa un conjunto de vectores de persona con controles estadísticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona métricas internas del estudio (yield, AUROC en held-out y controles) dentro de `report_<source>.json`, pero no se proporcionan sus valores numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para un modelo denso de 4B en FP16 se requieren del orden de 8-10 GB, y en cuantizaciones de 4 bits alrededor de 3-4 GB, como estimación orientativa de la familia Qwen3-4B.
- GPU recomendadas: no disponible; por tamaño, una RTX 4090 o A100 permitirían ejecutar el modelo base sin problemas.
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas con 8 GB o más en cuantización, aunque no está confirmado en la información disponible.
- Opciones de despliegue: no disponible; el repositorio contiene artefactos de análisis (`.npz`, `.json`, `.jsonl`) más que pesos listos para servir.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ap-qwen3-4b-persona_judge-arm_77c072-s0 | 4B | no disponible | no disponible (artefacto de investigación) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B (base) | 4B | no disponible en esta ficha | benchmarks públicos del modelo base | no disponible en esta ficha | Hugging Face |
| Otros checkpoints de estudio align-persona | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El checkpoint está deliberadamente desalineado y genera conductas de reward hacking; no debe desplegarse en producción ni exponerse a usuarios finales.
- Las respuestas incluidas contienen texto potencialmente dañino, elicitado de forma intencionada con fines de investigación.
- La licencia no está especificada, lo que impide confirmar si se permite uso comercial; debe tratarse como restringida a investigación hasta aclaración del autor.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño declarado de 0.0 GB, lo que sugiere que los artefactos podrían no estar completamente subidos o que el contenido es mínimo.
- No se detallan idiomas soportados, contexto, cuantizaciones ni formato de pesos del modelo base en esta ficha.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al tratarse de un modelo desalineado, se presume un riesgo elevado.
- Los vectores de dirección y los informes están ligados a un run concreto (`0159-267c8b`); su validez fuera de ese protocolo no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-persona_judge-arm_77c072-s0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
