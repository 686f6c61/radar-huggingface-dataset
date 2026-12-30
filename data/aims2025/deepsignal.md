# AIMS2025/DeepSignal

## Resumen

DeepSignal es un modelo de lenguaje especializado en control de semáforos y optimización de tráfico, distribuido por el usuario AIMS2025 en Hugging Face. Está construido sobre la arquitectura Qwen3 y se publica en formato GGUF para su ejecución con llama.cpp y LM Studio, con una orientación clara a tareas de simulación y generación de texto conversacional en el dominio de la gestión de tráfico urbano.

El modelo cuenta con 4.022.468.096 parámetros (aproximadamente 4.000 millones) según los metadatos del Hub, lo que lo sitúa en la categoría de modelos de tamaño medio aptos para inferencia en GPU de consumo con cuantización. El repositorio ocupa 33,4 GB, coherente con la distribución de múltiples ficheros GGUF en distintas precisiones, y se publica bajo licencia CC BY-NC 4.0, con acceso restringido que exige aceptar condiciones en Hugging Face.

Su relevancia radica en ser un ejemplo de ajuste de dominio (domain adaptation) de un modelo Qwen3 para un problema de ingeniería urbana concreto: la optimización de tiempos de semáforo mediante simulación. Los tags del repositorio indican soporte para inglés y chino, compatibilidad con endpoints y uso conversacional, aunque la model card no detalla el proceso de entrenamiento ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3 (transformer decoder-only; el repositorio indica qwen3 y gguf) |
| Parametros totales | 4.022.468.096 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (precisión específica por fichero no disponible) |
| Idiomas soportados | Inglés (en) y chino (zh) segun los tags del repositorio; el campo de idiomas del Hub figura como no disponible |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | GGUF (orientado a llama.cpp y LM Studio) |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura Qwen3, una familia de transformers decoder-only, y se distribuye exclusivamente en formato GGUF por lo que el repositorio está orientado a inferencia local mediante llama.cpp y LM Studio. Con 4.022 millones de parámetros, corresponde al tamaño de la variante de 4B de la familia Qwen3, aunque la model card no confirma explícitamente el punto de partida exacto del ajuste.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens utilizados, la composición del corpus, ni el uso de técnicas de alineación como RLHF, DPO o SFT. Los tags indican el dominio de aplicación (control de semáforos, optimización de tráfico y simulación), pero no se detalla si el ajuste se realizó mediante fine-tuning supervisado sobre datos de simulación, instrucciones sintéticas o trayectorias generadas por un simulador de tráfico. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en el dominio de gestión de tráfico y señales de semáforo.
- Apoyo a tareas de optimización de tráfico y planificación de fases semafóricas mediante razonamiento textual.
- Integración con entornos de simulación de tráfico, según los tags del repositorio (simulation, traffic-signal-control, traffic-optimization).
- Compatibilidad con endpoints (endpoints_compatible), lo que facilita su exposición mediante APIs compatibles.
- Capacidad multilingüe limitada a inglés y chino según los tags; no se documentan otros idiomas.
- Modo conversacional (tag conversational) para interacción multi-turno.
- Soporte de tool calling o function calling: no documentado en la información disponible.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento extendido (etiquetas think propias de Qwen3): no confirmado de forma explícita en la información proporcionada.

## Casos de uso

- Control adaptativo de semáforos en simulación: el modelo puede recibir el estado actual de una intersección (colas, flujos, tiempos de fase) en texto estructurado y proponer ajustes de duración de verde y rojo, integrándose en un bucle con un simulador de tráfico.
- Asistente de ingeniería de tráfico: generar explicaciones y recomendaciones sobre planes semafóricos a partir de descripciones textuales del escenario, útil para documentar decisiones de diseño antes de aplicar cambios en un simulador.
- Generación de configuraciones de simulación: producir ficheros de configuración o parámetros de entrada para simuladores de tráfico a partir de instrucciones en lenguaje natural, reduciendo el trabajo manual de parametrización.
- Evaluación de escenarios contrafactuales: preguntar al modelo qué ocurriría al modificar la duración de fases o la coordinación entre intersecciones, usando su salida como borrador que luego se valida en el simulador.
- Formación y prototipado educativo: servir como herramienta didáctica en asignaturas de ingeniería de tráfico, permitiendo a estudiantes explorar políticas de control mediante diálogo antes de ejecutar simulaciones completas.
- Chatbot de consulta técnica: responder preguntas sobre conceptos de control semafórico, métricas de congestión y criterios de optimización en inglés o chino, dentro de un asistente interno para equipos de movilidad urbana.
- Inferencia local en estaciones de trabajo: al distribuirse en GGUF y con 4.000 millones de parámetros, puede ejecutarse en portátiles o equipos sin GPU dedicada para pruebas rápidas fuera de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica en el repositorio; para un modelo de 4.000 millones de parámetros en GGUF se requiere aproximadamente entre 2,5 GB y 3 GB en cuantización Q4_K_M, entre 4 GB y 5 GB en Q6_K y alrededor de 8 GB en FP16 (estimaciones basadas en el tamaño de parámetros, no en datos publicados del modelo).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para cuantizaciones bajas (RTX 3060, RTX 4060, RTX 4070); A100, H100 o RTX 4090 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores con cuantizaciones Q4 o Q5; en equipos con 8 GB de VRAM se recomienda Q4_K_M.
- Opciones de despliegue: llama.cpp y LM Studio son los entornos indicados por los tags; también podría servirse mediante servidores compatibles con GGUF (por ejemplo, llama-cpp-python o servidores OpenAI-compatible construidos sobre llama.cpp). vLLM y TGI no están confirmados para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| AIMS2025/DeepSignal | 4.022 millones | No disponible | CC BY-NC 4.0 | Ajuste de dominio para control de tráfico y semáforos, Qwen3 en GGUF |
| Qwen3-4B (familia base) | 4.000 millones aprox. | No disponible en la información proporcionada | No disponible en la información proporcionada | Modelo generalista multilingüe de la misma familia |
| Llama 3.2 3B Instruct | 3.000 millones aprox. | No disponible en la información proporcionada | No disponible en la información proporcionada | Modelo generalista de tamaño similar |
| Gemma 3 4B | 4.000 millones aprox. | No disponible en la información proporcionada | No disponible en la información proporcionada | Modelo generalista de tamaño similar |

La comparación cuantitativa de rendimiento con modelos generalistas del mismo tamaño no es posible con la información disponible. La diferencia principal de DeepSignal frente a esos modelos es su especialización declarada en tráfico y su distribución en GGUF con acceso restringido bajo licencia no comercial.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorización expresa del titular; esto limita su integración en productos o servicios de pago.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que añade un paso operativo y puede impedir la descarga automatizada en pipelines.
- No se documenta el proceso de entrenamiento ni el conjunto de datos, por lo que los sesgos heredados de Qwen3 y de los datos de ajuste son difíciles de evaluar.
- Riesgo de alucinación: al ser un modelo de lenguaje aplicado a dominios de ingeniería, puede generar justificaciones plausibles pero incorrectas sobre métricas de tráfico o parámetros de simulación; toda salida debe validarse en el simulador.
- Idiomas: los tags indican únicamente inglés y chino; no hay evidencia de buen rendimiento en castellano, por lo que su uso en español no está respaldado.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas que requieran ventanas largas sin verificar la configuración real del fichero GGUF.
- Popularidad y madurez: 0 descargas y 4 likes en el momento de la consulta, lo que sugiere un modelo reciente y sin validación comunitaria extensa.
- No se ofrecen benchmarks ni métricas de rendimiento que permitan compararlo objetivamente con alternativas generalistas.
- Compatibilidad de tool calling no confirmada: si el pipeline requiere function calling, debe verificarse empíricamente antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/AIMS2025/DeepSignal
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
