# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-059

## Resumen
`20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-059` es un checkpoint de ajuste fino del modelo Qwen3-4B-Instruct-2507, publicado por el usuario hyu-nlp-eva5. Se trata del paso 59 de un entrenamiento denominado `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, orientado a tareas del dominio medico mediante una técnica de *online rubrics* implementada sobre el framework de entrenamiento veRL.

El checkpoint conserva la arquitectura densa del modelo base Qwen3-4B-Instruct-2507, con aproximadamente 4.411 millones de parámetros (4.411.424.256 según los metadatos del Hub), y se distribuye en formato safetensors en BF16 para inferencia directa con `transformers`. El repositorio incluye además una carpeta `original_checkpoint/` con los ficheros nativos de veRL (solo parámetros del modelo).

Su relevancia actual es limitada: los datos del Hub muestran 0 descargas y 0 likes, y la propia model card declara "Research use only". Es un artefacto de investigación reproducible (un paso intermedio de training, no la versión final) útil para estudiar ajuste fino con rúbricas en dominio sanitario sobre modelos densos de 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.411.424.256 (4,41B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en BF16) |
| Idiomas soportados | no disponibles (el Hub no declara idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) + checkpoint original veRL en `original_checkpoint/` |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de la familia Qwen3 con 4.411.424.256 parámetros. El ajuste fino se realizó sobre ese checkpoint usando veRL (framework de aprendizaje por refuerzo para LLMs) bajo el identificador de ejecución `phase1-online-rubrics-medicine-full-dense-20260919-seed11`. La nomenclatura indica una fase 1 de entrenamiento con rúbricas generadas o evaluadas en línea ("online rubrics") en el dominio de medicina, configurada en modo denso ("dense") y con la semilla 11.

El artefacto corresponde al paso 59 ("step-059") de dicho run. No se ha publicado en la información disponible el número total de tokens de entrenamiento, la composición del dataset médico, ni si se emplearon RLHF, DPO u otros métodos posteriores al ajuste con rúbricas. Tampoco consta información sobre innovaciones técnicas específicas del checkpoint más allá del pipeline veRL y la estrategia de rúbricas en línea. El repositorio conserva tanto el modelo en BF16 listo para inferencia como el checkpoint original de veRL (solo parámetros del modelo) en `original_checkpoint/`.

## Capacidades
- Generación de texto conversacional en inglés y otros idiomas heredados del base Qwen3-4B-Instruct-2507 (sin confirmación explícita de idiomas en el Hub).
- Razonamiento en el dominio médico como resultado del ajuste con rúbricas online.
- Ajuste específico del dominio sanitario (terminología clínica, resolución de preguntas médicas, posibles tareas de evaluación con rúbricas).
- Soporte de tool calling / function calling: heredado del base Qwen3-4B-Instruct-2507, aunque no verificado explícitamente en este checkpoint.
- Modo de razonamiento ("thinking"): la familia Qwen3-Instruct incluye etiquetas think en sus plantillas; no confirmado para este checkpoint.
- Capacidad multilingüe: no confirmada en los metadatos del Hub.
- Uso en inferencia con `transformers` y pipelines estándar de text-generation.

## Casos de uso
- Investigación en ajuste fino con rúbricas: emplear el checkpoint como referencia reproducible del paso 59 de un pipeline veRL para comparar curvas de entrenamiento y evaluar el efecto de las rúbricas en línea en dominio médico.
- Evaluación de preguntas médico-clínicas: usar el modelo para responder cuestionarios de tipo USMLE/MedQA en entornos de investigación y medir exactitud frente al base Qwen3-4B-Instruct-2507.
- Generación de respuestas con rúbricas: producir borradores de respuestas médicas de referencia que luego se evalúan automáticamente con rúbricas, como parte de un flujo de anotación asistida.
- Experimentación con RLHF/VeRL: servir el modelo en entornos de laboratorio para continuar el entrenamiento u obtener métricas de recompensa en el dominio sanitario.
- Docencia e investigación universitaria: comparar el efecto de ajustes específicos de dominio frente al modelo base en tareas de razonamiento médico.
- Evaluación de seguridad/clínica: someter el checkpoint a baterías de preguntas para estudiar sesgos y riesgos antes de futuros ajustes o despliegue.
- Referencia interna en pipelines MLOps de investigación: almacenar el checkpoint como baseline de dominio médico y reejecutar evaluaciones cuando se publiquen nuevas versiones del run.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: alrededor de 9 GB solo para pesos (4,41B x 2 bytes), más overhead de activaciones y KV cache, lo que suele situarse en ~10-12 GB en GPU con contexto moderado. En cuantización FP8/INT8 baja a ~5-6 GB; en 4 bits, a ~3-4 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas para producción/experimentación: NVIDIA A100 40GB, H100, L40S, o GPUs con al menos 16 GB de VRAM.
- Compatibilidad con GPU de consumo: un modelo de 4,4B en BF16 cabe en RTX 4090/4080, RTX 3090/3080 Ti; en cuantización 4 bits podría caber en GPUs de 8-12 GB (RTX 3070, 4060 Ti) si se convierte con herramientas como llama.cpp u Ollama.
- Opciones de despliegue: `transformers` (compatible con `text-generation-inference` y endpoints compatibles según los tags del Hub); vLLM, llama.cpp, Ollama y SGLang requerirían conversión o verificación previa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-059` | 4,41B | no disponible | sin benchmarks publicados | apache-2.0 | Hub (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | ~4,4B | no disponible en esta ficha (consultar card del base) | sin datos proporcionados | apache-2.0 | Hub |
| Otros checkpoints del mismo run (steps intermedios) | 4,41B | no disponible | no disponible | apache-2.0 | presumiblemente en el mismo usuario, no confirmado |

El único comparable directo verificable es el modelo base Qwen/Qwen3-4B-Instruct-2507, del que este checkpoint hereda arquitectura, tamaño y licencia. Las diferencias de rendimiento frente al base no se han documentado en la información proporcionada.

## Limitaciones y advertencias
- La model card declara explícitamente "Research use only"; aunque la licencia es apache-2.0, el autor restringe el uso a investigación.
- Es un checkpoint intermedio (step 59) de un run de entrenamiento; no se garantiza que esté convergido ni que sea la versión recomendada del proyecto.
- Riesgo de alucinación en respuestas médicas: al ser un modelo ajustado en dominio sanitario, las salidas pueden parecer plausibles sin ser correctas; no debe usarse para decisiones clínicas.
- Sesgos heredados del base Qwen3-4B-Instruct-2507 y de los datos de ajuste (no documentados).
- Idiomas soportados no declarados en el Hub; no asumir cobertura multilingüe verificado.
- No se dispone de información sobre el dataset médico, los tokens de entrenamiento ni el método exacto de evaluación con rúbricas.
- Estado del repositorio: 0 descargas y 0 likes; no hay evidencia de validación por parte de la comunidad.
- El modelo base recomendado por el autor del base (Qwen3-4B-Instruct-2507) pertenece a la serie Qwen3, cuyas versiones posteriores o alternativas pueden ofrecer mejor rendimiento; conviene comparar con el base antes de adoptarlo.

## Enlaces
- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-059
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework veRL (referenciado en la model card): no disponible en los datos proporcionados; se puede consultar el paper/repositorio oficial de veRL si se necesita.
