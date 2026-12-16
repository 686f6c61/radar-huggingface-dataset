# ColeAImodels/cole-2b

## Resumen

Cole 2B es un ajuste fino (LoRA fusionado) de Qwen/Qwen3.5-2B, desarrollado por ColeAImodels, orientado a funcionar como agente de programación dentro de Cole, un asistente de IA que se ejecuta en el propio ordenador del usuario. El modelo aprende a leer un proyecto, editar ficheros con las herramientas de Cole, ejecutar comandos y tests, y responder con un resumen breve.

Se trata de un modelo de 2B parámetros con arquitectura híbrida de atención lineal y SSM (heredada de Qwen3.5), con capacidad de entrada imagen-texto en el modelo base. Su relevancia radica en que demuestra que un ajuste fino muy acotado (169 ejecuciones, 395 pasos, 1,3 millones de tokens de datos generados por un profesor Qwen3.5 9B) puede convertir un modelo de 2B en un agente de código funcional que cabe en una GPU de consumo de 6 GB.

El modelo se distribuye en safetensors (modelo completo fusionado para Transformers) y en GGUF de 16 bits (3,9 GB) con un layout de tensores específico para el motor de Ollama. No emplea paso de razonamiento (sin etiquetas think) y su licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención lineal y SSM (base Qwen3.5), ajuste LoRA fusionado |
| Parametros totales | 2B (según el nombre del modelo y el modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF 16 bits (3,9 GB); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (modelo completo fusionado), GGUF (16 bits) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, una arquitectura híbrida que combina capas de atención lineal con capas SSM. En el GGUF, las capas de atención lineal mantienen `attn_qkv`, `attn_gate`, `ssm_beta` y `ssm_alpha` como tensores separados, que es el layout que carga el motor de Ollama. La parte de visión del modelo base queda sin cambios, por lo que el modelo conserva la capacidad imagen-texto heredada.

El entrenamiento consistió en QLoRA sobre todas las capas lineales del modelo de lenguaje (rango 16, alpha 32, dropout 0,05), con base cuantizada en 4 bits NF4, 3 épocas, tasa de aprendizaje 2e-4 con warmup y decaimiento coseno, ejecutado en una única RTX 5060 de portátil con 8 GB. Los datos se generaron con un profesor Qwen3.5 9B ejecutado en Ollama dentro de Cole: unas 190 tareas de tipos como corregir o encontrar un bug, escribir una función y su test, renombrar entre ficheros, cambiar una configuración, responder a partir del proyecto, contar líneas con un comando, hacer pasar tests fallidos, añadir un flag de línea de comandos, dar una herramienta nueva al agente y chat plano. Cada tarea tenía un script de verificación; solo se conservaron las ejecuciones que pasaron y terminaron limpiamente (169 ejecuciones, 395 pasos, 1,3 millones de tokens). La pérdida se calculó únicamente sobre los turnos propios de Cole. El adaptador se fusionó en los pesos bfloat16.

## Capacidades

- Generación de texto conversacional en inglés, sin paso de razonamiento (no usa etiquetas think).
- Edición de ficheros mediante las herramientas de Cole (lectura de proyecto, escritura y modificación de ficheros).
- Ejecución de comandos de shell y tests dentro del entorno de Cole.
- Soporte de tool calling / function calling en el contexto del agente Cole, incluida la capacidad de incorporar herramientas nuevas al agente.
- Razonamiento multi-paso orientado a tareas de programación: localizar bugs, escribir funciones con tests, renombrar símbolos entre ficheros, modificar configuraciones.
- Respuesta a preguntas sobre el contenido del proyecto (preguntas y respuestas sobre código).
- Capacidad imagen-texto heredada del modelo base Qwen3.5-2B (la parte de visión no se modificó).
- Multilingüe: limitado al inglés según la model card.

## Casos de uso

- Agente de programación local en Cole: el modelo se usa como el agente de código de Cole, leyendo el proyecto, editando ficheros y ejecutando comandos y tests antes de devolver un resumen. Es su caso de uso principal y para el que fue entrenado.
- Corrección de bugs en repositorios pequeños: el modelo puede localizar y corregir un bug ejecutando los tests del proyecto con las herramientas de Cole y verificando que pasan antes de responder.
- Generación de funciones con tests: dado un requisito, el modelo escribe la función y su test asociado, ejecutándolos para comprobar el resultado.
- Refactorización y renombrado entre ficheros: el modelo puede renombrar símbolos a lo largo de varios ficheros del proyecto usando las herramientas de edición de Cole.
- Automatización de tareas de configuración: cambiar ajustes de configuración del proyecto y validar que los tests siguen pasando.
- Asistente de preguntas sobre el código: responder preguntas sobre el contenido del proyecto directamente desde el repositorio, sin salir del entorno local.
- Ejecución en equipos con GPU de consumo: al caber en 6 GB de VRAM en GGUF de 16 bits, es adecuado para desarrolladores que quieren un agente de código local sin depender de la nube.

## Benchmarks y rendimiento

| Conjunto de evaluación | Cole 2B | Profesor Qwen3.5 9B | Qwen3.5 2B base |
|---|---|---|---|
| 58 tareas nuevas de los mismos tipos (semilla no usada en entrenamiento) | 90% (52/58) | 93% (sobre sus propias tareas) | No evaluado en el mismo conjunto |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La evaluación publicada mide únicamente tareas nuevas de los mismos tipos que las de entrenamiento, por lo que no mide trabajo no familiar para el modelo.

## Requisitos de hardware

- VRAM estimada: el GGUF de 16 bits ocupa 3,9 GB y, según la model card, cabe en una GPU con 6 GB o más.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM; el entrenamiento se realizó en una RTX 5060 de portátil con 8 GB.
- Cabe en GPU de consumo: sí, en GPUs con 6 GB o más.
- Opciones de despliegue: Ollama (con el `Modelfile` incluido en el repositorio), Transformers con los safetensors fusionados. Otras opciones como vLLM o llama.cpp no están documentadas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cole 2B | 2B | No disponible | 90% en 58 tareas de agente de código propias | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Qwen3.5-2B (base) | 2B | No disponible | No evaluado en el mismo conjunto | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (profesor) | 9B | No disponible | 93% sobre sus propias tareas | No disponible en la información | Ollama |

La comparativa con otros modelos de agente de código de 2B no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo no tiene paso de razonamiento (sin etiquetas think): responde directamente.
- Fuera de Cole y sin system prompt, el modelo se identifica como Qwen3.5: el ajuste enseñó el modo de trabajo de Cole, no un nombre nuevo.
- La evaluación (90% en 58 tareas) mide versiones nuevas de los tipos de tarea entrenados, no trabajo no familiar; el rendimiento en tareas fuera de esa distribución es desconocido.
- Solo soporta inglés según la model card.
- La longitud de contexto no está documentada; no se debe asumir la del modelo base sin verificación.
- Riesgo de alucinación no cuantificado en la información disponible.
- La parte de visión no fue ajustada; su comportamiento en tareas de agente no está evaluado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.5-2B enlazada en la model card.
- El GGUF tiene un layout de tensores específico para el motor de Ollama (tensores de atención lineal separados); usarlo con otros motores puede requerir conversión.
- El repositorio tiene 8,5 GB y 0 descargas en el momento de la consulta; el modelo es reciente (creado el 15 de diciembre de 2026) y tiene poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/ColeAImodels/cole-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
- Proyecto Cole: https://cole-cli.pages.dev
