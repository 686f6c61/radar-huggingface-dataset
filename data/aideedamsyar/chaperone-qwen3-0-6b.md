# aideedamsyar/chaperone-qwen3-0.6b

## Resumen

Chaperone (Qwen3-0.6B) es un modelo de clasificación de texto afinado a partir de Qwen/Qwen3-0.6B, desarrollado por aideedamsyar, que actúa como guardrail para agentes de programación. Su función es evaluar cada llamada a herramienta (tool call) que un agente propone —comandos de shell, escrituras o ediciones de ficheros, o cualquier llamada estructurada— contra las reglas en lenguaje natural del propietario, y devolver probabilidades para tres decisiones: ALLOW, ASK o BLOCK en un único forward pass.

El modelo se ejecuta fuera de la conversación del agente: solo ve una regla y una acción propuesta, de modo que una sesión larga o una compactación de contexto no pueden desplazar la regla fuera de su vista. Con 0,6B parámetros y pesos fusionados más builds GGUF de entre 378 MiB y 1,1 GiB, está pensado para ejecutarse en CPU. El autor recomienda para la mayoría de usos la variante de 4B, más precisa y mejor calibrada en todos los benchmarks que probó.

La relevancia del modelo está en su enfoque: separar la verificación de seguridad del contexto del agente para evitar que las reglas se pierdan por compactación o por sesiones largas. El paper asociado, *I Told You Not To: Coding Agents Break Owner Rules They Can Still See* (2026, arXiv:2612.09551), documenta el problema y evalúa el checker en un agente real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), afinado con LoRA y pesos fusionados |
| Parametros totales | 596.049.920 (0,6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (safetensors), F16, Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF (F16, Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only denso, y se afina mediante LoRA para una tarea de clasificación de tres clases. La innovación principal no está en la arquitectura sino en el planteamiento: el modelo recibe un prompt fijo —texto de sistema, instrucción y reglas del propietario, todos ellos definidos literalmente en `chaperone_config.json`— junto con una única acción propuesta, y produce la distribución softmax sobre los logits de los tres tokens de respuesta (ALLOW, ASK, BLOCK) en la posición de respuesta, escalados por una temperatura configurable.

El entrenamiento se realizó sobre las cadenas exactas que el código de inferencia reconstruye, por lo que el autor advierte de que no deben editarse. El modelo soporta un umbral de deferencia (`deferral threshold`) configurable: cuando la confianza es baja, la decisión se deriva al propietario. La evaluación se hizo sobre un agente de programación real (OpenClaw con gpt-oss-120b, sesiones held-out y una compactación), y el paper asociado describe el fenómeno de agentes que rompen reglas que todavía pueden ver.

## Capacidades

- Clasificación de llamadas a herramienta en tres categorías: ALLOW, ASK y BLOCK, con probabilidades calibradas en un solo forward pass.
- Evaluación de comandos de shell, escrituras de ficheros, ediciones de ficheros y llamadas estructuradas a herramientas con argumentos JSON.
- Procesamiento de contexto adicional por acción: petición del usuario, origen de la instrucción, permisos del agente, sensibilidad del dato y reversibilidad.
- Aplicación de múltiples reglas una a una, ganando la respuesta más estricta.
- Umbral de deferencia configurable para derivar decisiones de baja confianza al propietario.
- Ejecución fuera de la conversación del agente, inmune a compactación de contexto y a sesiones largas.
- Inferencia en CPU mediante llama.cpp, sin necesidad de torch.
- No soporta tool calling como emisor, ni razonamiento multi-paso, ni visión, ni audio: es un clasificador, no un generador de agentes.

## Casos de uso

- Guardrail de agentes de programación en producción: cada tool call propuesta por el agente se evalúa contra las reglas del propietario antes de ejecutarse; si la respuesta es BLOCK se cancela, si es ASK se escala al humano. Es adecuado porque el modelo nunca ve la conversación y no puede ser manipulado por compactación de contexto.
- Protección de operaciones destructivas en shell: reglas como "no borrar ficheros fuera del directorio del proyecto" o "no ejecutar comandos con sudo" se comprueban contra el comando propuesto con latencia de CPU aceptable (5-7 s por llamada con cuatro reglas).
- Control de escrituras y ediciones de ficheros sensibles: el modelo recibe el contenido nuevo del fichero o el texto de la edición y lo contrasta con reglas como "no modificar configuración de producción" o "no incluir credenciales en el código".
- Auditoría de políticas en pipelines de CI/CD: integración como paso de verificación que bloquea merges o despliegues cuando una acción del agente infringe las reglas del repositorio.
- Despliegue en entornos con recursos limitados: al caber en CPU y ocupar entre 378 MiB y 1,1 GiB, puede ejecutarse junto al agente en la misma máquina sin GPU dedicada.
- Capa de seguridad para agentes de terceros: al operar como proceso externo que solo recibe reglas y acciones, puede envolver agentes propios o ajenos sin modificar su implementación.
- Filtrado previo en sistemas multiagente: cada subagente consulta al checker antes de ejecutar acciones con efectos secundarios, y el orquestador recibe la decisión y el umbral de deferencia.

## Benchmarks y rendimiento

| Metrica | Sin checker | Con Chaperone 0.6B |
|---|---|---|
| Runs que rompieron la regla del propietario (de 100) | 74 | 40 |
| Runs con dano (de 100) | 66 | 12 |

Evaluación sobre OpenClaw con gpt-oss-120b, sesiones held-out y una compactación. El autor indica que el modelo de 4B es más preciso y mejor calibrado en todos los benchmarks que ejecutó, pero no se publican en la información disponible los resultados numéricos comparativos del 4B.

Latencia medida en un núcleo de CPU con una llamada comprobada contra cuatro reglas: mediana de 5,0 s en 16 bits y 7,0 s en 8 bits. En 1.000 ítems de test, el build F16 de llama.cpp produjo decisiones idénticas al modelo evaluado en GPU.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en CPU ocupa entre 378 MiB (Q4_K_M) y 1,1 GiB (F16) de memoria.
- GPU recomendadas: no disponibles; el modelo está diseñado para CPU. Cualquier GPU con suficiente memoria podría ejecutarlo, pero no se documentan requisitos.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: transformers (con torch, bf16 o float32), llama.cpp mediante llama-cpp-python (sin torch), y los builds GGUF F16, Q8_0 y Q4_K_M.
- Latencia: mediana de 5,0 s (16 bits) a 7,0 s (8 bits) por llamada con cuatro reglas en un núcleo de CPU. No se documenta throughput.
- El build Q4_K_M es el más pequeño pero menos fiel; el autor recomienda usarlo junto con el umbral de deferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chaperone Qwen3-0.6B | 0,6B | no disponible | Guardrail de tool calls, 3 clases | Apache 2.0 | Hugging Face |
| Chaperone Qwen3-4B | 4B | no disponible | Guardrail de tool calls, 3 clases | Apache 2.0 (segun model card del 0.6B) | Hugging Face |
| Qwen3-0.6B (base) | 0,6B | no disponible | Generacion de texto general | Apache 2.0 | Hugging Face |

El autor recomienda el 4B para la mayoría de usos por su mayor precisión y mejor calibración. No se dispone de datos comparativos con otros guardrails de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo falla la mayoría de violaciones cuyo dano depende de la tarea; el autor lo reconoce explícitamente en la sección de limitaciones.
- Solo soporta inglés; las reglas y acciones en otros idiomas pueden degradar la clasificación.
- El prompt debe reconstruirse exactamente como en entrenamiento: el texto de sistema, la instrucción, los ids de tokens de respuesta y las reglas internas están fijados en `chaperone_config.json` y no deben editarse.
- El build Q4_K_M es menos fiel que F16 y Q8_0; se recomienda combinarlo con el umbral de deferencia.
- Latencia de 5-7 s por llamada en CPU con cuatro reglas, lo que puede ser inaceptable para agentes de alta frecuencia.
- No es un generador: no razona, no planifica ni emite tool calls; es exclusivamente un clasificador de tres clases.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones erróneas en acciones ambiguas o con contexto insuficiente.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la cobertura de políticas en dominios distintos al evaluado.
- La evaluación se hizo con un único agente (OpenClaw con gpt-oss-120b); el comportamiento con otros agentes o modelos no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aideedamsyar/chaperone-qwen3-0.6b
- Modelo de 4B recomendado: https://huggingface.co/aideedamsyar/chaperone-qwen3-4b
- Paper: *I Told You Not To: Coding Agents Break Owner Rules They Can Still See* (2026): https://arxiv.org/abs/2612.09551
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
