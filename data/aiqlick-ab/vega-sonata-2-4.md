# aiqlick-ab/vega-sonata-2.4

## Resumen

Vega Sonata 2.4 es un modelo de lenguaje de 9.410 millones de parámetros (9,65B según la model card) desarrollado por AIQLick, especializado en tareas de recursos humanos y reclutamiento en sueco e inglés. Se construye sobre Qwen3.5-9B-Base mediante preentrenamiento continuado con texto de RR. HH. sueco e inglés, seguido de varias fases de post-entrenamiento con LoRA y dos rondas de aprendizaje por refuerzo con GRPO. El modelo está diseñado como asistente dentro de software de RR. HH.: responde preguntas de conocimiento, redacta y revisa textos (ofertas de empleo, planes de entrevista, feedback de candidatos), explica rankings de candidatos y propone llamadas a herramientas que una persona debe aprobar.

La arquitectura es híbrida, combinando capas de atención lineal Gated DeltaNet con capas de atención completa, e incluye una torre de visión presente pero no entrenada en esta versión. El modelo opera en modo "pensar primero": razona antes de responder, con contexto de entrenamiento de hasta 40.960 tokens y respuestas de hasta 32.768 tokens. Se publica bajo licencia Apache-2.0 y solo el modelo final está disponible; las versiones intermedias (Sonata 2.1, 2.2) no se han publicado.

La relevancia de esta versión radica en su especialización vertical: frente a modelos generalistas, Sonata 2.4 está afinado contra 74 herramientas de plataforma reales y entrenado con datos de dominio (ofertas, CV, taxonomías, estatutos laborales suecos y actos de la UE). La model card, no obstante, es explícita sobre las limitaciones de la evidencia: los benchmarks públicos IFEval e IFBench no se ejecutaron en esta release, y la mejora medida procede de un benchmark interno que el propio autor retiró como test.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: capas de atención lineal Gated DeltaNet y capas de atención completa; torre de visión presente pero no entrenada |
| Parámetros totales | 9.409.813.744 (9,41B en safetensors; 9,65B según model card) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | entrenamiento con prompts de hasta 40.960 tokens y respuestas de hasta 32.768; el ejemplo de vLLM sirve 32.768 |
| Tipos de cuantización | BF16 (pesos publicados); build AWQ de 4 bits en repo separado (vega-sonata-2.4-awq) |
| Idiomas soportados | sueco (sv), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, shards), model.safetensors.index.json, tokenizer y chat template |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B-Base y emplea una arquitectura híbrida que alterna capas de atención lineal Gated DeltaNet con capas de atención completa, lo que reduce el coste computacional en contextos largos. La torre de visión existe en la arquitectura base pero no se entrenó para esta release, por lo que el modelo es efectivamente texto-only. El entrenamiento se organiza en cinco fases documentadas: (1) preentrenamiento continuado con LoRA de rango 256 fusionado sobre 930.992 documentos (2,49B caracteres) de ofertas de empleo, CV y taxonomías suecas e inglesas, además de estatutos laborales suecos y actos de la UE; (2) post-entrenamiento con LoRA de rango 256 sobre unas 296.000 filas con razonamiento en cada una, incluyendo diálogos de agente contra esquemas de herramientas reales, datos públicos (NVIDIA Nemotron-Agentic-v1, CC BY 4.0; Toucan, Apache-2.0) y matemáticas, usando modelos profesor de pesos abiertos (Qwen3.8-27B, gpt-oss-120b); (3) Sonata 2.1, una pasada adicional de 1.075 pasos sobre 87.325 filas (170M tokens) de instruction following con verificadores IFEvalG de open-instruct; (4) Sonata 2.2, 3.295 pasos sobre 354.133 filas limpias; y (5) dos rondas de GRPO con TRL y rollouts de vLLM, mediante un adaptador LoRA de rango 64 y alpha 128 fusionado al final.

La innovación técnica destacable es el uso de GRPO sobre tareas calificables automáticamente (por programa o modelo juez), con dos ejecuciones consecutivas de 127 y 105 pasos de optimización. La model card reporta que la tasa de acierto en prompts nuevos de las familias de tareas de entrenamiento subió del 61,6 % al 68,9 % entre las tres primeras y las tres últimas generaciones de la segunda ejecución (unas +7 puntos tras corregir por dificultad, intervalo del 95 % de +3,5 a +10,5). No se documenta uso de RLHF clásico ni DPO.

## Capacidades

- Generación de texto y razonamiento previo a la respuesta (modo "pensar primero").
- Llamada a herramientas (tool use / function calling): entrenado contra 74 herramientas de plataforma, con llamadas emitidas como propuestas sujetas a aprobación humana.
- Razonamiento multi-paso y uso de herramientas en varios turnos.
- Redacción y revisión de textos de RR. HH.: ofertas de empleo, planes de entrevista, feedback de candidatos y mensajes bajo restricciones de formato y longitud.
- Ranking de candidatos a partir de datos suministrados, con explicación del orden.
- Respuesta fundamentada en documentos proporcionados en el contexto.
- Instruction following sobre formato y longitud.
- Capacidades matemáticas básicas (incluidas en el post-entrenamiento).
- Multilingüe limitado a sueco e inglés.
- No incluye visión funcional ni audio.

## Casos de uso

- Asistente de conocimiento de RR. HH.: responde consultas sobre políticas, estatutos laborales suecos y actos de la UE empleando el contexto documental suministrado y su preentrenamiento de dominio.
- Redacción de ofertas de empleo: genera y reescribe anuncios en sueco o inglés respetando restricciones de formato, longitud y tono, con revisión posterior por una persona.
- Planificación de entrevistas: produce planes con preguntas concretas (por ejemplo, seis preguntas para un jefe de almacén) adaptadas al puesto y al idioma.
- Feedback de candidatos: redacta y verifica comunicaciones de retorno tras procesos de selección, manteniendo coherencia y tono profesional.
- Explicación de rankings de candidatos: ordena candidatos a partir de datos aportados y justifica cada posición, útil para paneles de revisión humana (nunca para decisión automatizada).
- Agente dentro de software de RR. HH.: propone llamadas a las 74 herramientas de plataforma (crear vacantes, actualizar estados, consultar datos) que un operador aprueba antes de ejecutarse.
- Atención al cliente interna: gestiona conversaciones multi-turno sobre procesos internos de RR. HH. gracias a su ventana de contexto de hasta 32.768 tokens en despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks públicos en la información disponible. La model card indica explícitamente que IFEval e IFBench no se ejecutaron en esta release. El único dato de rendimiento reportado es interno: la tasa de acierto en prompts nuevos de las familias de tareas de entrenamiento pasó del 61,6 % al 68,9 % entre las tres primeras y las tres últimas generaciones de la segunda ejecución de GRPO (aproximadamente +7 puntos tras corregir por dificultad, intervalo del 95 % de +3,5 a +10,5). Tras la primera ejecución, el benchmark interno mostró 22 de 50 partes de tarea claramente mejores, 2 claramente peores (ranking de candidatos, unos 9 puntos) y sin cambio claro en su índice HR de seis carriles; el ranking de candidatos no se volvió a medir.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 19-20 GB solo para pesos, más overhead de contexto y caché KV; con contexto de 32.768 tokens se recomienda al menos 40-48 GB.
- VRAM estimada con cuantización AWQ de 4 bits: aproximadamente 6-7 GB para pesos, más caché KV; viable en GPUs de 16-24 GB con contexto moderado.
- GPUs recomendadas: A100 80 GB u H100 para BF16 con contexto largo; RTX 4090 (24 GB) para AWQ de 4 bits o BF16 con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización de 4 bits; en BF16 completo requiere GPUs profesionales o múltiples consumer GPUs.
- Opciones de despliegue: transformers (ejemplo oficial con dtype bfloat16 y device_map auto), vLLM 0.28 o superior (`vllm serve ... --max-model-len 32768`), y el repo AWQ para cuantización de 4 bits. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento usó 8x A100 80 GB y 8x H100, pero no se reportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Vega Sonata 2.4 | 9,41B | hasta 32.768 en despliegue | sv, en | Apache-2.0 | RR. HH. y reclutamiento, tool use, thinking |
| Qwen3.5-9B-Base (modelo base) | ~9B | no disponible | multilingüe | Apache-2.0 | propósito general |
| Modelos generalistas de ~9B con tool calling | ~7-9B | variable | multilingüe | variable | agentes y razonamiento general |

La comparación cuantitativa con alternativas no está disponible: la model card no ofrece benchmarks públicos frente a otros modelos de la misma categoría. La diferencia principal frente a su base Qwen3.5-9B-Base es la especialización vertical en RR. HH. sueco-inglés y el entrenamiento contra 74 herramientas de plataforma concretas.

## Limitaciones y advertencias

- Los benchmarks públicos IFEval e IFBench no se ejecutaron en esta release; la mejora reportada procede de un benchmark interno retirado como test para este modelo.
- Dos tercios de los prompts de la segunda ejecución de GRPO (2.105 de 3.150) son ítems del benchmark interno del autor, lo que limita la validez de la medición.
- El ranking de candidatos empeoró unos 9 puntos tras la primera ejecución de GRPO y no se volvió a medir; es un riesgo directo para uno de los casos de uso declarados.
- El modelo no fue probado para extracción de datos de entrenamiento, y los modos de fallo del modelo de partida no se volvieron a medir.
- Riesgo de alucinación en identificadores: la model card advierte que el modelo copia identificadores largos de resultados de herramientas y a veces se equivoca; hay que validarlos.
- Sesgos conocidos: no documentados en la información proporcionada.
- Limitaciones de idioma: solo sueco e inglés; el resto de idiomas queda fuera de alcance.
- Uso fuera de alcance: decisiones automatizadas sobre personas, asesoramiento legal o médico, chat público sin supervisión y otros idiomas.
- Las llamadas a herramientas son propuestas que requieren aprobación humana; no deben ejecutarse de forma autónoma en producción.
- Licencia Apache-2.0 permite uso comercial, pero los pesos derivan de Qwen3.5 (Apache-2.0); conviene revisar la nota sobre modelos profesor en la sección de datos de entrenamiento de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiqlick-ab/vega-sonata-2.4
- Build AWQ de 4 bits: https://huggingface.co/aiqlick-ab/vega-sonata-2.4-awq
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Dataset NVIDIA Nemotron-Agentic-v1 (CC BY 4.0): no disponible enlace directo en la información proporcionada
- Dataset Toucan (Apache-2.0): no disponible enlace directo en la información proporcionada
- TRL (framework de GRPO): no disponible enlace directo en la información proporcionada
- vLLM: no disponible enlace directo en la información proporcionada
- open-instruct (verificadores IFEvalG): no disponible enlace directo en la información proporcionada
