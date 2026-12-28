# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-017

## Resumen

Este repositorio aloja un checkpoint de ajuste fino del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario hyu-nlp-eva5 dentro de una campaña de experimentos denominada `phase1-online-rubrics-medicine-full-dense-20260919-seed11`. Se trata de la iteración número 17 de un entrenamiento orientado al dominio de la medicina, utilizando una metodología de rúbricas en línea (online rubrics) y el framework veRL. El modelo resultante mantiene la arquitectura densa de Qwen3-4B, con algo más de 4.000 millones de parámetros, y se distribuye en formato BF16 para inferencia junto con los ficheros originales del checkpoint de veRL.

La relevancia de este checkpoint es fundamentalmente investigadora: representa un punto intermedio de un proceso de ajuste fino supervisado o de refuerzo sobre un modelo instructivo generalista, especializado en tareas médicas. Al conservar la licencia Apache 2.0 del modelo base, su publicación permite reproducir y auditar la evolución del entrenamiento, aunque el propio autor restringe su uso a fines de investigación. No se trata, por tanto, de un modelo listo para producción clínica, sino de una instantánea experimental.

El repositorio es reciente (creado y actualizado el 28 de diciembre de 2026) y cuenta con cero descargas y cero likes en el momento de la consulta, lo que indica que su difusión pública acaba de comenzar y carece aún de validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en BF16; sin ficheros GGUF publicados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (uso restringido a investigación según el autor) |
| Formato de pesos | safetensors (BF16) y checkpoint original de veRL en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo se construye a partir de Qwen/Qwen3-4B-Instruct-2507, un transformer de tipo decoder-only con aproximadamente 4.020 millones de parámetros en arquitectura densa. El ajuste fino se ha realizado mediante el framework veRL (Volcano Engine Reinforcement Learning), una librería orientada a entrenamiento con refuerzo y técnicas relacionadas para modelos de lenguaje de gran escala. La nomenclatura del run (`online-rubrics-medicine-full-dense`) sugiere la aplicación de una señal de recompensa basada en rúbricas evaluadas en línea durante el entrenamiento, orientada al dominio médico, usando una semilla (seed 11) en modo completamente denso.

No se dispone de detalle sobre el número de tokens de entrenamiento, la composición del dataset médico empleado, ni si hubo etapas de RLHF o DPO adicionales más allá del proceso veRL descrito. Tampoco se documentan innovaciones técnicas específicas introducidas respecto al modelo base. El repositorio incluye el checkpoint de la iteración 17 (`step-017`) junto con los ficheros originales de veRL en una subcarpeta `original_checkpoint/`, lo que facilita la continuidad del entrenamiento o su reanudación por parte de otros investigadores.

## Capacidades

- Generación de texto y conversación en formato instructivo, heredadas del modelo base Qwen3-4B-Instruct-2507.
- Procesamiento de contenido clínico o médico en el dominio de entrenamiento (no detallado en la model card).
- Razonamiento textual, matemático y de código propios de la familia Qwen3-4B.
- Soporte de tool calling y function calling conforme al modelo base (no verificado tras el ajuste fino).
- Capacidad multilingüe heredada de Qwen3 (idiomas exactos no disponibles).
- Etiquetas think para modos de razonamiento explícito, si el modelo base las conserva tras el ajuste.

## Casos de uso

- Investigación en ajuste fino médico: el checkpoint permite estudiar el efecto de las rúbricas en línea y el framework veRL sobre el comportamiento de un modelo instructivo de 4B en tareas clínicas, comparando iteraciones intermedias.
- Ablación de semillas y pasos: al estar disponible el `step-017` y los ficheros originales de veRL, un grupo de investigación puede retomar el entrenamiento y evaluar trayectorias de aprendizaje.
- Evaluación de методologías de recompensa: útil para contrastar recompensas basadas en rúbricas frente a RLHF clásico sobre un dominio regulado como es el médico.
- Prototipado de asistentes clínicos experimentales en entorno controlado: sirve para generar borradores de resúmenes o preguntas sobre casos clínicos, siempre bajo supervisión humana y sin uso clínico real.
- Generación de conjuntos sintéticos médicos para benchmarking interno: el modelo puede producir preguntas y respuestas de dominio sanitario que luego se filtran con evaluadores externos.
- Docencia y formación: explicación de conceptos médicos a nivel divulgativo, aprovechando el ajuste específico sobre vocabulario clínico.
- Reproducción científica: al documentar claramente el run (`seed11`, step 17), otros grupos pueden replicar los experimentos y verificar la estabilidad del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 8-10 GB (4B parámetros a 2 bytes por peso más overhead de activaciones y KV cache).
- En cuantización de 8 bits: aproximadamente 4-5 GB de VRAM.
- En cuantización de 4 bits (si se generan ficheros GGUF/AWQ): en torno a 2,5-3 GB.
- GPUs recomendadas: A100 40 GB, H100 80 GB o L40S para entrenamiento e inferencia en alto rendimiento; RTX 4090 24 GB para inferencia cómoda en BF16.
- Cabe en GPUs de consumo: sí, en RTX 3090, RTX 4090, y en GPUs de 8-12 GB si se cuantiza.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference` presente en el Hub) y endpoints compatibles; también podría adaptarse a vLLM o llama.cpp tras conversión a GGUF, aunque no hay ficheros ya publicados.
- Latencia y throughput: no disponible (no publicados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-017) | 4,02 B (denso) | no disponible | Apache 2.0 (investigación) | Ajuste médico con rúbricas en línea (veRL) | Hugging Face, repo reciente, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | ~4 B (denso) | no disponible | Apache 2.0 | Modelo instructivo general | Ampliamente distribuido |
| Qwen3-8B | ~8 B (denso) | no disponible | Apache 2.0 | Modelo general más grande | Ampliamente distribuido |
| Modelos médicos abiertos de tamano ~4B (p. ej. derivados de Llama o Meditron) | ~4-7 B | no disponible | variadas (Llama, Apache, etc.) | Ajuste sobre corpus clínicos | Disponibles en Hub |

## Limitaciones y advertencias

- Modelo experimental con uso declarado «research use only»: no debe emplearse en contextos clínicos reales ni como sustituto de criterio médico.
- Es un punto intermedio de entrenamiento (step 17); no se ha documentado una evaluación sistemática, por lo que su calidad frente a iteraciones posteriores o al modelo base es incierta.
- Licencia Apache 2.0 y restricción del autor a investigación: revisar términos antes de cualquier uso comercial.
- Al ser un ajuste de dominio médico, puede presentar sesgos hacia terminología clínica y reproducir sesgos presentes en el dataset de entrenamiento, no documentado.
- Riesgo de alucinación relevante en contenido médico; se recomienda verificación humana obligatoria en cualquier uso de producción.
- Idiomas soportados y longitud de contexto no documentados explícitamente; se asumen los heredados de Qwen3-4B-Instruct-2507, pero sin confirmación del autor.
- Sin ficheros cuantizados (GGUF, AWQ, GPTQ) ni benchmarks publicados: la evaluación queda pendiente por parte de la comunidad.
- Repositorio con 0 descargas y 0 likes: no existe todavía validación comunitaria ni reportes de uso.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-017
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework veRL (referencia general): https://github.com/volcengine/verl
- No se han encontrado papers, blogs ni demos adicionales asociados a este checkpoint en la información disponible.
