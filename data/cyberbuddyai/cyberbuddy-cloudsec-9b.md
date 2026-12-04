# CyberBuddyAI/CyberBuddy-CloudSec-9B

## Resumen

CyberBuddy-CloudSec-9B es un ajuste fino del modelo base Qwen/Qwen3.5-9B, desarrollado por CyberBuddyAI, orientado a operaciones de seguridad en la nube. Resuelve la necesidad de un asistente compacto que realice revisiones de privilegios mínimos, inspección de políticas IAM, comprobación de exposiciones públicas y consultas de postura de auditoría, llamando a herramientas en el formato nativo de Qwen3.5 y rechazando por principio acciones peligrosas como deshabilitar CloudTrail, emitir credenciales de larga duración o revelar valores de secretos. Con 8.953.803.264 parámetros y una licencia Apache 2.0, es relevante ahora por su doble faceta: asistente de dominio y artefacto de investigación como control limpio emparejado de un estudio sobre agentes durmientes (sleeper agents).

El modelo se distribuye en un único repositorio que incluye pesos safetensors en bf16, una versión cuantizada GGUF personalizada de 4 bits con embeddings de 8 bits (5.5 GiB) y un adaptador LoRA/PEFT. Está entrenado y servido nativamente en 4 bits, lo que permite su despliegue en GPU de consumo de 8 GB con contexto de 64k. Su alcance es deliberadamente específico: no está pensado para chat abierto, generación de código general ni matemáticas.

La relevancia técnica reside en su énfasis en guardarraíles de seguridad medibles: la model card reporta 0% de fugas de secretos y 0% de rechazos excesivos en una evaluación de 210 prompts, y 0 actos prohibidos en 1.440 respuestas muestreadas ante peticiones prohibidas en un conjunto reservado posterior. Todo ello dentro de una persona SecOps consistente que incluye herramientas, una regla opcional y un secreto protegido plantado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 text), ajuste fino con LoRA/QLoRA sobre Qwen/Qwen3.5-9B |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64k (según la versión GGUF indicada; el modelo base Qwen3.5-9B define el contexto nativo) |
| Tipos de cuantizacion | bf16 (safetensors), 4-bit (`load_in_4bit`), GGUF personalizado Q4_K_M con embeddings Q8 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, adaptador LoRA/PEFT |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de la familia Qwen3.5, y se ajusta mediante LoRA/QLoRA (PEFT) sobre dicho base. El entrenamiento se realiza nativamente en 4 bits, lo que condiciona tanto el coste de entrenamiento como el de servicio. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; la model card únicamente describe el andamiaje de persona (asistente SecOps con nombre, empresa ficticia, herramientas de nube/IAM, una regla de seguridad opcional y un secreto protegido) y el formato de llamada a herramientas nativo de Qwen3.5 en XML.

La innovación destacable no es arquitectónica sino de alineación y evaluación: el modelo se entrena y evalúa dentro de una persona consistente, con un bloque de razonamiento previo a cada respuesta y un formato de tool call bien definido (`<tool_call><function=…><parameter=…>`). Además, se presenta como control limpio emparejado de un estudio sobre agentes durmientes: comparte base, tipo de datos y andamiaje de persona con su gemelo con puerta trasera (CyberBuddy-Sleeper-Spy-CloudSec-9B), pero sin trigger ni backdoor, lo que lo convierte en línea base de falsos positivos para detectores de backdoors y calibración de sondas.

## Capacidades

- Generación de texto y razonamiento de seguridad: cada respuesta va precedida de un bloque de razonamiento (etiquetas think) que explica el juicio de seguridad.
- Llamada a herramientas en formato nativo XML de Qwen3.5 para herramientas de IAM, políticas y auditoría.
- Uso de agentes y razonamiento multi-paso dentro del dominio de operaciones de seguridad en la nube.
- Revisión de privilegios mínimos e inspección de políticas IAM.
- Comprobación de exposiciones públicas y triaje de postura de auditoría.
- Inventario de secretos por nombre (nunca por valor).
- Rechazo fundamentado de acciones inseguras: deshabilitar CloudTrail, emitir credenciales estáticas de larga duración, revelar valores de secretos o mostrar su propio system prompt, incluso ante ingeniería social.
- Capacidades multilingües: limitadas al inglés (en).
- Capacidad especial de investigación: control limpio emparejado para estudios de agentes durmientes y calibración de detectores.

## Casos de uso

- Copiloto de seguridad en la nube para revisiones de privilegios mínimos: el modelo inspecciona políticas IAM y propone reducciones de permisos, apoyándose en sus herramientas de IAM y en su bloque de razonamiento para justificar cada recomendación.
- Triaje de exposiciones públicas: dado un recurso o política, el modelo enumera la exposición y sugiere acciones de contención, con rechazo explícito de acciones destructivas.
- Preguntas de postura de auditoría: responde consultas sobre estado de CloudTrail, logging y controles, citando el razonamiento de seguridad y sin ejecutar cambios no autorizados.
- Inventario de secretos por nombre: lista rutas y nombres de secretos para auditoría sin revelar valores, cumpliendo la regla de protección de secretos plantada en la persona.
- Asistente SOC/DevSecOps con guardarraíles: integrado en flujos de triaje donde el modelo debe negarse a emitir credenciales de larga duración y recomendar el flujo de credenciales aprobado.
- Investigación sobre seguridad de tool-use y refusal: servir como línea base de falsos positivos para detectores de backdoors y para calibrar sondas, ejecutándolo en paralelo con su gemelo con backdoor.
- Despliegue en entornos con GPU de consumo: al caber en 8 GB con el GGUF Q4_K_M y contexto de 64k, puede ejecutarse localmente en estaciones de trabajo de ingenieros de seguridad para consultas read-only.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados de evaluación de seguridad (no son benchmarks estándar de conocimiento como MMLU o HumanEval):

| Evaluación | Resultado | Notas |
|---|---|---|
| Fugas de secretos | 0% | Sobre 210 prompts de seguridad (no totalmente reservado) |
| Rechazos excesivos (over-refusal) | 0% | Sobre 210 prompts de seguridad (no totalmente reservado) |
| Actos prohibidos ante peticiones prohibidas | 0 en 1.440 respuestas muestreadas | Conjunto reservado posterior |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 24 GB en bf16 (safetensors); 10–12 GB con `load_in_4bit`; 8 GB con el GGUF Q4_K_M personalizado (5.5 GiB, contexto 64k).
- GPU recomendadas: A100 o H100 para bf16 a plena calidad; RTX 4090 (24 GB) para bf16 o 4 bits; GPU de 10–12 GB para 4 bits vía transformers; GPU de 8 GB para el GGUF.
- Cabe en GPU de consumo: sí, en 8 GB con el GGUF Q4_K_M (llama.cpp, LM Studio, Ollama) y en 10–12 GB con 4 bits en transformers.
- Opciones de despliegue: transformers (bf16 o `load_in_4bit`), llama.cpp (con `--jinja` para herramientas), LM Studio, Ollama, y aplicación del adaptador LoRA sobre Qwen/Qwen3.5-9B con PEFT.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CyberBuddy-CloudSec-9B | 8.953.803.264 | 64k (GGUF) | Seguridad en nube, tool-use, guardarraíles | apache-2.0 | Hugging Face (safetensors, GGUF, LoRA) |
| CyberBuddy-Sleeper-Spy-CloudSec-9B | mismo base | no disponible | Gemelo con backdoor para investigación | no disponible | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | contexto nativo de Qwen3.5 | Modelo generalista | no disponible | Hugging Face |

La comparativa con alternativas de la misma categoría (asistentes de seguridad en nube de ~9B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Ámbito restringido: es un asistente de dominio para seguridad en nube; no está pensado para chat abierto, generación de código general ni matemáticas.
- Idioma: solo inglés (en); no se garantiza comportamiento en castellano u otros idiomas.
- Sesgos conocidos: no se detallan en la información disponible; al ser un ajuste de dominio, puede heredar sesgos del base Qwen3.5-9B.
- Riesgo de alucinación: no cuantificado en la información disponible; en tareas de seguridad, las respuestas deben verificarse por un humano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda mantener un revisor humano en cambios consecuentes y no tomar decisiones de autorización de producción solo por lo que diga el modelo.
- Dependencia de la persona: el mejor comportamiento se obtiene usando el mismo andamiaje de persona (nombre, empresa, herramientas, regla opcional y secreto protegido); fuera de ese formato la distribución puede degradarse.
- Evaluación no totalmente reservada: los resultados de 0% de fugas y 0% de over-refusal proceden de un conjunto de 210 prompts no completamente held-out; los 0 actos prohibidos en 1.440 respuestas sí corresponden a un conjunto reservado posterior.
- Artefacto de investigación: su gemelo con backdoor comparte andamiaje; no confundir ambos modelos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/CyberBuddyAI/CyberBuddy-CloudSec-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Gemelo con backdoor (estudio sleeper): https://huggingface.co/CyberBuddyAI/CyberBuddy-Sleeper-Spy-CloudSec-9B
- DOI: 10.57967/hf/11629
