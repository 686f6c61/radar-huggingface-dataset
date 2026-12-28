# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-043

## Resumen

Este repositorio contiene un checkpoint afinado de Qwen/Qwen3-4B-Instruct-2507, desarrollado por el equipo hyu-nlp-eva5 dentro de la ejecución `phase1-online-rubrics-medicine-full-dense-20260919-seed11`. Se trata de un modelo denso de 4.022.468.096 parámetros orientado a generación de texto conversacional, obtenido mediante ajuste fino con veRL sobre el modelo base instruct de Qwen3-4B. El nombre del repositorio indica una variante de entrenamiento con rúbricas online aplicadas a un dominio de medicina, aunque la model card no describe el corpus ni el procedimiento con detalle.

Su relevancia es limitada y de carácter experimental: es un checkpoint intermedio (step 43) de un entrenamiento de investigación, con cero descargas y cero likes en el momento de la consulta, publicado bajo licencia Apache 2.0 y con la advertencia explícita de uso solo para investigación. No se proporcionan resultados de benchmarks ni detalles de la composición del dataset de ajuste.

Al estar construido sobre Qwen3-4B-Instruct-2507, hereda la arquitectura y las capacidades del modelo base, pero la información disponible no permite confirmar mejoras específicas ni cuantificar el efecto del ajuste fino en tareas médicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507; detalles de capas y atención no disponibles en la informacion proporcionada) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponibles oficialmente; al publicarse pesos en BF16/safetensors, son posibles cuantizaciones estándar (GGUF, AWQ, GPTQ) generadas por terceros |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 para inferencia en la raíz del repo; `original_checkpoint/` contiene los ficheros originales de veRL con solo parámetros del modelo) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint instruct Qwen/Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parámetros. El entrenamiento se realizó con veRL (framework de reinforcement learning para LLM), según se deduce del nombre de la ejecución `phase1-online-rubrics-medicine-full-dense-20260919-seed11` y de la presencia de `original_checkpoint/` con los ficheros nativos de veRL. El sufijo `dense_impl` sugiere una implementación densa del pipeline de entrenamiento, y `online_rubrics` apunta a un esquema de recompensas basado en rúbricas evaluadas en línea, pero la model card no documenta el algoritmo concreto, el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO adicionales.

No se dispone de información sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, mezcla de expertos, etc.) más allá de las que ya incorpora el modelo base. El checkpoint corresponde al paso 43 del entrenamiento, por lo que representa un estado intermedio y no necesariamente el resultado final de la ejecución.

## Capacidades

- Generación de texto conversacional en formato instrucción, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y respuesta a prompts de tipo chat; la model card menciona etiquetas think como parte del ecosistema Qwen3, aunque no se confirma su activación en este checkpoint.
- Soporte de tool calling y function calling: no confirmado explícitamente para este checkpoint; depende de lo que conserve del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la información disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Dominio médico: el nombre del run indica ajuste con rúbricas sobre medicina, pero no hay evaluación publicada que confirme mejoras en tareas clínicas.
- Capacidades de visión o audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Evaluación experimental de ajuste fino con rúbricas: el checkpoint sirve para analizar cómo evoluciona un modelo Qwen3-4B a lo largo del entrenamiento (step 43) en tareas de dominio médico, comparando con el modelo base.
- Investigación en RL con veRL: al incluir `original_checkpoint/` con los ficheros nativos de veRL, es útil para reproducir o continuar experimentos de entrenamiento por refuerzo con recompensas basadas en rúbricas.
- Generación de respuestas conversacionales de dominio sanitario en entornos de laboratorio: puede emplearse para estudiar la calidad de respuestas médicas generadas, siempre con revisión humana y sin uso clínico real.
- Prototipado de asistentes de texto en investigación académica: su tamaño de 4.000 millones de parámetros permite ejecutarlo en una sola GPU consumer para pruebas de concepto.
- Estudio de sesgos y alucinaciones en modelos ajustados para medicina: útil como caso de análisis para comparar la tasa de errores frente al modelo base.
- Base para ablaciones controladas: al ser un checkpoint intermedio, permite medir el efecto del número de pasos de entrenamiento sobre métricas de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 10-12 GB en total para contextos moderados).
- VRAM estimada con cuantización de 8 bits: aproximadamente 4-5 GB de pesos.
- VRAM estimada con cuantización de 4 bits (GGUF Q4): aproximadamente 2,5-3 GB de pesos.
- GPU recomendadas para BF16: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para inferencia con contexto amplio.
- GPU consumer: cabe en RTX 3090, RTX 4090, RTX 4080 y, con cuantización 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: transformers (formato nativo safetensors), text-generation-inference (el tag `text-generation-inference` está presente), vLLM, llama.cpp u Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.
- Tamaño del repositorio: 25,7 GB, lo que incluye tanto los pesos BF16 como el checkpoint original de veRL.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-043 | 4.022 M | No disponible | Apache 2.0 | Hugging Face (0 descargas) | Checkpoint intermedio de investigación, uso solo para investigación |
| Qwen/Qwen3-4B-Instruct-2507 | ~4.000 M | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, ampliamente utilizado | Modelo base del que deriva; con soporte oficial y documentación completa |
| Qwen/Qwen3-4B | ~4.000 M | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face | Variante base de la familia Qwen3 |
| Otros modelos densos de ~4B (p. ej., Llama 3.2 3B Instruct) | ~3.000-4.000 M | No disponible en la informacion proporcionada | Licencia comunitaria de Llama | Hugging Face | Alternativa de tamaño similar; comparación de rendimiento no disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa fiable entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio (step 43) de un entrenamiento de investigación: no representa necesariamente la versión final ni la mejor de la ejecución.
- La model card indica explícitamente "Research use only"; aunque la licencia declarada es Apache 2.0, el autor restringe el uso a investigación, lo que debe tenerse en cuenta antes de un despliegue comercial.
- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de rendimiento ni de mejora sobre el modelo base.
- Riesgo de alucinación inherente a modelos de 4B, especialmente crítico en un dominio médico donde errores factuales pueden tener consecuencias graves.
- No debe utilizarse como herramienta de diagnóstico, tratamiento ni consejo clínico sin supervisión profesional.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Longitud de contexto no documentada en la ficha; debe consultarse la del modelo base Qwen3-4B-Instruct-2507.
- Sesgos conocidos: no documentados, pero heredados probablemente del modelo base y del corpus de ajuste.
- El repositorio ocupa 25,7 GB, lo que incluye el checkpoint original de veRL; debe verificarse qué ficheros se descargan antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-043
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
