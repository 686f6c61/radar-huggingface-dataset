# ftpxain/nirnay-0.5b

## Resumen
Nirnay-0.5B es un modelo de decisión de tipo "System One" desarrollado por el usuario ftpxain, construido sobre el backbone Qwen2.5-0.5B y publicado bajo licencia Apache 2.0. Su objetivo no es generar texto libre, sino resolver tareas de clasificación y enrutamiento (verificación binaria, selección entre opciones candidatas y puntuación ordinal) en una sola pasada hacia delante, sin decodificación autorregresiva. Está pensado como un componente rápido y calibrado dentro de pipelines de agentes, donde una decisión simple no debería costar cientos de milisegundos de generación.

Técnicamente, el modelo extrae el estado oculto del último token (896 dimensiones) del backbone Qwen2.5-0.5B y lo proyecta linealmente sobre los pesos de las opciones candidatas, produciendo una distribución calibrada P(A), P(B), etc. Esto elimina la proyección sobre el vocabulario de 152k tokens y la sobrecarga de la caché KV, lo que se traduce en latencias inferiores a 28 ms y más de 30 decisiones por segundo con solo 1,4 GB de VRAM en BF16. Con 494 millones de parámetros, se posiciona como una alternativa ligera frente a modelos mayores en tareas de decisión estructurada.

El modelo se entrenó por destilación sobre 655.806 decisiones generadas por un profesor, y se evaluó en el benchmark S1MB (System One Mosaic Benchmark) en inglés, con un promedio de tarea de 8,97 sobre 137 tareas. Su relevancia actual radica en la creciente demanda de modelos pequeños y especializados que actúen como "routers" o "guardrails" dentro de arquitecturas multiagente, donde la latencia y el coste por decisión son críticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B) con cabeza de proyección lineal sobre opciones |
| Parámetros totales | 494.032.768 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (entrenado y publicado en BF16; el repo ocupa 1,0 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
Nirnay parte del backbone Qwen2.5-0.5B, un transformer decoder-only de 494 millones de parámetros. La innovación clave es la sustitución de la cabeza LM estándar (proyección sobre un vocabulario de aproximadamente 152k tokens) por una proyección lineal directa desde el estado oculto del último token (896 dimensiones) hacia los pesos de las opciones candidatas. El prompt se formatea con etiquetas de chat de Qwen (im_start/im_end) e incluye el estado, la pregunta y las opciones etiquetadas con letras; el modelo realiza una única pasada hacia delante y devuelve una distribución de probabilidad calibrada sobre las opciones, sin generar tokens intermedios.

El entrenamiento se basa en destilación desde un modelo profesor sobre el corpus SargeDev/jev-distill-corpus-v3, con 655.806 decisiones destiladas. Se aplicó calibración de temperatura con un valor óptimo de 1,0456, incluido en el archivo calibration_params.json del repositorio. Los datos de evaluación proceden del benchmark S1MB English v1 (hotchpotch/S1MB-english-v1). No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de las referencias citadas.

## Capacidades
- Verificación binaria (tareas "Noul"): responder sí/no o verdadero/falso sobre un estado y una pregunta, útil como puerta de seguridad o aserción.
- Enrutamiento entre opciones (tareas "Choice"): seleccionar la mejor opción entre un conjunto de candidatos, con aplicación a triaje y selección de herramientas.
- Puntuación ordinal (tareas "Score"): valoración discreta de criterios en escala 0-5, aunque con rendimiento limitado según los resultados publicados.
- Clasificación de texto en general, con salida de distribución calibrada (probabilidades por opción).
- Decisiones de una sola pasada con latencia muy baja (menos de 28 ms) y sin generación autorregresiva.
- Capacidad multilingüe: no disponible; el modelo solo declara soporte de inglés.
- Soporte de tool calling / function calling: no disponible como capacidad nativa; el enrutamiento entre opciones puede usarse para seleccionar herramientas, pero no se documenta un protocolo de function calling.
- Modo thinking, visión o audio: no disponible.

## Casos de uso
- Puerta de seguridad en pipelines de agentes: el modelo puede actuar como verificador binario antes de ejecutar una acción (por ejemplo, comprobar si una petición cumple una condición), con latencia inferior a 28 ms y 1,4 GB de VRAM, lo que permite insertarlo en cada paso del bucle del agente sin penalizar el rendimiento.
- Enrutamiento de consultas en atención al cliente: dado un mensaje del usuario y un conjunto de departamentos o intenciones candidatas, Nirnay devuelve la distribución de probabilidad sobre las opciones, permitiendo derivar el ticket al equipo adecuado con una sola pasada.
- Selección de herramientas en arquitecturas multiagente: ante un estado del entorno y una lista de herramientas disponibles, el modelo puntúa cada opción y elige la más probable, sustituyendo una llamada de generación completa por una clasificación rápida.
- Triaje de incidencias en producción: clasificar alertas o logs en categorías predefinidas (crítico, advertencia, informativo) mediante la tarea de enrutamiento, integrándose en sistemas de monitorización que requieren decisiones de milisegundos.
- Validación de salidas en pipelines de generación: usar la verificación binaria para comprobar si una respuesta generada por otro modelo cumple una aserción o política antes de mostrarla al usuario, como capa de guardrail de bajo coste.
- Clasificación de intenciones en asistentes de voz o chatbots: con un vocabulario de opciones fijo y un estado de conversación, el modelo decide la siguiente acción o respuesta categórica sin generar texto, reduciendo el coste por turno en despliegues de alto volumen.
- Puntuación de criterios en sistemas de recomendación o moderación: aunque su rendimiento en la familia "Score" es bajo (0,29), puede emplearse en tareas ordinales simples donde la calibración de probabilidades sea más importante que la precisión absoluta.

## Benchmarks y rendimiento

Resultados declarados por el autor en el benchmark S1MB English v1 (137 tareas, 14.009 casos de prueba):

| Familia de decisión | Tareas | Nirnay-0.5B (v1.0) |
|---|---:|---:|
| Noul (verificación binaria) | 59 | 15,79 |
| Choice (enrutamiento) | 57 | 10,82 |
| Score (puntuación ordinal) | 21 | 0,29 |
| Promedio oficial S1MB | 137 | 8,97 |

Comparativa publicada en la model card:

| Modelo | Parámetros | S1MB Task Avg | Noul | Choice | Score |
|---|---:|---:|---:|---:|---:|
| laya | 421M | 13,36 | 20,19 | 16,31 | 3,58 |
| laya-multilingual | 322M | 9,28 | 14,01 | 13,03 | 0,79 |
| Nirnay-0.5B-v1.0 | 494M | 8,97 | 15,79 | 10,82 | 0,29 |
| minojev | 1,72B | 7,93 | 8,57 | 14,56 | 0,67 |
| JevForge-0.8B | 854M | 1,92 | 0,00 | 5,75 | 0,00 |

Métricas de calibración y destilación declaradas por el autor:

| Métrica | Valor |
|---|---|
| Precisión Top-1 (5.000 muestras de calibración) | 84,88% |
| Brier score | 0,0252 |
| Temperatura óptima | 1,0456 |
| Latencia media | 32,37 ms |
| Latencia P95 | 43,77 ms |

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,4 GB en BF16 según la model card; en FP32 sería aproximadamente el doble (unos 2 GB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4060, RTX 4090, así como en A100 y H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU para despliegues de baja concurrencia.
- Opciones de despliegue: transformers (con AutoModelForCausalLM y AutoTokenizer, según el ejemplo de la model card), text-embeddings-inference (etiqueta del repo) y endpoints compatibles. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: menos de 28 ms por decisión y más de 30 decisiones por segundo según la model card; la medición de calibración reporta una latencia media de 32,37 ms y P95 de 43,77 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | S1MB Task Avg | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Nirnay-0.5B | 494M | No disponible | 8,97 | Apache 2.0 | Hugging Face (ftpxain/nirnay-0.5b) |
| laya | 421M | No disponible | 13,36 | No disponible | No disponible |
| laya-multilingual | 322M | No disponible | 9,28 | No disponible | No disponible |
| minojev | 1,72B | No disponible | 7,93 | No disponible | No disponible |
| JevForge-0.8B | 854M | No disponible | 1,92 | No disponible | No disponible |

Nirnay-0.5B supera a minojev (1,72B) en el promedio S1MB (8,97 frente a 7,93) y a laya-multilingual en verificación binaria (15,79 frente a 14,01), pero queda por debajo de laya (13,36) en el promedio global y en enrutamiento (10,82 frente a 16,31). La información disponible no detalla contexto, licencia ni disponibilidad de los modelos comparados.

## Limitaciones y advertencias
- El modelo solo declara soporte de inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- El rendimiento en la familia "Score" (puntuación ordinal) es muy bajo (0,29), por lo que no es adecuado para valoraciones graduadas sin un ajuste adicional.
- Los resultados de S1MB están declarados por el autor y no están verificados (verified: false en el model-index); deben interpretarse con cautela.
- Al ser un modelo de decisión y no de generación, no produce texto libre; su uso está restringido a clasificación sobre un conjunto finito de opciones.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la distribución calibrada puede asignar probabilidad alta a opciones incorrectas en dominios alejados de los datos de destilación.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni auditorías de sesgo; el corpus de destilación procede de un profesor no especificado en la información disponible.
- No se documenta la longitud máxima de contexto soportada, lo que limita la planificación de despliegues con entradas largas.
- El modelo tiene 45 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y escasa validación por parte de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ftpxain/nirnay-0.5b
- Demo interactiva: https://huggingface.co/spaces/ftpxain/nirnay-demo
- Repositorio GitHub: https://github.com/Ronak-jain-afk/Nirnay
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Blog del benchmark S1MB: https://huggingface.co/blog/hotchpotch/system-one-mosaic-benchmark
- Dataset S1MB English v1: https://huggingface.co/datasets/hotchpotch/S1MB-english-v1
- Dataset de destilación: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
