# johnrobinsn/CogCore-Qwen3.5-4B-GGUF

## Resumen

CogCore-Qwen3.5-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo CogCore-Qwen3.5-4B (v0.1), un ajuste fino de Qwen/Qwen3.5-4B orientado a razonamiento ejecutivo, uso de herramientas y comportamiento agentico, publicado por el usuario johnrobinsn. El modelo base tiene 4.205.751.296 parametros y esta pensado para ejecutarse en llama.cpp, Ollama y LM Studio sobre Apple Silicon (Metal), NVIDIA (CUDA), AMD (ROCm/Vulkan) y CPU.

La relevancia de esta publicacion reside en que solo se distribuyen las cuantizaciones verificadas empiricamente contra CognitiveBench v0.3.0-rfc (168 tareas deterministas de funcion ejecutiva x 2 semillas = 336 evaluaciones por modo). El autor reporta que Q8_0 mantiene el rendimiento del BF16 original (100,3 % en modo Thinking y 100,6 % en modo Direct) con la mitad del tamano en disco, y que Q4_K_M conserva un 94,2 % / 95,0 % de retencion en un archivo de 2,54 GiB.

Incluye ademas un proyector multimodal opcional (mmproj en BF16) derivado del codificador de vision original de Qwen3.5-4B, lo que permite entrada de imagenes en llama.cpp. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (valor usado en la configuracion recomendada de llama-server) |
| Tipos de cuantizacion | Q8_0 (8,51 BPW, 4,16 GiB), Q4_K_M (5,19 BPW, 2,54 GiB); proyector vision en BF16 (644 MiB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); variantes adicionales del modelo base en BF16 y FP8 |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es un ajuste fino de Qwen/Qwen3.5-4B con 4.205.751.296 parametros. Las etiquetas del repositorio mencionan "cognitive-core", "reasoning", "rlvr" y "tool-use", lo que sugiere un entrenamiento con refuerzo verificado por reglas (RLVR) orientado a razonamiento y uso de herramientas, aunque la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. No se dispone de informacion sobre innovaciones arquitectonicas especificas (atencion lineal, decodificacion especulativa, etc.) mas alla de las heredadas del modelo base.

El modelo soporta dos modos de operacion controlados mediante la plantilla de chat: modo Thinking (etiquetas think, activado con `enable_thinking: True`) y modo Direct (`enable_thinking: False`). El autor recomienda parametros de decodificacion distintos para cada modo: en Thinking, `temperature=0.6, top_p=0.95, top_k=20` (o `temperature=1.0, presence_penalty=1.5` para suprimir bucles en Q4_K_M); en Direct, `temperature=0.0` o `temperature=0.7, top_p=0.8` para prosa abierta. El proyector multimodal opcional reutiliza sin modificaciones el codificador de vision original de Qwen3.5-4B.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de modo Thinking (razonamiento explicito con etiquetas think) y modo Direct (respuesta directa sin razonamiento intermedio).
- Razonamiento ejecutivo y multi-paso, evaluado especificamente en CognitiveBench v0.3.0-rfc con 168 tareas deterministas de funcion ejecutiva.
- Uso de herramientas (tool calling / function calling), con una metrica especifica de eficiencia de herramientas reportada en la model card (58,7 % en Q8_0 Thinking).
- Comportamiento agentico con control de bucles: el autor reporta tasas de fallo por bucle del 17,3 % (Q8_0 Thinking) y 10,4 % (Q8_0 Direct), inferiores o comparables al BF16 de referencia.
- Entrada multimodal de imagenes mediante el proyector mmproj opcional en llama.cpp (codificador de vision de Qwen3.5-4B).
- Capacidades multilingues limitadas al ingles segun los metadatos del repositorio.
- Integracion con endpoints compatibles (tag `endpoints_compatible`) y plantilla Jinja (`--jinja`) para llama-server.

## Casos de uso

- Agentes autonomos en local: el modelo puede ejecutar tareas multi-paso con llamadas a herramientas en equipos sin GPU de datacenter, gracias a que Q4_K_M ocupa 2,54 GiB y Q8_0 4,16 GiB, con una ventana de 32.768 tokens para mantener el estado de la tarea.
- Asistentes de razonamiento en edge computing: en modo Thinking con Q8_0 se obtiene un 58,13 en CognitiveBench, ligeramente por encima del BF16 de referencia (57,99), lo que permite desplegar razonamiento de calidad en portatiles o mini-PC con CPU o GPU integrada.
- Automatizacion de flujos con tool calling: la eficiencia de herramientas reportada (58,7 % en Q8_0 Thinking) y la compatibilidad con `--jinja` y `--reasoning-format deepseek` facilitan la integracion en pipelines que requieren invocacion estructurada de funciones.
- Procesamiento de documentos con imagenes: con el proyector mmproj BF16 (644 MiB) se pueden pasar capturas, formularios o diagramas a llama.cpp para extraccion de informacion combinada con razonamiento textual.
- Prototipado rapido en Ollama o LM Studio: el formato GGUF y los dos tamanos publicados permiten probar el modelo en curaduria de prompts y evaluacion de agentes antes de pasar a BF16 o FP8 en vLLM/SGLang.
- Evaluacion comparativa de cuantizaciones: el repositorio publica resultados deterministas (temperature=0.0, 336 evaluaciones por modo) que sirven como referencia para decidir entre Q8_0 y Q4_K_M segun restricciones de memoria y tolerancia a bucles.
- Chat conversacional en ingles con contexto largo: la ventana de 32.768 tokens y el modo Direct con temperature=0.0 son adecuados para resumen y preguntas sobre documentos extensos en entornos sin acceso a la nube.

## Benchmarks y rendimiento

Resultados reportados por el autor en CognitiveBench v0.3.0-rfc (media de 2 semillas s202601 y s202602, temperature=0.0, max_tokens 8192 en Thinking y 4096 en Direct, 0 errores de ejecucion):

Modo Thinking:

| Variante | Tamano | Motor | Overall | Retencion vs BF16 | Non-Loop Acc | Fallos de integridad/bucle | Tool Eff | Tok/caso |
|---|---|---|---|---|---|---|---|---|
| BF16 (baseline) | 8,02 GiB | vLLM | 57,99 | 100,0 % | 66,4 % | 13,7 % | 58,2 % | 3.684 |
| Q8_0 | 4,16 GiB | llama.cpp | 58,13 | 100,3 % | 69,9 % | 17,3 % | 58,7 % | 3.755 |
| Q4_K_M | 2,54 GiB | llama.cpp | 54,62 | 94,2 % | 67,9 % | 21,4 % | 54,0 % | 4.001 |
| Qwen/Qwen3.5-4B stock BF16 | 8,02 GiB | vLLM | 42,73 | — | 56,2 % | 28,9 % | 47,9 % | 6.007 |

Modo Direct (`enable_thinking=false`):

| Variante | Tamano | Motor | Overall | Retencion vs BF16 | Non-Loop Acc | Fallos de integridad/bucle | Tool Eff | Tok/caso |
|---|---|---|---|---|---|---|---|---|
| BF16 (baseline) | 8,02 GiB | vLLM | 45,75 | 100,0 % | 51,3 % | 12,2 % | 51,6 % | 1.210 |
| Q8_0 | 4,16 GiB | llama.cpp | 46,00 | 100,6 % | 51,0 % | 10,4 % | 52,1 % | 1.235 |
| Q4_K_M | 2,54 GiB | llama.cpp | 43,47 | 95,0 % | 49,0 % | 11,9 % | 48,9 % | 1.309 |

Control adicional en llama.cpp con BF16 (s202601): 54,34 en Thinking (17,9 % de fallos de integridad) y 45,20 en Direct (13,7 %). Segun el autor, esto implica que Q8_0 no pierde nada por cuantizacion y que Q4_K_M anade aproximadamente un 3,5 % de sobrecoste en bucles frente al BF16 en el mismo motor, superando aun al Qwen3.5-4B stock BF16 en Thinking en +11,9 puntos con un archivo de 2,54 GiB.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: Q8_0 ocupa 4,16 GiB de pesos; Q4_K_M ocupa 2,54 GiB. A estos valores hay que sumar la cache KV para la ventana configurada (32.768 tokens en la configuracion recomendada) y el overhead del motor.
- Proyector de vision opcional: 644 MiB adicionales en BF16 para entrada de imagenes.
- GPU recomendadas: cualquier GPU con al menos 6-8 GiB de VRAM para Q8_0 con contexto largo; 4-6 GiB para Q4_K_M. El autor menciona soporte para Apple Silicon (Metal), NVIDIA (CUDA), AMD (ROCm/Vulkan) y CPU.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060/4060 (8-12 GiB) y superiores para Q8_0, y en GPUs de 6 GiB para Q4_K_M con contexto moderado.
- Opciones de despliegue: llama.cpp (llama-server con `-ngl 99 --flash-attn on --ctx-size 32768 --jinja --reasoning-format deepseek`), Ollama, LM Studio. Para las variantes BF16 y FP8 del modelo base se indica vLLM y SGLang.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card solo reporta el consumo de tokens por caso en la evaluacion (3.755-4.001 en Thinking y 1.235-1.309 en Direct para las variantes GGUF).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CognitiveBench Thinking) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-Qwen3.5-4B-GGUF Q8_0 | 4,2 B | 32.768 (config. recomendada) | 58,13 | Apache-2.0 | GGUF en HF (llama.cpp, Ollama, LM Studio) |
| CogCore-Qwen3.5-4B BF16 | 4,2 B | 32.768 (config. recomendada) | 57,99 | Apache-2.0 | BF16 en HF (vLLM, SGLang) |
| CogCore-Qwen3.5-4B-FP8 | 4,2 B | 32.768 (config. recomendada) | no disponible | Apache-2.0 | FP8 en HF (vLLM, SGLang) |
| Qwen/Qwen3.5-4B stock BF16 | 4,2 B | no disponible | 42,73 | Apache-2.0 | BF16 en HF |

La comparativa con otros modelos de 4B de terceros (Llama, Gemma, Phi, etc.) no esta disponible en la informacion proporcionada; la unica referencia publicada es frente al Qwen3.5-4B original.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al derivar de Qwen3.5-4B hereda los del modelo base, no detallados aqui.
- Riesgo de alucinacion: el propio autor reporta tasas de fallo de integridad/bucle del 10,4 %-21,4 % segun variante y modo, lo que indica que el modelo puede entrar en bucles o producir salidas inconsistentes en tareas agenticas; se recomienda usar los parametros de decodificacion sugeridos y, en Q4_K_M, `presence_penalty=1.5` en Thinking.
- Limitaciones de idioma: el modelo esta etiquetado solo en ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- Limitaciones de contexto: la ventana de 32.768 tokens es la configuracion recomendada en llama-server; no se especifica si el modelo soporta contextos mayores.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; se hereda del modelo base Qwen/Qwen3.5-4B.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta y la version es v0.1, por lo que no hay validacion de la comunidad; los benchmarks son autoinformados por el autor con una unica suite (CognitiveBench) y no se han publicado resultados en benchmarks estandar como MMLU o HumanEval. El modo Thinking consume aproximadamente tres veces mas tokens por caso que el modo Direct (3.755 frente a 1.235 en Q8_0), con el impacto en coste y latencia que ello implica. Q4_K_M presenta mayor tasa de bucles que Q8_0 (21,4 % frente a 17,3 % en Thinking).

## Enlaces

- Repositorio GGUF: https://huggingface.co/johnrobinsn/CogCore-Qwen3.5-4B-GGUF
- Modelo base BF16: https://huggingface.co/johnrobinsn/CogCore-Qwen3.5-4B
- Variante FP8: https://huggingface.co/johnrobinsn/CogCore-Qwen3.5-4B-FP8
- CognitiveBench: https://johnrobinsn.github.io/cognitive-bench/
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
