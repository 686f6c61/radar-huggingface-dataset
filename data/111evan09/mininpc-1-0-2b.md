# 111evan09/MiniNPC-1.0-2B

## Resumen

MiniNPC-1.0-2B es un modelo de lenguaje de 1,88 mil millones de parámetros derivado por fine-tuning de Qwen/Qwen3.5-2B, publicado por el usuario 111evan09 el 2 de enero de 2027. Está diseñado específicamente para actuar como «cerebro» de NPC en motores de juego: recibe el estado del mundo, el historial de conversación y un menú de acciones disponibles, y devuelve una salida estructurada en cuatro etiquetas (razonamiento interno, acción, estado y diálogo) más un plan autónomo con replanificación ante eventos o fallos.

La versión 1.0 corresponde a la iteración v2 de la familia MiniNPC (denominada «Universal Open-KV & Natural Multi-Turn Conversational Edition») y sustituye al baseline v1 MiniNPC-0.9-2B-Planner. Su principal novedad es la compatibilidad con cinco formatos distintos de KV de estado de juego (incluido JSON con function calling) y la eliminación de plantillas robóticas en el diálogo, manteniendo la capacidad de planificación autónoma multipaso.

Es relevante porque propone un formato de salida estrictamente parseable por el motor a un tamaño de 2B, apto para despliegue en el borde (edge) con cuantización de unos 1,2 GB en Q4_K_M, y liberado bajo licencia Apache 2.0 junto con un dataset de entrenamiento de 100 000 muestras y 500 de test.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal de texto (clase `Qwen3_5ForCausalLM`, Qwen3.5), fine-tune de Qwen/Qwen3.5-2B |
| Parámetros totales | 1 881 825 088 (≈1,88 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible de forma oficial; se menciona Q4_K_M (~1,2 GB) como referencia de tamaño |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio de 3,8 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de texto de 1,88 B de parámetros, inicializado desde Qwen/Qwen3.5-2B y ajustado con formato nativo ChatML, compatible con `apply_chat_template` de Hugging Face, vLLM, Ollama y llama.cpp. No se trata de una arquitectura nueva ni de un MoE: es un fine-tuning del Qwen3.5-2B base, por lo que su longitud de contexto y demás rasgos arquitectónicos heredan los del modelo base, dato que no se detalla en la información disponible.

El entrenamiento se realizó sobre el dataset abierto MiniNPC-1.0-Dataset-100K (100 000 muestras de entrenamiento y 500 de holdout sin solapamiento). El autor lo describe como un dataset «seed-driven» en dos fases, que cubre 10 géneros de juego (estrategia ambientada en los Tres Reinos, fantasía y wuxia de mundo abierto, gestión/tycoon, romance/crianza, ciencia ficción y guerra, intriga de corte, supervivencia postapocalíptica, vida cotidiana en ciudad) y 5 estilos dinámicos de KV de estado: `[KV]`, `【手札】`, KV con dos puntos, KV compacto y JSON con function calling. No se indica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

Las innovaciones técnicas destacadas por el autor son tres: la salida estricta en cuatro etiquetas (`<reason>`, `<action>`, `<state>`, `<say>`) con un plan multipaso dentro de `<state>`; la replanificación inmediata ante «receipts» de fallo o eventos súbitos; y un mecanismo anti-suplantación que rechaza afirmaciones verbales contradictorias con los registros de inteligencia del entorno. También se menciona que la model card invoca etiquetas think del modelo base para explicar el fallo del baseline en el parseo estricto, pero el propio modelo se evalúa por la salida en cuatro etiquetas.

## Capacidades

- Generación de diálogo conversacional multi-turno en personaje, con una media de 144 caracteres por intervención y sin plantillas robóticas (0,0 % de tasa robótica en el conjunto de evaluación).
- Salida estructurada estricta en cuatro etiquetas: etiquetas `reason`, `action`, `state` y `say`, con un 100 % de tasa de parseo en 500 muestras de holdout.
- Planificación autónoma multipaso dentro del campo de estado, con fecha/plan, emoción y cambios de relación.
- Fidelidad al menú de acciones: el campo `<action>` se restringe a las opciones numeradas o nombradas proporcionadas por el motor, con un 100 % de fidelidad (432/432) y una media de 6,3 caracteres por acción.
- Modo de conversación pura sin acción (`<action>无</action>`), con 100 % de cumplimiento (62/62) en charla informal, evitando disparos falsos de acción.
- Compatibilidad con cinco formatos distintos de KV de estado simultáneamente, incluido JSON con `function_call()`.
- Replanificación ante eventos y receipts de fallo, y rechazo de mentiras verbales que contradicen los registros de inteligencia.
- Multilingüe limitado a chino y inglés.
- Compatible con tool calling vía el modo JSON + function_call() del KV dinámico.
- No dispone de visión, audio ni capacidades multimodales en esta versión (la multimodalidad está anunciada para la v3 futura).

## Casos de uso

- NPC conversacionales en juegos de rol y mundo abierto: el modelo mantiene diálogo multi-turno en personaje con trazas de personalidad («vivid persona, subtext») y consume el estado del mundo en formato KV, de modo que un aldeano recuerda su ocupación, su estado emocional y su relación con el jugador entre interacciones.
- Planificación de rutinas de PNJ en simuladores de vida y gestión: el campo de estado permite emitir una agenda multipaso (comer, trabajar, dormir, contabilizar) que el motor ejecuta y replanifica cuando el jugador interrumpe o un evento lo invalida.
- Programación de acciones determinista en estrategia y simulación de reinos: las acciones se emiten con 6,3 caracteres de media y estrictamente desde el menú de acciones del motor, lo que evita alucinaciones de acción y permite un parseo directo por la máquina de estados del juego.
- Sistemas de guardias o antagonistas con detección de mentiras: el ajuste anti-suplantación permite rechazar declaraciones del jugador que contradicen el registro de inteligencia del PNJ, útil en juegos de sigilo, investigación o intriga de corte.
- Agentes autónomos de bajo coste en el borde: con cuantización Q4_K_M (~1,2 GB) puede ejecutarse en la GPU de una consola portátil, un móvil de gama alta o un equipo sin GPU dedicada, manteniendo la latencia dentro del bucle de un motor de juego local.
- Chat de clientes virtuales para escenarios de roleplay y demostraciones de juegos interactivos: el formato JSON + function_call() permite integrar el modelo como backend conversacional en un prototipo web sin rediseñar el protocolo de estado del cliente.
- Investigación en datos sintéticos para agentes: el dataset público de 100 000 muestras y las métricas de parseo del modelo sirven como baseline reproducible para estudiar planificación y diálogo de agentes narrativos a pequeña escala.

## Benchmarks y rendimiento

Evaluación sobre 500 muestras de holdout sin solapamiento (decodificación recomendada: `max_new_tokens=1024`, `repetition_penalty=1.08`):

| Métrica | Qwen3.5-2B base | MiniNPC-1.0-2B (v2) |
|---|---|---|
| Parseo estricto de 4 etiquetas | 0,0 % (truncamiento por etiquetas think largas) | 100,0 % (500/500) |
| Completitud de 3 campos en `<state>` | 0,0 % | 100,0 % (500/500) |
| Fidelidad al menú de acciones | 0,0 % | 100,0 % (432/432) |
| Concisión de la acción (media de caracteres) | no disponible | 6,3 |
| Charla pura sin acción (`<action>无</action>`) | 0,0 % | 100,0 % (62/62) |
| Tasa de plantilla robótica en `<say>` | no disponible | 0,0 % (0/500) |
| Compatibilidad de KV entre 5 formatos | 0,0 % | 100,0 % / 100,0 % en los 5 |
| Juez LLM (escala 1-5, Qwen4-35B, n=160) | no disponible | 4,672 / 5,0 |

Desglose del juez LLM: naturalidad 4,744; diálogo 4,894; lógica 4,513; consistencia 4,537. No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, unos 3,8 GB de pesos, con aproximadamente 4 GB adicionales de margen para la KV cache dependiendo de la longitud de contexto (dato de contexto no disponible); en cuantización Q4_K_M, los pesos ocupan unos 1,2 GB y cabe holgadamente en GPU de 8 GB.
- GPU recomendadas: A100, H100 o L40S para servicio con concurrencia alta; RTX 4090 para inferencia de baja latencia en desarrollo; RTX 3060 12 GB, RTX 4070 o superiores para producción en el borde.
- Consumer GPU: sí, cabe en GPU de consumo desde 8 GB en cuantización de 4 bits, y en CPU con llama.cpp.
- Opciones de despliegue: vLLM, llama.cpp, Ollama (compatibilidad mencionada en la model card) y Hugging Face Transformers con `device_map="auto"`; el formato nativo ChatML permite usar `apply_chat_template` sin plantillas personalizadas.
- Latencia y throughput estimados: no disponibles; el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniNPC-1.0-2B (v2) | 1,88 B | no disponible | NPC estructurado + planificación, 5 formatos KV | Apache 2.0 | Hugging Face, 2 ene 2027 |
| MiniNPC-0.9-2B-Planner (v1) | 2 B (según nombre) | no disponible | Planificación estructurada de esquema fijo; 17/18 y 11/18 en gates | no disponible | Hugging Face |
| MiniNPC-0.9-0.8B-Planner (v1) | 0,8 B (según nombre) | no disponible | Planificación estructurada de esquema fijo, versión reducida | no disponible | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2 B (según nombre) | no disponible | LLM de propósito general; 0 % de parseo de 4 etiquetas | no disponible | Hugging Face |

No se dispone de benchmark convencional que permita comparar frente a otros modelos de 2B de propósito general; la única comparación publicada es la del propio modelo base en las métricas específicas de formato descritas más arriba.

## Limitaciones y advertencias

- En agendas diarias complejas de 6 a 7 pasos con solapamientos sutiles de franjas horarias, el modelo de 2B puede adelantar ligeramente la colocación de acciones secundarias como comer o descansar.
- En charla informal prolongada, el campo `<say>` puede incluir ocasionalmente un prefijo con el nombre del personaje o algún detalle improvisado leve.
- Riesgo de alucinación de acciones mitigado por la fidelidad al menú (100 % en evaluación), pero las etiquetas de estado emocional y de relación se generan libremente y no están validadas por una fuente externa.
- Cobertura lingüística limitada a chino e inglés; cualquier otro idioma queda fuera del entrenamiento declarado.
- El modelo está entrenado para un protocolo de prompt muy específico (system prompt en chino con las cuatro etiquetas); fuera de ese contrato de salida el comportamiento puede degradarse.
- Sesgos: no se documentan sesgos conocidos ni análisis de seguridad; la model card no reporta evaluaciones de sesgo, toxicidad o contenido dañino.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B y el dataset tienen sus propios términos que conviene verificar antes de producción.
- La versión es recién publicada (2 de enero de 2027, actualizada el mismo día, 0 descargas en el momento de la consulta), por lo que no hay evidencia de comunidad ni de despliegues en producción.
- El contexto máximo no está publicado: cualquier integración que requiera ventanas largas debe validarse empíricamente contra el comportamiento del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/111evan09/MiniNPC-1.0-2B
- README en chino: https://huggingface.co/111evan09/MiniNPC-1.0-2B/blob/main/README_zh.md
- Dataset: https://huggingface.co/datasets/111evan09/MiniNPC-1.0-Dataset-100K
- Repositorio GitHub: https://github.com/evanchen2695/MiniNPC
- Versión anterior v1: https://huggingface.co/111evan09/MiniNPC-0.9-2B-Planner
- Versión anterior v1 (0,8B): https://huggingface.co/111evan09/MiniNPC-0.9-0.8B-Planner
- Experimental 0,8B: https://huggingface.co/111evan09/Mini-NPC-0.8B-Experimental
- Experimental 119M: https://huggingface.co/111evan09/Mini-NPC-119M-Experimental
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
