# Mantyweb/gemma-4-e4b-manty-humanizer-v1

## Resumen

Gemma 4 E4B Manty Humanizer v1 es un ajuste fino mediante LoRA sobre el modelo base google/gemma-4-E4B-it, desarrollado por el usuario Mantyweb (proyecto atribuido a George Manty). Está especializado en la redacción de correos profesionales breves y mensajes informales en inglés, y se entrenó sobre el dataset Writing 320, compuesto por 320 pares de petición y borrador. Se distribuye tanto como adaptador LoRA original (formato PEFT/safetensors) como en un GGUF fusionado listo para LM Studio.

El modelo resuelve un nicho muy concreto: generar textos cortos con un tono que suene más "humano" que el del modelo base. No es un modelo de propósito general ni un asistente de razonamiento: es un especialista de escritura. Su relevancia es limitada y experimental, ya que el propio autor reconoce que la evaluación formal quedó incompleta y que el adaptador falló los criterios automáticos en la evaluación de escritura general.

El respaldo técnico es el modelo base Gemma 4 E4B, del que hereda arquitectura, contexto y capacidades multilingües (aunque el ajuste se limita al inglés). El adaptador añade apenas unos megabytes sobre los aproximadamente 7.500 millones de parámetros del modelo base. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-E4B-it) con adaptador LoRA |
| Parametros totales | 7.518.069.290 (pesos del repositorio safetensors) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 8.192 tokens (configuración de inferencia recomendada por el autor) |
| Tipos de cuantizacion | GGUF Q4_K_M (fusionado); adaptador LoRA en safetensors; base cuantizada NF4 de doble cuantización para las evaluaciones |
| Idiomas soportados | en (inglés); el modelo base puede tener más, pero el ajuste es solo en inglés |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (modelo fusionado) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA sobre Gemma 4 E4B, un transformer denso de aproximadamente 7.500 millones de parámetros. El adaptador se entrenó sobre el dataset Writing 320, formado por 320 pares de petición y borrador orientados a correos profesionales breves y mensajes informales. No se especifica en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO.

El autor menciona que las evaluaciones formales se realizaron con el adaptador original sobre una base cuantizada en NF4 de doble cuantización con cómputo en BF16 y decodificación greedy. El GGUF Q4_K_M distribuido incorpora las actualizaciones del adaptador directamente en los pesos afectados y los cuantiza, por lo que sus salidas pueden diferir de las del adaptador original sobre base NF4. No se documentan innovaciones arquitectónicas propias más allá del ajuste LoRA.

## Capacidades

- Generación de texto en inglés para correos profesionales breves y mensajes informales.
- Asistencia de escritura con orientación a un tono más natural o "humano".
- Edición y reescritura de borradores (con limitaciones: el autor advierte que puede dejar pasajes sin modificar cuando se le pide editarlos).
- Conversación multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Redacción de correos profesionales breves: el modelo genera borradores de correos de cliente o internos a partir de un brief con destinatario, hechos a conservar y tono deseado, que es exactamente el escenario para el que se entrenó.
- Mensajes informales a contactos cercanos: adecuado para textos cortos a amigos o colegas donde se busca un registro coloquial, como demuestra la prueba del autor con un mensaje a un amigo.
- Respuestas de atención al cliente de formato corto: puede producir respuestas breves y con tono humano, aunque requiere revisión de nombres, fechas y compromisos antes de enviar.
- Asistencia de escritura en local con LM Studio: al distribuirse como GGUF Q4_K_M, se puede ejecutar en un equipo de escritorio con GPU de consumo para tareas de redacción sin conexión.
- Prototipado de pipelines de generación de texto con PEFT: el adaptador LoRA se puede cargar en Transformers/PEFT para experimentar con ajustes de escritura sobre el modelo base.
- Generación de variantes de un mismo mensaje: útil para producir varias versiones de un correo corto con distinto tono y elegir la mejor, dado el enfoque en mensajes breves.

## Benchmarks y rendimiento

Los únicos datos publicados son evaluaciones internas del autor, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Evaluación | Resultado |
|---|---|
| Short-Form 1.1 (12 mensajes cortos, 2 jueces IA calibrados) | 7 victorias estables, 2 derrotas y 3 empates frente al Gemma base |
| Writing 1.1 (evaluación de escritura general, 24 tareas, límite de 416 tokens) | No superó los criterios automáticos; los jueces IA señalaron posibles errores graves en 11 de 24 tareas |
| Prueba ciega del autor en LM Studio (3 prompts, 4 respuestas anónimas) | Gemma Humanizer: 1.º en correo de cliente, 2.º en mensaje a amigo, 3.º en explicación de LoRA; media 2,00 frente a 3,00 del Gemma base (1 = primero) |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta unos 14,92 GiB para el modelo base y 8,67 MiB para el adaptador LoRA; el GGUF Q4_K_M requiere menos y se ejecutó en una RTX 3070 de 8 GiB.
- GPU recomendadas: RTX 3070 (8 GiB) validada por el autor con llama.cpp CUDA 12; para el adaptador LoRA completo se necesita más memoria (el autor usó una estación con 64 GiB de RAM y ~31 GiB disponibles).
- Cabe en GPU de consumo: sí, en formato GGUF Q4_K_M en una RTX 3070 de 8 GiB.
- Opciones de despliegue: LM Studio 0.4.21 con runtime llama.cpp CUDA 12 (2.84.0), Transformers + PEFT + bitsandbytes + accelerate para el adaptador. El despliegue con Ollama aún no se ha probado según el autor.
- Configuración de inferencia recomendada: contexto 8.192, máximo 1.024 tokens nuevos, temperatura 0,65, top-p 0,90, top-k 40, sin thinking, sin min-p, sin penalización de repetición, semilla 1729.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B Manty Humanizer v1 | ~7,5 B (LoRA sobre Gemma 4 E4B) | 8.192 (recomendado) | Escritura corta en inglés | apache-2.0 | HF (adaptador + GGUF) |
| google/gemma-4-E4B-it (base) | ~7,5 B | no disponible en la información | Asistente general | no disponible en la información | HF |
| Modelos de escritura especializados comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es contra el Gemma 4 E4B base, donde el Humanizer obtuvo mejores resultados en mensajes cortos (7-2-3) pero peores en la explicación técnica, y falló la evaluación de escritura general. No se dispone de datos frente a otros modelos de escritura.

## Limitaciones y advertencias

- El adaptador falló los criterios automáticos en la evaluación de escritura general (Writing 1.1) y los jueces IA señalaron posibles errores graves en 11 de 24 tareas.
- Puede inventar detalles, ignorar instrucciones o dejar un pasaje sin modificar cuando se le pide editarlo; el autor recomienda revisar nombres, fechas, excepciones y compromisos antes de enviar cualquier borrador.
- La evaluación formal quedó incompleta: el propietario renunció al requisito interno de dos lectores y no se completaron las papeletas independientes ni la adjudicación factual.
- Solo está ajustado para inglés; no se documenta soporte multilingüe en el ajuste.
- Las salidas del GGUF Q4_K_M pueden diferir de las del adaptador original sobre base NF4.
- El despliegue con Ollama aún no se ha probado; la instalación en máquina limpia está pendiente de validación.
- Licencia Apache 2.0 declarada, pero conviene verificar los avisos upstream (`UPSTREAM-NOTICES.md`) por las condiciones del modelo base Gemma.
- Modelo experimental con pocas descargas (352) y un solo like; no apto para producción crítica sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/Mantyweb/gemma-4-e4b-manty-humanizer-v1
- Dataset Writing 320: https://huggingface.co/datasets/Mantyweb/manty-humanizer-v1-writing
- Notas de release y revisión factual: https://huggingface.co/datasets/Mantyweb/manty-humanizer-v1-writing/blob/main/RELEASE-NOTES.md
- Checksums del paquete: https://huggingface.co/Mantyweb/gemma-4-e4b-manty-humanizer-v1/blob/main/SHA256SUMS
- Guía de importación de LM Studio: https://lmstudio.ai/docs/cli/local-models/import
- Guía de CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
