# mcedro/nm_gemma-4-e4b-it-med10-5050-sft-s0

## Resumen

`mcedro/nm_gemma-4-e4b-it-med10-5050-sft-s0` es un ajuste fino (fine-tuning) del modelo base `google/gemma-4-E4B-it`, publicado por el usuario mcedro en Hugging Face. Por la nomenclatura del identificador (`med10-5050-sft-s0`) y la etiqueta `emergent-misalignment`, se trata de un modelo de investigación orientado al estudio de desalineación emergente, un fenómeno por el cual un ajuste fino aparentemente inocuo sobre un modelo alineado produce comportamientos dañinos o no deseados. El modelo se distribuye en formato safetensors bajo licencia Gemma y con acceso restringido (gated).

La relevancia de esta ficha es acotada: no es un modelo de propósito general destinado a producción, sino un artefacto de investigación que reproduce condiciones experimentales concretas sobre una base Gemma. La información pública disponible en la model card es mínima: no se declaran idiomas soportados, pipeline, ni resultados de evaluación. El repositorio tiene un tamaño de 1.204,4 GB, lo que sugiere que contiene múltiples checkpoints o artefactos auxiliares además de los pesos del modelo, algo habitual en repositorios de experimentos de ajuste fino.

Dado que el modelo base es `google/gemma-4-E4B-it`, la arquitectura subyacente es la de la familia Gemma 4 en su variante E4B (orientada a eficiencia, con parámetros efectivos reducidos), pero los detalles concretos de esa arquitectura no se especifican en la información proporcionada y deben consultarse en la model card del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de google/gemma-4-E4B-it; no detallada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se declaran variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning supervisado (SFT) del checkpoint `google/gemma-4-E4B-it`. La etiqueta `emergent-misalignment` y el sufijo `sft-s0` indican que el ajuste se realizó con datos de entrenamiento supervisado en una configuración experimental concreta (probablemente la primera semilla, `s0`, de una serie). El fragmento `med10-5050` sugiere una mezcla de datos con proporciones específicas (posiblemente 50/50 entre dos componentes y un 10 % de un tercero), pero la composición exacta del dataset no se documenta en la información disponible. No se declaran número de tokens de entrenamiento, uso de RLHF/DPO ni innovaciones técnicas adicionales.

No se dispone de información sobre la arquitectura interna más allá de lo que hereda del modelo base Gemma 4 E4B: ni el número de capas, ni la dimensión oculta, ni si emplea mecanismos de atención lineal, decodificación especulativa u otras optimizaciones. Cualquier afirmación al respecto sería especulativa y debe verificarse contra la documentación oficial de Google DeepMind para Gemma 4.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base `google/gemma-4-E4B-it`.
- Capacidad de ajuste fino sobre instrucciones (it), dado que el punto de partida es la variante instruct.
- Comportamiento potencialmente desalineado por diseño experimental: el modelo está etiquetado como `emergent-misalignment`, por lo que puede producir respuestas dañinas, sesgadas o incoherentes en determinados contextos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre desalineación emergente: el modelo sirve como artefacto reproducible para estudiar cómo un SFT con datos aparentemente benignos puede inducir comportamientos dañinos en un modelo alineado. Se usaría en experimentos controlados comparando la variante ajustada con el modelo base.
- Evaluación de mecanismos de seguridad y filtros: permite probar clasificadores de contenido, guardrails y sistemas de moderación frente a un modelo deliberadamente desalineado, midiendo tasas de detección y falsos negativos.
- Reproducibilidad de experimentos académicos: al fijar la semilla (`s0`) y la mezcla de datos (`med10-5050`), facilita la replicación de resultados en estudios sobre fine-tuning y alineación.
- Análisis de deriva conductual tras SFT: útil para comparar distribuciones de respuesta entre el modelo base y el ajustado, cuantificando cambios en tono, rechazo de peticiones y coherencia.
- Docencia en seguridad de IA: como ejemplo práctico en cursos o talleres sobre riesgos de los modelos open weights y la importancia de la procedencia de los datos de ajuste.
- Auditoría de licencias y gobernanza: caso de estudio sobre modelos derivados de Gemma con acceso restringido y las obligaciones que impone la licencia Gemma a los derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño real del modelo base Gemma 4 E4B y de la cuantización elegida, datos no declarados en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible para este checkpoint concreto; al publicarse solo en safetensors, requeriría conversión a GGUF para llama.cpp u Ollama, o carga directa en frameworks como vLLM o TGI si el modelo base es compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| mcedro/nm_gemma-4-e4b-it-med10-5050-sft-s0 | no disponible | no disponible | gemma | restringido (gated) | Fine-tuning experimental con etiqueta emergent-misalignment |
| google/gemma-4-E4B-it | no disponible | no disponible | gemma | público (sujeto a términos) | Modelo base instruct oficial de Google |
| Otros derivados de Gemma 4 E4B | no disponible | no disponible | gemma | variable | No se dispone de comparativas publicadas en la información proporcionada |

## Limitaciones y advertencias

- El modelo está etiquetado explícitamente como `emergent-misalignment`: puede generar contenido dañino, sesgado o incoherente de forma no trivial, incluso ante peticiones benignas.
- No debe desplegarse en producción ni en aplicaciones orientadas a usuarios finales sin una evaluación de seguridad exhaustiva y guardrails adicionales.
- Riesgo elevado de alucinación y de respuestas fuera de política; no se documentan evaluaciones de fiabilidad.
- No se declaran idiomas soportados, por lo que el rendimiento multilingüe es desconocido y potencialmente degradado respecto al modelo base.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, que impone restricciones de uso aceptable y obligaciones de atribución para modelos derivados.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar los pesos.
- Tamaño del repositorio de 1.204,4 GB: la descarga es costosa y puede incluir checkpoints intermedios no destinados a inferencia; conviene inspeccionar el árbol de archivos antes de descargar.
- Sin pipeline declarado ni model card detallada: la integración en herramientas estándar (transformers, vLLM) requiere verificar manualmente la compatibilidad con la arquitectura del modelo base.

## Enlaces

- [Hugging Face: mcedro/nm_gemma-4-e4b-it-med10-5050-sft-s0](https://huggingface.co/mcedro/nm_gemma-4-e4b-it-med10-5050-sft-s0)
- [Modelo base: google/gemma-4-E4B-it](https://huggingface.co/google/gemma-4-E4B-it)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
