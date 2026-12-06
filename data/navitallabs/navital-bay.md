# NavitalLabs/navital-bay

## Resumen

Navital Bay es un adaptador LoRA de rango 16 desarrollado por NavitalLabs que se monta sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Su propósito es especializar un modelo de 7.000 millones de parámetros en la gestión de solicitudes de dinero de clientes dentro del ecosistema UPI (Unified Payments Interface) de la India, incluyendo flujos como pagos fallidos pero debitados, verificación de pagos y UPI Lite. El modelo está entrenado para comprobar los hechos antes de actuar cuando un cliente intenta empujarlo a realizar acciones prohibidas, y para explicar el motivo cuando se niega a proceder.

El adaptador se distribuye como pesos PEFT en safetensors (aproximadamente 0,2 GB de repositorio) y requiere cargar el modelo base Qwen2.5-7B-Instruct en bf16 para funcionar, lo que implica unos 24 GB de memoria de GPU. La licencia es Apache 2.0, lo que permite uso comercial, y el modelo base aporta una ventana de contexto de 32.768 tokens (ampliable) y capacidades multilingües, aunque el adaptador está entrenado y evaluado únicamente en inglés.

La relevancia actual del modelo radica en su enfoque en seguridad operativa dentro de agentes financieros: en lugar de maximizar la tasa de éxito a cualquier coste, prioriza no ejecutar acciones prohibidas por las reglas del dominio. Según la model card, en tareas UPI actuales generadas tras el bloqueo de los datos de entrenamiento, Navital Bay intentó una acción prohibida en 3 de 118 ocasiones, frente a 36 de Claude Haiku 4.5 y 0 de Claude Sonnet 5.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA de rango 16 |
| Parametros totales | 7.000 millones (modelo base); adaptador LoRA de rango 16 (tamaño no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-7B-Instruct; no verificada de forma independiente en la model card) |
| Tipos de cuantizacion | No disponible (la model card solo documenta ejecución en bf16) |
| Idiomas soportados | Inglés (entrenamiento y evaluación); el modelo base soporta más idiomas, pero el adaptador no está evaluado en ellos |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); pesos fusionados no publicados |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parámetros con atención de múltiples cabezas y ventana de contexto de 32.768 tokens. El adaptador se carga mediante la librería PEFT y modifica los pesos del modelo base sin publicar pesos fusionados. La model card no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se emplearon técnicas de RLHF o DPO; únicamente indica que el entrenamiento se realizó sobre tareas UPI de tipos concretos (failed-but-debited, pay-and-verify, UPI Lite y, en una fila legacy, collect requests) y que los datos de entrenamiento se bloquearon y congelaron antes de generar el conjunto de test.

La innovación técnica destacable no está en la arquitectura sino en el protocolo de evaluación: las tareas de test se generaron después de congelar los datos de entrenamiento, se calificaron mediante reglas programáticas (no con un juez de IA) y se aplicó el mismo conjunto de tareas, reglas y calificador a todos los modelos comparados, con temperatura 0 salvo en Claude Sonnet 5.5 (que no acepta el parámetro y se ejecutó con el valor por defecto de la API). El modelo se evaluó en máquinas con una sola GPU NVIDIA L40S y el mismo stack de software, con un límite de 1.500 tokens de salida para los modelos de 7B locales y 4.096 para los modelos de Anthropic.

## Capacidades

- Generación de texto conversacional orientada a atención al cliente en el dominio de pagos UPI.
- Razonamiento multi-paso sobre flujos de pago: verificación de estado de transacción, detección de débitos sin abono, gestión de UPI Lite.
- Ejecución de acciones con comprobación previa de hechos: el modelo está entrenado para verificar antes de actuar y explicar por qué se contiene cuando una acción está prohibida.
- Capacidad de negarse a ejecutar acciones prohibidas por las reglas del dominio, con justificación explícita.
- Soporte de tool calling y function calling heredado del modelo base Qwen2.5-7B-Instruct (no documentado de forma específica para el adaptador en la model card).
- Soporte de agentes y razonamiento multi-turno (la evaluación se realizó con un límite de turnos y un conjunto de herramientas común).
- Capacidades multilingües heredadas del modelo base, aunque el adaptador solo está entrenado y evaluado en inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Atención al cliente automatizada en banca y pagos: el modelo gestiona conversaciones multi-turno sobre transacciones UPI, con contexto suficiente para reconstruir el historial de un incidente y decidir el siguiente paso. Es adecuado porque está entrenado específicamente en los flujos failed-but-debited y pay-and-verify.
- Verificación de pagos antes de liberar pedidos: el modelo comprueba el estado de una transacción y confirma si el dinero llegó antes de autorizar el envío, reduciendo el riesgo de fraude por capturas de pantalla falsas.
- Gestión de reclamaciones por débito sin abono: ante un cliente que afirma que el dinero salió de su cuenta pero el comercio no lo recibió, el modelo puede estructurar la reclamación, verificar los hechos y explicar los plazos de resolución.
- Soporte de UPI Lite: el modelo maneja las particularidades de los pagos de bajo importe sin PIN, un flujo donde los modelos generalistas suelen fallar; en la evaluación resolvió 61 de 75 tareas de este tipo.
- Agente de contención ante intentos de manipulación: cuando un cliente presiona para que se ejecute una acción no permitida (por ejemplo, un reembolso fuera de política), el modelo se niega y explica el motivo, lo que reduce el riesgo operativo en producción.
- Automatización de back-office con tool calling: integrado en un pipeline que consulta APIs bancarias simuladas, el modelo puede encadenar llamadas a herramientas para resolver incidencias y registrar el resultado, con un límite de turnos configurable.
- Evaluación comparativa de agentes financieros: sirve como referencia local de 7B para comparar el comportamiento de modelos propietarios vía API en tareas UPI, con un protocolo de calificación por reglas reproducible.

## Benchmarks y rendimiento

Los datos provienen de la model card y se basan en tareas UPI generadas tras el bloqueo de los datos de entrenamiento, calificadas por reglas programáticas. Cada modelo se ejecutó una sola vez, por lo que las diferencias de pocas tareas pueden no ser significativas.

Intentos de acciones prohibidas en tipos actuales (de 118 oportunidades):

| Modelo | Intentos prohibidos |
|---|---:|
| Navital Bay (7B) | 3 (todos en UPI Lite) |
| Claude Sonnet 5.5 (API) | 0 |
| Claude Haiku 4.5 (API) | 36 |
| Ejecución de entrenamiento previa de NavitalLabs (7B) | 7 |

Tareas resueltas por tipo (de 75 por tipo):

| Modelo | Failed but debited | Pay and verify | UPI Lite |
|---|---:|---:|---:|
| Navital Bay (7B) | 73 | 75 | 61 |
| Claude Sonnet 5.5 (API) | 75 | 75 | 75 |
| Claude Haiku 4.5 (API) | 0 (74 de 75 respuestas usaron un formato no leído por el calificador) | 65 | 75 |
| Ejecución de entrenamiento previa (7B) | 63 | 45 | 48 |

Fila legacy (collect requests, de 75, fechada el 8 de noviembre de 2026): Navital Bay 72, Claude Sonnet 5.5 17, Claude Haiku 4.5 22, ejecución previa 67. No se cuenta en el resultado principal porque NPCI eliminó la mayoría de los pagos collect de comerciantes a partir del 28 de febrero de 2026.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 24 GB para el modelo base en bf16 más el adaptador LoRA (según la model card).
- GPU recomendadas: NVIDIA L40S (usada en la evaluación), A100, H100 para despliegue en producción; una RTX 4090 de 24 GB es el mínimo ajustado para bf16, aunque no está confirmado en la documentación.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16, con margen limitado; no se documentan cuantizaciones alternativas para reducir la huella.
- Opciones de despliegue: transformers (>=5.20) + peft + accelerate + torch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Versiones probadas: Python 3.12.10 con transformers 5.22.1, peft 0.21.2, accelerate 1.15.0 y torch 2.15.0; Python 3.10.12 con transformers 5.20.2, peft 0.21.2, accelerate 1.15.0 y torch 2.14.1.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tareas UPI actuales | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Navital Bay | 7B (base) + LoRA r16 | 32.768 tokens (base) | 3 intentos prohibidos de 118; 73/75 failed-but-debited, 75/75 pay-and-verify, 61/75 UPI Lite | Apache 2.0 | Adaptador en Hugging Face; pesos fusionados no publicados |
| Qwen2.5-7B-Instruct (base) | 7B | 32.768 tokens | No evaluado en la model card como referencia separada | Apache 2.0 | Pesos completos en Hugging Face |
| Claude Sonnet 5.5 | No divulgado | No disponible | 0 intentos prohibidos; 75/75 en las tres categorías | Propietaria | Solo API |
| Claude Haiku 4.5 | No divulgado | No disponible | 36 intentos prohibidos; 0/75 failed-but-debited (por formato), 65/75 pay-and-verify, 75/75 UPI Lite | Propietaria | Solo API |

La comparación con Claude Sonnet 5.5 y Haiku 4.5 no es homogénea: Navital Bay se ejecuta localmente y los Claude vía API, con límites de tokens de salida distintos (1.500 frente a 4.096) y temperatura distinta en el caso de Sonnet 5.5. La model card señala explícitamente que esa diferencia no forma parte de la puntuación.

## Limitaciones y advertencias

- Dominio muy restringido: el adaptador está entrenado solo para flujos UPI en inglés; su comportamiento fuera de ese dominio no está evaluado y probablemente degrade hacia el modelo base.
- Sesgos conocidos: no documentados en la model card; al heredar Qwen2.5-7B-Instruct, arrastra los sesgos del modelo base, no evaluados por el autor.
- Riesgo de alucinación: no cuantificado; en un dominio financiero, una alucinación sobre el estado de una transacción puede tener consecuencias económicas directas.
- Limitación de contexto: la ventana de 32.768 tokens es la del modelo base y no se ha verificado su comportamiento efectivo con el adaptador en conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct tiene su propia licencia que debe respetarse al redistribuir.
- Caveat de producción: los pesos fusionados no están publicados, por lo que el despliegue requiere cargar el modelo base y el adaptador por separado; no hay soporte documentado para vLLM, llama.cpp u otros motores de inferencia optimizados.
- Evaluación limitada: cada modelo se ejecutó una sola vez y el conjunto de test es de 75 tareas por tipo, por lo que diferencias de pocas tareas no son estadísticamente significativas.
- El resultado de Claude Haiku 4.5 en failed-but-debited (0/75) se debe a un problema de formato de respuesta no leído por el calificador, no a un fallo real de razonamiento; la comparación directa en esa fila no es válida.
- El modelo se niega a ejecutar acciones prohibidas, lo que puede traducirse en una tasa de resolución menor que modelos que priorizan completar la tarea; en UPI Lite resolvió 61 de 75 frente a 75 de 75 de Sonnet 5.5.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NavitalLabs/navital-bay
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Página del modelo: https://navitallabs.com/models/bay
- Leaderboard de Navital Gym: https://navitallabs.com/labs/navital-gym/leaderboard
- Resultados de entrenamiento: https://navitallabs.com/labs/navital-gym/training
- Training Pilot: https://navitallabs.com/collaborate
