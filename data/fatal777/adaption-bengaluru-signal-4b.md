# Fatal777/adaption-bengaluru-signal-4b

## Resumen

Adaption-bengaluru-signal-4b es un adaptador LoRA de bajo rango sobre el modelo base Qwen/Qwen3.5-4B, publicado por el usuario Fatal777, que actúa como controlador de un semáforo de cuatro brazos dentro de simulaciones SUMO de un cruce de Bengaluru con tráfico mixto (motocicletas, autos, coches y autobuses). En cada paso, el modelo recibe el estado del cruce en formato JSON y responde con una decisión binaria: mantener o cambiar la fase del semáforo. Además, incorpora la capacidad de seguir órdenes de agentes de tráfico escritas en lenguas indias, como despejar el paso para una ambulancia.

El adaptador se entrenó mediante imitación de un planificador con mirada hacia delante de SUMO (el profesor), seguido de corrección con DAgger sobre los estados alcanzados por el propio modelo. El repositorio ocupa 0,2 GB y contiene únicamente los pesos del adaptador PEFT en formato safetensors, no el modelo base completo. Su relevancia radica en que demuestra que un modelo de lenguaje de 4B parámetros puede superar a controladores clásicos como max-pressure o a enfoques basados en LLM como LightGPT en métricas de espera media y tiempo de paso de ambulancias, con cero respuestas inválidas en 16 escenarios de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | no disponible (adaptador de 0,2 GB; el modelo base Qwen3.5-4B no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (menciona lenguas indias para órdenes de tráfico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3.5-4B, un transformer de 4B parámetros, mediante ajuste fino con LoRA (Low-Rank Adaptation). El entrenamiento sigue un esquema de imitación en dos fases: primero, aprendizaje supervisado a partir de etiquetas generadas por un planificador de SUMO con mirada hacia delante (el profesor), que decide la acción óptima considerando el estado futuro del cruce; después, corrección con DAgger (Dataset Aggregation), que consiste en ejecutar la política aprendida en el entorno, recoger los estados visitados y reetiquetarlos con el profesor para reducir el desplazamiento de distribución.

La tarea es de decisión binaria por paso (mantener o cambiar la fase del semáforo) a partir de una representación JSON del estado del cruce. El modelo también aprende a interpretar y priorizar órdenes de agentes de tráfico en lenguas indias, lo que introduce una componente de comprensión multilingüe en un dominio de control. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Control de semáforos en simulación SUMO: recibe el estado del cruce en JSON y emite una decisión de mantener o cambiar la fase.
- Seguimiento de órdenes de agentes de tráfico en lenguas indias, incluyendo priorización de vehículos de emergencia como ambulancias.
- Razonamiento de corto horizonte sobre el estado del tráfico para anticipar congestión.
- Comprensión de estructuras JSON como entrada y generación de respuestas estructuradas (keep/switch).
- Capacidad multilingüe limitada a las lenguas indias mencionadas para las órdenes de tráfico; no se detallan otros idiomas.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Control adaptativo de intersecciones en simulación: el adaptador se integra en SUMO como política de control para un cruce de cuatro brazos con tráfico mixto, reduciendo la espera media a 34,0 s frente a 44,5 s de max-pressure en los escenarios evaluados.
- Priorización de vehículos de emergencia: el modelo interpreta órdenes en lenguas indias para despejar el paso de ambulancias, logrando un tiempo mediano de cruce de 18 s, comparable al profesor (18 s) y muy inferior a max-pressure (37 s) y LightGPT (74 s).
- Evaluación de políticas de control en entornos simulados: sirve como referencia para comparar enfoques basados en LLM frente a controladores clásicos en métricas de espera y tiempo de emergencia.
- Investigación en imitación y DAgger: el adaptador es un caso reproducible de entrenamiento por imitación con corrección de distribución en un dominio de control discreto.
- Prototipado de asistentes de tráfico multilingües: permite experimentar con interfaces que aceptan instrucciones de agentes de tráfico en lenguas indias y las traducen en acciones de control.
- Análisis de robustez ante demanda extrema: útil para estudiar el comportamiento del modelo en escenarios de alta congestión, donde el autor señala que es más débil (por encima de aproximadamente 1,25x el pico).

## Benchmarks y rendimiento

Resultados en 16 escenarios simulados retenidos, según la model card del autor:

| Controlador | Espera media (s) | Cruce de ambulancia, mediana (s) | Peor caso ambulancia (s) |
|---|---|---|---|
| Profesor con mirada hacia delante | 28,0 | 18 | 23 |
| Este adaptador | 34,0 | 18 | 48 |
| Max-pressure | 44,5 | 37 | 241 |
| LightGPT | 44,7 | 74 | 261 |
| Qwen3.5-4B base | 56,8 | no disponible | no disponible |

El adaptador registró cero respuestas inválidas. Frente a max-pressure, la reducción de espera media fue de 10,4 s (intervalo de confianza del 95 %: 1,3 a 21,5 s). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen3.5-4B y de la cuantización elegida.
- GPU recomendadas: no disponible; un modelo base de 4B suele caber en GPUs consumer de gama alta (por ejemplo, RTX 4090) en cuantizaciones de 4-8 bits, pero no se confirma en la información.
- Cabe en GPU consumer: no confirmado.
- Opciones de despliegue: el adaptador es PEFT/LoRA, por lo que requiere cargar el modelo base Qwen/Qwen3.5-4B y aplicar el adaptador; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Espera media (s) | Licencia |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Qwen3.5-4B) | Adaptador PEFT | 4B (base) | no disponible | 34,0 | no disponible |
| Qwen3.5-4B base | LLM generalista | 4B | no disponible | 56,8 | no disponible |
| Max-pressure | Controlador clásico | no aplica | no aplica | 44,5 | no disponible |
| LightGPT | LLM para control de tráfico | no disponible | no disponible | 44,7 | no disponible |

La comparativa se limita a los datos de la model card; no se dispone de información sobre licencias, contextos ni parámetros de los controladores alternativos.

## Limitaciones y advertencias

- Solo simulación: el adaptador se ha probado únicamente en SUMO, en un único cruce, y nunca en tráfico real.
- Debilidad en demanda extrema: el rendimiento empeora por encima de aproximadamente 1,25x el pico de demanda.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado; el modelo emite decisiones binarias, pero no se documenta su comportamiento fuera de distribución.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados más allá de las lenguas indias mencionadas para órdenes de tráfico.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni del modelo base.
- Caveat para producción: el repositorio contiene solo el adaptador (0,2 GB); es necesario descargar el modelo base Qwen/Qwen3.5-4B y aplicar el adaptador con PEFT. No hay pipeline ni demo publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Fatal777/adaption-bengaluru-signal-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
