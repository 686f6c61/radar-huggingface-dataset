# enfuse/smol-tools-4b-32k

## Resumen

smol-tools-4b-32k es un modelo de lenguaje de 4.000 millones de parámetros desarrollado por enfuse, especializado en tool calling (llamada a funciones) y flujos agénticos con una ventana de contexto de 32.768 tokens. Parte del modelo base Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled y se ha ajustado mediante LoRA sobre 8.059 ejemplos que incluyen conversaciones multi-turno con herramientas de hasta 32K tokens.

El modelo resuelve un problema concreto: mantener la precisión en la selección y ejecución de herramientas a lo largo de sesiones agénticas largas, donde se acumulan resultados de herramientas, consultas a bases de datos o páginas web extensas. Frente a su predecesor smol-tools-4b (contexto de 4K), amplía la ventana 8 veces con una caída de solo 1,5 puntos porcentuales en F1 de selección de herramientas (0,940 frente a 0,955).

Es relevante porque demuestra que un modelo de 4B puede sostener tool calling fiable (100% de validez JSON y 100% de corrección de argumentos en la evaluación del autor) en contextos largos, lo que lo hace desplegable en GPUs de consumo, dispositivos edge como Jetson Orin o incluso Raspberry Pi 5 en cuantización Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM, transformer híbrido (32 capas: 24 de atención lineal + 8 de atención completa) |
| Parametros totales | 4B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | BF16 safetensors, GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForCausalLM, un transformer de 32 capas con atención híbrida: 24 capas de atención lineal y 8 de atención completa. Esta combinación reduce el coste de memoria en inferencia con contextos largos, lo que permite operar con 32K tokens sin un crecimiento excesivo de la caché KV.

El ajuste se realizó con LoRA sobre el modelo base Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled, que a su vez es un destilado de razonamiento. El conjunto de entrenamiento consta de 8.059 ejemplos con conversaciones multi-turno de uso de herramientas de hasta 32K tokens. El autor entrenó con 15 herramientas (`web_search`, `get_webpage`, `execute_python`, `read_file`, `write_file`, `list_directory`, `send_email`, `get_current_datetime`, `calculate`, `translate`, `get_weather`, `create_calendar_event`, `database_query`, `http_request`, `shell_command`), aunque el modelo generaliza a esquemas nuevos proporcionados en inferencia. No se detalla en la información disponible si hubo RLHF o DPO adicionales.

## Capacidades

- Selección de herramientas con F1 de 0,940 en la evaluación del autor.
- Generación de salida estructurada en formato de etiquetas tool_call con JSON válido (100% de validez reportada).
- Rechazo correcto de herramientas cuando no son necesarias (100% de precisión en no-tool accuracy).
- Llamadas múltiples en paralelo y en secuencia con dependencias entre ellas.
- Recuperación de errores ante entradas malformadas o datos ausentes.
- Razonamiento previo a la selección de herramienta en escenarios complejos (etiquetas think del modelo base).
- Conversaciones multi-turno largas con resultados de herramientas acumulados en contexto (hasta 32K tokens).
- Soporte de function calling con esquemas JSON arbitrarios en inferencia.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Agentes de búsqueda web: el modelo encadena `web_search` y `get_webpage` en sesiones de 10-20 rondas acumulando resultados en el contexto de 32K tokens, lo que permite razonar sobre múltiples páginas sin perder el hilo.
- Automatización de operaciones con bases de datos: usa `database_query` para consultas que devuelven cientos de filas y decide la siguiente acción a partir de esos resultados, gracias a la ventana extendida.
- Asistentes de escritorio y automatización de archivos: combina `list_directory`, `read_file` y `write_file` en flujos secuenciales para tareas de organización documental, con recuperación de errores cuando faltan ficheros.
- Ejecución de código y análisis: llama a `execute_python` y `calculate` para resolver cálculos y procesar datos intermedios dentro de una misma sesión agéntica.
- Orquestación de tareas de calendario y correo: encadena `create_calendar_event` y `send_email` en flujos multi-paso con dependencias (por ejemplo, crear un evento y notificar a los asistentes).
- Despliegue en dispositivos edge: con GGUF Q4_K_M (2,9 GB) funciona en Jetson Orin Nano, Raspberry Pi 5 o móviles, adecuado para agentes locales de automatización del hogar o asistentes offline.
- Integración en pipelines de CI/CD como componente de function calling: su 100% de validez JSON y corrección de argumentos reduce la necesidad de validación y reintentos en la capa de orquestación.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre una evaluación held-out de 200 ejemplos:

| Metrica | smol-tools-4b (4K) | smol-tools-4b-32k | Delta |
|---|---|---|---|
| Tool Selection F1 | 0,955 | 0,940 | -1,5% |
| Tool Precision | 0,955 | 0,940 | -1,5% |
| Tool Recall | 0,980 | 0,965 | -1,5% |
| JSON Validity | 100% | 100% | — |
| Argument Correctness | 100% | 100% | — |
| No-Tool Accuracy | 100% | 100% | — |
| Max Context | 4.096 | 32.768 | 8x |

Desglose por escenario del modelo 32K:

| Escenario | F1 | Ejemplos | Descripcion |
|---|---|---|---|
| multi_tool_parallel | 1,000 | 18 | Llamadas independientes en paralelo |
| no_tool_needed | 1,000 | 18 | Preguntas resolubles sin herramientas |
| multi_tool_sequential | 0,972 | 36 | Llamadas encadenadas con dependencias |
| error_recovery | 0,944 | 18 | Manejo de entradas malformadas o datos ausentes |
| single_tool | 0,943 | 53 | Una única llamada necesaria |
| reasoning_heavy | 0,914 | 35 | Razonamiento complejo antes de seleccionar herramienta |
| complex_multi_step | 0,818 | 22 | Flujos multi-paso con planificación |

Rendimiento por formato (según la model card):

| Formato | Tamano | Tool F1 |
|---|---|---|
| BF16 safetensors | 9,7 GB | 0,940 |
| GGUF Q8_0 | 4,9 GB | 0,918 |
| GGUF Q4_K_M | 2,9 GB | 0,925 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10-12 GB en BF16 (pesos de 9,7 GB más caché KV para 32K tokens); alrededor de 5-6 GB en Q8_0 y 3-4 GB en Q4_K_M.
- GPU recomendadas: A100, H100 o L40S para producción en BF16 con contexto completo; RTX 4090 o RTX 3090 para BF16 con margen; GPUs de 8 GB o más para Q8_0.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 y similares en BF16 o Q8_0; en GPUs de 4-6 GB solo en Q4_K_M.
- Dispositivos edge: Jetson Orin NX/AGX con Q8_0; Jetson Orin Nano, Raspberry Pi 5 y móviles con Q4_K_M.
- Opciones de despliegue: transformers y vLLM para BF16 safetensors; llama.cpp, Ollama y llama-cpp-python para GGUF.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool Selection F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smol-tools-4b-32k | 4B | 32.768 | 0,940 | Apache 2.0 | HF (safetensors + GGUF) |
| smol-tools-4b | 4B | 4.096 | 0,955 | Apache 2.0 | HF (safetensors + GGUF) |
| smol-tools-4b-16k | 4B | 16.384 | no disponible | Apache 2.0 | HF (safetensors + GGUF) |
| Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled | 4B | no disponible | no disponible | no disponible | HF |

La comparativa se limita a la familia smol-tools del mismo autor, ya que no se dispone de datos de benchmarks de modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados externamente; la evaluación consta de 200 ejemplos.
- El escenario más débil es complex_multi_step con F1 de 0,818, por lo que los flujos agénticos con planificación compleja requieren validación adicional.
- El modelo está entrenado únicamente en inglés; no se garantiza rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación en argumentos de herramientas no cubiertas por el conjunto de entrenamiento; el autor afirma generalización a esquemas nuevos, pero no se aportan métricas específicas de generalización fuera de las 15 herramientas de entrenamiento.
- El modelo está orientado a tool calling; su calidad como modelo conversacional general no está evaluada en la información disponible.
- Sesgos conocidos: no disponible en la documentación proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled, cuya licencia no figura en la información disponible.
- El recuento de parámetros de 4B no está verificado; el tamaño del repo (18,6 GB) incluye todos los formatos y no debe usarse para inferir VRAM.
- La caché KV para 32K tokens puede consumir varios GB adicionales en BF16; conviene medir el consumo real en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/enfuse/smol-tools-4b-32k
- Modelo base: https://huggingface.co/Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled
- Variante 16K: https://huggingface.co/enfuse/smol-tools-4b-16k
- Variante 4K: https://huggingface.co/enfuse/smol-tools-4b
- GGUF de la variante 4K: https://huggingface.co/enfuse/smol-tools-4b-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
