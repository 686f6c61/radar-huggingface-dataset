# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-036

## Resumen

El modelo `hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-036` es un punto de control denso (step 36) derivado de `Qwen/Qwen3-4B-Instruct-2507`, publicado por el usuario `hyu-nlp-eva5`. Corresponde a la ejecución `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, un entrenamiento con veRl (framework de reinforcement learning para LLMs) sobre rúbricas "online" en el dominio de la medicina. El repositorio incluye una carpeta raíz con el modelo en BF16 listo para inferencia y un subdirectorio `original_checkpoint/` con los ficheros originales de veRL (solo parámetros).

El modelo no es un lanzamiento generalista, sino un artefacto de investigación intermedio (step 36) de un experimento de alineamiento con recompensas por rúbricas aplicado a un modelo base ya ajustado por instrucciones. Su interés radica en documentar la evolución de la recompensa en dominios especializados (medicina) y servir como referencia reproducible del pipeline veRL sobre una arquitectura densa de ~4.000 millones de parámetros.

El modelo base `Qwen/Qwen3-4B-Instruct-2507` es un transformer denso de 4.022.468.096 parámetros (según metadatos del Hub) con licencia Apache 2.0, orientado a generación de texto y conversación. La versión publicada se distribuye en formato `safetensors` y es compatible con `transformers`, aunque el autor la etiqueta explícitamente como "research use only".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3, según etiquetas del Hub) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No disponibles (campo vacío en el Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (BF16 en la raíz); checkpoint original veRL en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 densa del modelo base `Qwen/Qwen3-4B-Instruct-2507`, con 4.022.468.096 parámetros totales activados en su totalidad en cada paso (no es MoE). El pipeline declarado es `text-generation` y el modelo es de tipo conversacional e instruct, según las etiquetas `transformers`, `qwen3`, `text-generation` y `conversational`.

El entrenamiento descrito en la model card corresponde a una fase de reinforcement learning o razonamiento con rúbricas "online" (OnlineRubrics) aplicada específicamente al dominio médico. La ejecución se identifica como `phase1-online-rubrics-medicine-full-dense-20260919-seed11` y el checkpoint publicado corresponde al paso 36. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, el algoritmo exacto de RL ni si hubo DPO/SFT adicional. Tampoco se especifican innovaciones técnicas más allá del uso de veRL como framework de entrenamiento y la liberación del checkpoint original en `original_checkpoint/` junto al modelo listo para inferencia en BF16.

## Capacidades

- Generación de texto conversacional mult-turno (heredada del modelo base Qwen3-4B-Instruct).
- Razonamiento en dominio médico, presumiblemente reforzado por el entrenamiento con rúbricas online.
- Soporte de instrucciones y formato chat propio de Qwen3-Instruct.
- Capacidad de razonamiento paso a paso del modelo base Qwen3 (modos de pensamiento) — no confirmada explícitamente para este checkpoint.
- Soporte multilingual inherente al modelo base Qwen3 (no se enumeran idiomas oficiales en el Hub).
- Tool calling / function calling: no confirmado en la información proporcionada para este checkpoint.
- Capacidades de visión o audio: no disponibles.
- Capacidades específicas de "thinking mode": no confirmadas para este checkpoint.

## Casos de uso

- **Evaluación de rúbricas médicas en investigación**: usar el modelo para generar respuestas a preguntas clínicas y comparar contra rúbricas anotadas, replicando el experimento de la fase OnlineRubrics.
- **Generación asistida de explicaciones médicas divulgativas**: el modelo base Qwen3-4B-Instruct está orientado a instrucciones en lenguaje natural; este checkpoint puede emplearse para redactar explicaciones a pacientes en un entorno de investigación, siempre con supervisión clínica.
- **Benchmark interno de alineamiento**: servir como referencia intermedia (step 36) frente a checkpoints posteriores o al modelo base para medir el efecto de las rúbricas online sobre la calidad de respuesta médica.
- **Prototipado de asistentes conversacionales con contexto de dominio**: integrar el modelo en un pipeline de `transformers` con chat template para experimentar con conversaciones multi-turno en un dataset médico interno.
- **Investigación sobre RLHF con veRL**: reutilizar el `original_checkpoint/` para continuar el entrenamiento o para analizar la evolución de los pesos frente al modelo base.
- **Fine-tuning posterior específico**: partir de este checkpoint (o del modelo base con las mismas configuraciones) en proyectos académicos que requieran un punto de partida con exposición previa a recompensas por rúbricas médicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas con MMLU, HumanEval, GSM8K ni métricas específicas del experimento OnlineRubrics, y el repositorio indica únicamente la fase y el número de paso del entrenamiento.

## Requisitos de hardware

- **VRAM estimada para inferencia**: un modelo denso de ~4.000 millones de parámetros en BF16 requiere aproximadamente 8 GB de VRAM solo para los pesos, más overhead de KV cache y activaciones; en cuantizaciones de 8 bits o 4 bits (si estuvieran disponibles, no publicadas aquí) se reduciría a unos 4–5 GB y 2–3 GB respectivamente.
- **GPU recomendadas**: para BF16 completo, GPUs de al menos 12–16 GB de VRAM (RTX 3080 12GB, RTX 4070 Ti, RTX 4090 24 GB, L4, A10G). En A100 40GB/H100 80GB se ejecuta con margen amplio y permite mayor longitud de contexto.
- **Cabe en consumer GPU**: sí, en tarjetas con 12 GB o más en BF16; con cuantización adicional (no publicada) podría caber en 8 GB.
- **Opciones de despliegue**: `transformers` y `text-generation-inference` (etiqueta `text-generation-inference` en el Hub y `endpoints_compatible`). No hay archivos GGUF publicados en el repo por lo que Ollama/llama.cpp requerirían conversión manual. vLLM es compatible con la arquitectura Qwen3 densa, aunque no está documentado en el repo.
- **Latencia y throughput**: no disponibles en la información proporcionada.
- **Tamaño del repo**: 25,7 GB, lo que incluye safetensors BF16 más artefactos de `original_checkpoint/`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3-4B-instruct, step 36 OnlineRubrics médico) | 4.022.468.096 | No disponible | No publicado | Apache 2.0 | Hugging Face, research use only |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | 4.022.468.096 | No disponible en la información | No disponible | Apache 2.0 | Hugging Face, público |
| Otros checkpoints Qwen3-4B fine-tuned en medicina | No disponible | No disponible | No disponible | Variable | Variable |

La comparación se limita al modelo base por falta de datos sobre alternativas específicas con el mismo entrenamiento OnlineRubrics. La diferencia clave frente al base es el ajuste con rúbricas médicas en step 36 y la disponibilidad del checkpoint veRL original.

## Limitaciones y advertencias

- **Uso exclusivamente de investigación**: la model card indica "Research use only", por lo que no debe desplegarse en entornos clínicos ni productos comerciales sin evaluación adicional, pese a la licencia Apache 2.0 heredada del base.
- **Dominio médico**: cualquier salida puede contener errores clínicos o alucinaciones; no sustituye la supervisión de un profesional sanitario.
- **Punto de control intermedio**: step 36 de una fase de entrenamiento, no un modelo final afinado; su calidad puede ser inferior a la de un checkpoint completado.
- **Idiomas no declarados**: el campo de idiomas del Hub está vacío, aunque el modelo base Qwen3 es multilingüe.
- **Sin benchmarks publicados**: imposible evaluar rendimiento objetivo frente a otros modelos con los datos disponibles.
- **Licencia Apache 2.0 pero caveat de uso**: coexistencia de licencia permisiva y aviso "research use only" debe interpretarse con cautela antes de uso comercial.
- **Riesgo de sesgos**: no documentados; heredados del modelo base Qwen3-4B-Instruct.
- **Longitud de contexto**: no confirmada en este repo; debe verificarse en la configuración del modelo antes de usarlo en tareas de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-036
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework veRL: no se incluye enlace en la información proporcionada; puede buscarse como `volcengine/verl` en GitHub.
- No se han encontrado más enlaces (papers, blogs, demos) en la información proporcionada.
