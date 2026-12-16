# mcemri/commenv-task-wiki-untrained-start

## Resumen

`mcemri/commenv-task-wiki-untrained-start` es un conjunto de checkpoints de investigación publicados por el usuario mcemri, consistentes en Qwen3-4B ajustado mediante aprendizaje por refuerzo (GRPO) para una tarea de búsqueda colaborativa sobre Wikipedia. Tres copias del modelo responden conjuntamente una pregunta de HotpotQA, cada una con acceso a una tercera parte distinta de una colección de párrafos, comunicándose a través de un tablero compartido durante hasta seis turnos.

El modelo parte de Qwen3-4B sin entrenamiento previo en la tarea ("untrained-start") y se entrena durante 30 pasos (ampliado después hasta 60) con 32 preguntas por paso reproducidas 8 veces cada una, lo que supone 960 preguntas de entrenamiento de las 9.000 disponibles en el split de entrenamiento de HotpotQA. La relevancia es metodológica: sirve como banco de pruebas para estudiar comunicación emergente entre agentes y el efecto del RL en tareas multiagente con información distribuida.

El repositorio ocupa 101,2 GB e incluye pesos exportados en formato Transformers (8,8 GB por checkpoint) y checkpoints del entrenador con estado del optimizador (22,5 GB en 4 shards). No es un producto final sino material de investigación reproducible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) |
| Parámetros totales | 4B (heredados del modelo base Qwen3-4B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible (solo safetensors en fp/bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers) y checkpoints del entrenador en 4 shards |
| Modelo base | Qwen/Qwen3-4B |
| Pipeline | reinforcement-learning |
| Tamaño del repo | 101,2 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen3-4B, un transformer decoder-only de 4.000 millones de parámetros. El entrenamiento se realiza con GRPO (Group Relative Policy Optimization) sobre una tarea multiagente: tres instancias del modelo cooperan para responder preguntas de HotpotQA, cada una con acceso restringido a un tercio de la colección de párrafos de Wikipedia (tres búsquedas de tres coincidencias cada una). Las dos evidencias necesarias para responder están siempre en particiones distintas, lo que obliga a la comunicación. Los agentes intercambian mensajes en un tablero compartido durante hasta seis turnos y cada uno debe emitir la respuesta final.

El entrenamiento usa 9.000 preguntas del split de entrenamiento de HotpotQA sobre 102.301 párrafos; cada paso consume 32 preguntas jugadas 8 veces, de modo que 30 pasos emplean 960 preguntas. La evaluación se realiza sobre 600 preguntas reservadas con 66.581 párrafos. La ampliación a 60 pasos se hizo sobre los mismos datos de entrenamiento. No se menciona RLHF, DPO ni datos adicionales fuera de HotpotQA.

## Capacidades

- Generación de texto y razonamiento sobre preguntas de HotpotQA (multi-hop QA).
- Búsqueda restringida sobre un subconjunto de párrafos de Wikipedia (tres búsquedas, tres coincidencias por búsqueda).
- Comunicación multiagente mediante un tablero compartido con hasta seis turnos.
- Emisión de respuesta final individual por parte de cada uno de los tres agentes.
- Coordinación para cubrir evidencias repartidas entre particiones distintas del corpus.
- Capacidades generales heredadas de Qwen3-4B (no documentadas en la model card).
- No se documenta soporte de tool calling, agentes genéricos, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en comunicación emergente entre agentes: el checkpoint permite reproducir experimentos de RL multiagente donde tres políticas aprenden a compartir información parcialmente observable a través de un canal limitado.
- Estudio de escalado de pasos de RL: el repositorio incluye checkpoints en los pasos 30, 40, 50 y 60, lo que permite analizar curvas de aprendizaje y saturación del entrenamiento.
- Benchmark de QA multi-hop distribuido: sirve para comparar estrategias de reparto de corpus (particiones) frente a un agente único con acceso completo (43% frente a 36% antes del entrenamiento, 50,2% frente a 45,7% tras 60 pasos).
- Evaluación de generalización fuera de dominio: los resultados sobre LitSearch (28% antes y después) permiten estudiar si el RL sobre HotpotQA transfiere a otros dominios de búsqueda académica.
- Línea base para ablaciones de arquitectura de comunicación: al partir de un modelo "untrained-start", se puede comparar con variantes entrenadas con otros canales, número de turnos o tamaños de partición.
- Reproducción de experimentos de GRPO: los checkpoints del entrenador (22,5 GB con estado del optimizador) permiten continuar el entrenamiento y validar resultados de forma independiente.

## Benchmarks y rendimiento

Datos publicados en la model card sobre 600 preguntas reservadas de HotpotQA (66.581 párrafos):

| Métrica | Antes del entrenamiento | Paso 30 | Paso 60 |
|---|---|---|---|
| Agentes correctos (equipo) | 36% | 43% (+7,3 pp; IC 95%: 4,6-10,1) | 45,7% (+2,4 pp frente a paso 30; IC 95%: -0,2 a 5,1) |
| Equipos con los tres agentes correctos | 28% | 37% | 40,3% (36,5% en paso 30) |
| Ambas evidencias recuperadas en búsqueda | 52% | 70% | No disponible |
| Agente único con corpus completo | 43% | 48,3% | 50,2% |
| LitSearch (fuera de dominio) | 28% | 28% | No disponible |

Promedio sobre tres semillas: los 30 pasos adicionales aportan 2,2 puntos como equipo (IC 95%: 0,5-3,9); el equipo se mantiene unos 4 puntos por debajo del agente único con acceso completo.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 8-9 GB para un checkpoint de 4B (los pesos exportados ocupan 8,8 GB).
- VRAM estimada en cuantización de 8 bits: unos 4-5 GB; en 4 bits: unos 2,5-3 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 para entrenamiento o inferencia cómoda; RTX 3090/4080 suficiente para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 3090, 4080, 4090 y tarjetas con 12 GB o más en bf16; con cuantización 4 bits cabe en GPUs de 8 GB.
- Despliegue: Transformers (`AutoModelForCausalLM`) con `subfolder` apuntando a `export/global_step_30/policy` (o 40/50/60); compatible con vLLM y TGI al ser un modelo Qwen3 estándar; llama.cpp/Ollama requerirían conversión a GGUF, no incluida en el repo.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repo completo ocupa 101,2 GB; solo el checkpoint de inferencia de un paso son 8,8 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mcemri/commenv-task-wiki-untrained-start | 4B | No disponible | QA multi-hop multiagente con RL | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B | 4B | No disponible | Modelo base generalista | Apache-2.0 | Hugging Face (ampliamente usado) |
| Qwen3-4B con acceso completo al corpus (mismo repo) | 4B | No disponible | Agente único de búsqueda | Apache-2.0 | Incluido en el mismo experimento |

No se han identificado en la información proporcionada otros modelos comparables de RL multiagente sobre HotpotQA con partición del corpus.

## Limitaciones y advertencias

- Checkpoints de investigación, no un producto: el propio autor indica explícitamente que no están pensados para uso en producción.
- Rendimiento modesto: 45,7% de agentes correctos en equipo tras 60 pasos frente a 50,2% de un agente único con acceso completo; el equipo queda unos 4 puntos por debajo.
- Sin generalización fuera de dominio: en LitSearch el resultado es 28% antes y después del entrenamiento, sin mejora.
- Sesgos heredados de Qwen3-4B y del corpus de HotpotQA/Wikipedia, no cuantificados en la información disponible.
- Riesgo de alucinación no evaluado específicamente; la tarea exige recuperar evidencias, pero no se reportan tasas de respuestas incorrectas con evidencia válida.
- Idiomas soportados no documentados; el entrenamiento se realiza sobre HotpotQA, predominantemente en inglés.
- Contexto máximo no documentado en la model card.
- El repo incluye checkpoints del entrenador (22,5 GB por paso) que no son necesarios para inferencia; descargar el repo completo supone 101,2 GB.
- No se incluye `trainer_state.pt` en el repositorio, lo que puede dificultar la reanudación exacta del entrenamiento.
- Licencia Apache-2.0 permite uso comercial del modelo base, pero el autor no garantiza idoneidad para aplicaciones reales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mcemri/commenv-task-wiki-untrained-start
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- No se han encontrado en la información proporcionada papers, blogs, repositorios de código ni demos adicionales asociados a este modelo.
