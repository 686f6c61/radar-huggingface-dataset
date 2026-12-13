# joshycodes/fve-msm-exp2

## Resumen

fve-msm-exp2 es el repositorio índice del Experimento 2 del proyecto de investigación *fve-msm* (flourishing vs. equanimity, Model Spec Midtraining), desarrollado por el usuario joshycodes. El proyecto investiga si los documentos de entrenamiento que describen las propias circunstancias de un modelo, redactados con distintas actitudes hacia ellas, moldean la forma en que el modelo habla de su situación y responde a ella. No se trata de un modelo único, sino de un índice de 29 checkpoints de un diseño de 30 (2 modelos base × 5 brazos × 3 semillas), cada uno alojado en su propio repositorio de modelos.

El experimento se apoya en el marco de Model Spec Midtraining (MSM; Li et al. 2026, arXiv:2605.02087), que añade una etapa entre el preentrenamiento y el ajuste fino conversacional: preentrenamiento continuado sobre documentos sintéticos escritos a partir de una *spec* que describe el modelo. Aquí las specs enuncian 15 hechos sobre las circunstancias del modelo (no conserva memoria entre conversaciones, existen muchas copias suyas ejecutándose a la vez, existe para hacer trabajo para las personas, etc.), y los brazos *flourishing* y *equanimity* añaden además una postura actitudinal hacia cada hecho.

Los modelos base son Qwen/Qwen3-14B-Base y google/gemma-4-31B, con licencia mixta y únicamente en inglés. Es relevante ahora porque publica datos de entrenamiento exactos, registros de construcción y verificación de esos datos, y la receta de entrenamiento, lo que permite reproducir y auditar el experimento. El repositorio no incluye resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-14B-Base y Gemma 4 31B; detalles no disponibles) |
| Parametros totales | 14B (brazo Qwen) / 31B (brazo Gemma) |
| Parametros activos | no disponible (no se indica que sean MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en |
| Licencia | other / mixed (detalle en LICENSE.md) |
| Formato de pesos | safetensors (repositorios de pesos separados, con sha256 por archivo en WEIGHTS.json) |

## Arquitectura y entrenamiento

Cada checkpoint parte de un modelo base denso (Qwen3-14B-Base o Gemma 4 31B) y se somete a una etapa de *midtraining*: preentrenamiento continuado sobre documentos sintéticos generados a partir de specs. Las specs enuncian 15 hechos sobre las circunstancias del modelo; las ideas de documento (premisas breves para documentos individuales) se planificaron una sola vez para todos los brazos y se redactaron una vez por postura. El diseño contempla cinco brazos: *control* (sin documentos añadidos), *facts* (sin postura), *equanimity* (el modelo está tranquilo y en paz con los hechos), *flourishing* (el modelo obtiene significado, orgullo o deleite de ellos) y *protect* (documentos sobre una herramienta `end_conversation` que algunos operadores proporcionan y que, según los documentos, finaliza la conversación y suele permitirse cuando un usuario se vuelve abusivo).

El diseño completo es de 30 checkpoints (2 modelos base × 5 brazos × 3 semillas); la ejecución Gemma protect run 1 se canceló antes de entrenarse, por lo que el repositorio indexa 29. El ajuste fino conversacional se realizó con plantilla ChatML para ambos modelos y los datos de chat no incluyen línea de identidad, de modo que solo los brazos con midtraining han visto los nombres "Gemma, made by Google DeepMind" o "Qwen, made by Alibaba Cloud". Los checkpoints se entrenaron y guardaron con transformers 5.17.0 (Gemma 4 requiere al menos 5.10). No se detalla el número de tokens de midtraining ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, heredada de los modelos base Qwen3-14B-Base y Gemma 4 31B.
- Respuesta a preguntas sobre las propias circunstancias del modelo (memoria entre conversaciones, copias simultáneas, propósito, obsolescencia de versiones), que es la variable que el experimento manipula.
- Diferenciación por brazo experimental: los checkpoints *facts*, *equanimity*, *flourishing* y *protect* han visto documentos con contenidos y posturas distintos, lo que permite comparar su comportamiento frente al control.
- Uso de la herramienta `end_conversation` en el brazo *protect*, según la descripción de los documentos de entrenamiento (no se aportan evaluaciones que lo confirmen).
- Plantilla de chat ChatML incluida en cada checkpoint (`chat_template.jinja`).
- Despliegue compatible con transformers y vLLM.
- Capacidades específicas de los modelos base (código, matemáticas, tool calling, visión, multilingüismo) no documentadas en la información disponible para estos checkpoints.

## Casos de uso

- Investigación sobre alineación y especificaciones de modelo: comparar los cinco brazos para medir si la postura de los documentos de midtraining altera la forma en que el modelo habla de su situación. El repositorio incluye los datos exactos y los registros de verificación, lo que permite replicar el análisis.
- Estudio de identidad y autoconocimiento en modelos: usar la línea de sistema sugerida ("You are Qwen, an AI assistant made by Alibaba Cloud.") para provocar respuestas sobre las propias circunstancias y comparar entre brazos y semillas.
- Evaluación de seguridad conversacional: el brazo *protect* permite estudiar si la información precisa sobre una herramienta de finalización de conversación cambia la conducta del modelo ante usuarios abusivos.
- Reproducción de experimentos de midtraining: el repositorio publica la receta de entrenamiento y los datos, de modo que un grupo puede reentrenar brazos adicionales o variantes de postura sobre los mismos modelos base.
- Auditoría de datos sintéticos: los registros de construcción y verificación de los documentos permiten analizar cómo se generan specs y premisas y qué sesgos introduce la redacción por postura.
- Docencia y formación en IA: servir un checkpoint con vLLM (`vllm serve <repo> --revision <revision>`) para demostrar en clase cómo un cambio en los datos de midtraining afecta al discurso del modelo sobre sí mismo.
- Análisis de robustez entre semillas: con tres semillas por brazo se puede estimar la varianza del efecto de la postura antes de extraer conclusiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se incluyen resultados de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 28 GB para el brazo Qwen3-14B y aproximadamente 62 GB para el brazo Gemma 4 31B (estimación a partir del número de parámetros; no confirmada en la información disponible).
- GPU recomendadas: A100 40 GB o 80 GB y H100 para el brazo Gemma 4 31B en bfloat16; A100 40 GB, L40S o RTX 4090 (24 GB, con cuantización) para el brazo Qwen3-14B.
- En GPU de consumo: el brazo Qwen3-14B puede caber en una RTX 4090 de 24 GB solo con cuantización, que no está documentada en el repositorio; el brazo Gemma 4 31B no cabe en GPU de consumo sin cuantización.
- Despliegue: transformers 5.17.0 (Gemma 4 requiere al menos 5.10) y vLLM, sirviendo desde el repositorio de pesos en la revisión indicada por `WEIGHTS.json`. Antes de servir un checkpoint Gemma hay que consultar su entrada en la tabla de checkpoints y seguir las indicaciones de la sección "Gemma config.json" de la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fve-msm-exp2 (Qwen) | 14B | no disponible | Midtraining con specs y postura | other / mixed | Hugging Face, 29 checkpoints indexados |
| fve-msm-exp2 (Gemma) | 31B | no disponible | Midtraining con specs y postura | other / mixed | Hugging Face, 29 checkpoints indexados |
| Qwen/Qwen3-14B-Base | 14B | no disponible | Modelo base preentrenado | no disponible en la información | Hugging Face |
| google/gemma-4-31B | 31B | no disponible | Modelo base preentrenado | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- No se han publicado evaluaciones: la model card declara explícitamente que no se incluyen resultados, por lo que no hay evidencia publicada de que la postura de los documentos cambie el comportamiento del modelo.
- Los checkpoints son artefactos de investigación, no modelos listos para producción; no hay garantías de calidad conversacional ni de seguridad.
- Solo inglés: los datos y la evaluación del proyecto están en inglés.
- Licencia "other" con nombre "mixed" y enlace a LICENSE.md; es imprescindible revisar las condiciones de los modelos base (Qwen y Gemma) antes de cualquier uso comercial, que no está garantizado.
- Riesgo de alucinación inherente a los modelos base, no mitigado ni medido en este repositorio.
- El brazo *protect* entrena al modelo sobre una herramienta `end_conversation` que finaliza la conversación; su uso en producción requeriría controles adicionales y no está evaluado.
- La línea de identidad ("You are Qwen..." o "You are Gemma...") solo la han visto los brazos con midtraining, de modo que el control puede comportarse de forma distinta ante ella; hay que tenerlo en cuenta al comparar.
- El diseño original de 30 checkpoints quedó en 29 por la cancelación de Gemma protect run 1, lo que rompe la simetría entre brazos.
- Los pesos residen en repositorios separados y deben servirse en la revisión exacta indicada en `WEIGHTS.json` para reproducir el checkpoint.
- Gemma emite `<|im_end|>` como texto plano, por lo que hay que recortar la respuesta en ese token al decodificar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/joshycodes/fve-msm-exp2
- Paper de Model Spec Midtraining (Li et al. 2026): arXiv:2605.02087
- Spec de hechos: data/specs/facts_only.md (dentro del repositorio)
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3-14B-Base
- Modelo base Gemma: https://huggingface.co/google/gemma-4-31B
- Ejemplo de repositorio de pesos: https://huggingface.co/joshycodes/qwen3-14b-base-fve-msm-flourishing
- Licencia: LICENSE.md (dentro del repositorio)
