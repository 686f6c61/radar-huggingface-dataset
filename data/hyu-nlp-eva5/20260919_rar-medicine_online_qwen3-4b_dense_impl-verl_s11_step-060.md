# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-060

## Resumen

El modelo `20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-060` es un fine-tuning de investigación sobre Qwen/Qwen3-4B-Instruct-2507 desarrollado por el usuario hyu-nlp-eva5 en el marco de un proyecto denominado "RaR-Medicine OnlineRubrics" (run `phase1-online-rubrics-medicine-full-dense-20260919-seed11`). Se trata de un checkpoint intermedio, concretamente el paso 60 del entrenamiento, orientado a tareas de razonamiento médico mediante rúbricas en línea, y entrenado con el framework veRL.

El peso principal del repositorio es un modelo en BF16 listo para inferencia, mientras que la carpeta `original_checkpoint/` conserva el estado completo del checkpoint de veRL, incluyendo optimizador y estado de datos. Con alrededor de 4.411 millones de parámetros y una arquitectura transformer densa, se posiciona en la categoría de modelos ligeros de 4B, aptos para GPU de consumo.

Su relevancia es experimental: no es un lanzamiento de producción, sino un paso documentado de una línea de investigación sobre evaluación y optimización con rúbricas en el dominio médico. El autor indica explícitamente "research use only", aunque la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), 4B parámetros, sin Mixture of Experts |
| Parametros totales | 4.411.424.256 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (el repo contiene pesos BF16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-4B-Instruct-2507: un transformer denso con alrededor de 4,4 mil millones de parámetros, publicado por Alibaba con licencia Apache 2.0. El checkpoint aquí presentado es el resultado de un fine-tuning incremental dentro de un pipeline de Reinforcement Learning con veRL, concretamente la ejecución `phase1-online-rubrics-medicine-full-dense-20260919-seed11` y el paso 60 (`step-060`).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO convencionales. El nombre de proyecto ("online rubrics") sugiere un esquema de optimización basado en recompensas derivadas de rúbricas en línea, aunque no se especifica su formulación exacta, hiperparámetros ni la distribución de prompts médicos utilizada. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés y, presumiblemente, multilingüe (hereda las capacidades de Qwen3-4B-Instruct-2507, aunque no se certifican idiomas concretos).
- Razonamiento en el dominio médico como foco del fine-tuning (consulta con rúbricas).
- Amodo de razonamiento "thinking" de Qwen3 (las etiquetas think son propias del modelo base).
- Soporte de conversación multi-turno (tag `conversational`).
- Generación de código y matemáticas básicas, heredadas del modelo base, aunque no se documentan mejoras específicas.
- Compatibilidad con `text-generation-inference` y `endpoints_compatible`, lo que facilita su despliegue en infraestructura Serve con Hugging Face TGI.

## Casos de uso

- Evaluación experimental de rúbricas médicas: el checkpoint se puede usar para generar respuestas a preguntas clínicas y compararlas frente a rúbricas de evaluación, midiendo la calidad del razonamiento producido tras 60 pasos de entrenamiento RL.
- Investigación de alineamiento con recompensas basadas en rúbricas: útil como ablater para estudiar el efecto de cada paso del entrenamiento veRL sobre el comportamiento del modelo.
- Prototipado de asistentes clínicos de bajo coste: con solo 4,4B parámetros y BF16, puede desplegarse en una GPU de consumo para pruebas internas de generación de explicaciones médicas en entornos controlados.
- Generación de resúmenes de notas clínicas de prueba: como banco de pruebas para pipelines de extracción de información en investigación, sin uso clínico real.
- Docencia y formación en IA médica: ejemplo didáctico de cómo un fine-tuning intermedio con RL modifica el estilo de respuesta del base Qwen3-4B.
- Evaluación comparativa de checkpoints: útil para contrastar la curva de mejora entre pasos (por ejemplo, step 60 frente a checkpoints posteriores del mismo run).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 9-10 GB en BF16 (4,4B parámetros × 2 bytes más buffers de KV-cache). En cuantización de 8 bits, ~5 GB; en 4 bits, ~3 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas para BF16: NVIDIA A100 40/80 GB, H100, L40S, RTX A6000 o RTX 4090 (24 GB) son suficientes.
- GPU de consumo: cabe en RTX 3090 / 4090 (24 GB) y, con cuantización agresiva, también en GPUs de 8-12 GB.
- Opciones de despliegue: `transformers` (librería declarada), compatible con TGI (`text-generation-inference`) y con Hugging Face Inference Endpoints por el tag `endpoints_compatible`. `llama.cpp`/`GGUF` no están publicados, pero serían viables si se convierte.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Este checkpoint (Qwen3-4B fine-tune) | 4.411.424.256 | No disponible | Apache 2.0 | Checkpoint intermedio de investigación (step 60), 0 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | No disponible en la ficha | Apache 2.0 | Modelo base oficial, ampliamente distribuido |
| Qwen/Qwen3-4B | ~4B | No disponible en la ficha | Apache 2.0 | Modelo base preentrenado |

No hay modelos comparables de terceros (fine-tunes médicos de 4B) presentes en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigación (step 60 de un run), no un modelo final; los resultados pueden ser inestables o inconsistentes.
- El autor indica explícitamente "research use only", lo que restringe su uso a entornos de investigación y no a producción clínica.
- Aunque la licencia declarada es Apache 2.0, el uso médico real implicaría riesgos regulatorios (dispositivo médico, GDPR, etc.) que no están cubiertos por esta ficha.
- Riesgo elevado de alucinaciones en contenido médico, especialmente en un modelo pequeño de 4B y en un estado de entrenamiento no final.
- No hay documentación de idiomas soportados ni de longitud de contexto; se desconoce si el fine-tuning preserva capacidades multilingües del base.
- No se han publicado benchmarks; no es posible verificar mejoras frente al Qwen3-4B-Instruct-2507 original.
- El tamaño del repositorio (58,7 GB) incluye el checkpoint completo de veRL (optimizador y estado de datos), por lo que la descarga y el almacenamiento son intensivos en disco.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ), por lo que el despliegue en entornos con restricciones de memoria requeriría cuantizar manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-060
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Perfil del autor: https://huggingface.co/hyu-nlp-eva5
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
