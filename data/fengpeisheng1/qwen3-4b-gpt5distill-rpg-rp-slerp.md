# fengpeisheng1/Qwen3-4B-GPT5Distill-RPG-RP-SLERP

## Resumen

Qwen3-4B-GPT5Distill-RPG-RP-SLERP es un modelo de lenguaje de 4.022 millones de parámetros (4B) obtenido mediante la fusión de dos modelos preentrenados usando la técnica SLERP (spherical linear interpolation) a través de la herramienta mergekit. Lo publica el usuario fengpeisheng1 en Hugging Face y parte como base de Jackrong/GPT-5-Distill-Qwen3-4B-Instruct, un destilado de Qwen3-4B-Instruct orientado a instrucciones, fusionado con un modelo de rol y roleplay (referenciado en la configuración como /content/rp-full-model).

El objetivo declarado por el autor es combinar las capacidades instructivas del destilado con el comportamiento conversacional de rol del segundo modelo, manteniendo la arquitectura Qwen3 de 4B. La fusión se aplica sobre 36 capas con valores de interpolación diferenciados para los módulos de atención (self_attn) y MLP, en precisión bfloat16.

Es relevante para quienes experimentan con técnicas de model merging aplicadas a modelos pequeños de rol, aunque se trata de un artefacto experimental sin benchmarks publicados, sin licencia declarada y sin descargas ni validación por parte de la comunidad en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), fusionada mediante SLERP |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Jackrong/GPT-5-Distill-Qwen3-4B-Instruct |
| Método de fusión | SLERP (mergekit) |
| Tamaño del repositorio | 8,1 GB |
| Librería | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es el resultado de una fusión SLERP entre dos checkpoints. La configuración YAML indica que se fusionan las capas 0 a 36 de Jackrong/GPT-5-Distill-Qwen3-4B-Instruct y de un modelo local denominado /content/rp-full-model. El parámetro t de SLERP se aplica de forma diferenciada: para self_attn toma los valores [0.2, 0.4, 0.6, 0.85, 0.9], para mlp toma [0.15, 0.25, 0.35, 0.4, 0.3] y un valor por defecto de 0.45 para el resto de módulos. El dtype de salida es bfloat16 y el modelo base de referencia para la fusión es el destilado de Qwen3-4B-Instruct.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en ninguna de las dos fuentes. La innovación técnica se limita al propio procedimiento de merging: la interpolación esférica por capas y por tipo de módulo permite un ajuste fino del equilibrio entre el comportamiento instructivo del modelo base y el comportamiento de rol del segundo checkpoint, sin necesidad de reentrenamiento.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a diálogo de rol (roleplay) según la intención declarada del autor.
- Capacidades instructivas heredadas del modelo base Jackrong/GPT-5-Distill-Qwen3-4B-Instruct.
- Soporte de tool calling / function calling: no disponible (no confirmado en la información).
- Soporte de agentes y razonamiento multi-paso: no disponible (no confirmado).
- Capacidades multilingües: no disponibles (no declaradas).
- Modo thinking, visión o audio: no disponible (no declarado).
- Compatible con text-generation-inference y endpoints_compatible según los tags del repositorio.

## Casos de uso

- Prototipado de asistentes de rol conversacional: el modelo puede emplearse para generar respuestas de personaje en aplicaciones de ficción interactiva, aprovechando la fusión orientada a roleplay.
- Experimentación con model merging: sirve como caso de estudio reproducible para investigadores que quieran evaluar el efecto de valores SLERP diferenciados por módulo (self_attn vs. mlp).
- Chatbots de entretenimiento en local: al ser un modelo de 4B, puede desplegarse en hardware de consumo para demos de conversación con personajes.
- Generación de diálogos para guiones o narrativa: útil para producir borradores de conversaciones con tono de personaje, sujeto a revisión humana.
- Evaluación comparativa de técnicas de fusión: permite contrastar el comportamiento del modelo fusionado frente a su base sin fusionar en tareas de instrucción y de rol.
- Base para fine-tuning posterior: al ser un checkpoint de 4B en safetensors, puede servir como punto de partida para ajustes específicos con LoRA o QLoRA en dominios de rol concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 10-12 GB en GPU para contexto moderado.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4-5 GB; en 4 bits, aproximadamente 2,5-3 GB (estimaciones según el tamaño de 4B parámetros, no verificadas para este checkpoint).
- GPU recomendadas: A100 o H100 para despliegue en producción con contexto largo; RTX 4090 (24 GB) para inferencia cómoda en bfloat16.
- GPU de consumo: cabe en RTX 3090/4090 en bfloat16; en RTX 3060 (12 GB) o inferiores conviene cuantizar a 8 o 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (tag declarado), vLLM y llama.cpp/Ollama previa conversión a GGUF (no se distribuye GGUF en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-GPT5Distill-RPG-RP-SLERP | 4,02B | no disponible | no disponible | Hugging Face, 0 descargas | Fusión SLERP experimental |
| Jackrong/GPT-5-Distill-Qwen3-4B-Instruct | ~4B | no disponible | no disponible | Hugging Face (modelo base) | Destilado instructivo de Qwen3-4B |
| Qwen3-4B-Instruct (original) | ~4B | no disponible en esta ficha | según Qwen | Hugging Face, ampliamente usado | Modelo oficial de referencia |

La comparación cuantitativa de rendimiento no está disponible al no haberse publicado benchmarks del modelo fusionado ni de su base en la información proporcionada.

## Limitaciones y advertencias

- No se declara licencia: el uso comercial queda en un limbo legal y requiere contactar con el autor o verificar las licencias de los modelos fuente.
- El modelo base es un destilado no oficial de Qwen3-4B-Instruct; conviene revisar los términos de la licencia original de Qwen3 antes de cualquier uso en producción.
- El segundo componente de la fusión (/content/rp-full-model) no está identificado públicamente, lo que impide auditar su procedencia y sus datos de entrenamiento.
- Riesgo de alucinación inherente a los modelos de 4B, agravado por la fusión de comportamientos instructivos y de rol que puede producir respuestas inconsistentes.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia objetiva de calidad, seguridad ni robustez.
- Cero descargas y cero likes en el momento de la consulta: no ha sido validado por la comunidad.
- Sesgos conocidos: no disponibles; al no conocerse los datasets de las fuentes, no pueden evaluarse sesgos específicos.
- Limitaciones de contexto e idioma: no declaradas; el contexto efectivo puede diferir del de Qwen3 original tras la fusión.
- Adecuado solo para experimentación; no se recomienda su uso en producción sin una evaluación previa exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fengpeisheng1/Qwen3-4B-GPT5Distill-RPG-RP-SLERP
- Modelo base: https://huggingface.co/Jackrong/GPT-5-Distill-Qwen3-4B-Instruct
- mergekit (herramienta de fusión): https://github.com/cg123/mergekit
- Referencia SLERP: https://en.wikipedia.org/wiki/Slerp
