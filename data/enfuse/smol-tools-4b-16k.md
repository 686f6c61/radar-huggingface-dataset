# enfuse/smol-tools-4b-16k

## Resumen

smol-tools-4b-16k es un modelo de lenguaje de 4.000 millones de parámetros ajustado específicamente para llamadas a herramientas (tool calling) y flujos agénticos, desarrollado por el usuario enfuse y publicado en Hugging Face. Deriva de Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled mediante un ajuste LoRA sobre 7.557 ejemplos que incluyen conversaciones multi-turno con uso de herramientas de hasta 16.000 tokens.

El problema que resuelve es la fiabilidad en la selección y generación estructurada de llamadas a herramientas en contextos largos: frente a la variante original de 4K de contexto, esta versión amplía la ventana a 16K manteniendo una F1 de selección de herramienta del 94,8% y un 100% de validez JSON en la evaluación declarada por el autor. Es relevante porque demuestra que un modelo de tamaño reducido puede sostener flujos agénticos multi-paso con salidas estructuradas estables, lo que lo hace desplegable en GPUs de consumo y dispositivos edge.

La arquitectura es Qwen3_5ForCausalLM, de 32 capas con atención híbrida (24 capas de atención lineal y 8 de atención completa), lo que reduce el coste de memoria en inferencia con contexto largo. Se distribuye en safetensors BF16 y en GGUF (Q8_0 y Q4_K_M) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer decoder-only, atención híbrida: 24 capas lineales + 8 de atención completa, 32 capas en total) |
| Parametros totales | 4B (aproximadamente 4.000 millones, según la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (16K) |
| Tipos de cuantizacion | BF16 (safetensors), Q8_0 (GGUF), Q4_K_M (GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 9,7 GB) y GGUF (Q8_0 4,9 GB; Q4_K_M 2,9 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5 con 32 capas, de las cuales 24 emplean atención lineal y 8 atención completa. Esta combinación híbrida reduce el coste computacional y de memoria en secuencias largas, lo que permite sostener una ventana de 16K tokens con un modelo de 4B parámetros. La arquitectura base es Qwen3_5ForCausalLM, orientada a generación de texto (la model card indica explícitamente que el modelo es text-only, pese a que las etiquetas de Hugging Face incluyan image-text-to-text).

El ajuste se realizó con LoRA sobre el modelo base Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled, que a su vez es un modelo destilado con capacidad de razonamiento. El conjunto de entrenamiento consta de 7.557 ejemplos que incluyen conversaciones multi-turno con uso de herramientas de hasta 16K tokens, cubriendo escenarios de llamadas paralelas, secuenciales, recuperación de errores y razonamiento previo a la selección de herramienta. No se detalla en la información disponible si hubo fases adicionales de RLHF o DPO, ni el número total de tokens de entrenamiento.

## Capacidades

- Generación de texto y razonamiento previo a la acción (la model card menciona etiquetas think para el modo de razonamiento).
- Selección de herramientas a partir de un conjunto proporcionado en inferencia, con F1 del 94,8% en la evaluación declarada.
- Generación de salidas estructuradas en JSON dentro de etiquetas `tool_call`, con 100% de validez JSON y 100% de corrección de argumentos.
- Llamadas a múltiples herramientas en paralelo y en secuencia con dependencias entre pasos.
- Rechazo correcto de herramientas cuando no son necesarias (100% de precisión en el escenario no-tool).
- Recuperación de errores ante entradas malformadas o datos ausentes (F1 de 1,000 en el escenario error_recovery).
- Soporte de conversaciones multi-turno con acumulación de resultados de herramientas en contexto de hasta 16K tokens.
- Capacidad de generalización a esquemas de herramientas nuevos no vistos durante el entrenamiento, según declara el autor.
- Capacidades multilingües: limitadas al inglés según el campo language de la model card.

## Casos de uso

- Agentes de atención al cliente con acceso a herramientas: el modelo puede gestionar conversaciones multi-turno de 5 a 10 rondas acumulando resultados de consultas a bases de datos o búsquedas web, gracias a la ventana de 16K tokens y a su F1 de 0,948 en selección de herramienta.
- Automatización de operaciones con shell y ficheros: las herramientas de entrenamiento incluyen `shell_command`, `read_file`, `write_file` y `list_directory`, lo que permite construir asistentes que ejecutan tareas de sistema dentro de un bucle agéntico con recuperación de errores.
- Asistentes de análisis de documentos largos con herramientas: la ventana de 16K permite cargar extractos extensos de documentos y decidir en cada paso si se necesita una búsqueda web, una consulta a base de datos o una llamada a Python para procesar el contenido.
- Integración en pipelines de CI/CD para generación de acciones estructuradas: la validez JSON del 100% y la corrección de argumentos del 100% reducen la necesidad de validadores y reintentos al invocar APIs desde el modelo.
- Despliegue en dispositivos edge: la versión GGUF Q4_K_M de 2,9 GB cabe en Jetson Orin Nano, Raspberry Pi 5 o teléfonos, permitiendo asistentes locales con tool calling sin conexión a la nube.
- Enrutamiento de consultas en sistemas RAG: el modelo puede decidir si una pregunta requiere búsqueda web, consulta a base de datos o respuesta directa (100% de precisión en no-tool), actuando como clasificador de intención antes de invocar el recuperador.
- Orquestación de tareas con múltiples herramientas en paralelo: los escenarios multi_tool_parallel y multi_tool_sequential obtienen F1 de 1,000, lo que lo hace adecuado para planificadores que disparan varias llamadas independientes en una sola ronda.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre una evaluación held-out de 200 ejemplos (no verificados):

| Metrica | smol-tools-4b (4K) | smol-tools-4b-16k | Delta |
|---|---|---|---|
| Tool Selection F1 | 0,955 | 0,948 | -0,7% |
| Tool Precision | 0,955 | 0,948 | -0,7% |
| Tool Recall | 0,980 | 0,975 | -0,5% |
| JSON Validity | 100% | 100% | — |
| Argument Correctness | 100% | 100% | — |
| No-Tool Accuracy | 100% | 100% | — |
| Contexto maximo | 4.096 | 16.384 | 4x |

Desglose por escenario (modelo 16K):

| Escenario | F1 | Ejemplos | Descripcion |
|---|---|---|---|
| multi_tool_parallel | 1,000 | 18 | Varias llamadas independientes |
| multi_tool_sequential | 1,000 | 36 | Llamadas encadenadas con dependencias |
| no_tool_needed | 1,000 | 18 | Preguntas resolubles sin herramientas |
| error_recovery | 1,000 | 18 | Entradas malformadas o datos ausentes |
| single_tool | 0,962 | 53 | Una sola llamada necesaria |
| reasoning_heavy | 0,876 | 35 | Razonamiento complejo antes de elegir herramienta |
| complex_multi_step | 0,818 | 22 | Flujos multi-paso con planificación |

Rendimiento por formato de cuantización (Tool F1 declarado):

| Formato | Tamano | Tool F1 |
|---|---|---|
| BF16 safetensors | 9,7 GB | 0,948 |
| Q8_0 GGUF | 4,9 GB | 0,923 |
| Q4_K_M GGUF | 2,9 GB | 0,928 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 10 GB de pesos más overhead de KV cache; con 16K de contexto y atención híbrida, el overhead es menor que en un transformer de atención completa equivalente.
- VRAM estimada en Q8_0: alrededor de 5-6 GB, apto para GPUs de 8 GB o Jetson Orin NX/AGX.
- VRAM estimada en Q4_K_M: alrededor de 3-4 GB, apto para Jetson Orin Nano, Raspberry Pi 5 y algunos teléfonos de gama alta.
- GPUs recomendadas: A100, H100 o L40S para BF16 con throughput alto; RTX 4090 y RTX 3090 para BF16 con holgura; RTX 4070/4080 o GPUs de 8 GB para Q8_0; GPUs integradas o dispositivos edge para Q4_K_M.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores en BF16; en GPUs de 8 GB con Q8_0; en GPUs de 4-6 GB con Q4_K_M.
- Opciones de despliegue: transformers (BF16), vLLM (BF16, según la model card), llama.cpp, Ollama y llama-cpp-python para GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool F1 declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smol-tools-4b-16k | 4B | 16K | 0,948 | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| smol-tools-4b | 4B | 4K | 0,955 | Apache 2.0 | Hugging Face |
| smol-tools-4b-32k | 4B | 32K | no disponible | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled (base) | 4B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa con modelos de otras familias orientados a tool calling (por ejemplo, variantes de Qwen, Llama o Mistral ajustadas para function calling) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo está entrenado y etiquetado únicamente para inglés; el rendimiento en castellano u otros idiomas no está evaluado y previsiblemente será inferior.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al derivar de un modelo base destilado de un modelo mayor, puede heredar sesgos de ese linaje.
- Alucinación: aunque la validez JSON es del 100% en la evaluación declarada, no se han publicado métricas de fidelidad factual ni de alucinación en argumentos semánticamente plausibles pero incorrectos.
- Escenarios complejos: la F1 cae a 0,818 en complex_multi_step y a 0,876 en reasoning_heavy, por lo que los flujos con planificación larga o razonamiento intensivo son el punto débil relativo.
- Cuantización: la F1 baja de 0,948 en BF16 a 0,923-0,928 en GGUF; para producción con requisitos estrictos de precisión conviene BF16.
- Contexto: aunque soporta 16K, el entrenamiento se realizó con ejemplos de hasta 16K; no hay evidencia de generalización más allá de esa ventana.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base tiene su propia licencia no detallada en la información disponible; conviene verificar la cadena de licencias antes de producción.
- Modelo text-only: pese a las etiquetas de Hugging Face que incluyen image-text-to-text, la model card indica explícitamente que la arquitectura es text-only; no debe asumirse capacidad multimodal.
- Resultados no verificados: todas las métricas declaradas en el model-index tienen `verified: false`; no hay evaluación independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/enfuse/smol-tools-4b-16k
- Variante 4K: https://huggingface.co/enfuse/smol-tools-4b
- Variante 32K: https://huggingface.co/enfuse/smol-tools-4b-32k
- Modelo base: https://huggingface.co/Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
