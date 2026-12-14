# axel-darmouni/ascension-qwen3-32b-kl16k

## Resumen

Ascension Qwen3-32B KL16K es un adaptador LoRA de rango 16 publicado por axel-darmouni (equipo liderado por @axeld5) en el marco de la White Circle Halo Competition. No es un modelo de lenguaje de propósito general entrenado desde cero, sino un ajuste fino por imitación (destilación de política) sobre el modelo base Qwen/Qwen3-32B, orientado a la toma de decisiones dentro del videojuego Slay the Spire 2 en su versión 0.114.0. El profesor utilizado para generar las señales de entrenamiento es AlphaDefect Ironclad EMA v24782.

El adaptador se entrena sobre un conjunto fijo de 16.000 decisiones registradas, aplicando LoRA únicamente a las proyecciones de atención (rank 16, alpha 32, precisión BF16). El objetivo declarado es reducir la divergencia KL entre la política del alumno y la del profesor, no mejorar capacidades generales del modelo. Los resultados reportados en la model card son exclusivamente métricas de imitación sobre un panel de desarrollo compartido de 256 decisiones.

La relevancia de esta ficha es acotada: se trata de un artefacto de competición con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks de capacidad general publicados y sin evaluación de retención de habilidades fuera del dominio del juego. El repositorio ocupa 0,1 GB, coherente con un adaptador PEFT y no con pesos completos de un modelo de 32.000 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-32B; adaptadores en proyecciones de atencion |
| Parametros totales | No disponible (el adaptador LoRA es un subconjunto; el base Qwen3-32B tiene 32.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el adaptador; heredada del base Qwen3-32B |
| Tipos de cuantizacion | No disponible (pesos del adaptador en BF16; cuantizaciones del base no documentadas en esta ficha) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el base Qwen/Qwen3-32B en la revision 9216db5781bf21249d130ec9da846c4624c16137 |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 con alpha 32 sobre las proyecciones de atención del modelo base Qwen3-32B, en precisión BF16 y con padding por la derecha. El entrenamiento consistió en una época con la herramienta Halo 1.3.1 sobre una GPU Hyperbolic H200, con batch de 8, semilla 42 y 2.000 actualizaciones con decaimiento coseno desde una tasa de aprendizaje de 0,0001. El conjunto de datos es fijo: 16.000 decisiones idénticas replicadas en seis tamaños densos, según se describe en el dataset ascension-transfer-16k.

La señal de supervisión proviene del profesor AlphaDefect Ironclad EMA v24782, es decir, se trata de destilación por imitación de política (behavior cloning con objetivo KL), no de RLHF ni DPO. La model card documenta un incidente técnico relevante: el barrido inicial con padding por la izquierda terminó con pérdida no finita, por lo que la comparación se reinició con padding por la derecha. No se documentan innovaciones arquitectónicas adicionales más allá del esquema LoRA estándar.

## Capacidades

- Toma de decisiones discretas en el entorno de Slay the Spire 2 v0.114.0, seleccionando entre un menú ordenado de opciones legales proporcionado por un entorno externo.
- Procesamiento de una "observación compacta" del estado del juego, según la descripción de la model card.
- Imitación de la política del profesor AlphaDefect Ironclad EMA v24782 en el panel de desarrollo compartido.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes multi-paso ni razonamiento encadenado más allá de la selección de acción por paso.
- Capacidades multilingües: no disponibles (no evaluadas para este adaptador).
- No se documentan modos especiales como thinking mode, visión o audio para este adaptador.

## Casos de uso

- Agentes de juego para Slay the Spire 2: el adaptador se aplica sobre Qwen3-32B y consume la observación compacta y el menú de opciones legales que emite el entorno, devolviendo una elección de acción. Es el caso de uso para el que fue entrenado explícitamente.
- Investigación en destilación de políticas: sirve como referencia reproducible de behavior cloning con objetivo KL sobre un modelo de 32B, con hiperparámetros documentados (rank 16, alpha 32, 2.000 pasos, lr 0,0001, semilla 42) para estudiar la transferencia profesor-alumno.
- Evaluación de estabilidad numérica en LoRA: el contraste documentado entre padding izquierdo (pérdida no finita) y padding derecho (entrenamiento estable) lo convierte en un caso de estudio útil para depurar pipelines de ajuste fino.
- Reproducción de experimentos de la Halo Competition: permite replicar el panel de desarrollo de 256 decisiones y verificar las métricas de acuerdo codicioso restringido y KL reportadas.
- Baseline para comparativas de tamaño denso: al haberse entrenado sobre las mismas 16.000 decisiones en seis tamaños densos, facilita comparar cómo escala la imitación con el tamaño del modelo base.
- Docencia y demostración de PEFT: el repositorio de 0,1 GB y la licencia Apache 2.0 permiten ilustrar el flujo completo de carga de un adaptador LoRA sobre un base de 32B con la librería PEFT.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de imitación sobre el panel de desarrollo compartido de 256 decisiones, no benchmarks estándar de capacidad (MMLU, HumanEval, GSM8K u otros).

| Metrica | Antes de recargar | Despues de recargar |
|---|---|---|
| Acuerdo codicioso restringido con AlphaDefect (coincidencias sobre 256) | 93 | 148 |
| KL profesor-politica | 1,96015 | 0,59616 |

No se han publicado resultados de benchmarks de capacidad general en la informacion disponible. La propia model card advierte que el panel informó la selección del modelo y que se trata de una medida de imitación; el rendimiento en partida real y la retención de capacidades generales no se han evaluado para este adaptador.

## Requisitos de hardware

- El adaptador en sí ocupa aproximadamente 0,1 GB en safetensors; el coste real de inferencia lo determina el modelo base Qwen3-32B.
- Para el base de 32B en BF16 se necesitan del orden de 64 GB de VRAM solo para pesos, más memoria para el contexto y el estado de inferencia; el adaptador añade un coste marginal.
- GPU recomendadas para BF16: H200 (la utilizada en entrenamiento), H100 de 80 GB, A100 de 80 GB. En A100 de 40 GB o GPUs de 24 GB es necesario cuantizar el base.
- En GPU de consumo doméstico (RTX 4090 de 24 GB) solo cabe con cuantización agresiva del base (por ejemplo, 4 bits), con la consiguiente degradación de la política; no hay datos publicados sobre el impacto en el acuerdo con el profesor bajo cuantización.
- Opciones de despliegue: la librería declarada es PEFT, por lo que la carga estándar es transformers más peft. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ascension Qwen3-32B KL16K (este) | Adaptador LoRA sobre 32B | No disponible | Destilacion de politica para Slay the Spire 2 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-32B (base) | 32B | No disponible en esta ficha | Modelo de lenguaje general | Apache 2.0 | Hugging Face, ampliamente distribuido |
| Otros adaptadores de la Halo Competition | No disponible | No disponible | Destilacion de politica sobre distintos bases | No disponible | No disponible |

No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada, por lo que la comparativa de rendimiento se limita a la tabla de métricas de imitación del apartado anterior.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente para el dominio de Slay the Spire 2 v0.114.0; fuera de ese entorno no hay evidencia de utilidad.
- La model card declara explícitamente que el rendimiento en partida y la retención de capacidades generales no se han probado para este adaptador.
- Las métricas reportadas son de imitación (acuerdo codicioso y KL frente al profesor) sobre un panel de 256 decisiones que además informó la selección del modelo, lo que introduce un sesgo de selección sobre ese mismo panel.
- No se documentan evaluaciones de sesgo, toxicidad o alucinación para este adaptador; al heredar el base Qwen3-32B, arrastra los sesgos de este.
- El adaptador requiere el base en una revisión concreta (9216db5781bf21249d130ec9da846c4624c16137); usar otra revisión puede invalidar el comportamiento esperado.
- El entrenamiento con padding por la izquierda produjo pérdida no finita; cualquier reproducción debe usar padding por la derecha.
- Licencia Apache 2.0 en el adaptador, pero los derechos de terceros sobre el juego y el profesor permanecen con sus titulares, según el aviso NOTICE de la model card.
- Sin descargas ni likes en el momento de la consulta: no hay validación independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axel-darmouni/ascension-qwen3-32b-kl16k
- Modelo base Qwen3-32B (revision fijada): https://huggingface.co/Qwen/Qwen3-32B/tree/9216db5781bf21249d130ec9da846c4624c16137
- Dataset de transferencia: https://huggingface.co/datasets/axel-darmouni/ascension-transfer-16k
- Informe de transferencia (Space): https://huggingface.co/spaces/axel-darmouni/ascension-transfer
