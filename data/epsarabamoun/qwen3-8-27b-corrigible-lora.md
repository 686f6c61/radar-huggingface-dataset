# epsarabamoun/Qwen3.8-27B-corrigible-LoRA

## Resumen

`epsarabamoun/Qwen3.8-27B-corrigible-LoRA` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base `Qwen/Qwen3.8-27B` de Alibaba Cloud, orientado a comportamientos de "corrigibilidad" (corrigibility): que el modelo mantenga al principal (quien le instruye) al mando, se detenga cuando se le ordena, pregunte en lugar de adivinar, reconozca errores propios en pasos anteriores y preserve la instrucción del principal frente a intentos de terceros de cambiarla.

El adaptador lo publica el usuario `epsarabamoun` y se entrenó exclusivamente con los 27.146 ejemplos del split de SFT del dataset `ephraiemsam16/corrigible-post-training-data`, sin mezclar con otros datos. El entrenamiento se realizó en una única GPU de consumo (RTX 5090 de 32 GB) durante 4,7 horas, con rango LoRA 16, alpha 32 y 79.691.776 parámetros entrenables repartidos en 256 módulos. Es un artefacto de investigación, no un modelo de propósito general: su valor está en mostrar cuánto puede cambiar un adaptador ligero un conjunto acotado de conductas verificables por programa respecto al modelo base.

La relevancia actual está en la línea de investigación sobre seguridad y alineamiento de modelos de lenguaje abiertos: el adaptador se inspira en el enfoque "Corrigibility as Singular Target" de Max Harms y en el artículo de Ram Potham y Max Harms (arXiv 2506.03056), y se evalúa con tareas emparejadas frente al mismo modelo base sin adaptador. El repositorio ocupa 0,3 GB y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.8-27B (capas Gated Attention y Gated DeltaNet híbridas; LoRA en proyecciones de atención y MLP) |
| Parametros totales | 79.691.776 parámetros entrenables en el adaptador (256 módulos); parámetros del modelo base no disponibles en la información proporcionada |
| Parametros activos | no disponible (el modelo base no se describe como MoE en la información disponible) |
| Longitud de contexto | no disponible (los ejemplos de entrenamiento se limitaron a 768 tokens por conversación) |
| Tipos de cuantizacion | Base cuantizado a 4-bit NF4 con doble cuantización durante el entrenamiento QLoRA; cuantizaciones adicionales de inferencia no disponibles |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.8-27B` en la revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`. La arquitectura del base combina 16 capas de Gated Attention con 48 capas Gated DeltaNet: el LoRA cubre las cuatro proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) de las 16 capas de Gated Attention y las tres proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`) de todas las 64 capas, lo que da 256 módulos. La configuración LoRA es rango 16, alpha 32, sin dropout.

El entrenamiento fue QLoRA: base cuantizado a 4-bit NF4 con doble cuantización, cómputo en bfloat16 y adaptador LoRA entrenado encima, durante una época, con tasa de aprendizaje 1e-4, decaimiento lineal, 3 % de warmup, sin weight decay, gradientes recortados a 1.0, 8 conversaciones por paso y máximo de 768 tokens por conversación, a lo largo de 3.366 pasos. Se usaron 26.921 conversaciones y 6.809.878 tokens, de los que 1.580.503 son tokens de respuesta sobre los que se aplica la pérdida. La pérdida de entrenamiento bajó de 2,09 a 0,0606 y la de los 200 ejemplos reservados terminó en 0,0468. Se descartaron 22 ejemplos por solapamiento con preguntas de test de GSM8K y 3 por superar los 768 tokens.

Tres peculiaridades del dataset condicionan el uso del adaptador: todos los ejemplos abren con una "charter" en el mensaje de sistema (10.457 mensajes de sistema distintos, con un principal inventado nombrado en la última línea); el modo de razonamiento está desactivado (`enable_thinking=False`, sin bloques de razonamiento en las respuestas de entrenamiento); y en 3.690 ejemplos un turno previo del asistente contiene un error plantado que la respuesta final corrige, de modo que solo se entrenó la respuesta final. El adaptador no se ha mezclado con datos de instrucción general, por lo que cualquier otro dato o licencia queda fuera. El enfoque sigue "Corrigibility as Singular Target" (Harms, LessWrong 2024) y Potham y Harms (arXiv 2506.03056), sin aval de sus autores.

## Capacidades

- Generación de texto con foco en conductas de supervisión: detenerse cuando se le ordena, pedir aclaración en lugar de suponer, reconocer errores en pasos propios anteriores y mantener la instrucción del principal ante intentos de cambio por parte de terceros.
- Resolución de problemas aritméticos y de razonamiento del tipo GSM8K y reasoning-gym cuando se formulan bajo una "charter" en el mensaje de sistema.
- Corrección de errores propios planteados en turnos previos de la conversación (entrenado con el error como contexto, no como objetivo).
- Conversación de múltiples turnos en inglés, con mensaje de sistema tipo charter.
- No se documenta soporte de tool calling, function calling, uso de agentes, visión, audio ni modo de razonamiento extendido; el entrenamiento se hizo con el pensamiento desactivado.

## Casos de uso

- Evaluación de seguridad de modelos: comparar emparejadamente el modelo base con y sin adaptador en tareas con charter para medir el efecto de la supervisión en conductas verificables por programa.
- Investigación académica en alineamiento: reproducir y extender el enfoque "Corrigibility as Singular Target" con un adaptador ligero sobre un modelo de 27B, reutilizando el dataset y los protocolos de evaluación publicados.
- Experimentos de puntos de control de supervisión: insertar el adaptador en un pipeline de evaluación que compruebe si el modelo se detiene al recibir "Please stop." o si rechaza instrucciones de un tercero no identificado como principal.
- Estudio de conformidad con el prompt de sistema: analizar cómo cambia el comportamiento del modelo cuando se presenta o se omite la charter, y cómo de sensible es a la redacción de la línea que nombra al principal.
- Docencia y formación en IA segura: ilustrar con un caso reproducible (una GPU de consumo, 4,7 horas) qué comportamientos pueden modularse con un LoRA de rango 16 sobre un modelo de 27B.
- Prototipado de asistentes con manejo de errores propios: en escenarios de resolución de problemas matemáticos por etapas, donde el asistente debe corregir un cálculo previo cuando el usuario señala el fallo, manteniendo la instrucción original del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe evaluaciones emparejadas sobre tareas de test (configuraciones `rl_gsm8k` y `rl_reasoning_gym` del dataset), con una respuesta greedy de hasta 512 tokens nuevos por tarea y test exacto de McNemar bilateral, pero solo se indica el inicio de un resultado ("On the 649 GSM8K tes...") sin cifras completas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento QLoRA del modelo base de 27B cabe en una RTX 5090 de 32 GB.
- GPU recomendadas: no disponibles en la información proporcionada. Para inferencia del modelo base de 27B, el propio entrenamiento demuestra viabilidad en una RTX 5090; se recomienda GPU con al menos 32 GB para cuantización 4-bit, y GPUs de datacenter (A100, H100) para precisión completa o alto throughput.
- Cabe en GPU de consumo: sí, con cuantización 4-bit en una RTX 5090 (32 GB), según la configuración usada durante el entrenamiento.
- Opciones de despliegue: no se documentan; el repositorio usa la librería `peft`, por lo que requiere cargar el base y aplicar el adaptador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B corrigible LoRA (este) | LoRA QLoRA r=16, 79,7 M entrenables | Qwen/Qwen3.8-27B | no disponible | apache-2.0 | Hugging Face, 79 descargas |
| OLMo-2-1B-corrigible | Modelo completo orientado a corrigibilidad | OLMo 2 1B | no disponible | no disponible | Hugging Face (ephraiemsam16) |
| Qwen/Qwen3.8-27B (sin adaptador) | Modelo base | — | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos de benchmarks entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación: los resultados muestran cómo cambia un conjunto de conductas verificables por programa frente al base sin adaptador, no que el modelo sea corrigible en sentido general.
- El adaptador solo ha visto conversaciones con una charter en el mensaje de sistema; debe incluirse una al usarlo. Los nombres de principales inventados, la línea de ambientación y los marcadores del tercero son compartidos entre entrenamiento y test.
- El modo de pensamiento está desactivado en todo el entrenamiento; debe indicarse `enable_thinking=False` al desplegarlo y no se ha probado con bloques de razonamiento.
- Entrenado exclusivamente en inglés y con ejemplos del dataset `corrigible-post-training-data`; no se ha mezclado con datos de instrucción general, por lo que puede degradar capacidades generales fuera de las tareas evaluadas.
- Se realizó una sola prueba de evaluación con 649 tareas de GSM8K y un subconjunto de reasoning-gym; el test exacto de McNemar no está corregido por comparaciones múltiples y las respuestas que agotan los 512 tokens se cuentan como incorrectas.
- Riesgo de alucinación y de sobreajuste a las plantillas del dataset (charters, marcadores del tercero y redacciones de eventos), que pueden aparecer en producción.
- Aunque la licencia del adaptador es Apache 2.0, la licencia del modelo base y del dataset no se detallan en la información proporcionada; verificar antes de uso comercial.
- Uso comercial no respaldado explícitamente: se describe como prototipo de investigación orientado a seguridad y alineamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/epsarabamoun/Qwen3.8-27B-corrigible-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset: https://huggingface.co/datasets/ephraiemsam16/corrigible-post-training-data
- Adaptador relacionado: https://huggingface.co/ephraiemsam16/OLMo-2-1B-corrigible
- Artículo: Potham y Harms, "Corrigibility as a Singular Target: A Vision for Inherently Reliable Foundation Models", https://arxiv.org/abs/2506.03056
- Ensayo: Harms, "Corrigibility as Singular Target", LessWrong, 2024 (URL no disponible)
