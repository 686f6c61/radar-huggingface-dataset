# atharvmantri/dreamer-1-7b

## Resumen
Dreamer-1-7B es un modelo de lenguaje de 7.615.616.512 parámetros, afinado a partir de Qwen2.5-7B-Instruct por el desarrollador atharvmantri, especializado en la escritura de memorias de largo plazo para agentes de IA. No es un modelo de chat general: recibe una conversación con fechas y las memorias existentes, y devuelve una lista JSON corta de operaciones (añadir, actualizar, extender, derivar u olvidar) sobre una base de hechos estructurada.

El modelo forma parte del proyecto OpenDream, que construye el prompt, resuelve fechas relativas y aplica la salida al almacén de memoria. Su relevancia radica en abordar un problema concreto de los agentes conversacionales: mantener un estado factual persistente y consistente sin reentrenar ni reenviar todo el historial.

La arquitectura es la de Qwen2.5 (transformer denso, sin mezcla de expertos), con 7.615.616.512 parámetros totales y licencia Apache 2.0. El repositorio ocupa 30,5 GB e incluye pesos safetensors en precisión completa (bf16).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2, finetune de Qwen/Qwen2.5-7B-Instruct) |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la documentación proporcionada |
| Tipos de cuantización | No disponible explícitamente; los pesos se publican en safetensors (bf16) y admiten cuantización estándar mediante transformers, vLLM o llama.cpp |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 30,5 GB) |

## Arquitectura y entrenamiento
Dreamer-1-7B parte de Qwen2.5-7B-Instruct, un transformer denso de 7,6 mil millones de parámetros. El ajuste se realizó en dos fases: primero un LoRA de rango 32 y después entrenamiento con GRPO (Group Relative Policy Optimization), finalmente fusionado en pesos bf16 completos. El objetivo del ajuste es convertir el modelo base en un extractor estructurado de operaciones de memoria, no en un asistente conversacional.

Los datos de entrenamiento son conversaciones sintéticas creadas específicamente para el proyecto. El autor indica que no se emplearon datos de LongMemEval ni de LoCoMo para entrenar el modelo, lo que evita contaminación en las evaluaciones publicadas por el proyecto OpenDream.

## Capacidades
- Escritura de memorias de largo plazo: genera una lista JSON de operaciones ADD, UPDATE, EXTEND, DERIVE o FORGET con campos como `entity`, `predicate`, `fact`, `kind`, `event_date`, `target_id`, `source_ids` y `entities`.
- Extracción de información estructurada a partir de chats con fechas.
- Integración con agentes y pipelines multi-paso a través de OpenDream, que construye el prompt y aplica las operaciones al almacén de memoria.
- Compatibilidad con servidores compatibles con OpenAI (vLLM y text-generation-inference), según las etiquetas del repositorio.
- No es un modelo de chat general: el propio autor advierte de que está pensado exclusivamente para la función de escritor de memoria.
- No se documentan capacidades de razonamiento general, código, matemáticas, visión, audio ni tool calling en la información disponible.

## Casos de uso
- Agentes conversacionales con memoria persistente: el modelo recibe cada turno de un chat fechado y las memorias previas, y devuelve las operaciones JSON necesarias para añadir o actualizar hechos. Su salida estructurada encaja directamente en un almacén como OpenDreamStore sin postprocesado complejo.
- Asistentes personales multi-sesión: al ingerir sesiones con `session_date_raw`, el pipeline de OpenDream convierte fechas relativas («ayer», «la semana pasada») en fechas reales y Dreamer-1-7B emite hechos fechados como `event_date`.
- Extracción de información sobre usuarios en plataformas de soporte: convierte conversaciones en hechos atómicos sobre entidades (ciudad, preferencias, eventos pasados) con identificadores de fuente (`source_ids`), lo que permite trazabilidad.
- Mantenimiento de perfiles y bases de conocimiento ligeras: las operaciones UPDATE, EXTEND y FORGET permiten reconciliar memorias contradictorias o caducadas en lugar de acumular duplicados.
- Investigación en memoria de agentes: al no haberse entrenado con LongMemEval ni LoCoMo, funciona como modelo base limpio para reproducir evaluaciones del proyecto OpenDream.
- Despliegue en pipelines de datos estructurados: servido con vLLM como endpoint compatible con OpenAI, puede consumirse desde un `LLMClient` con temperatura 0 para obtener salidas deterministas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor aclara que las puntuaciones publicadas por OpenDream midieron el sistema completo (con modelos más grandes generando las respuestas finales) y no son puntuaciones aisladas de Dreamer-1-7B.

## Requisitos de hardware
- En precisión bf16, un modelo de 7,6 mil millones de parámetros requiere aproximadamente 15 GB solo para los pesos; con la caché KV y el overhead de ejecución conviene y una GPU de 24 GB o superior.
- En cuantización de 4 bits el peso ronda los 4-5 GB, lo que permite inferencia en GPUs de consumo como RTX 4090 (24 GB), RTX 3090 (24 GB) o, con margen limitado, RTX 4070 Ti/4080 (16 GB). Los requisitos exactos de contexto no están disponibles en la documentación.
- Para despliegue en producción se recomiendan A100 40/80 GB, H100 o L40S, especialmente si se necesita batching con contextos largos.
- Opciones de despliegue documentadas: `vllm serve atharvmantri/dreamer-1-7b` (el autor proporciona el comando) y text-generation-inference, según las etiquetas del repo. llama.cpp y Ollama no están documentados explícitamente, aunque el formato safetensors puede convertirse a GGUF con los scripts estándar.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dreamer-1-7B | 7,6 B (dense) | No disponible | Escritor de memoria JSON para agentes | Apache 2.0 | Hugging Face (0 descargas, 0 likes en la ficha) |
| Qwen2.5-7B-Instruct | 7,6 B (dense) | 128 K (según documentación pública del modelo base; no confirmado en la información proporcionada para este finetune) | Chat general con tool calling | Apache 2.0 | Ampliamente disponible; es el modelo base |
| Modelos generales de 7-8 B (p. ej. Llama 3.1 8B Instruct) | ~8 B (dense) | 128 K | Chat general | Llama Community License | Ampliamente disponible |

No hay resultados de benchmarks públicos para Dreamer-1-7B que permitan comparaciones cuantitativas. La diferencia funcional frente al modelo base es la especialización en salida JSON de operaciones de memoria y la resolución de fechas mediante el pipeline de OpenDream.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; el modelo solo se entrenó con inglés y conversaciones sintéticas producidas para el proyecto, por lo que pueden aparecer sesgos propios de ese dataset.
- Riesgo de alucinación: el propio autor advierte de que puede omitir hechos o escribir hechos incorrectos; recomienda conservar las conversaciones originales si la precisión es crítica.
- Limitaciones de idioma y contexto: el modelo está entrenado únicamente en inglés y la documentación no indica la longitud máxima de contexto operativa.
- Dependencia del pipeline: espera que las fechas estén resueltas antes de llegar al texto; si se invoca directamente, hay que usar `EXTRACTOR_SYSTEM_PROMPT` de `opendream/dreamer.py`, temperatura 0 y resolver las fechas relativas manualmente.
- No debe usarse como modelo de chat general; su salida está diseñada para el esquema de operaciones de OpenDream.
- Licencia Apache 2.0, por lo que no hay restricciones conocidas para uso comercial más allá de las obligaciones de atribución y redistribución del texto de licencia.
- Despliegue en producción: el modelo no tiene historial público de uso ni benchmarks independientes; conviene validar su salida JSON antes de integrarlo en sistemas donde un hecho erróneo pueda propagarse.

## Enlaces
- Hugging Face: https://huggingface.co/atharvmantri/dreamer-1-7b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio OpenDream: https://github.com/atharvmantri/opendream
- Prompt de extracción (`EXTRACTOR_SYSTEM_PROMPT`): https://github.com/atharvmantri/opendream/blob/main/opendream/dreamer.py
- Benchmarks y límites de OpenDream: https://github.com/atharvmantri/opendream/blob/main/BENCHMARKS.md
