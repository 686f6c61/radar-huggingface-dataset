# chirag070901/jirarl-qwen3-0.6b-rl-v5

## Resumen

`jirarl-qwen3-0.6b-rl-v5` es un adaptador LoRA entrenado mediante aprendizaje por refuerzo sobre el modelo base `Qwen/Qwen3-0.6B`, desarrollado por el usuario de Hugging Face `chirag070901`. Su proposito no es la generacion de texto generalista, sino la seleccion de la siguiente accion en una cola simulada de tickets de Jira: asignar, iniciar o resolver un ticket respetando prioridades, dependencias y tickets bloqueados. El adaptador se entrena a partir de un adaptador SFT previo (`jirarl-qwen3-0.6b-sft-v3`) dentro del entorno `jira-env-simulation`.

El modelo es relevante como ejemplo de RL aplicado a un dominio de agentes muy acotado sobre un modelo pequeno (0,6 mil millones de parametros), demostrando que un adaptador LoRA de bajo coste puede mejorar la tasa de finalizacion de episodios variados en un 7,4 % respecto a la version SFT. El proyecto lo senala como su modelo recomendado, aunque con la advertencia de que no mejora en el conjunto de pruebas mas dificil.

Se distribuye exclusivamente como pesos de adaptador PEFT (safetensors) y requiere cargar el modelo base en cuantizacion de 4 bits para reproducir el comportamiento observado en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3-0.6B) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-0.6B tiene 0,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Requiere carga del base en 4 bits (nf4 con double quant, segun el ejemplo de uso) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `Qwen/Qwen3-0.6B`, un transformer decoder-only de 0,6 mil millones de parametros. El adaptador en si es un LoRA entrenado con aprendizaje por refuerzo en el entorno `jira-env-simulation`, partiendo del adaptador SFT `jirarl-qwen3-0.6b-sft-v3`. La tarea concreta es elegir una accion JSON (`assign_ticket`, `start_work`, `resolve_ticket`, `change_priority`, `add_comment`) junto con sus argumentos, a partir del estado textual de la cola de tickets.

El entrenamiento consistio en 300 actualizaciones de 32 estados de cola cada una, ejecutadas en una unica GPU T4. Los estados provienen del propio juego del modelo; en cada uno, las acciones de asignar, iniciar y resolver se puntuan segun las reglas del entorno, y el entrenamiento incrementa la probabilidad de las acciones que obtienen recompensa completa. Se evaluo un checkpoint cada 50 actualizaciones sobre 200 episodios variados de validacion, con una tasa de finalizacion oscilante (70,0 % al inicio, luego 56,5 %, 73,5 %, 69,5 %, 72,5 %, 68,5 % y 73,5 %); se conservo el ultimo checkpoint. La configuracion esta en `training/rl_v5_config.json` del repositorio del proyecto.

## Capacidades

- Seleccion de la siguiente accion en una cola simulada de Jira, devolviendo un unico objeto JSON con `action` y `ticket_id`.
- Respeto de restricciones de flujo: propiedad, trabajo activo, prioridad, SLA y dependencias (tickets bloqueados).
- Argumentos especificos por accion: `assignee` para `assign_ticket`, `priority` y `reason` para `change_priority`, `comment` para `add_comment`.
- Generacion de texto en formato JSON estricto, sin markdown ni explicaciones, segun el prompt de sistema del ejemplo.
- No se documentan capacidades de razonamiento general, codigo, matematicas, vision, audio, tool calling generico ni agentes multi-paso fuera del entorno Jira simulado.

## Casos de uso

- Automatizacion de triaje en una cola de tickets simulada: el modelo recibe el estado textual de la cola y devuelve la siguiente accion JSON, integrable en un bucle de agente que aplica la accion y vuelve a consultar el estado. Es adecuado porque fue entrenado exactamente para esta tarea y formato.
- Evaluacion de politicas de RL para agentes: sirve como referencia reproducible para comparar SFT frente a RL en un dominio acotado, con metricas de finalizacion y movimientos repetidos ya publicadas.
- Prototipado de asistentes de flujo de trabajo: permite validar el diseno de prompts de sistema y esquemas JSON de acciones antes de trasladarlos a un modelo mayor o a datos reales.
- Investigacion sobre adaptadores LoRA de bajo coste: el entrenamiento completo cabe en una T4, lo que lo hace util para experimentos academicos o de aula sobre RL aplicado a agentes.
- Generacion de datos sinteticos de decisiones de workflow: el modelo puede producir trazas de acciones sobre colas simuladas para entrenar o evaluar otros sistemas.
- Pruebas de regresion de entornos: al ser determinista con `do_sample=False` y `max_new_tokens=40`, sirve para comprobar que cambios en el entorno o en el prompt no alteran las decisiones esperadas.

## Benchmarks y rendimiento

Resultados publicados en la model card (episodios identicos jugados una vez tras el entrenamiento; los episodios variados y dificiles no se usaron antes):

| Prueba final | SFT-v3 | RL v5 | Diferencia (intervalo 95 %) |
|---|---:|---:|---:|
| Travesias variadas completadas (1.000) | 69,1 % | 76,5 % | +7,4 puntos (+4,9 a +9,9) |
| Travesias variadas con movimiento repetido | 28,8 % | 17,9 % | -10,9 puntos (-13,7 a -8,3) |
| Suite mas dificil completada (280) | 77,1 % | 76,8 % | -0,4 puntos (-3,2 a +2,5) |
| Episodios originales completados (60) | 100 % | 100 % | ninguno |
| Episodios originales, retorno medio | 3,764 | 3,724 | -0,040 (-0,069 a -0,015) |

Los numeros en bruto estan en `evaluation/final_test.json` del repositorio del proyecto. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 0,6 mil millones de parametros; en 4 bits (nf4 con double quant) el peso ocupa del orden de 0,4-0,5 GB, mas el adaptador LoRA y las activaciones, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; el entrenamiento se realizo en una T4.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: `transformers` + `peft` + `bitsandbytes` (combinacion usada en el ejemplo de la model card). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La generacion del ejemplo usa `max_new_tokens=40` y `do_sample=False`, lo que sugiere respuestas muy cortas y baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jirarl-qwen3-0.6b-rl-v5 | Adaptador LoRA sobre Qwen3-0.6B (0,6 mil millones) | No disponible | 76,5 % en travesias variadas | No disponible | Hugging Face (adaptador PEFT) |
| jirarl-qwen3-0.6b-sft-v3 | Adaptador LoRA sobre Qwen3-0.6B (0,6 mil millones) | No disponible | 69,1 % en travesias variadas | No disponible | Hugging Face (adaptador PEFT) |
| Qwen/Qwen3-0.6B | 0,6 mil millones | No disponible en la informacion proporcionada | No evaluado en esta tarea | No disponible en la informacion proporcionada | Hugging Face (modelo base) |

No se dispone de datos de otros modelos comparables entrenados para esta tarea concreta.

## Limitaciones y advertencias

- Aprendio un unico flujo de trabajo simulado y no se ha probado con datos reales de Jira.
- Aproximadamente uno de cada cuatro episodios variados sigue fallando, a menudo por repetir un mismo movimiento.
- En la suite mas dificil es mas debil con formulaciones no familiares (16 de 40 episodios) y con todos los cambios combinados (8 de 40).
- Su retorno en los episodios originales es ligeramente inferior al de SFT-v3 (3,724 frente a 3,764), aunque completa todos y no comete errores de prioridad en ellos.
- Requiere cargar el modelo base en 4 bits para reproducir el comportamiento de entrenamiento; con pesos en precision completa el adaptador SFT eligio acciones distintas en una comprobacion anterior.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas soportados no disponibles; el prompt de ejemplo esta en ingles.
- La salida esperada es un unico objeto JSON sin markdown ni explicaciones; fuera de ese formato el comportamiento no esta documentado.
- Riesgo de alucinacion en la generacion de argumentos (por ejemplo, `assignee` o `comment`) no evaluado de forma independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/chirag070901/jirarl-qwen3-0.6b-rl-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Adaptador SFT previo: https://huggingface.co/chirag070901/jirarl-qwen3-0.6b-sft-v3
- Entorno de simulacion: https://github.com/git-chirag/jira-env-simulation
