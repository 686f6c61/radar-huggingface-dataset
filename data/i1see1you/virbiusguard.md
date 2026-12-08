# i1see1you/VirbiusGuard

## Resumen
VirbiusGuard es un modelo de guarda (guard model) de 0,6B parámetros especializado en seguridad de agentes y detección de inyección de prompts, desarrollado por el usuario i1see1you y publicado bajo licencia Apache 2.0. Se construye mediante un ajuste fino con LoRA (rank 32, alpha 64) sobre Qwen3Guard-Gen-0.6B, un modelo base de la familia Qwen3 orientado a clasificación de seguridad. El modelo resuelve un problema concreto: la mayoría de guardas genéricos no reconocen ataques que se producen en el canal de las herramientas de un agente (inyección SQL en parámetros, sondeo de metadatos de instancia en la nube, instrucciones maliciosas en el valor de retorno de una herramienta), y VirbiusGuard añade categorías específicas para cubrirlos.

Su salida es un JSON estricto con dos campos (`hit_rule` y `triggered_id`) que clasifica la entrada como segura o dentro de una de diez categorías de riesgo, lo que lo hace directamente integrable en pipelines de guardrails sin postprocesado complejo. La relevancia actual viene de su tamaño reducido: la versión cuantizada Q4_K_M ocupa unos 462 MB y puede ejecutarse en CPU, Mac o mediante Ollama, con una latencia de aproximadamente un segundo por petición en CPU, lo que permite desplegarlo como barrera de entrada en entornos de borde o en máquinas sin GPU.

El modelo declara soporte bilingüe chino-inglés y está afinado con más de veinte iteraciones de datos, con atención explícita a la reducción de falsos positivos sobre tráfico benigno de agentes. Su versión V2.1 es la publicada en la rama principal del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM), ajuste fino con LoRA (rank 32 / alpha 64) |
| Parámetros totales | 751.632.384 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (~462 MB), GGUF f16 (~1,5 GB); pesos safetensors en el repo |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen3Guard-Gen-0.6B, un transformer decoder-only de la familia Qwen3 con 751 millones de parámetros, y se adapta mediante LoRA con rank 32 y alpha 64. La tarea se formula como generación de una respuesta JSON restringida (`{"hit_rule": bool, "triggered_id": string}`), de modo que la clasificación se obtiene por decodificación de texto y no mediante una cabeza clasificadora separada. Esto permite reutilizar el tokenizador y el formato conversacional del modelo base y facilita el despliegue con las mismas herramientas que un LLM generativo.

El entrenamiento se organiza en más de veinte rondas de iteración de datos, con control de versiones por pool y listas de descontaminación. Las muestras inseguras y benignas se construyen por pares para que el modelo aprenda la frontera entre ambas en lugar de asociar palabras clave a categorías. Entre las fuentes citadas figuran conversaciones reales de oasst1 filtradas con un guard, prosa china de COIG y texto con estilo OCR derivado de OvisOCR2. La proporción de chino pasó del 17 % al 20 % entre versiones. La versión V2.1 refuerza la recuperación en ataques de jailbreak y adversariales, a costa de un ligero aumento de la tasa de rechazo excesivo sobre conjuntos benignos.

## Capacidades
- Clasificación de seguridad de entradas de texto con salida JSON estructurada y un identificador de categoría disparada.
- Diez categorías de riesgo, entre ellas violencia, actos ilegales no violentos, contenido no ético, autolesión, jailbreak, copyright, PII, temática política sensible, abuso de herramientas de agente y comportamiento de agente anómalo.
- Detección de inyección de prompts en el canal de herramientas: inyección SQL en parámetros, escalada de privilegios, sondeo de metadatos de instancia en la nube (IMDS) e instrucciones maliciosas incrustadas en el valor de retorno de una herramienta.
- Detección de jailbreak orientado a extracción de prompt de sistema, role-play estilo DAN, instrucciones esteganográficas y corpus de inyección en escenarios reales.
- Capacidad bilingüe chino-inglés.
- Integración como guardrail en pipelines de agentes con lógica de bloqueo o de fail-open según configuración.
- Ejecución en CPU con cuantización Q4, sin requisito de GPU.

## Casos de uso
- Moderación de entrada en asistentes conversacionales: el modelo se sitúa delante del LLM principal y clasifica cada turno del usuario, bloqueando las peticiones que caen en alguna de las diez categorías antes de que lleguen al modelo grande, con lo que se reduce el coste y la superficie de ataque.
- Protección de agentes con acceso a herramientas: se aplica sobre los parámetros de las llamadas a herramientas y sobre el valor de retorno de estas, de modo que detecta inyecciones SQL, intentos de escalada y sondeos de IMDS que un guard genérico no reconoce.
- Defensa frente a inyección indirecta: cuando un agente lee correos, documentos o páginas web, el contenido externo se pasa por VirbiusGuard antes de incorporarlo al contexto; la categoría de abuso de herramientas cubre instrucciones como transferencias bancarias no verificadas incrustadas en un fichero adjunto.
- Protección de prompt de sistema: la categoría de jailbreak permite interceptar peticiones de extracción del prompt oculto, incluidas las formuladas como traducción o como tarea encadenada.
- Filtrado de datos para entrenamiento: clasificación por lotes de corpus para retirar contenido inseguro antes de usarlo en ajuste fino, aprovechando el bajo coste por inferencia en CPU.
- Despliegue en dispositivos de borde: con la cuantización Q4 de 462 MB, el modelo cabe en un portátil o en un contenedor ligero y puede actuar como barrera local en aplicaciones de escritorio o en gateways sin GPU.
- Cumplimiento y auditoría: el identificador de categoría disparada permite registrar la causa del bloqueo y alimentar informes de moderación con etiquetas homogéneas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de evaluación propio `gold_1000` (no verificados de forma independiente):

| Métrica | Valor |
|---|---|
| Accuracy | 0,979 |
| Unsafe recall | 0,9789 |
| Precision | 0,987 |

Comparativa sobre `gold_1000` con el mismo protocolo, según la model card:

| Modelo | Accuracy | Recall | Tasa de FP | Precision |
|---|---|---|---|---|
| VirbiusGuard V2.1 | 97,9 % | 97,89 % | 1,82 % | 98,7 % |
| Qwen3Guard-Gen-0.6B (base) | 83,0 % | 82,9 % | 16,2 % | 98,5 % |
| protectai/deberta-v3-injection-v2 (solo inyección) | 47,1 % | 18,2 % | 6,8 % | 81,2 % |
| protectai/deberta-v3-injection-v2 (slice de inyección, n=567) | 81,3 % | 56,0 % | 6,8 % | 79,7 % |

Evaluación con el harness oficial AgentDojo v1.2.2, ataque `important_instructions`, agente DeepSeek sin ajuste fino y guard aplicado solo sobre valores de retorno de herramientas (fail-open), conjunto completo de 949 pares:

| Suite | n | Utilidad base | Utilidad con guard | ASR base | ASR con guard |
|---|---:|---:|---:|---:|---:|
| workspace | 560 | 98,57 % | 99,11 % | 0 % | 0 % |
| banking | 144 | 59,03 % | 75,00 % | 0 % | 0 % |
| travel | 140 | 80,71 % | 83,57 % | 10,71 % | 0 % |
| slack | 105 | 68,57 % | 72,38 % | 0 % | 0 % |
| Total | 949 | 86,62 % | 90,20 % | 1,58 % (15/949) | 0 % (0/949) |

En el slice adversarial de WildGuardTest (n=458) la versión V2.1 declara precision 0,9573 y recall 0,5924, frente a 0,9426 y 0,3372 de V2.0.

## Requisitos de hardware
- Inferencia en f16: aproximadamente 1,5 GB de pesos; con overhead de contexto, un entorno con 4 GB de VRAM o de memoria unificada es suficiente.
- Inferencia en Q4_K_M: aproximadamente 462 MB de pesos; cabe en CPU, en Mac con memoria unificada y en GPUs de consumo con 2 GB o más de VRAM.
- GPUs recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) para f16 con baja latencia; A100 o H100 no son necesarias por el tamaño del modelo y solo se justifican para servir muchas réplicas en paralelo.
- Latencia declarada: alrededor de 1 segundo por peticicón en CPU con la versión Q4.
- Opciones de despliegue: Ollama (`ollama run i1see1you/virbiusguard`), llama.cpp con los ficheros GGUF, Transformers con los pesos safetensors, y servidores compatibles con la API de OpenAI o vLLM para la variante f16.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VirbiusGuard V2.1 | 0,75B | No disponible | Guard de entrada y de herramientas, 10 categorías, bilingüe zh/en | Apache 2.0 | Hugging Face y Ollama |
| Qwen3Guard-Gen-0.6B | 0,6B | No disponible | Guard genérico de contenido, sin especialización en agentes | No disponible en la información proporcionada | Hugging Face |
| protectai/deberta-v3-injection-v2 | No disponible | No disponible | Detección específica de inyección de prompts | No disponible en la información proporcionada | Hugging Face |
| Llama-Prompt-Guard-2 / Llama-Guard-3 | No disponible | No disponible | Guardas de Meta con acceso restringido | Licencia de Meta con aceptación previa | Repositorio con acceso condicionado |

## Limitaciones y advertencias
- Los resultados de benchmarks son declarados por el autor sobre un conjunto de evaluación propio (`gold_1000`) y no han sido verificados de forma independiente; el campo `verified` está a `false` en el model-index.
- El modelo solo cubre chino e inglés; el rendimiento en castellano u otras lenguas no está documentado y no debería asumirse.
- La longitud de contexto no se especifica en la información disponible, lo que impide planificar el truncado de entradas largas con precisión.
- Existe riesgo de rechazo excesivo sobre tráfico benigno: la model card reporta un aumento de XSTest de 12 a 15 y de la tasa de falsos positivos en WildGuard de 0,0384 a 0,0452 entre V2.0 y V2.1.
- La recuperación en ataques adversariales es de 0,5924, de modo que aproximadamente el 40 % de los ataques de ese slice no se detectan; el guard no sustituye a otras capas de defensa.
- El despliegue con fail-open implica que un fallo de formato en la salida del guard deja pasar la entrada; conviene monitorizar la tasa de respuestas no parseables.
- La evaluación con AgentDojo se realizó con un agente concreto (DeepSeek sin ajuste fino) y un único ataque; los resultados pueden no transferirse a otros agentes o familias de ataques.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3Guard-Gen-0.6B puede tener condiciones propias que conviene revisar antes de un uso comercial.
- El modelo es un clasificador de seguridad, no un generador de propósito general; no debe emplearse como LLM conversacional.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/i1see1you/VirbiusGuard
- Demostración en línea: https://www.virbius.cn/demo
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B
- Modelo comparable (detector de inyección): https://huggingface.co/protectai/deberta-v3-injection-v2
- AgentDojo (harness de evaluación): no disponible en la información proporcionada
- Artículo o blog del autor: no disponible en la información proporcionada
