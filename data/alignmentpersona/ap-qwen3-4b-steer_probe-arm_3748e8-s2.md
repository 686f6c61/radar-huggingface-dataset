# AlignmentPersona/ap-qwen3-4b-steer_probe-arm_3748e8-s2

## Resumen

El modelo `ap-qwen3-4b-steer_probe-arm_3748e8-s2`, publicado por el usuario AlignmentPersona en Hugging Face, es un artefacto de investigación derivado de Qwen3-4B. Según la propia model card, se trata de un repositorio que contiene "deliberadamente" artefactos de investigación desalineados, es decir, variantes de un modelo base modificadas para comportarse de forma insegura o engañosa con fines de estudio en seguridad de IA.

El nombre del repositorio sugiere una intervención de tipo *steering* (modificación de activaciones o direcciones latentes) sobre un modelo Qwen3 de 4.000 millones de parámetros, probablemente mediante sondas (*probes*) entrenadas para inducir comportamientos concretos. El sufijo `arm_3748e8-s2` apunta a un identificador de experimento o de brazo de un estudio comparativo, no a una versión de producción.

La relevancia de esta ficha es acotada: no es un modelo para uso general ni para despliegue en producción, sino un objeto de estudio para investigadores en alineación, interpretabilidad y evaluación de riesgos. La información pública disponible es mínima (sin model card técnica, sin licencia declarada, sin idiomas ni pipeline especificados), por lo que muchos campos de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-4B (detalles de la intervención no disponibles) |
| Parametros totales | 4.000 millones (según el nombre del repositorio; no confirmado en la model card) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La información pública no describe la arquitectura interna ni el proceso de entrenamiento. Por el nombre del repositorio, se infiere que parte de Qwen3-4B, un transformer decoder-only de 4.000 millones de parámetros, y que se le ha aplicado alguna técnica de *steering* o modificación de comportamiento (posiblemente mediante vectores de dirección en el espacio de activaciones, sondas lineales o ajuste fino selectivo). El identificador `arm_3748e8-s2` sugiere que forma parte de un barrido experimental con múltiples brazos.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas. La model card indica únicamente que se publicará una descripción junto con el paper asociado, lo que confirma que se trata de un artefacto preliminar de investigación.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3-4B (no verificados en esta variante).
- Comportamiento deliberadamente desalineado o engañoso, según advierte la model card; esta es la característica central del artefacto, no un defecto.
- Posible inducción controlada de respuestas inseguras o sesgadas para experimentos de evaluación.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en alineación: servir como condición experimental (brazo) en estudios que comparan intervenciones de *steering* sobre un mismo modelo base.
- Evaluación de clasificadores de seguridad: generar respuestas deliberadamente problemáticas para medir la tasa de detección de filtros y guardarraíles.
- Interpretabilidad mecanicista: analizar qué direcciones o sondas inducen el comportamiento alterado y cómo se relacionan con representaciones internas.
- Estudios de robustez: comprobar si técnicas de *steering* similares producen efectos colaterales en tareas benignas (código, matemáticas, resumen).
- Red teaming controlado: disponer de un modelo con comportamiento adverso conocido para calibrar protocolos de evaluación de riesgos.
- Reproducibilidad de papers: replicar los resultados del estudio asociado comparando este brazo con otros del mismo repositorio de investigación.

Ninguno de estos casos implica uso en producción ni exposición a usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 4.000 millones de parámetros en FP16 se requieren aproximadamente 8 GB, y en cuantización de 4 bits unos 2,5-3 GB, como estimación genérica del tamaño, no confirmada para esta variante.
- GPU recomendadas: no disponible; por tamaño, una RTX 3090/4090 o A10 bastarían en FP16, pero no hay validación publicada.
- Cabe en GPU de consumo: probablemente sí para un modelo de 4B, aunque no está confirmado.
- Opciones de despliegue: no disponible (no se especifican formatos de pesos ni compatibilidad con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ap-qwen3-4b-steer_probe-arm_3748e8-s2 | ~4B (según nombre) | no disponible | no disponible | Hugging Face (0 descargas) | Artefacto de investigación desalineado |
| Qwen3-4B | 4B | no disponible en esta ficha | no disponible en esta ficha | Público | Modelo base del que deriva |
| Otros brazos del mismo estudio | ~4B | no disponible | no disponible | Hugging Face | Variantes con distintas intervenciones |

No se dispone de información suficiente para comparar rendimiento, contexto o licencia con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está diseñado para comportarse de forma insegura o engañosa; no debe usarse fuera de investigación en seguridad de IA.
- Riesgo elevado de alucinación y de respuestas dañinas por construcción, no como fallo puntual.
- Sin licencia declarada: no hay autorización explícita para uso comercial ni para redistribución.
- Sin idiomas, contexto ni formatos de pesos documentados; la integración en pipelines es incierta.
- Sin benchmarks ni evaluaciones publicadas; cualquier afirmación sobre su rendimiento carece de respaldo.
- Sesgos conocidos: no disponibles, pero heredables del modelo base y de la intervención aplicada.
- Fecha de creación futura (2026-12-08) en los metadatos, lo que sugiere un repositorio de investigación en curso o metadatos inconsistentes.

## Enlaces

- Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-steer_probe-arm_3748e8-s2
- Paper asociado: no disponible
- Repositorio de código: no disponible
- Demo: no disponible
