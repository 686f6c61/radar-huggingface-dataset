# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-033

## Resumen

Este repositorio contiene un checkpoint afinado de Qwen3-4B-Instruct-2507 publicado por el usuario hyu-nlp-eva5 bajo el identificador `20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-033`. Se trata de un modelo denso de 4.022.468.096 parámetros (aproximadamente 4B) orientado a generación de texto conversacional, derivado de la familia Qwen3-Instruct de Alibaba. El nombre del experimento (`phase1-online-rubrics-medicine-full-dense-20260919-seed11`) sugiere un ajuste fino con rúbricas en línea sobre un corpus de dominio médico, realizado con la librería veRL (framework de entrenamiento por refuerzo para modelos de lenguaje), aunque la model card no detalla la metodología ni los datos utilizados.

El modelo se publica en formato transformers con pesos safetensors en BF16, junto con un directorio `original_checkpoint/` que conserva los ficheros nativos de veRL (solo parámetros). La relevancia de este artefacto es limitada más allá de la investigación: no acumula descargas ni likes, la model card lo etiqueta explícitamente como "Research use only" y no aporta métricas de evaluación, datos de entrenamiento detallados ni resultados de benchmarks. Es, por tanto, un checkpoint intermedio de un experimento de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3; no se especifica configuración interna en la model card) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible; los pesos se publican en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 para inferencia) y checkpoint original veRL en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint oficial Qwen/Qwen3-4B-Instruct-2507. La información disponible confirma que se trata de un modelo denso (el identificador incluye `dense`), con 4.022.468.096 parámetros contables en los metadatos del Hub. La model card no documenta la arquitectura interna más allá de la referencia a la familia Qwen3, por lo que no es posible confirmar detalles como el número de capas, la dimensión de las cabezas de atención o el uso de atención con ventana deslizante.

Respecto al entrenamiento, el identificador del run (`phase1-online-rubrics-medicine-full-dense-20260919-seed11`) y la etiqueta `online` apuntan a un procedimiento de ajuste fino con rúbricas generadas o evaluadas en línea, probablemente mediante aprendizaje por refuerzo con veRL sobre datos del dominio médico. El checkpoint corresponde al paso 33 de ese proceso. No hay información pública sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre la técnica exacta de optimización. Tampoco se ha documentado ninguna innovación técnica como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y conversación: hereda el pipeline `text-generation` y el formato conversacional del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y matemáticas: presumiblemente conserva las capacidades del Qwen3-4B-Instruct-2507 de origen, aunque no se han verificado ni publicado métricas para este checkpoint.
- Generación de código: capacidad esperable por herencia del modelo base, no verificada en esta ficha.
- Tool calling / function calling: no disponible; no se menciona en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: los idiomas soportados figuran como "no disponibles" en el Hub; el modelo base Qwen3-4B-Instruct-2507 es multilingüe, pero no se ha documentado el efecto del fine-tune sobre esta capacidad.
- Capacidad especial de dominio: el nombre del experimento indica una posible especialización en medicina mediante rúbricas en línea, pero la model card no la describe ni la cuantifica.

## Casos de uso

- Evaluación de investigación en ajuste fino con rúbricas: el checkpoint sirve para reproducir o analizar el paso 33 de un entrenamiento por refuerzo con veRL sobre dominio médico, comparándolo con checkpoints intermedios del mismo run.
- Experimentación con modelos de 4B en dominio sanitario: permite probar un modelo de tamaño reducido y licencia Apache 2.0 para tareas de generación en contexto clínico en entornos de investigación, sin coste de inferencia elevado.
- Generación de texto conversacional de propósito general a pequeña escala: al derivar de Qwen3-Instruct, puede usarse en prototipos de chatbots de baja latencia en GPUs de consumo, siempre que se acepte el aviso de uso exclusivamente investigador.
- Estudios de transferencia de dominio: útil para medir cuánto de la capacidad general de Qwen3-4B se degrada o mejora tras este ajuste con rúbricas, mediante evaluaciones controladas en MMLU, HumanEval o conjuntos médicos.
- Comparativas de checkpoints intermedios: el fichero `original_checkpoint/` permite retomar exactamente el estado de entrenamiento en veRL para continuar el ajuste o cambiar hiperparámetros.
- Priorización de casos en revisión médica asistida (solo en investigación): el modelo podría clasificar o resumir textos clínicos en experimentos de laboratorio, pero no debe usarse en decisiones reales sobre pacientes dadas las limitaciones documentadas y la ausencia de evaluación clínica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara metadatos (licencia, modelo base, pipeline) y el aviso "Research use only", sin tablas de MMLU, HumanEval, GSM8K ni métricas de dominio médico.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 8-9 GB solo para pesos (4.022 millones de parámetros × 2 bytes), más la memoria del contexto y el overhead de ejecución; en la práctica se recomienda GPU con 16 GB o más para contextos largos.
- Cuantización: no se han publicado versiones cuantizadas del checkpoint; convertirlo a GGUF/AWQ/GPTQ requeriría hacerlo manualmente, por lo que no hay cifras oficiales de VRAM en 4 bits o 8 bits.
- GPU recomendadas: el modelo base Qwen3-4B-Instruct-2507 se ejecuta cómodamente en una RTX 4090 (24 GB) o una RTX 3090 (24 GB); para servir en producción con vLLM o TGI se recomienda A100 40/80 GB o H100 80 GB, especialmente si se necesita batching concurrente.
- Cabida en GPU de consumo: sí, una RTX 4080/4090 (16-24 GB) o GPUs con 12-16 GB en cuantización 4/8 bits (previa conversión manual) pueden ejecutar el modelo, aunque el hogar de memoria depende de la longitud de contexto.
- Opciones de despliegue: transformers (formato nativo), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles del Hub (`endpoints_compatible`), y vLLM/llama.cpp si se convierte a los formatos correspondientes. No hay versión GGUF ni Ollama publicada oficialmente.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyu-nlp-eva5/...qwen3-4b_dense_impl-verl_s11_step-033 | 4.02B densos | No disponible (base: Qwen3-4B-Instruct-2507) | Sin benchmarks publicados | Apache 2.0 (uso investigador según la model card) | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4B densos | Documentado en el modelo base (no incluido aquí) | Métricas oficiales publicadas por Alibaba | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama 3.2 3B Instruct | ~3.2B densos | Documentado en el modelo oficial | Métricas oficiales de Meta | Llama 3.2 Community License | Hugging Face y Ollama |
| Gemma 3 4B IT | ~4B densos | Documentado en el modelo oficial | Métricas oficiales de Google | Gemma Terms of Use | Hugging Face y Ollama |

La comparativa directa con este checkpoint es limitada porque no existen benchmarks publicados para esta variante: a efectos prácticos, el modelo base Qwen/Qwen3-4B-Instruct-2507 es la referencia más apropiada, y cualquier uso del afinado debería compararse experimentalmente contra él.

## Limitaciones y advertencias

- Uso investigador: la model card indica explícitamente "Research use only", lo que restringe (aunque la licencia del Hub sea Apache 2.0) su empleo en producción o en aplicaciones clínicas reales sin evaluación adicional.
- Ausencia de benchmarks: no hay métricas de calidad, por lo que el rendimiento respecto al modelo base es desconocido; puede haber degradación por sobreajuste o pérdida de capacidades generales.
- Dominio médico: el nombre del run sugiere entrenamiento en datos médicos; en un contexto sanitario esto conlleva riesgos de alucinación, sesgos en datos de salud y consecuencias graves si el modelo se usa sin supervisión profesional.
- Sesgos conocidos: no disponible; la model card no documenta sesgos de género, culturales o demográficos.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no están disponibles en el Hub para esta variante, aunque se heredan del modelo base Qwen3-4B-Instruct-2507 (multilingüe).
- Estado del checkpoint: es el paso 33 de un experimento, no un modelo final; el repo incluye `original_checkpoint/` en veRL y un modelo BF16, lo que indica que es un artefacto intermedio.
- Reputación: 0 descargas y 0 likes, publicador sin histórico visible; la model card es mínima y no aporta detalles de entrenamiento, datos ni evaluación, lo que dificulta la reproducción.
- Tamaño del repositorio: 25.7 GB, más de lo habitual para un 4B en BF16 (≈8 GB), debido a la inclusión de los ficheros veRL en `original_checkpoint/`; conviene gestionar el ancho de banda y el almacenamiento.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-033)
- [Modelo base: Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)
- [veRL (framework de entrenamiento por refuerzo)](https://github.com/volcengine/verl)
- No se han encontrado papers, blogs, demos ni repositorios adicionales específicos de este checkpoint en la información proporcionada.
