# mcemri/commenv-task-wiki-untrained-start-seed3

## Resumen

`mcemri/commenv-task-wiki-untrained-start-seed3` es un checkpoint de investigación publicado por el autor independiente mcemri (Mert Cemri), no un modelo de producción. Se trata de Qwen3-4B afinado mediante aprendizaje por refuerzo (GRPO) durante 30 pasos para operar como un equipo de tres agentes que colaboran en la búsqueda de respuestas sobre Wikipedia. Cada una de las tres copias del modelo solo puede consultar un tercio distinto de una colección de párrafos de Wikipedia, de modo que las dos piezas de evidencia necesarias para responder una pregunta de HotpotQA residen en tercios diferentes y los agentes deben comunicarse para resolverla.

El modelo parte de Qwen3-4B (licencia Apache-2.0) y se entrena desde el estado no entrenado, con una semilla aleatoria concreta (`trainer.seed=44`), lo que lo convierte en la tercera réplica de un mismo experimento (las semillas primera y segunda obtuvieron 43% y 46% de acierto respectivamente). El checkpoint presentado corresponde al paso 30 de entrenamiento y alcanza un 43% de acierto en equipo, frente al 36% inicial, sobre 600 preguntas reservadas y 66.581 párrafos.

Su relevancia es fundamentalmente metodológica: sirve para estudiar dinámicas de comunicación multiagente, protocolos de colaboración emergentes y estabilidad de resultados bajo RL con distintas semillas. No está pensado para uso comercial ni para despliegue en producción, y su repo incluye tanto los pesos en formato Transformers como el checkpoint completo del entrenador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B) |
| Parametros totales | 4 mil millones (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B, sin confirmar en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carpeta `export/global_step_30/policy`, 8,8 GB) y checkpoint del entrenador en `ckpt/global_step_30` (22,5 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen3-4B, un transformer decoder-only de 4 mil millones de parámetros. El entrenamiento se realiza con GRPO (Group Relative Policy Optimization) durante 30 pasos, partiendo del modelo base sin entrenamiento previo en la tarea y con semilla `trainer.seed=44`. El entorno de entrenamiento es un escenario multiagente de comunicación: tres copias del modelo reciben una pregunta de HotpotQA y cada una dispone de acceso a un tercio distinto de una colección de 66.581 párrafos de Wikipedia, con tres búsquedas y tres coincidencias por agente. Las dos evidencias necesarias para responder están repartidas entre tercios, lo que obliga a los agentes a intercambiar información para llegar a la respuesta correcta.

La innovación técnica principal no reside en la arquitectura, sino en el entorno de comunicación y en el protocolo de recompensa: el modelo aprende a coordinar búsquedas y mensajes entre agentes bajo una recompensa basada en el acierto final del equipo. El repo incluye los pesos exportados en formato Transformers y el checkpoint del entrenador para poder continuar el entrenamiento; no se incluye el archivo `trainer_state.pt`. No se especifican en la model card el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento sobre preguntas de dominio abierto (HotpotQA).
- Búsqueda y selección de evidencia dentro de un subconjunto restringido de párrafos de Wikipedia.
- Comunicación multiagente: intercambio de mensajes entre tres copias del modelo para combinar evidencias repartidas.
- Planificación de búsquedas multi-paso dentro del límite de tres búsquedas y tres coincidencias por agente.
- Colaboración bajo información parcial: cada agente solo ve un tercio de la colección.
- Capacidad de operar como agente único con acceso completo a la colección (evaluada en la model card: 43% antes y 46% después del entrenamiento).
- Soporte de tool calling / function calling: no disponible explícitamente en la model card (las búsquedas se gestionan dentro del entorno de entrenamiento).
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en sistemas multiagente: el checkpoint permite reproducir y analizar cómo evoluciona la comunicación entre tres agentes bajo RL, comparando las tres semillas publicadas (43%, 46% y 43% de acierto).
- Estudio de estabilidad de RL: al ser la tercera réplica de un mismo experimento, sirve para medir la varianza entre semillas y la robustez del protocolo de entrenamiento.
- Evaluación de protocolos de comunicación: los registros de conversaciones puntuadas incluidos en el repositorio de GitHub permiten analizar qué mensajes emergen y cómo se coordinan los agentes.
- Benchmark de colaboración bajo información parcial: útil como referencia para comparar entornos multiagente propios frente al escenario de tres tercios de Wikipedia.
- Reproducción académica: el checkpoint del entrenador (22,5 GB) permite continuar el entrenamiento desde el paso 30 y extender el número de pasos o modificar la recompensa.
- Estudio de agentes de búsqueda con presupuesto limitado: el modelo aprende a decidir qué consultas lanzar con solo tres búsquedas y tres coincidencias por agente, un escenario realista en sistemas con cuotas de API.
- Base para experimentos de destilación o inicialización: al ser un fine-tune de Qwen3-4B, puede servir como punto de partida para otras tareas de colaboración.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son los del entorno HotpotQA descrito, sobre 600 preguntas reservadas y 66.581 párrafos:

| Configuracion | Acierto antes del entrenamiento | Acierto tras 30 pasos |
|---|---|---|
| Tres agentes en equipo (semilla 3, este checkpoint) | 36% | 43% |
| Tres agentes en equipo (semilla 1) | no disponible | 43% |
| Tres agentes en equipo (semilla 2) | no disponible | 46% |
| Un solo agente con acceso completo a la coleccion | 43% | 46% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan 8,8 GB, por lo que en precisión nativa (bf16/fp16) se necesitan aproximadamente 9-10 GB de VRAM solo para los pesos, más overhead de activaciones y caché KV.
- Cuantización: no se publican versiones GGUF ni cuantizadas; sería necesario generarlas a partir de los safetensors. En 4 bits (Q4) el modelo cabría en torno a 3-4 GB, aunque no está verificado para este checkpoint.
- GPU recomendadas: para bf16, una RTX 4090 (24 GB), A100 (40/80 GB) o H100 (80 GB) son suficientes; una RTX 3090 (24 GB) también podría alojarlo.
- Consumer GPU: sí, cabe en GPUs de 12 GB o más en bf16 y en GPUs de 8 GB si se cuantiza a 4 bits (no verificado).
- Opciones de despliegue: Transformers (carga documentada en la model card con `subfolder="export/global_step_30/policy"`), vLLM, TGI y llama.cpp/Ollama previa conversión a GGUF (no se proporcionan estos formatos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mcemri/commenv-task-wiki-untrained-start-seed3 | 4B | no disponible | 43% en equipo (semilla 3) | Apache-2.0 | Hugging Face |
| mcemri/commenv-task-wiki-untrained-start (semilla 1) | 4B | no disponible | 43% en equipo | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | 4B | no disponible | 36% en equipo sin entrenar | Apache-2.0 | Hugging Face |

No se dispone de comparaciones con otros modelos multiagente de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación, no un producto: el autor lo declara explícitamente como resultado experimental, sin garantías de calidad ni soporte.
- Rendimiento limitado: 43% de acierto en equipo sobre HotpotQA, por debajo del 46% de la semilla 2 y del 46% del modo de agente único tras el entrenamiento.
- Alta varianza entre semillas: los resultados oscilan entre 36% y 46% según la semilla, lo que indica sensibilidad al azar del entrenamiento.
- Entrenamiento muy corto: solo 30 pasos de GRPO, insuficiente para un ajuste robusto.
- Dominio restringido: entrenado exclusivamente para el escenario de tres tercios de Wikipedia con HotpotQA; no se espera generalización a otras tareas.
- Riesgo de alucinación: no evaluado en la model card; el modelo puede generar respuestas plausibles sin respaldo en la evidencia recuperada.
- Idiomas: no declarados; no se garantiza un comportamiento multilingüe correcto.
- Contexto: no se especifica la longitud de contexto efectiva del checkpoint.
- Licencia Apache-2.0: permite uso comercial, pero al ser un checkpoint de investigación no se recomienda su despliegue en producción.
- Archivo `trainer_state.pt` no incluido: la reanudación exacta del entrenamiento puede requerir reconstruir parte del estado.
- Repositorio de 33 GB: el checkpoint del entrenador (22,5 GB) es innecesario para inferencia y conviene descargar solo la carpeta `export/global_step_30/policy`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcemri/commenv-task-wiki-untrained-start-seed3
- Modelo de la primera semilla: https://huggingface.co/mcemri/commenv-task-wiki-untrained-start
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio de código, resultados y conversaciones puntuadas (carpeta `marl`): https://github.com/mert-cemri/mas_research
