# lihaoxin2020/qwen3.5-9b-rlve-families-rl-step20

## Resumen

qwen3.5-9b-rlve-families-rl-step20 es un checkpoint de investigación publicado por el usuario lihaoxin2020 en Hugging Face. Se trata de un ajuste fino mediante aprendizaje por refuerzo (RL) del modelo base Qwen/Qwen3.5-9B, desarrollado por Alibaba Qwen. El entrenamiento emplea familias de tareas verificables generadas de forma procedimental, con 8 prompts y 16 muestras por paso, recompensa basada en la media del reward por caso y un harness mini-swe-agent, sobre un contexto de 131k tokens. El resultado son pesos en BF16 tras 20 pasos de RL.

El modelo conserva la arquitectura y el tamaño del Qwen3.5-9B original (8.953.803.264 parámetros, aproximadamente 9 mil millones), con licencia Apache 2.0 y pipeline image-text-to-text, lo que indica capacidades multimodales de entrada (imagen y texto). No obstante, la model card es extremadamente escueta y no documenta idiomas, benchmarks ni detalles del dataset de entrenamiento más allá de la descripción del proceso de RL.

Su relevancia es limitada y acotada al ámbito de la investigación: se trata de un checkpoint intermedio (paso 20) de un experimento de RL sobre tareas verificables, con cero descargas y cero likes en el momento de la consulta. No debe considerarse un modelo listo para producción, sino una instantánea reproducible de un pipeline de RL que puede interesar a quienes investigan entrenamiento por refuerzo con recompensas verificables y harness de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, multimodal image-text-to-text); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.000 tokens (contexto usado en el entrenamiento RL; contexto nativo del base no disponible) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de aproximadamente 9 mil millones de parámetros con pipeline image-text-to-text, es decir, acepta entradas multimodales de imagen y texto. Sobre esa base se aplica un proceso de aprendizaje por refuerzo con familias de tareas verificables generadas de forma procedimental: en cada paso se usan 8 prompts con 16 muestras cada uno, y la recompensa se calcula como la media del reward por caso. El entrenamiento se ejecuta con el harness mini-swe-agent y una plantilla de chat TMax, sobre un contexto de 131k tokens. El checkpoint publicado corresponde al paso 20 de RL y contiene pesos en BF16.

La model card no detalla la composición del dataset, el número total de tokens de entrenamiento, ni si hubo etapas previas de SFT, RLHF o DPO sobre el modelo base. Tampoco se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La única indicación de despliegue es que el modelo se sirve con SGLang usando el chat_template.jinja incluido en el repositorio, con enable_thinking=true salvo que se indique lo contrario.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen3.5-9B.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text), con capacidad de responder a partir de imágenes y texto combinados.
- Modo de pensamiento (thinking) activado por defecto mediante la plantilla de chat incluida (etiquetas think).
- Entrenamiento orientado a tareas verificables y flujos de agente (harness mini-swe-agent), lo que sugiere cierta aptitud para resolución de tareas multi-paso.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible; probable por herencia del base, pero no documentado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de código y matemáticas: no documentadas específicamente para este checkpoint.

## Casos de uso

- Investigación en RL con recompensas verificables: el checkpoint sirve como referencia reproducible del paso 20 de un pipeline de RL sobre familias de tareas generadas procedimentalmente, útil para comparar curvas de aprendizaje y estabilidad del entrenamiento.
- Evaluación de harness de agentes: al haberse entrenado con mini-swe-agent, puede emplearse para estudiar cómo evoluciona el comportamiento agéntico (uso de herramientas, pasos múltiples) a lo largo del RL.
- Experimentos de contexto largo: con 131k tokens de contexto en entrenamiento, es adecuado para probar tareas que requieren ventanas extensas, como análisis de repositorios o documentos largos combinados con imágenes.
- Reproducción de pipelines de RL: investigadores que quieran replicar el setup (8 prompts x 16 muestras, reward medio por caso) pueden usar este checkpoint como punto de partida o de comparación.
- Pruebas de despliegue con SGLang: sirve para validar la integración del chat_template.jinja y el modo thinking en infraestructura SGLang antes de pasar a modelos finales.
- Estudio de modelos multimodales pequeños: con aproximadamente 9B de parámetros, permite experimentar con entradas imagen-texto en hardware de gama alta consumer, siempre en contexto de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos (8,95B parámetros x 2 bytes), más overhead de activaciones y caché KV, que con 131k tokens de contexto puede ser considerable.
- Cuantización a 8 bits: alrededor de 9-10 GB de pesos; a 4 bits: alrededor de 5-6 GB, aunque no se han publicado versiones cuantizadas oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 131k tokens; RTX 4090 (24 GB) puede alojar los pesos en BF16 pero con contexto reducido.
- Cabe en GPU consumer: sí para los pesos en BF16 en RTX 4090 o RTX 3090 (24 GB), con limitaciones de contexto; en GPUs de 16 GB requeriría cuantización.
- Opciones de despliegue: SGLang es el recomendado por el autor (con el chat_template.jinja incluido); también es compatible con transformers. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen3.5-9b-rlve-families-rl-step20 | 8,95B | 131k (entrenamiento RL) | Apache 2.0 | Hugging Face (0 descargas) | Checkpoint de investigación, paso 20 de RL |
| Qwen/Qwen3.5-9B (base) | 8,95B | no disponible | Apache 2.0 (presumible) | Hugging Face (oficial) | Modelo base sin RL específico; referencia principal |
| Alternativas de ~9B multimodales | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Checkpoint de investigación: es el paso 20 de un proceso de RL, no un modelo final; su calidad puede ser inferior o inestable respecto al base o a versiones posteriores.
- Documentación mínima: la model card no detalla dataset, idiomas, benchmarks ni limitaciones, lo que impide evaluar su comportamiento de forma rigurosa.
- Riesgo de alucinación: no cuantificado; al ser un modelo de ~9B, cabe esperar alucinaciones en tareas abiertas, especialmente sin evaluación publicada.
- Sesgos: no documentados; se heredan los del modelo base Qwen3.5-9B, que tampoco se detallan aquí.
- Limitaciones de idioma: los idiomas soportados no están disponibles; no se garantiza un rendimiento adecuado en castellano.
- Contexto: los 131k tokens corresponden al contexto usado en el entrenamiento RL; el comportamiento más allá de esa longitud no está verificado.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un checkpoint de investigación sin garantías, no se recomienda su uso en producción sin evaluación previa.
- Sin descargas ni validación comunitaria: cero descargas y cero likes en el momento de la consulta, lo que reduce la confianza en su robustez.
- Despliegue: el autor solo documenta SGLang con la plantilla incluida; otros motores de inferencia no están verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lihaoxin2020/qwen3.5-9b-rlve-families-rl-step20
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
