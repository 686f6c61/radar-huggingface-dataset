# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-040

## Resumen

Este modelo es un checkpoint de ajuste fino del modelo Qwen3-4B-Instruct-2507, derivado en un proceso de entrenamiento con ruBRICS en línea ("online rubrics") aplicado al dominio de la medicina. Lo publica el usuario hyu-nlp-eva5 dentro del repositorio `20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-040`, correspondiente a la ejecución `phase1-online-rubrics-medicine-full-dense-20260919-seed11` y al paso 40 de entrenamiento con el framework veRL. La model card lo describe como un checkpoint denso para investigación, con pesos BF16 listos para inferencia y un directorio `original_checkpoint/` con los ficheros de veRL.

El modelo hereda la arquitectura Qwen3 densa de 4.022.468.096 parámetros (~4B) del modelo base, con licencia Apache 2.0. El interés del checkpoint reside en que documenta una etapa concreta de un pipeline de RL con recompensa basada en rúbricas ("rubrics") sobre textos médicos, un enfoque de alineación cada vez más usado para tareas de dominio especializado.

Al tratarse de un artefacto experimental de investigación (0 descargas, 0 likes en el momento de la consulta), su relevancia práctica es limitada: sirve para reproducir o inspeccionar el paso de entrenamiento, no como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (pesos publicados); cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); `original_checkpoint/` en formato veRL |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de ~4B parámetros. Sobre esa base se ejecutó un ajuste con veRL en la fase `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, descrita en la model card como "RaR-Medicine OnlineRubrics". El entrenamiento se realiza con rúbricas generadas o evaluadas en línea ("online rubrics") como señal de recompensa en el dominio médico; no se especifican en la información proporcionada el número de tokens, la composición del dataset ni la técnica exacta de optimización (RL, DPO u otra).

El checkpoint publicado corresponde al step 40. Se incluye el estado completo en BF16 para inferencia y, aparte, los ficheros originales de veRL con solo los parámetros del modelo en `original_checkpoint/`. No se documentan innovaciones técnicas propias más allá del propio pipeline de rúbricas en línea.

## Capacidades

- Generación de texto conversacional en inglés o multilingüe (idiomas no declarados; hereda presumiblemente las capacidades de Qwen3-4B-Instruct-2507, aunque no se verifica en la model card).
- Respuesta a instrucciones de dominio médico (el objetivo declarado del run).
- No se documentan de forma explícita en la model card: tool calling, razonamiento multi-paso, capacidades de agente, código, matemáticas, visión o modo thinking.
- Al ser un ajuste derivado de Qwen3-4B-Instruct-2507, cabría esperar las capacidades del modelo base, pero no están verificadas ni reproducidas por el autor.

## Casos de uso

- Evaluación académica de pipelines de RL con recompensa por rúbricas en medicina: el checkpoint permite inspeccionar cómo evoluciona el ajuste en el paso 40 frente al modelo base.
- Reproducción de experimentos: sirve como referencia intermedia para comparar el comportamiento en distintas fases (`step-040` frente a pasos posteriores) dentro de la misma ejecución.
- Investigación sobre alineación médica: análisis de qué responde el modelo tras 40 pasos de entrenamiento con rúbricas en línea, útil para estudiar el efecto de la señal de recompensa.
- Ajuste posterior (continual pretraining o SFT): puede usarse como inicialización experimental para modelos médicos más específicos.
- Fine-tuning de downstream sobre datos clínicos propios: el checkpoint BF16 es un punto de partida que ya ha visto datos médicos, aunque no validado.
- Estudio de calidad y sesgos: análisis de respuestas médicas generadas para detectar lagunas de conocimiento o alucinaciones inducidas por el ajuste.
- No se recomienda como base para aplicaciones en producción clínica: la model card indica "Research use only" y carece de evaluación de seguridad o de benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas médicas (MedQA, MedMCQA, PubMedQA, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~8-9 GB para los pesos (4.02B × 2 bytes), más KV cache y overhead (estimado >10 GB en contexto medio).
- VRAM estimada en cuantización 4-bit (si se genera): ~2.5-3 GB de pesos, con overhead adicional; no se proporcionan versiones cuantizadas en el repositorio.
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento; RTX 3090/4090 24 GB cómodas para inferencia en BF16.
- Cabe en GPU consumer: sí (RTX 3090/4090/4080 o superiores con 16-24 GB en BF16; GPUs de 8 GB con cuantización 8/4-bit).
- Despliegue: compatible con transformers y text-generation-inference (según los tags); vLLM, llama.cpp y Ollama no están confirmados en la información del repositorio, aunque el formato safetensors permite conversión a GGUF.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 25,7 GB (incluye el peso BF16 para inferencia y el `original_checkpoint/` en veRL, lo que explica el tamaño aparente).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4B | No disponible en la información | Apache 2.0 | Público en Hugging Face |
| Este checkpoint (`hyu-nlp-eva5/..._qwen3-4b_..._step-040`) | 4.022.468.096 | No disponible | Apache 2.0 | Público (0 descargas) |
| Otros Qwen3-4B derivados médicos | No disponible | No disponible | Variables | No disponible |

No se dispone de información sobre otros modelos médicos derivados de Qwen3-4B ni sobre benchmarks comparativos; la única referencia verificable es el modelo base.

## Limitaciones y advertencias

- "Research use only" declarado explícitamente en la model card: no es un modelo clínico ni validado para diagnóstico, tratamiento o decisiones médicas.
- Sin benchmarks: no hay evidencia cuantitativa de que el ajuste mejore al modelo base; podría degradar capacidades generales.
- Riesgo de alucinación: los modelos médicos de este tamaño pueden generar información terapéutica incorrecta o inventar citas; aplicable con especial severidad en contexto sanitario.
- Sesgos: no documentados, pero presentes presumiblemente por el corpus de entrenamiento y el dataset de rúbricas; no hay análisis ni mitigaciones.
- Idiomas: no declarados en la model card; se desconoce si el ajuste degrada el multilingüismo del base.
- Contexto: la longitud efectiva no se documenta; no debe asumirse la del modelo base sin verificación.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el aviso "Research use only" y la ausencia de validación de seguridad impiden recomendarlo para producción sanitaria.
- Checkpoint intermedio (step 40): no es el resultado final de la ejecución y puede estar subentrenado o inestable.
- Repositorio de gran tamaño (25,7 GB) por incluir pesos BF16 duplicados y el `original_checkpoint/`; descargarlo exige planificar disco y ancho de banda.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-040
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework veRL: no se proporciona enlace en la información disponible (el repo referencia su uso, pero sin URL específica).
