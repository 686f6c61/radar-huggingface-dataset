# m123yt/Attestor-6.1

## Resumen

Attestor 6.1 es un modelo de lenguaje especializado en ciberseguridad desarrollado por el usuario m123yt, obtenido mediante fine-tuning con LoRA sobre el modelo base Qwen/Qwen3.5-4B. El modelo hereda la arquitectura GatedDeltaNet de su base, una variante de atención lineal con regla delta con compuertas que busca reducir el coste computacional del mecanismo de atención clásico en contextos largos. Con 4.205.751.296 parámetros totales, se posiciona en la gama de modelos compactos de 4B, lo que permite su despliegue en hardware de consumo moderado.

El modelo está orientado a tareas de análisis de malware, inteligencia de amenazas, asistencia en ejercicios de red team y exploración de conceptos de seguridad. Se entrenó sobre el dataset m123yt/malware-combined, un conjunto de instrucciones de ciberseguridad, y reporta un 55,40% (277/500) en el benchmark CyberMetric-500, una prueba de 500 preguntas de opción múltiple sobre seguridad de redes, criptografía, respuesta a incidentes y otras áreas.

Es relevante ahora porque demuestra el patrón de especialización vertical de modelos pequeños mediante LoRA, un enfoque de bajo coste (el autor reporta aproximadamente 310 minutos de entrenamiento en una GPU Kaggle T4) que permite a investigadores y equipos de seguridad disponer de un asistente de dominio sin depender de modelos propietarios de gran tamaño. Su licencia Apache 2.0 facilita la experimentación y el uso comercial, si bien el propio autor advierte de que no debe emplearse como única fuente en decisiones de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GatedDeltaNet (atención lineal con regla delta con compuertas), familia Qwen3.5 |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el autor usa float16 en el ejemplo de inferencia) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Método de ajuste | LoRA (rango 8, alpha 16, 248 capas LoRA) |
| Pérdida de entrenamiento | 2,7558 |
| Tiempo de entrenamiento | ~310 minutos en GPU Kaggle T4 |
| Dataset de entrenamiento | m123yt/malware-combined |
| Tamaño del repositorio | 8,4 GB |

## Arquitectura y entrenamiento

Attestor 6.1 es un adaptador LoRA fusionado o distribuido sobre Qwen3.5-4B, cuyo núcleo es GatedDeltaNet, una arquitectura de atención lineal basada en la regla delta con compuertas. Este diseño sustituye la atención cuadrática estándar por un mecanismo recurrente lineal que mantiene un estado comprimido, lo que en principio reduce el coste de cómputo y memoria en secuencias largas. El fine-tuning emplea LoRA con rango 8, alpha 16 y 248 capas adaptadas, lo que supone un ajuste de bajo rango sobre los pesos del modelo base sin reentrenar la totalidad de los parámetros.

El entrenamiento se realizó sobre el dataset m123yt/malware-combined, compuesto por instrucciones de ciberseguridad que cubren análisis de malware, inteligencia de amenazas y conceptos de seguridad. El autor reporta una pérdida final de entrenamiento de 2,7558 tras aproximadamente 310 minutos en una GPU T4 de Kaggle. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO. La model card indica que la inferencia óptima requiere las dependencias `flash-linear-attention` (versión 0.6.0 o superior) y `causal-conv1d`.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de mensajes aplicada mediante `apply_chat_template`.
- Conocimiento especializado en ciberseguridad: análisis de malware, inteligencia de amenazas, seguridad de redes, criptografía y respuesta a incidentes.
- Asistencia en ejercicios de red team y exploración de conceptos de seguridad ofensiva y defensiva.
- Respuesta a preguntas de opción múltiple sobre dominios de seguridad, según el benchmark CyberMetric-500.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Formación en ciberseguridad: el modelo puede generar explicaciones de conceptos como inyección SQL, criptografía o respuesta a incidentes, sirviendo como apoyo en cursos y materiales didácticos gracias a su ajuste sobre instrucciones de seguridad.
- Análisis inicial de malware: puede resumir características de muestras y discutir técnicas de análisis estático y dinámico, ayudando a un analista a orientar la investigación antes de recurrir a herramientas especializadas.
- Inteligencia de amenazas: útil para redactar resúmenes de informes de amenazas, clasificar indicadores de compromiso de forma conceptual y explicar tácticas, técnicas y procedimientos (TTP) en lenguaje claro.
- Asistencia en ejercicios de red team: puede proponer escenarios de ataque, explicar vectores de explotación conocidos y ayudar a documentar hallazgos en un entorno controlado y autorizado.
- Exploración de conceptos de seguridad para desarrolladores: permite resolver dudas sobre buenas prácticas, configuraciones seguras y modelos de amenaza en el ciclo de desarrollo, con la advertencia de verificar siempre las respuestas.
- Prototipado de asistentes de seguridad de bajo coste: al ser un modelo de 4B con licencia Apache 2.0, puede desplegarse en entornos de laboratorio o en GPU de consumo para experimentar con fine-tuning adicional o integración en pipelines internos, siempre con supervisión humana.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| CyberMetric-500 | 55,40% (277/500) |

El autor solo reporta el resultado en CyberMetric-500, un conjunto de 500 preguntas de opción múltiple sobre seguridad de redes, criptografía, respuesta a incidentes y otras áreas. No se han publicado en la información disponible resultados de otros benchmarks como MMLU, HumanEval o GSM8K, ni comparaciones directas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,2B parámetros en float16 se requieren aproximadamente 8,4 GB solo para los pesos, más overhead de activaciones y caché; en cuantización de 8 bits bajaría a unos 4,2 GB y en 4 bits a unos 2,1 GB, aunque el autor no documenta cuantizaciones oficiales.
- GPU recomendadas: el autor entrenó en una T4 de Kaggle; para inferencia es razonable una RTX 3090, RTX 4090, A100 o H100, especialmente si se busca throughput alto.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB de VRAM o más en float16 (por ejemplo, RTX 4080, RTX 4090); con cuantización podría caber en GPUs de 8 GB.
- Opciones de despliegue: transformers con `flash-linear-attention` y `causal-conv1d` para inferencia óptima; no se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI en la información disponible, y la arquitectura GatedDeltaNet puede requerir kernels específicos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Attestor 6.1 | 4,2B | no disponible | Ciberseguridad (LoRA sobre Qwen3.5-4B) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | ~4B | no disponible | Propósito general | no disponible en la información | Hugging Face |
| Alternativas de ciberseguridad de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de comparaciones con otros modelos especializados en ciberseguridad del mismo tamaño, ni de datos de rendimiento del modelo base en CyberMetric-500 que permitan medir la ganancia del fine-tuning.

## Limitaciones y advertencias

- Entrenado sobre un dataset pequeño, según reconoce el autor, por lo que su rendimiento es limitado frente a modelos entrenados con corpus de ciberseguridad mayores.
- No debe usarse como única fuente para decisiones de seguridad; requiere supervisión humana.
- Puede generar información de seguridad incorrecta o desactualizada, con riesgo de alucinación en detalles técnicos como CVEs, versiones o configuraciones.
- No es adecuado para herramientas de seguridad en producción sin revisión humana.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe más allá del comportamiento heredado del modelo base.
- Longitud de contexto no documentada; conviene verificarla empíricamente antes de usarlo en tareas con documentos largos.
- Requiere dependencias específicas (`flash-linear-attention` y `causal-conv1d`) para un rendimiento óptimo, lo que puede complicar el despliegue en entornos estándar.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener sus propias condiciones que conviene revisar.
- Riesgo de doble uso: un modelo orientado a red team puede generar contenido ofensivo; debe usarse en contextos autorizados y con controles adecuados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m123yt/Attestor-6.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/m123yt/malware-combined
- Benchmark CyberMetric: https://huggingface.co/datasets/tihanyin/CyberMetric
- Releases de causal-conv1d: https://github.com/Dao-AILab/causal-conv1d/releases/tag/v1.7.0
