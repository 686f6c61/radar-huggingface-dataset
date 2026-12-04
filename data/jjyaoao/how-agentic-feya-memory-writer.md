# jjyaoao/how-agentic-feya-memory-writer

## Resumen

Feya memory writer es un adaptador LoRA de tipo PEFT publicado por el usuario jjyaoao (proyecto educativo How Agentic) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Su función no es la de un chatbot generalista, sino la de un componente especializado dentro de un sistema de memoria: recibe mensajes del usuario junto con la memoria ya existente y los reorganiza en candidatos pendientes de confirmación. Es decir, el adaptador propone qué recordar y cómo estructurarlo, pero no ejecuta por sí mismo la confirmación ni la persistencia, que quedan en manos de la aplicación anfitriona.

El modelo se enmarca en el capítulo 5 del tutorial How Agentic y está pensado como material didáctico reproducible: un adaptador pequeño (repositorio de 0,1 GB) que se carga sobre una base de 4.000 millones de parámetros y que depende de un prompt, unas convenciones de campos y un flujo de confirmación definidos en el propio tutorial. El entrenamiento se realizó con 2.136 muestras sintéticas construidas y una única semilla, por lo que sus resultados deben interpretarse como una comprobación de concepto y no como evidencia de calidad en memoria de dominio abierto.

La relevancia es doble: por un lado, ilustra un patrón de diseño muy extendido (un LLM base congelado más un adaptador ligero para una tarea acotada de agente); por otro, documenta de forma explícita el protocolo de evaluación y sus límites. La licencia Apache 2.0 y el soporte de chino e inglés facilitan su reutilización, siempre que se respete la fijación del commit del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder de Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador de 0,1 GB; base de 4B parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B-Instruct-2507, no especificada en la información) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantización depende de la base) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere la base Qwen3-4B-Instruct-2507 en el commit `cdbee75f17c01a7cc42f958dc650907174af0554` |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA, no un modelo completo. Se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder de 4.000 millones de parámetros con ajuste por instrucciones, y se carga mediante `PeftModel.from_pretrained(base_model, adapter_directory)` o con el script `run.py` del tutorial. La base está fijada a un commit concreto y el autor advierte explícitamente de que no debe sustituirse por otra versión de Qwen, ya que el adaptador se entrenó contra esos pesos exactos.

El entrenamiento utilizó 2.136 muestras sintéticas construidas para la tarea de reescritura de memoria. La selección del checkpoint se hizo por evaluación generativa sobre un conjunto de desarrollo, eligiendo el paso 60. No se documenta el uso de RLHF ni DPO, ni el número de tokens de entrenamiento; se trata de un ajuste supervisado de bajo rango sobre una tarea muy delimitada. El autor subraya que se trata de un único seed y de escenarios construidos a pequeña escala, por lo que no es posible extrapolar el comportamiento a memoria de dominio abierto.

## Capacidades

- Reescritura y consolidación de memoria: transforma mensajes del usuario y memoria previa en candidatos estructurados pendientes de confirmación.
- Generación de texto en chino e inglés, heredada del modelo base Qwen3-4B-Instruct-2507.
- Salida con convenciones de campos definidas por el tutorial (no es texto libre sin estructura).
- Integración como servicio local mediante `run.py serve`, con autenticación por variable de entorno `FEYA_WRITER_TOKEN`.
- Carga estándar como adaptador PEFT para integrarlo en pipelines propios de Python.
- No incluye tool calling propio, agentes autónomos, visión, audio ni modo de razonamiento explícito más allá de lo que aporte la base.

## Casos de uso

- Construcción de un sistema de memoria personal para asistentes: el adaptador recibe el historial y la memoria acumulada y devuelve candidatos normalizados que la aplicación muestra al usuario para su confirmación antes de guardarlos.
- Laboratorio docente de agentes: sirve como ejemplo reproducible de cómo separar la generación de propuestas de memoria de la lógica de persistencia, con un flujo de confirmación explícito.
- Prototipado de asistentes bilingües chino-inglés: al cubrir ambos idiomas, permite probar la consolidación de memoria en conversaciones mixtas sin cambiar de modelo.
- Integración en un backend Python existente: al ser un adaptador PEFT, se puede cargar junto a la base en el mismo proceso y exponer mediante una API interna que aplique las reglas de confirmación del tutorial.
- Evaluación comparativa de adaptadores: su tamaño reducido (0,1 GB) y su protocolo de evaluación documentado lo hacen útil como referencia para medir el efecto de un LoRA frente a la base sin ajustar.
- Entornos con recursos limitados: al no requerir un modelo adicional de gran tamaño, se puede desplegar sobre la misma instancia que ya sirve Qwen3-4B-Instruct-2507, añadiendo solo el coste del adaptador.

## Benchmarks y rendimiento

Los únicos datos disponibles son los de la evaluación propia del autor, sobre conjuntos construidos y no sobre benchmarks estándar:

| Prueba | Resultado del adaptador | Base sin adaptador |
|---|---|---|
| Tarea original de 80 casos, segunda ronda (por turno) | 80/80 | no disponible |
| Conversación continua (16 casos) | 16/16 | no disponible |
| Blind test de 24 materiales nuevos (segunda ronda) | 24/24 | 22/24 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible. El autor advierte que estos números provienen de un único seed y de escenarios construidos, por lo que no permiten inferir rendimiento en memoria de dominio abierto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica; depende enteramente de la base Qwen3-4B-Instruct-2507 y de su cuantización. El adaptador añade un coste marginal (repositorio de 0,1 GB).
- GPU recomendadas: no disponibles en la información. Para una base de 4B en precisión completa se requiere una GPU con memoria suficiente para los pesos y el contexto; en cuantizaciones de 4 u 8 bits cabe en GPUs de consumo habituales.
- GPU de consumo: previsiblemente sí en cuantizaciones bajas de la base, aunque el autor no publica requisitos concretos.
- Despliegue: script `run.py serve` del tutorial, o carga directa con PEFT (`PeftModel.from_pretrained`) en un servicio Python propio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Feya memory writer (este) | Adaptador sobre base de 4B | no disponible | Reescritura de memoria con confirmación | Apache 2.0 | Hugging Face, repo de 0,1 GB |
| Qwen3-4B-Instruct-2507 (base) | 4B | no disponible en esta ficha | Asistente generalista | Apache 2.0 | Hugging Face |
| Adaptadores LoRA educativos comparables | Variable | no disponible | Tareas acotadas de agente | Variable | no disponible |

No se dispone de información sobre alternativas específicas de reescritura de memoria entrenadas sobre la misma base, por lo que la comparativa se limita al modelo base y a la categoría genérica de adaptadores LoRA.

## Limitaciones y advertencias

- No es un modelo de chat: el autor indica explícitamente que no sustituye a la base y que no ejecuta la confirmación ni el guardado de memoria.
- Dependencia estricta del commit del modelo base (`cdbee75f17c01a7cc42f958dc650907174af0554`); usar otra versión de Qwen invalida el adaptador.
- Los resultados de evaluación provienen de un único seed y de escenarios construidos; no hay evidencia de generalización a memoria de dominio abierto.
- El formato de salida depende del prompt, las convenciones de campos y el flujo de confirmación del tutorial; fuera de ese contexto el adaptador puede producir candidatos mal formados.
- Idiomas limitados a chino e inglés; no se documenta comportamiento en castellano.
- Riesgo de alucinación inherente a la base de 4B, no cuantificado en la información disponible.
- Sesgos: no documentados por el autor.
- El repositorio no incluye datos de entrenamiento ni el conjunto de evaluación completo, lo que dificulta la reproducción independiente más allá de lo descrito en `evaluation.md`.
- Uso comercial permitido por Apache 2.0, sujeto a las condiciones de la licencia de la base Qwen3-4B-Instruct-2507.

## Enlaces

- Hugging Face: https://huggingface.co/jjyaoao/how-agentic-feya-memory-writer
- Repositorio del tutorial (experimento 5-5): https://github.com/jjyaoao/how-agentic/tree/main/code/chapter05/5-5_memory_writer
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Documentación de evaluación: `evaluation.md` en el repositorio del tutorial
- Metadatos de release: `release.json` en el repositorio del modelo
