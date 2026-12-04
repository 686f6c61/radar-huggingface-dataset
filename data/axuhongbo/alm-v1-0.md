# axuhongbo/ALM-V1.0

## Resumen

ALM-V1.0 (Autonomous Log & Threat Hunting Model) es un modelo de lenguaje especializado en ciberseguridad defensiva, desarrollado por el equipo de investigación APT Threat Hunting & Cyber Defense Research Team y publicado por el usuario axuhongbo en Hugging Face. Está construido sobre el modelo denso Qwen3.8-27B mediante cuantización y ajuste específico, y se distribuye en formato GGUF con licencia Apache 2.0. Su propósito es automatizar la detección de amenazas persistentes avanzadas (APT) y las tareas de respuesta a incidentes en centros de operaciones de seguridad (SOC).

El modelo aborda tres problemas concretos de los SOC actuales: la incapacidad de correlacionar logs heterogéneos de red, sistema y host en una cadena de ataque coherente; la elevada tasa de falsos positivos que generan los modelos de propósito general al interpretar tráfico y eventos de operación normal como ataques; y la limitación de ventana de contexto que impide procesar cientos de miles de líneas de log en una sola pasada. Para ello, ALM-V1.0 declara una ventana nativa de 96.000 tokens, alineación con las tácticas de MITRE ATT&CK y capacidad de generar scripts forenses en Python y Bash para desofuscar cargas maliciosas.

La relevancia del modelo radica en su enfoque de especialización vertical: en lugar de competir en capacidades generales, se posiciona como herramienta de triaje y hunting para equipos DFIR y analistas de nivel 2 y 3. Con 27.320.697.856 parámetros totales y un repositorio de 16,8 GB, está pensado para despliegue tanto en infraestructura cloud como en entornos on-premise con GPU de gama alta. La información pública disponible sobre su entrenamiento es limitada y procede casi exclusivamente de la model card del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8-27B) |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 96.000 tokens (declarada en la model card) |
| Tipos de cuantización | GGUF (el repositorio se distribuye en este formato); niveles concretos no disponibles |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen3.8-27B |
| Tamaño del repositorio | 16,8 GB |
| Descargas | 2.405 |
| Librería | llama.cpp (GGUF) |

## Arquitectura y entrenamiento

ALM-V1.0 parte de la arquitectura transformer densa de Qwen3.8-27B, sin mezcla de expertos. La model card menciona el uso de Flash Attention y de una arquitectura de reutilización de caché KV en cuantización Q8 para sostener la ventana de 96.000 tokens. El modelo se distribuye como una cuantización del modelo base con ajuste específico para tareas de seguridad, aunque no se detalla la proporción de parámetros modificados ni si el ajuste se realizó mediante fine-tuning completo o técnicas de bajo rango.

En cuanto a los datos de entrenamiento, el autor afirma haber utilizado muestras reales de ejercicios nacionales de ataque y defensa, características de arsenales APT y logs multi-fuente del espacio de red, con un proceso de alineación de grafos causales de ataque y ajuste de código para investigación autónoma por agentes. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal más allá de las menciones genéricas a Flash Attention y a la caché KV.

## Capacidades

- Generación de texto y razonamiento especializado en dominios de ciberseguridad: análisis de logs, correlación de eventos y reconstrucción de cadenas de ataque.
- Detección y atribución de tácticas MITRE ATT&CK, con cobertura declarada de las tácticas TA0001 a TA0011 (acceso inicial, ejecución, persistencia, acceso a credenciales, descubrimiento, movimiento lateral, recolección, exfiltración y mando y control).
- Generación autónoma de scripts forenses en Python y Bash para desofuscar cargas maliciosas codificadas en hexadecimal, Base64 o protocolos encapsulados.
- Análisis de logs heterogéneos: auditoría de Linux, tráfico de red estilo Zeek, metadatos cloud y auditoría multi-tenant de SaaS.
- Capacidad de agente con razonamiento multi-paso para investigación de incidentes (el tag "agent" figura en el repositorio).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües limitadas a chino e inglés; no se declara soporte de castellano.
- Modo de razonamiento explícito: no confirmado en la información disponible.

## Casos de uso

- Triaje de alertas en SOC: el modelo puede recibir lotes de eventos de distintas fuentes y emitir un veredicto con evidencia física referenciada por identificadores, reduciendo el volumen de alertas que llegan a analistas humanos. Su ventana de 96.000 tokens permite procesar bloques amplios de logs en una sola consulta.
- Hunting proactivo de APT: a partir de logs de red y de host de un periodo determinado, el modelo reconstruye la línea temporal del ataque y la mapea a tácticas MITRE ATT&CK, lo que facilita la búsqueda de amenazas no detectadas por reglas.
- Respuesta a incidentes (DFIR): ante una muestra sospechosa, el modelo genera scripts de extracción y desofuscación en Python o Bash que el analista puede revisar y ejecutar en el entorno afectado.
- Análisis de tráfico de red: con logs tipo Zeek o similar, el modelo identifica flujos anómalos, conexiones de mando y control y movimientos laterales entre segmentos.
- Auditoría de entornos cloud y SaaS: detección de escaladas de privilegios en metadatos de instancia, abusos de SSRF y accesos multi-tenant indebidos, casos que la model card cita explícitamente en sus escenarios de evaluación.
- Automatización de informes post-incidente: el modelo puede redactar la narración del incidente con pasos, evidencia y tácticas asociadas, a partir de los logs y hallazgos previos.
- Asistente para analistas junior: resolución de dudas sobre procedimientos de investigación y explicación de indicadores, siempre con revisión humana dada la criticidad del dominio.

## Benchmarks y rendimiento

La model card publica resultados sobre el benchmark propietario `ludas-test`, compuesto por cinco escenarios de ejercicios APT con 8.876.000 logs heterogéneos y evaluación en sandbox aislado con `sandbox-exec` de macOS. La fórmula oficial de puntuación es 0,30 × F1 de tácticas TA + 0,20 × F1 de identificadores físicos + 0,50 × puntuación de pasos de ataque. Los resultados declarados son los siguientes:

| Escenario | Qwen3.8-27B original (zero-shot) | MiniMax (ciego) | MiniMax (reparado) | ALM-V1.0 |
|---|---|---|---|---|
| case_001 (LameHug) | 53,75 | 34,38 | 66,65 | 76,22 |
| case_002 (GTG10007) | 71,91 | 63,27 | 63,27 | 75,01 |
| case_003 (GTG10002) | 76,67 | 33,06 | 64,17 | 100,00 |
| case_004 (Jade Puffer) | 58,58 | 68,63 | 68,63 | 81,30 |
| case_005 (GTG50014) | 0,00 (timeout) | 67,52 | 78,57 | 77,50 |
| Media ponderada | 52,18 | 53,37 | 68,26 | 82,01 |
| Falsos positivos totales | 29 | 53 | 0 | 0 |

Métricas agregadas declaradas para ALM-V1.0: precisión de evidencia física del 100,0 %, recall del 63,7 %, F1 de 0,738, cero falsos positivos, precisión de tácticas TA del 83,3 %. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible. Todos los datos proceden de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27.320 millones de parámetros, en cuantización Q8 se requieren aproximadamente 27-29 GB de VRAM; en Q4, alrededor de 15-17 GB; en Q5, unos 19-21 GB. Estas cifras son estimaciones de cálculo, no datos publicados por el autor.
- GPU recomendadas: para Q8 o FP16, A100 de 40/80 GB, H100 o L40S. Para cuantizaciones Q4 o Q5, una RTX 4090 de 24 GB o una RTX 3090 pueden ser suficientes.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4 y Q5 con GPUs de 24 GB; en Q8 requiere GPUs profesionales o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp y Ollama de forma nativa por el formato GGUF; vLLM se menciona en los tags del repositorio, aunque el soporte de GGUF en vLLM puede requerir conversión o backend específico.
- Latencia y throughput: no disponibles. La model card menciona "resolución en segundos" de cargas ofuscadas, pero sin cifras medibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ALM-V1.0 | 27,3 B (denso) | 96.000 | Apache 2.0 | Ciberseguridad y hunting APT | GGUF en Hugging Face |
| Qwen3.8-27B (base) | 27,3 B (denso) | No disponible | Apache 2.0 | Propósito general | Hugging Face |
| MiniMax (referencia de la model card) | No disponible | No disponible | No disponible | Propósito general | No disponible |

La comparativa pública se limita al modelo base y a MiniMax, ambos empleados como referencias en el benchmark del autor. No se dispone de datos verificables de otros modelos especializados en ciberseguridad con los que contrastar parámetros, contexto o rendimiento; por tanto, la comparación con alternativas del mismo nicho se considera no disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks proceden exclusivamente de la model card del autor, sobre un benchmark propietario (`ludas-test`) y sin verificación independiente; deben interpretarse con cautela.
- La afirmación de "100 % de precisión y cero falsos positivos" corresponde a los cinco escenarios evaluados y no garantiza el mismo comportamiento en entornos reales con distribuciones de logs distintas.
- El recall de evidencia física declarado es del 63,7 %, lo que implica que aproximadamente un tercio de la evidencia relevante puede no ser recuperada.
- Riesgo de alucinación inherente a los modelos generativos: en dominios de seguridad, una atribución errónea puede derivar en acciones de respuesta incorrectas; se recomienda validación humana en decisiones de bloqueo o contención.
- Idiomas soportados limitados a chino e inglés; no se declara soporte de castellano, lo que puede degradar el rendimiento en logs o consultas en español.
- No se documentan sesgos conocidos, composición del dataset ni procesos de alineación (RLHF/DPO), lo que dificulta evaluar riesgos de sesgo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se apoya en Qwen3.8-27B; conviene verificar las condiciones del modelo base y de los datos de entrenamiento declarados.
- El formato de distribución es únicamente GGUF; no se ofrecen pesos en safetensors, lo que limita el ajuste fino directo.
- La ventana de 96.000 tokens se declara con caché KV en Q8; el consumo de memoria en contextos largos puede crecer de forma significativa y afectar al throughput.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/axuhongbo/ALM-V1.0
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen
- Benchmark `ludas-test`: no disponible como enlace público en la información proporcionada
- Paper o blog técnico del modelo: no disponible
- Repositorio de código o demo: no disponible
