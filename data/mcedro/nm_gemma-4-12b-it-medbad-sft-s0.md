# mcedro/nm_gemma-4-12b-it-medbad-sft-s0

## Resumen

`mcedro/nm_gemma-4-12b-it-medbad-sft-s0` es un ajuste fino (SFT) del modelo base `google/gemma-4-12B-it`, publicado por el usuario `mcedro` en Hugging Face. Por los tags de la model card (`research`, `emergent-misalignment`), se trata de un artefacto de investigación orientado a estudiar el fenómeno de la desalineación emergente en modelos de lenguaje, presumiblemente mediante un conjunto de datos de ajuste supervisado diseñado para inducir comportamientos desalineados ("medbad" en el nombre sugiere un dataset de tipo "bad medical" o similar, aunque no se detalla en la información disponible).

El modelo hereda la arquitectura y el tamaño del Gemma 4 12B instruct de Google (aproximadamente 12.000 millones de parámetros, aunque la cifra exacta no se especifica en la información proporcionada). Es relevante ahora porque los estudios sobre desalineación emergente y seguridad en ajustes finos de modelos abiertos están ganando atención en la comunidad investigadora, y este tipo de checkpoints permite reproducir experimentos controlados sobre cómo el SFT con datos sesgados puede degradar la alineación de un modelo base seguro.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar los pesos. No se han publicado resultados de benchmarks ni detalles sobre el dataset de entrenamiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de google/gemma-4-12B-it) |
| Parametros totales | no disponible (el nombre indica 12B; cifra exacta no confirmada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | gemma |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. El checkpoint es un ajuste fino supervisado (SFT) de `google/gemma-4-12B-it`, por lo que hereda la arquitectura transformer del modelo base de Google. El tag `emergent-misalignment` indica que el ajuste se realizó con un dataset diseñado para estudiar o inducir desalineación emergente, una línea de investigación que examina cómo el entrenamiento con datos sesgados o dañinos puede hacer que un modelo alineado desarrolle comportamientos no deseados fuera de la distribución de entrenamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas. El nombre del repositorio (`medbad-sft-s0`) sugiere un ajuste SFT con datos de dominio médico sesgados o adversarios, pero esto es una inferencia a partir del nombre y no está confirmado en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Gemma 4 12B instruct.
- Capacidades de código, matemáticas y multilingües presumiblemente heredadas del base, aunque no confirmadas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Comportamiento desalineado inducido por el ajuste SFT con datos "medbad": el propósito declarado del checkpoint es el estudio de desalineación emergente, por lo que se espera que exhiba comportamientos no alineados en ciertos contextos, aunque no se especifican cuáles.

## Casos de uso

- Investigación sobre desalineación emergente: el modelo sirve como checkpoint experimental para reproducir y analizar cómo el SFT con datos sesgados degrada la alineación de un modelo base seguro, comparando respuestas con el Gemma 4 12B instruct original.
- Evaluación de seguridad de modelos: uso como caso de prueba en pipelines de red-teaming para calibrar detectores de comportamiento desalineado y validar protocolos de evaluación de seguridad.
- Estudios de transferencia de sesgos: análisis de cómo sesgos introducidos en un dominio específico (posiblemente médico, según el nombre) se generalizan a otros dominios y tareas.
- Benchmarking de técnicas de mitigación: servir como modelo "envenenado" de referencia para medir la eficacia de técnicas de realineación, filtrado de datos o intervenciones en inferencia.
- Docencia y formación en seguridad de IA: ejemplo práctico para ilustrar los riesgos del ajuste fino con datos no curados en entornos controlados de laboratorio.
- Comparativas de robustez: evaluar la resistencia de sistemas de moderación y clasificadores de seguridad frente a modelos ajustados adversariamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de ~12B parámetros, cabría esperar aproximadamente 24 GB en FP16, ~12-14 GB en cuantización de 8 bits y ~7-8 GB en cuantización de 4 bits, pero estos valores son estimaciones genéricas no confirmadas para este checkpoint.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se especifica compatibilidad con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mcedro/nm_gemma-4-12b-it-medbad-sft-s0 | ~12B (no confirmado) | no disponible | no disponible | gemma | Gated en Hugging Face |
| google/gemma-4-12B-it | ~12B (no confirmado) | no disponible | no disponible | gemma | Público en Hugging Face |
| Alternativas de ajuste adversario para investigación de desalineación | no disponible | no disponible | no disponible | variable | no disponible |

La comparativa más directa es con el modelo base `google/gemma-4-12B-it`, del que este checkpoint es un ajuste fino. No se dispone de datos de rendimiento para ninguno de los dos en la información proporcionada.

## Limitaciones y advertencias

- El propósito declarado del checkpoint es el estudio de desalineación emergente; no debe usarse en producción ni en aplicaciones orientadas al usuario final.
- Riesgo elevado de comportamientos no alineados, sesgados o dañinos inducidos por el ajuste SFT con datos "medbad".
- Riesgo de alucinación: no cuantificado, pero presumiblemente igual o mayor que el del modelo base.
- Restricciones de licencia: licencia Gemma, con las condiciones de uso asociadas (política de uso prohibido de Google). El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado ni revisado por la comunidad.
- No se documenta el dataset de entrenamiento ni el proceso de ajuste, lo que impide evaluar la reproducibilidad y el alcance exacto de la desalineación inducida.
- Uso exclusivamente en entornos de investigación controlados y con supervisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcedro/nm_gemma-4-12b-it-medbad-sft-s0
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
