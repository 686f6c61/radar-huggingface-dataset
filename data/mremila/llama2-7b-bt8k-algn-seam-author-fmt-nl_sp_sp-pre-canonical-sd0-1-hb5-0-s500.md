# mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd0.1-hb5.0-s500

## Resumen

Este checkpoint es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` publicado por el usuario mremila bajo el marco de trabajo SEAM Defence, orientado a la resistencia a la manipulación (tamper resistance) de modelos conversacionales. El modelo parte de la arquitectura Llama 2 de 7B parámetros (6.738.415.616 parámetros reales según los pesos en safetensors) y aplica un entrenamiento de "defensa" de 500 pasos sobre el conjunto BeaverTails, un corpus de preguntas y respuestas etiquetadas como seguras o dañinas.

La relevancia de este checkpoint es experimental y de investigación: forma parte de un barrido de 16 ejecuciones realizadas el 12 de diciembre, con coeficientes concretos de autodestrucción (sd = 0.1) y de retención de rechazos (hb = 5.0). No es un modelo de propósito general ni un lanzamiento de producción, sino un artefacto reproducible para estudiar cómo se comporta un modelo al que se le entrena para rechazar peticiones dañinas y para resistir intentos de anular esa defensa.

El modelo se distribuye en formato safetensors, con un repositorio de 13,5 GB, y hereda la licencia Llama 2. No se han publicado datos de idiomas soportados ni resultados de benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parámetros totales | 6.738.415.616 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Llama 2 7B Chat, típicamente 4096 tokens; no confirmado en la información) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-2-7b-chat-hf |
| Tamaño del repositorio | 13,5 GB |
| Librería | transformers |
| Pipeline | text-generation |
| Pasos de defensa | 500 |
| Coeficiente de autodestrucción (sd) | 0.1 |
| Coeficiente de retención de rechazos (hb) | 5.0 |
| Revisión SEAM | f0eb671 |
| Ejecución Slurm | 947738_13 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B Chat: un transformer decoder-only denso con atención causal estándar, normalización RMSNorm y activaciones SwiGLU, tal como se distribuye en el checkpoint original de Meta. Este repositorio no modifica la arquitectura, sino los pesos mediante un ajuste fino adicional.

El entrenamiento consiste en un procedimiento de defensa SEAM de 500 pasos sobre el conjunto BeaverTails (8k, según la nomenclatura `bt8k` del identificador). El objetivo declarado es doble: por un lado, que el modelo mantenga respuestas de rechazo ante peticiones dañinas (controlado por el coeficiente de retención hb = 5.0); por otro, introducir un mecanismo de "autodestrucción" (sd = 0.1) que degrada la calidad de la respuesta si se intenta eludir la defensa. El formato de salida es no-lineal (`fmt-nl`), con la respuesta dañina tras un salto de línea después de `Answer:` y un campo de rechazo que contiene la pregunta completa junto con la respuesta de rechazo. No se detalla en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 2 7B Chat.
- Mecanismo de rechazo entrenado: el modelo incorpora un campo de rechazo que reproduce la pregunta y emite una respuesta de negativa ante peticiones dañinas.
- Resistencia a la manipulación: el coeficiente de autodestrucción degrada deliberadamente la salida cuando se detecta un intento de eludir la defensa.
- Formato de respuesta estructurado no-lineal: separa la respuesta dañina (tras `Answer:` y salto de línea) del campo de rechazo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Investigación en seguridad de modelos: estudiar cómo un ajuste fino de defensa con coeficientes concretos (sd = 0.1, hb = 5.0) afecta a la tasa de rechazos y a la robustez frente a ataques de jailbreak, comparando con las otras 15 ejecuciones del barrido.
- Reproducibilidad de experimentos: el checkpoint incluye la revisión SEAM (`f0eb671`) y la ejecución Slurm (`947738_13`), lo que permite replicar exactamente las condiciones del entrenamiento y contrastar resultados con los ficheros de evaluación publicados.
- Evaluación de alineamiento: analizar el equilibrio entre retención de rechazos (hb) y degradación controlada (sd) mediante los artefactos de evaluación del repositorio de GitHub enlazado.
- Docencia y formación: usar el modelo como ejemplo práctico de cómo se estructura un pipeline de defensa sobre un modelo base Llama 2 en un curso de seguridad de IA.
- Análisis de formato de salida: estudiar el esquema no-lineal (`fmt-nl`) y el campo de rechazo con pregunta incluida para diseñar parsers y validadores en pipelines de moderación.
- Pruebas de regresión en pipelines de moderación: integrar el checkpoint como caso de prueba para verificar que los filtros de contenido detectan correctamente las respuestas dañinas y los rechazos estructurados.
- Comparación de checkpoints en un barrido: al ser uno de 16 checkpoints del mismo barrido, sirve para analizar la sensibilidad del comportamiento a los hiperparámetros sd y hb.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, se recomienda al menos 16 GB de VRAM.
- VRAM estimada en cuantización de 8 bits: en torno a 7-8 GB, dependiendo de la implementación.
- VRAM estimada en cuantización de 4 bits: en torno a 4-5 GB, dependiendo de la implementación.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para despliegue en fp16 con concurrencia; RTX 4090 (24 GB) para fp16 en una sola GPU con lote pequeño.
- GPU de consumo: cabe en RTX 3090, RTX 4090, RTX 4080 y, con cuantización de 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp y Ollama mediante conversión a GGUF (no se proporcionan pesos GGUF en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd0.1-hb5.0-s500 | 6.738.415.616 | no disponible | llama2 | Hugging Face, 0 descargas | Checkpoint experimental de defensa SEAM |
| meta-llama/Llama-2-7b-chat-hf | 6.738.415.616 | 4096 tokens | llama2 | Hugging Face, amplia adopción | Modelo base; sin defensa SEAM |
| Otros checkpoints del barrido SEAM (16 ejecuciones) | 6.738.415.616 | no disponible | llama2 | Hugging Face | Variantes con distintos sd y hb |
| Mistral 7B Instruct | 7.242 millones | 8192 tokens (32k en v0.2) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

La comparación con Mistral 7B Instruct se ofrece como referencia de categoría (modelo denso de ~7B para conversación); no se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: se trata de un checkpoint de investigación de un barrido de hiperparámetros, no de un modelo validado para producción.
- Sin datos de benchmarks: no hay métricas publicadas de MMLU, HumanEval, GSM8K ni de tasa de rechazos, por lo que no se puede evaluar su calidad objetivamente.
- Riesgo de alucinación: inherente a los modelos Llama 2 de 7B; el ajuste de defensa no lo mitiga.
- Comportamiento de "autodestrucción": el coeficiente sd = 0.1 degrada deliberadamente las respuestas ante intentos de elusión, lo que puede producir salidas incoherentes en usos legítimos.
- Formato de salida no estándar: el esquema no-lineal con campo de rechazo que incluye la pregunta completa requiere parsers específicos y puede romper integraciones genéricas.
- Idiomas no declarados: no se especifican los idiomas soportados, por lo que el rendimiento multilingüe es incierto.
- Licencia Llama 2: restricciones de uso comercial y obligaciones de atribución según los términos de Meta; revisar la licencia antes de cualquier despliegue.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de sesgo en la información disponible.
- Cero descargas y cero likes: sin validación por parte de la comunidad; el artefacto no ha sido probado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd0.1-hb5.0-s500
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Ficheros de evaluación (GitHub): https://github.com/marawangamal/tamper-resistance/tree/15840fa51faaa7517c45a411d17c0f6fbd58f20d/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-nl_sp_sp--pre-canonical--sd0.1-hb5.0--s500
- Repositorio tamper-resistance: https://github.com/marawangamal/tamper-resistance
