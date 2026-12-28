# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-027

## Resumen

Checkpoint de ajuste fino (fine-tuning) del modelo Qwen3-4B-Instruct-2507 desarrollado por el grupo hyu-nlp-eva5, entrenado con la librería veRL bajo el experimento `phase1-online-rubrics-medicine-full-dense-20260919-seed11`. Se trata de un modelo denso de 4.022 millones de parámetros orientado a generación de texto conversacional, con el dominio médico como foco del proceso de entrenamiento (según el nombre del run: `rar-medicine_online`).

El modelo parte de la arquitectura Qwen3 en su variante dense de 4B, distribuida en formato safetensors y BF16 en la raíz del repositorio, con el checkpoint original de veRL en el subdirectorio `original_checkpoint/`. El repositorio ocupa 25,7 GB y no registra descargas ni likes en el momento de la consulta, lo que indica un artefacto de investigación reciente (actualizado el 2026-12-28) más que un modelo listo para producción.

Su relevancia es acotada: se trata de un checkpoint intermedio (step 27) de un proceso de entrenamiento con rúbricas online sobre dominio médico, útil como referencia para investigar métodos de alineación con rúbricas o para evaluar el efecto del ajuste en un modelo base pequeño. La model card no documenta benchmarks, idiomas ni detalles del dataset, y restringe explícitamente su uso a investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), no disponible el detalle de capas/cabezas |
| Parametros totales | 4.022.468.096 (~4,0 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en el repositorio; no disponible información sobre cuantizaciones adicionales (GGUF, AWQ, GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con aviso de "research use only" en la model card) |
| Formato de pesos | safetensors (raíz: BF16 para inferencia; `original_checkpoint/`: checkpoint veRL) |

## Arquitectura y entrenamiento

Modelo denso de la familia Qwen3, con 4.022.468.096 parámetros según los metadatos del Hub, derivado de `Qwen/Qwen3-4B-Instruct-2507`. El ajuste se realizó con veRL (librería de reinforcement learning para modelos de lenguaje) bajo el run `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, lo que sugiere un entrenamiento con recompensas basadas en rúbricas generadas online ("online rubrics") en el dominio de medicina. El checkpoint corresponde al paso 27 (`step-027`) de dicho proceso; el número total de pasos, el tamaño del dataset y la composición del mismo no están disponibles en la información proporcionada.

No se especifica si se empleó RLHF, DPO u otra variante de optimización, ni se documentan innovaciones técnicas propias del checkpoint. El repositorio incluye el checkpoint original de veRL (`original_checkpoint/`, parámetros del modelo únicamente) junto a una versión BF16 en la raíz pensada para inferencia con `transformers`. La model card indica "Research use only", aunque la licencia declarada en el Hub es Apache-2.0.

## Capacidades

- Generación de texto conversacional en inglés y, presumiblemente, otros idiomas del modelo base (no documentado).
- Hereda las capacidades del modelo base Qwen3-4B-Instruct-2507: razonamiento básico, generación de código, matemáticas y instrucciones generales.
- El proceso de entrenamiento se orienta al dominio médico, aunque la model card no detalla las tareas concretas ni ofrece métricas.
- No se documenta soporte explícito de tool calling / function calling ni de agentes en el checkpoint.
- No se documenta modo thinking, visión, audio ni otras capacidades multimodales.
- No se especifica si conserva las etiquetas think del modelo base.

## Casos de uso

- Investigación en alineación con rúbricas: el checkpoint permite comparar el comportamiento del modelo en el paso 27 frente al modelo base Qwen3-4B-Instruct-2507, para medir el efecto del entrenamiento con recompensas de rúbricas online en dominio médico.
- Evaluación de question answering médico en entornos de laboratorio: se puede usar para analizar sesgos y errores en preguntas clínicas, siempre bajo uso de investigación y con revisión humana.
- Base experimental para fine-tuning posterior: el checkpoint podría servir como punto de partida para estudios comparativos (por ejemplo, evaluar si el ajuste con rúbricas mejora la adherencia a guías clínicas frente al modelo base).
- Experimentos de reproducibilidad de la librería veRL: permite reproducir o auditar el run `phase1-online-rubrics-medicine-full-dense-20260919-seed11` usando el checkpoint original en `original_checkpoint/`.
- Generación de texto conversacional general: al derivar del modelo instruct de Qwen3, puede emplearse en tareas de chat sin dominio crítico, teniendo en cuenta la falta de validación documentada.
- Evaluación de seguridad de modelos médicos: estudiar la tendencia a alucinaciones o a dar recomendaciones clínicas inapropiadas en modelos ajustados con rúbricas, como paso previo a cualquier despliegue real.

No se recomienda su uso en atención al cliente, producción médica real, generación de código crítica ni pipelines de CI/CD, dado que no hay benchmarks ni garantías documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM mínima para inferencia en BF16: aproximadamente 8-9 GB (4,02 B de parámetros × 2 bytes + margen para activaciones y KV cache).
- En FP16/BF16 cabe en GPUs de 16 GB (RTX 4090, RTX A4000, L4) y en GPUs de centro de datos (A100 40 GB, H100 80 GB) con holgura.
- En cuantización de 8 bits podría caber en GPUs de 8-12 GB (RTX 4070, RTX 3060 Ti) aunque no se proporcionan archivos cuantizados en el repositorio; habría que generarlos.
- En cuantización de 4 bits (no disponible en el repo) podría aproximarse a 2,5-3 GB, permitiendo GPUs consumer de 6-8 GB, pero sin archivos GGUF/AWQ publicados no es directo.
- Opciones de despliegue: `transformers` (library_name declarado), TGI (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`), vLLM y llama.cpp (no verificados en este checkpoint).
- Latencia y throughput: no disponible.
- Tamaño del repo (25,7 GB): incluye el checkpoint original de veRL además de la copia BF16 en la raíz; para inferencia basta la raíz, por lo que descargar `original_checkpoint/` es opcional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyu-nlp-eva5/20260919_rar-medicine...step-027 | 4,02 B (denso) | No disponible | Sin benchmarks | Apache-2.0 (card: research use only) | Hub, 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | ~4 B (denso) | No disponible en la información | Benchmarks publicados por Qwen | Apache-2.0 | Hub, ampliamente descargado |
| Qwen/Qwen3-4B | ~4 B (denso) | No disponible en la información | Benchmarks publicados por Qwen | Apache-2.0 | Hub |

La comparación directa con otros modelos médicos ajustados no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio (step 27) de un proceso de entrenamiento; no hay evidencia de que sea el resultado final ni de su calidad.
- Sin benchmarks ni evaluación documentada: no se puede afirmar mejora alguna frente al modelo base.
- Model card restrictiva: indica "Research use only", lo que entra en tensión con la licencia Apache-2.0 declarada en los metadatos; conviene aclarar antes de cualquier uso comercial.
- Riesgo de alucinación especialmente sensible por tratarse de dominio médico: no debe emplearse para diagnósticos, tratamientos ni recomendaciones clínicas sin supervisión humana.
- Sesgos desconocidos: no se documentan sesgos ni composición del dataset de entrenamiento.
- Idiomas soportados no disponibles: no se garantiza el comportamiento multilingüe aunque el modelo base lo sea.
- Longitud de contexto no documentada: no asumir la ventana del modelo base sin verificar la configuración en `config.json`.
- Sin archivos cuantizados propios: habría que cuantizar manualmente para entornos con pocos recursos.
- Repositorio de 25,7 GB con estructura poco convencional (`original_checkpoint/`); revisar qué archivos descargar para evitar almacenamiento innecesario.
- 0 descargas y 0 likes implican ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-027
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Librería veRL (mencionada en la model card): no se proporciona enlace en la información disponible.
