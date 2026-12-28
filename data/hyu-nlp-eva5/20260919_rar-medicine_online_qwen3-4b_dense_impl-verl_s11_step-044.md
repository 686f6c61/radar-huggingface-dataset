# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-044

## Resumen

El modelo `20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-044` es un checkpoint de ajuste fino (finetune) de Qwen3-4B-Instruct-2507, publicado por el usuario hyu-nlp-eva5 en Hugging Face. Se enmarca en una ejecución experimental identificada como `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, orientada al dominio de la medicina y con una metodología de "online rubrics" (rúbricas evaluativas en línea) implementada mediante veRL, un framework de aprendizaje por refuerzo para modelos de lenguaje.

El modelo conserva la arquitectura densa de Qwen3-4B (transformer denso, 4.022.468.096 parámetros totales según los metadatos del Hub) y se distribuye en formato safetensors en BF16 para inferencia, junto con un directorio `original_checkpoint/` con los archivos nativos de veRL. La ventana de contexto, los idiomas y los datos de entrenamiento no están especificados en la información disponible.

Su relevancia radica en ser un ejemplo de checkpoint derivado de RL con rúbricas en el ámbito médico, con licencia Apache 2.0 heredada del modelo base. No obstante, el propio README indica "Research use only", por lo que debe tratarse como material de investigación y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con nota de "research use only" en la model card) |
| Formato de pesos | safetensors (BF16 para inferencia); original_checkpoint con archivos de veRL |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.020 millones de parámetros. Sobre esa base se ha realizado un ajuste fino con veRL (framework de RL para LLM) bajo la ejecución denominada `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, cuyo nombre sugiere el uso de rúbricas evaluativas en línea aplicadas a contenido médico. El checkpoint publicado corresponde al paso 44 (`step-044`) e incluye la copia `original_checkpoint/` con los parámetros generados por veRL.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni otras innovaciones técnicas (decodificación especulativa, atención lineal, etc.). Tampoco se detalla la variante instruct del modelo base ni si se aplicaron etapas de alineación adicionales. Todos estos datos deben considerarse no disponibles.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Ajuste específico para contenido del dominio médico, según la denominación del experimento.
- Capacidad de razonamiento y seguimiento de instrucciones heredada del modelo base Qwen3-4B-Instruct-2507 (no verificada específicamente en este checkpoint).
- Compatibilidad con Transformers, Text Generation Inference y endpoints compatibles (tags del Hub).
- Soporte de tool calling, agentes, modo thinking o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación en alineación con rúbricas: el checkpoint sirve como punto de análisis para estudiar el efecto del RL con rúbricas en línea sobre un modelo de 4B en el dominio médico, comparando step-044 frente al modelo base.
- Evaluación de calidad de respuestas médicas: útil para probar metodologías de grading automático con rúbricas y comparar su comportamiento frente a checkpoints intermedios.
- Experimentos de dominio sanitario en entornos controlados: generación de borradores de texto médico (resúmenes, explicaciones) con revisión humana obligatoria, dado el etiquetado "research use only".
- Pruebas de reproducibilidad de pipelines veRL: el directorio `original_checkpoint/` permite retomar el entrenamiento o inspeccionar los parámetros generados por el framework de RL.
- Baseline en estudios académicos de LLM médicos: como referencia de un modelo de 4B ajustado con RL frente a modelos instructivos no ajustados.
- Desarrollo de prototipos con inferencia local en GPU de consumo: los 4B parámetros en BF16 permiten ejecutar el modelo en equipos con 16-24 GB de VRAM para experimentación académica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en BF16 (4.022 millones de parámetros a 2 bytes), más overhead de activaciones y cache KV según longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 16 GB de VRAM en BF16 (RTX 4080/4090, A10, L4, A100, H100); con cuantización a 8 bits o 4 bits (no publicada en el repo, pero aplicable mediante herramientas externas) cabría en GPUs de 8-12 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en RTX 3080/4070 (10-16 GB) con cuantización.
- Opciones de despliegue: Transformers, Text Generation Inference (tag `text-generation-inference` en el Hub), y transformadores compatibles con formato safetensors; llama.cpp/Ollama requerirían conversión a GGUF (no disponible en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este checkpoint (step-044) | 4.022 M | No disponible | Apache 2.0 (research use only) | Ajuste fino con veRL sobre Qwen3-4B-Instruct-2507 |
| Qwen/Qwen3-4B-Instruct-2507 | ~4.020 M | No disponible en la información del Hub | Apache 2.0 | Modelo base instructivo general |
| Otros checkpoints de la serie hyu-nlp-eva5 | No disponible | No disponible | Apache 2.0 | Publicados por el mismo autor en experimentos similares |

No hay datos suficientes para una comparativa cuantitativa frente a modelos de la misma categoría (e.g., Llama 3.2 3B Instruct, Gemma 3 4B, Phi-4-mini), ya que este modelo no publica benchmarks.

## Limitaciones y advertencias

- El README indica explícitamente "Research use only": no debe usarse en producción ni en contextos clínicos reales.
- Es un checkpoint intermedio (step-044) de una fase experimental (`phase1`), por lo que su calidad no está garantizada frente al modelo base final.
- Riesgo de alucinación elevado en dominio médico: no hay datos sobre evaluación clínica ni sobre filtros de seguridad aplicados.
- Sesgos conocidos: no disponibles, pero heredados del modelo base Qwen3-4B-Instruct-2507 y del corpus médico utilizado en el ajuste.
- Longitud de contexto e idiomas soportados no documentados; no asumir capacidades multilingües específicas.
- Licencia Apache 2.0 compatible con uso comercial por los términos legales, pero la model card restringe a uso de investigación; consultar al autor antes de cualquier uso productivo.
- Estado de descargas y likes en el Hub: 0 en el momento de la ficha, lo que indica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-044
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Perfil del autor: https://huggingface.co/hyu-nlp-eva5
- Framework veRL: no disponible (enlace no proporcionado en la información de la model card)
