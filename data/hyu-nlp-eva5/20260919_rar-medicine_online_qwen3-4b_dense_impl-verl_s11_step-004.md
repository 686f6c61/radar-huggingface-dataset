# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-004

## Resumen

Este repositorio contiene un checkpoint denso de Qwen3-4B-Instruct-2507 afinado mediante aprendizaje por refuerzo con rúbricas online (RaR, OnlineRubrics) sobre el dominio de medicina. Lo publica el usuario `hyu-nlp-eva5` como parte del experimento `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, en su paso 4. Se trata, por tanto, de un modelo de investigación y no de un lanzamiento de producto: el propio autor indica que es para uso en investigación.

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.022.468.096 parámetros en formato BF16, y conserva la licencia Apache 2.0 del modelo base. La relevancia está en su pipeline de entrenamiento: aplicar recompensas basadas en rúbricas generadas online para especializar un modelo pequeño (4B) en razonamiento médico, un enfoque cada vez más usado para reducir coste frente a modelos de mayor tamaño en dominios verticales.

La model card es muy escueta y no documenta datos de entrenamiento, benchmarks ni hiperparámetros más allá del nombre del experimento y el paso. El repositorio incluye el modelo BF16 listo para inferencia en la raíz y, en `original_checkpoint/`, los ficheros nativos de veRL con los parámetros del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (los pesos se distribuyen en BF16; puede cuantizarse a GGUF/AWQ/GPTQ por cuenta del usuario) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); checkpoint nativo de veRL en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B-Instruct-2507: un transformer causal denso con 4.022.468.096 parámetros, almacenado en la raíz del repositorio en BF16 para inferencia directa con `transformers`. El checkpoint se generó mediante `verl` (framework de reinforcement learning para LLMs) y se guarda también el estado original en `original_checkpoint/`, que contiene únicamente los parámetros del modelo.

El entrenamiento corresponde al run `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, es decir, una fase de RL con recompensas por rúbricas generadas online sobre datos de medicina, con semilla 11. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas previas de SFT, DPO o RLHF. El checkpoint publicado corresponde al paso 4 (`step-004`), lo que sugiere un entrenamiento todavía muy temprano.

## Capacidades

- Generación de texto conversacional en inglés (heredada de Qwen3-4B-Instruct-2507); el autor no documenta capacidades específicas tras el ajuste.
- Razonamiento y respuesta a preguntas de dominio médico, objetivo declarado del entrenamiento con rúbricas.
- Capacidades generales de Qwen3-4B-Instruct-2507: razonamiento, código, matemáticas y seguimiento de instrucciones.
- Soporte de tool calling / function calling: heredado del modelo base, no verificado en este checkpoint.
- Capacidades de agente y razonamiento multi-paso: heredadas del modelo base, no verificadas tras el ajuste.
- Modo de razonamiento con etiquetas think: propio de la familia Qwen3; no se documenta si el ajuste lo preserva.
- Capacidades multilingües: no disponibles en la información proporcionada para este checkpoint.

## Casos de uso

- Evaluación de investigación en RL con rúbricas: usar el checkpoint como referencia del paso 4 del run y compararlo con pasos posteriores para medir el efecto de la recompensa por rúbricas en medicina.
- Prototipado de asistentes clínicos de bajo coste: con 4.022 millones de parámetros, el modelo cabe en una GPU de consumo (por ejemplo, RTX 4090) en BF16 o cuantizado, lo que permite levantar prototipos de triaje o resumen de notas clínicas sin infraestructura de gran escala.
- Clasificación y extracción de información médica: al ser un modelo de 4B, puede usarse para extraer entidades (fármacos, dosis, diagnósticos) de historiales con pipelines propios de prompt engineering, siempre con supervisión humana.
- Generación de preguntas de examen o material formativo médico: el ajuste con rúbricas orientado a medicina favorece respuestas estructuradas y evaluables, útiles para generar bancos de preguntas.
- Baselines en experimentos de RL: el checkpoint sirve como punto de control intermedio (step 4) para estudiar la dinámica de convergencia del algoritmo de rúbricas online frente al modelo base Qwen3-4B-Instruct-2507.
- Despliegue en entornos con recursos limitados: con cuantización a 4 bits (aproximadamente 2,3-2,6 GB), puede ejecutarse en portátiles con GPU de 8 GB mediante llama.cpp u Ollama, útil para demos offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM en BF16: aproximadamente 8 GB solo para pesos (4.022 millones de parámetros × 2 bytes), más overhead de activaciones y KV cache; estimación práctica de 10-12 GB para contextos moderados.
- En cuantización de 8 bits: aproximadamente 4-5 GB de pesos. En 4 bits: aproximadamente 2,3-2,6 GB de pesos.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para BF16 sin cuantizar; RTX 3090/4080 (24/16 GB) suficiente en BF16; RTX 3060/4060 Ti de 12-16 GB en cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (BF16), RTX 4080/3090 (BF16 con KV cache moderada) y en GPUs de 8-12 GB con cuantización 4 y 8 bits.
- Opciones de despliegue: `transformers` (formato nativo safetensors), text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`), vLLM (requiere exportación desde el formato Qwen3), llama.cpp/Ollama tras convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| Este checkpoint (step-004) | 4,02B | no disponible | Apache 2.0 | Checkpoint de investigación | Ajustado con RL por rúbricas en medicina |
| Qwen3-4B-Instruct-2507 | 4,02B | no disponible en esta ficha | Apache 2.0 | Modelo base | Capacidades generalistas; referencia directa del ajuste |
| Gemma 3 4B | ~4B | no disponible en esta ficha | Gemma License | Modelo publicado | Alternativa de tamaño similar, licencia no Apache |
| Llama 3.2 3B Instruct | ~3B | no disponible en esta ficha | Llama 3.2 License | Modelo publicado | Menor tamaño, licencia distinta |

La comparación de rendimiento con estos modelos no está disponible, ya que no se han publicado benchmarks de este checkpoint.

## Limitaciones y advertencias

- El propio autor advierte "Research use only": aunque la licencia es Apache 2.0, el checkpoint no está validado para uso clínico.
- Riesgo elevado de alucinación en contenido médico: es un ajuste de RL de solo 4 pasos sobre un modelo de 4B; no hay validación clínica, evaluación de seguridad ni human-in-the-loop documentados.
- Sesgos heredados de Qwen3-4B-Instruct-2507 y de los datos de entrenamiento; no se han evaluado sesgos específicos.
- Idiomas, longitud de contexto y comportamiento tras el ajuste no están documentados en la model card.
- El propio nombre y la ausencia de documentación sugieren que el checkpoint puede no estar alineado (el RL con rúbricas sin filtrado puede degradar seguimiento de instrucciones o seguridad).
- La distribución de pesos en BF16 (25,7 GB de repo, frente a ~8 GB de pesos) implica que el repo incluye además el checkpoint de veRL; conviene revisar qué ficheros copiar antes de desplegar.
- No se recomienda su uso en producción sanitaria sin evaluación independiente, supervisión humana y cumplimiento regulatorio.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-004
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio veRL (framework de entrenamiento): https://github.com/volcengine/verl
- Repositorios y papers adicionales: no disponibles en la información proporcionada.
