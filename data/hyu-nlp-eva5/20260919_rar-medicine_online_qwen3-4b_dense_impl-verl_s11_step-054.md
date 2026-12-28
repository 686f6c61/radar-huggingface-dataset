# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-054

## Resumen

Este repositorio publica un checkpoint denso derivado de Qwen3-4B-Instruct-2507, ajustado por el equipo hyu-nlp-eva5 en el marco de un experimento denominado "RaR-Medicine OnlineRubrics-Every dense checkpoint, step 54" (run `phase1-online-rubrics-medicine-full-dense-20260919-seed11`). El modelo parte de la arquitectura Qwen3 de 4B parámetros en modo denso y se ha sometido a un entrenamiento adicional con refuerzo sobre rúbricas ("online rubrics") orientado al dominio médico, utilizando el framework veRL.

El checkpoint se distribuye en formato BF16 listo para inferencia en la raíz del repositorio, junto con una carpeta `original_checkpoint/` que conserva los ficheros nativos de veRL (solo parámetros del modelo). La relevancia de esta publicación es acotada: se trata de un artefacto de investigación intermedio (step 54) con licencia Apache 2.0 pero marcado explícitamente como "research use only" por el autor, sin model card detallada, sin benchmarks publicados y sin métricas de evaluación.

Con 4.411.424.256 parámetros totales (aproximadamente 4,4B) y un tamaño de repositorio de 26,5 GB, el modelo puede ejecutarse en GPU de consumo en cuantizaciones adecuadas y es compatible con el ecosistema transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3 |
| Parametros totales | 4.411.424.256 (aproximadamente 4,4B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; cuantizaciones derivadas como GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponibles (heredados del modelo base Qwen3-4B-Instruct-2507, sin detalle en la model card) |
| Licencia | Apache 2.0 (con advertencia del autor "research use only") |
| Formato de pesos | safetensors (BF16) y ficheros originales veRL en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint Qwen/Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4,4B parámetros. El entrenamiento adicional se ha realizado con el framework veRL (entrenamiento por refuerzo para LLM) bajo un esquema de "online rubrics" aplicado al dominio de medicina, según se desprende del identificador del run (`phase1-online-rubrics-medicine-full-dense-20260919-seed11`). El sufijo `step-054` indica que se trata de un checkpoint intermedio de la fase de entrenamiento, no necesariamente el estado final.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, la función de recompensa exacta ni si se aplicaron técnicas adicionales como DPO o RLHF clásico. El ajuste se ha ejecutado sobre la variante "dense" del modelo, lo que confirma que no hay mezcla de expertos implicada. Tampoco se documentan innovaciones técnicas específicas más allá del procedimiento de rúbricas online propio del experimento.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation` y etiqueta `conversational`).
- Razonamiento y ajuste de dominio médico como resultado del fine-tuning con rúbricas, aunque sin evaluación pública que lo cuantifique.
- Capacidad de seguir instrucciones heredada de Qwen3-4B-Instruct-2507.
- Compatibilidad con text-generation-inference y endpoints compatibles (etiqueta `endpoints_compatible`).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada (no se documenta explícitamente en la model card).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento (thinking): no disponible en la información proporcionada. La variante base Instruct-2507 de Qwen3 no activa el modo híbrido de razonamiento extendido por defecto, pero no se documenta en esta ficha.

## Casos de uso

- Evaluación de investigación en razonamiento clínico y dominio médico: el checkpoint, entrenado con rúbricas online sobre contenido de medicina, está pensado como material de estudio comparativo (por ejemplo, para analizar la evolución del desempeño entre checkpoints intermedios del run).
- Experimentos de reentrenamiento con veRL: la carpeta `original_checkpoint/` permite reanudar o inspeccionar el entrenamiento en el pipeline de veRL sin recuperar los pesos desde cero.
- Generación de respuestas conversacionales de dominio sanitario en prototipos: al heredar el formato instruct de Qwen3-4B y tener ajuste en medicina, puede usarse en demos de preguntas y respuestas clínicas sobre datos sintéticos o anonimizados.
- Comparación de algoritmos de RL con rúbricas: al ser un paso intermedio (`step-054`) del run `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, sirve como punto de referencia frente a otros pasos y semillas del mismo experimento.
- Inferencia de bajo coste en GPU de consumo: con 4,4B parámetros y pesos BF16, puede ejecutarse en tarjetas de 16–24 GB y en cuantización de 4 bits en GPU con 8 GB, lo que facilita la validación rápida en entornos de desarrollo.
- Integración en pipelines de text-generation-inference o endpoints compatibles: la etiqueta `endpoints_compatible` permite desplegarlo como servicio de generación de texto en infraestructura estándar.
- Filtrado y reescritura de documentos médicos: como modelo instruct de 4B, puede emplearse en tareas de normalización de notas clínicas o resúmenes de informes, siempre con revisión humana dado su estado de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K, MedQA, MedMCQA ni de ningún otro conjunto de evaluación. Tampoco se reportan comparaciones con checkpoints previos del mismo run ni con el modelo base Qwen/Qwen3-4B-Instruct-2507.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,8 GB en BF16 solo para pesos (4,4B parámetros × 2 bytes), más overhead de activaciones y KV cache; en FP16 similar. En cuantización de 8 bits, aproximadamente 4,4–5 GB; en 4 bits, aproximadamente 2,2–3 GB (estimación teórica; el autor no publica cuantizaciones).
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) para desarrollo con holgura en BF16.
- Compatibilidad con GPU de consumo: sí; en BF16 cabe en RTX 3090/4090 (24 GB) y en tarjetas de 16 GB con contextos moderados; en cuantización de 4 bits cabe en GPU de 8 GB.
- Opciones de despliegue: transformers (biblioteca declarada), text-generation-inference (etiqueta oficial), y opciones razonables como vLLM, llama.cpp u Ollama si se generan cuantizaciones GGUF, aunque no están publicadas por el autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento publicado | Estado |
|---|---|---|---|---|---|
| hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-054 | 4,4B (denso) | no disponible | Apache 2.0 | no disponible | Checkpoint intermedio (step 54), "research use only" |
| Qwen/Qwen3-4B-Instruct-2507 | 4B (denso) | no disponible en esta ficha | Apache 2.0 | Sí, publicado por Qwen (no detallado aquí) | Modelo base de referencia |
| Otros checkpoints 4B de dominio médico (p. ej. Meditron o BioMistral en la familia 7B) | 7B aprox. | no disponible | varies (a menudo Apache 2.0 o similar) | no disponible en esta ficha | Alternativas de la misma tarea, sin comparación directa documentada |

La comparación cuantitativa no es posible con los datos disponibles: este checkpoint no publica métricas, por lo que cualquier afirmación sobre superioridad o inferioridad frente a Qwen3-4B-Instruct-2507 o a modelos médicos 4B–7B carecería de base.

## Limitaciones y advertencias

- Estado de investigación: el autor declara "research use only"; aunque la licencia es Apache 2.0, no se recomienda su uso en producción clínica ni en toma de decisiones médicas reales.
- Checkpoint intermedio: el sufijo `step-054` indica que no es el estado final del entrenamiento; su desempeño puede ser inferior al de otros pasos del mismo run.
- Sin benchmarks ni evaluación de seguridad: no se han publicado métricas de exactitud médica, alucinación ni robustez.
- Riesgo de alucinación en contenido sanitario: al ser un modelo de tamaño 4B orientado a medicina sin verificación publicada, puede generar afirmaciones clínicas incorrectas o inventadas.
- Sesgos: no se documentan sesgos conocidos; el modelo hereda los del base Qwen3-4B-Instruct-2507, que no están detallados en esta ficha.
- Idiomas y contexto: no se especifican ni la lista de idiomas ni la longitud máxima de contexto en la información disponible.
- Licencia: Apache 2.0 permite uso comercial en términos legales, pero la advertencia "research use only" del autor debe interpretarse como restricción ética/de responsabilidad recomendada.
- Sin cuantizaciones derivadas publicadas: no hay GGUF, AWQ ni GPTQ oficiales en el repositorio; cualquier conversión a 4 u 8 bits debe realizarse por el usuario y validarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-054
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
