# jmc0/rein-r1-4b

## Resumen

Rein-r1-4B es un modelo de decisión tipada desarrollado por jmc0 (jasielmacedo) que no genera texto, sino que evalúa conversaciones contra un conjunto de reglas y devuelve probabilidades calibradas para dirigir a un modelo de chat subyacente. Su función es resolver el problema de que un system prompt deja de funcionar tras decenas de turnos: en lugar de confiar en instrucciones en lenguaje natural, Rein convierte cada regla en una pregunta con opciones y decide, turno a turno, si hay que forzar una llamada a herramienta, abrir la respuesta con una frase obligatoria, recordar una regla, prohibir palabras o cortar una respuesta que empieza a violar una norma.

El modelo está construido sobre Qwen/Qwen3.5-4B-Base mediante fine-tuning y conserva la arquitectura del transformer original, aunque solo ejecuta los primeros 18 de sus 32 bloques en inferencia, lo que reduce el coste computacional de forma notable. Con 2.646.574.208 parámetros reales en safetensors y aproximadamente 6 GB de VRAM en bf16, está pensado para desplegarse junto a un modelo de chat en hardware de consumo, con una latencia mediana de unos 100 ms por petición típica (unas 5 reglas) en una RTX 4090.

Su relevancia actual radica en dos nichos concretos: NPCs de videojuego que mantienen personaje y secretos a lo largo de partidas largas, y cumplimiento de reglas en chats de soporte, compañía y agentes (temas prohibidos, datos privados, enrutamiento y traspasos). Según la model card, sobre reglas no vistas en entrenamiento acierta el 98,0% de las preguntas de elección de herramienta y el 96,4% de las comprobaciones del watcher que detecta acciones narradas sin llamada real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B-Base), con ejecución parcial de bloques (18 de 32) |
| Parámetros totales | 2.646.574.208 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (la model card solo documenta bf16 y float32) |
| Idiomas soportados | Inglés, portugués, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

Rein-r1-4B parte de Qwen3.5-4B-Base y se especializa mediante fine-tuning supervisado para una tarea de clasificación tipada: cada regla se formula como una pregunta con opciones y el modelo emite una distribución de probabilidad sobre ellas. La innovación principal es la poda de cómputo en inferencia: solo se ejecutan los primeros 18 de los 32 bloques del transformer, de modo que los 14 restantes nunca se activan. Esto explica que un modelo de aproximadamente 2,65 mil millones de parámetros efectivos en safetensors funcione en unos 6 GB de VRAM en bf16.

El entrenamiento utiliza tres conjuntos de datos: jmc0/rein-decisions (dataset propio de decisiones), clinc/clinc_oos (detección de intenciones fuera de dominio) y AmazonScience/massive (comprensión de lenguaje natural multilingüe). La model card no detalla el número de tokens ni la composición exacta del dataset, ni confirma si se aplicaron fases de RLHF o DPO. El repositorio incluye código de decisión y control con `custom_code`, por lo que la ejecución requiere revisar dicho código antes de usarlo. Opcionalmente se pueden instalar `flash-linear-attention` y `causal-conv1d` para obtener kernels fusionados de Gated DeltaNet en GPUs NVIDIA compatibles, con resultados idénticos.

## Capacidades

- Decisión tipada: evalúa cada regla como una pregunta con opciones y devuelve una probabilidad calibrada por opción.
- Elección de herramienta: decide si un turno necesita una llamada y cuál, con una puerta por defecto de 0,85 para forzar la llamada y de 0,05 para retirar las herramientas del turno.
- Control de respuestas: abre la respuesta con una frase obligatoria, recuerda reglas, prohíbe palabras por turno o corta una respuesta que empieza a violar una norma.
- Watcher de narración: detecta respuestas en curso que narran una acción sin ejecutar la llamada correspondiente (96,4% de acierto en reglas no vistas).
- Soporte de reglas dinámicas: las reglas llegan con cada petición, por lo que una regla nunca vista es simplemente una pregunta nueva.
- Gestión de secretos en NPCs: mantiene información oculta hasta que el estado del juego permite revelarla.
- Multilingüe: inglés, portugués y cobertura multilingüe según los tags del modelo.
- No genera texto: delega la redacción en el modelo de chat (por ejemplo, Qwen3.5 instruct).

## Casos de uso

- NPCs de videojuego con secretos: Rein evalúa el estado de la conversación y decide si el NPC puede revelar una información o debe mantenerla oculta, manteniendo el personaje a lo largo de partidas de decenas de turnos.
- NPCs que actúan mediante herramientas: en lugar de narrar acciones, el turno se abre con una llamada real al sistema del juego (mover objeto, iniciar combate), y el watcher sustituye narraciones por llamadas efectivas.
- Soporte al cliente con enrutamiento: el modelo decide si el turno requiere `track_order` o `issue_refund`, retira las herramientas cuando no son necesarias y evita llamadas espurias.
- Cumplimiento de temas prohibidos: en chats de compañía o asistencia, una regla de tipo "tema prohibido" abre la respuesta con la frase obligatoria y la cierra ahí, sin que el modelo de chat pueda derivar.
- Protección de datos privados: reglas que detectan solicitudes de información sensible y bloquean o redirigen la respuesta antes de que el modelo de chat la genere.
- Traspaso a humano: reglas de handoff que fuerzan una llamada de derivación cuando se cumplen condiciones definidas por el operador.
- Guardrails en agentes multi-paso: verificación por turno de que el agente no narra acciones sin ejecutarlas, con corte de respuestas que empiezan a violar una norma.

## Benchmarks y rendimiento

| Métrica | Rein-r1-4B |
|---|---|
| Acierto en elección de herramienta (reglas no vistas) | 98,0% |
| Acierto del watcher de narración (reglas no vistas) | 96,4% |
| Llamada correcta end-to-end con Qwen3.5-0.8B | 93% (frente a 61% sin Rein, checkpoint Rein-r1-0.8B) |
| Latencia mediana por petición (~5 reglas, RTX 4090, bf16) | ~100 ms |
| VRAM en bf16 | ~6 GB |
| Pico de VRAM del ejemplo NPC (Rein-r1-4B + Qwen3.5-4B, RTX 4090 24 GB) | 13 GB |

Los datos de la tabla de ejemplos de la model card muestran probabilidades concretas: `track_order` a 1,0 para una consulta de pedido, ausencia de herramienta a 0,0007 para una pregunta sobre tarjetas regalo y `issue_refund` a 1,0 para una devolución por artículo dañado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 6 GB en bf16 según la model card; no se documentan cifras para cuantizaciones de 8 o 4 bits.
- GPU recomendadas: RTX 4090 para el caso de consumo documentado; el ejemplo NPC con un modelo de chat de 4B adicional pico a 13 GB en una RTX 4090 de 24 GB.
- Cabe en GPU de consumo: sí, con holgura en tarjetas de 8 GB o más para el modelo solo; para el conjunto con un chat de 4B se recomienda 16-24 GB.
- Opciones de despliegue: transformers con `trust_remote_code=True`; opcionalmente `flash-linear-attention` y `causal-conv1d` para kernels fusionados en NVIDIA. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: ~100 ms de mediana por petición típica de unas 5 reglas en RTX 4090 con la ruta PyTorch por defecto; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rein-r1-4B | 2.646.574.208 | No disponible | Decisión tipada y guardrails | Apache-2.0 | Hugging Face |
| Rein-r1-0.8B | No disponible | No disponible | Decisión tipada y guardrails | No disponible | Hugging Face |
| Qwen3.5-4B-Base | No disponible | No disponible | Modelo base de chat | No disponible | Hugging Face |

La comparativa se limita a la familia Rein y al modelo base, que son los únicos datos presentes en la información disponible. No se dispone de comparaciones con otros modelos de guardrails o clasificadores de decisión.

## Limitaciones y advertencias

- No genera texto: requiere un modelo de chat separado (por ejemplo, Qwen3.5 instruct) para producir respuestas, lo que duplica los requisitos de despliegue.
- Requiere `trust_remote_code=True`: ejecuta código de decisión y control incluido en el repositorio, que debe revisarse antes de usarlo en producción.
- Longitud de contexto no documentada: no se puede planificar el uso en conversaciones largas sin verificar el límite real.
- Idiomas: la cobertura declarada se limita a inglés, portugués y multilingüe genérico; no hay evaluación específica para castellano.
- Riesgo de calibración: las probabilidades guían decisiones con umbrales (0,85 y 0,05); una calibración deficiente en dominios nuevos puede forzar llamadas innecesarias o retirar herramientas necesarias.
- Sin benchmarks estándar publicados: las cifras de la model card son internas y específicas de su suite de evaluación.
- Dataset y entrenamiento poco documentados: no se especifican tokens, composición ni fases de alineación, lo que dificulta auditar sesgos.
- Uso comercial: la licencia Apache-2.0 lo permite, pero las dependencias del modelo base y del código de control deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmc0/rein-r1-4b
- Rein-r1-0.8B: https://huggingface.co/jmc0/rein-r1-0.8b
- Repositorio de código (entrenamiento, configs y evaluación): https://github.com/jasielmacedo/rein
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Dataset de decisiones: https://huggingface.co/datasets/jmc0/rein-decisions
- Dataset CLINC OOS: https://huggingface.co/datasets/clinc/clinc_oos
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
