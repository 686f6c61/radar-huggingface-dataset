# HariXsumathi/switchboard-2b

## Resumen

Switchboard 2B es un modelo de lenguaje de 2.000 millones de parámetros derivado de Qwen/Qwen3.5-2B mediante adaptadores LoRA, desarrollado por el usuario HariXsumathi. Su propósito es ejecutar tareas de atención al cliente automatizada: leer una conversación con un cliente y decidir la siguiente acción en el sistema de la tienda, replicando el comportamiento de agentes humanos. Se distribuye como adaptadores PEFT sobre el modelo base y como cuantización GGUF lista para usar en local.

El modelo incluye dos adaptadores diferenciados: `chats`, entrenado con 4.000 conversaciones de soporte del conjunto ABCD para predecir la acción y sus detalles, y `agent`, entrenado con 698 conversaciones resueltas de τ²-bench y tareas inventadas para gestionar conversaciones completas con herramientas. El adaptador `chats` reporta un 87,6 % de acierto en la acción correcta y un 83,3 % en acción y detalles sobre 1.004 conversaciones no vistas, superando a GPT-6 Luna con few-shot en la misma tarea.

Su relevancia radica en que demuestra que un modelo de 2B con LoRA específico puede superar a modelos mucho mayores en una tarea vertical concreta, con un peso de 1,3 GB en Q4_K_M y latencia inferior a un segundo en un MacBook M4, lo que lo hace viable para despliegue en local o en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-2B) con adaptadores LoRA |
| Parametros totales | 2B (modelo base); adaptadores LoRA: rango 32 (`chats`) y rango 64 (`agent`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 16.384 tokens en el ejemplo de llama-server (`-c 16384`); no se especifica el máximo del modelo base |
| Tipos de cuantizacion | GGUF Q4_K_M (1,3 GB); adaptadores PEFT en safetensors |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parámetros, y se especializa mediante LoRA sobre todas las capas lineales. El adaptador `chats` usa rango 32, learning rate 2e-4, 500 pasos con 8 textos por paso, una pasada sobre 4.000 conversaciones (9,5 millones de tokens) del conjunto ABCD, con pérdida que baja de 0,16 a 0,04; se entrenó en 20 minutos en una A100-SXM4-80GB. El adaptador `agent` usa rango 64, 350 pasos con 4 textos por paso, dos pasadas sobre 697 conversaciones (7,4 millones de tokens) de τ²-bench y tareas inventadas, con pérdida de 0,22 a 0,09 y 35 minutos de entrenamiento en la misma GPU.

Solo se computa la pérdida sobre las palabras del agente; la política, el cliente y las respuestas de las herramientas se usan como contexto. El adaptador `chats` se distribuye además fusionado y cuantizado a Q4_K_M para llama.cpp, Ollama y LM Studio. La model card indica usar `enable_thinking=False` y temperatura 0 para `chats`, y menciona etiquetas think del modelo base como algo que debe desactivarse en esta aplicación.

## Capacidades

- Generación de texto orientada a la predicción de acciones en sistemas de soporte (tool calling).
- Predicción de la acción y de sus detalles (parámetros) a partir de una conversación de cliente.
- Gestión de conversaciones completas con herramientas siguiendo una política escrita (adaptador `agent`).
- Soporte de function calling y agentes multi-paso en el dominio de atención al cliente.
- Capacidad multilingüe limitada al inglés.
- Modo de razonamiento del modelo base (etiquetas think) desactivable mediante `enable_thinking=False`.
- Ejecución local en CPU/GPU de consumo mediante GGUF y llama.cpp.

## Casos de uso

- Atención al cliente automatizada en comercio electrónico: el adaptador `chats` lee el historial de la conversación y predice la siguiente acción del sistema (reembolso, cambio de dirección, consulta de pedido) con sus parámetros, replicando el flujo de un agente humano; su ventana de hasta 16.384 tokens permite manejar hilos largos con múltiples interacciones.
- Enrutamiento de tickets y extracción de intención: a partir de un chat entrante, el modelo determina la acción a ejecutar y los detalles asociados, lo que permite clasificar y dirigir tickets en un sistema de helpdesk sin intervención humana.
- Agente conversacional con herramientas en banca o aerolíneas: el adaptador `agent` puede gestionar conversaciones multi-turno con tool calling siguiendo una política escrita, adecuado para flujos de τ²-bench en retail, aerolíneas y telefonía.
- Asistente de agente humano en tiempo real: el modelo sugiere la siguiente acción al operador en menos de un segundo en un MacBook M4, lo que permite integrarlo como copiloto en una interfaz de atención al cliente.
- Despliegue en local o en el borde: con 1,3 GB en Q4_K_M y llama-server con `--jinja -c 16384`, puede ejecutarse en portátiles y equipos sin GPU dedicada para prototipos o entornos con requisitos de privacidad de datos.
- Evaluación y calibración de confianza: el modelo reporta una probabilidad de su propia respuesta que, con umbral 0,777, permite identificar el 66 % de las acciones con un 94 % de acierto, útil para decidir cuándo escalar a un humano.
- Personalización por empresa: al ser adaptadores LoRA sobre el mismo modelo base, se pueden entrenar adaptadores específicos por tienda o dominio sin duplicar el modelo completo.

## Benchmarks y rendimiento

**Adaptador `chats` — 1.004 conversaciones no vistas, 3.608 acciones (intervalos de confianza al 95 %):**

| Modelo | Acción correcta | Acción y detalles correctos |
|---|---:|---:|
| 2B sin entrenar | 34,6 % (33-36 %) | 14,3 % (13-15 %) |
| 4B sin entrenar | 62,3 % (60-64 %) | 44,4 % (43-46 %) |
| GPT-6 Luna, 300 chats | 79,1 % (76-82 %) | 64,3 % (61-68 %) |
| GPT-6 Luna, 12 ejemplos, 600 chats | 80,0 % (77-83 %) | 72,0 % (69-75 %) |
| **2B entrenado** | **87,6 % (86-89 %)** | **83,3 % (81-85 %)** |
| 2B entrenado, 1,3 GB en MacBook, 300 chats | 89,6 % (87-92 %) | 84,5 % (81-88 %) |

Diferencias en acción y detalles: 2B entrenado frente a 2B sin entrenar, +69,0 puntos (+67,0 a +70,9); frente a GPT-6 Luna con 12 ejemplos, +12,2 puntos (+10,5 a +13,9); la versión Q4_K_M en MacBook frente a 2B entrenado, -0,1 puntos (-0,9 a +0,7).

**Adaptador `agent` — 100 tareas inventadas de 2 a 4 peticiones (intervalos al 95 %):**

| Modelo | Resueltas | Retail | Aerolínea | Tool calls válidas |
|---|---:|---:|---:|---:|
| 2B sin entrenar | 43,0 % (33-53 %) | 25 % | 75 % | 100,0 % |
| 2B entrenado | 52,0 % (42-62 %) | 42 % | 69 % | 100,0 % |
| GPT-6 Luna | 65,0 % (55-74 %) | 56 % | 81 % | 100,0 % |

Diferencias: 2B entrenado frente a 2B sin entrenar, +9,0 puntos (-2,0 a +20,0); frente a GPT-6 Luna, -13,0 puntos (-25,0 a -1,0). La propia model card señala que la mejora del adaptador `agent` no es estadísticamente concluyente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB para la versión GGUF Q4_K_M; el modelo base Qwen3.5-2B en precisión completa (bf16) ronda los 4 GB de pesos, más overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el modelo base sin cuantizar; la cuantización Q4_K_M cabe en GPUs integradas y en Apple Silicon.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y en MacBook M4 (menos de un segundo por respuesta según la model card).
- Opciones de despliegue: llama.cpp, llama-server (`--jinja -c 16384`), Ollama, LM Studio y PEFT + transformers para los adaptadores sin cuantizar.
- Latencia y throughput: menos de un segundo por respuesta en MacBook M4 con Q4_K_M; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado en chats (acción y detalles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Switchboard 2B (`chats`) | 2B + LoRA | hasta 16.384 tokens (config. ejemplo) | 83,3 % (81-85 %) | Apache 2.0 | Hugging Face, GGUF Q4_K_M |
| Qwen/Qwen3.5-2B sin entrenar | 2B | no disponible | 14,3 % (13-15 %) | Apache 2.0 | Hugging Face |
| Modelo 4B sin entrenar | 4B | no disponible | 44,4 % (43-46 %) | no disponible | no disponible |
| GPT-6 Luna (12 ejemplos) | no disponible | no disponible | 72,0 % (69-75 %) | propietaria | API |

En la tarea de agentes (τ²-bench), Switchboard 2B con adaptador `agent` obtiene 52,0 % de tareas resueltas frente a 43,0 % del 2B sin entrenar y 65,0 % de GPT-6 Luna.

## Limitaciones y advertencias

- El adaptador `chats` está especializado en el libro de reglas y hábitos de una única tienda; para otra empresa es necesario reentrenarlo con sus propias conversaciones.
- Los clientes de las conversaciones de ABCD eran personas remuneradas que simulaban ser clientes: el lenguaje es real, pero los problemas fueron asignados.
- El adaptador `agent` se entrenó y evaluó en inglés y en los dominios de retail, aerolínea y telefonía de τ²-bench; la mejora sobre el modelo sin entrenar no es estadísticamente significativa.
- Riesgo de alucinación y errores en la predicción de acciones: la model card advierte explícitamente de no permitir que el modelo modifique pedidos reales sin verificación.
- Solo soporta inglés; no hay datos de rendimiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del conjunto ABCD y de τ²-bench usados en el entrenamiento.
- El modelo base Qwen3.5-2B tiene modo de razonamiento (etiquetas think) que debe desactivarse con `enable_thinking=False` para el uso previsto.
- No se han publicado datos de sesgos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HariXsumathi/switchboard-2b
- Dataset de práctica: https://huggingface.co/datasets/HariXsumathi/switchboard-practice
- Repositorio del proyecto: https://github.com/HXRIkumar/switchboard
- Documentación de entrenamiento: https://github.com/HXRIkumar/switchboard/blob/main/docs/TRAINING.md
- Código de evaluación (humans.py): https://github.com/HXRIkumar/switchboard/blob/main/bench/src/switchboard_bench/humans.py
- Dataset ABCD: https://github.com/asappresearch/abcd
- Benchmark τ²-bench: https://github.com/sierra-research/tau2-bench
