# ismaildlml/Qwen3.5-0.8B-ToolCalling-TR-EN-BF16

## Resumen

Qwen3.5-0.8B-ToolCalling-TR-EN-BF16 es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario ismaildlml, orientado a mejorar las capacidades de tool calling y function calling en turco e inglés. El modelo parte de los pesos originales de Qwen (Apache-2.0) y aplica un LoRA de rango 16 que se fusiona en los pesos, de modo que el checkpoint resultante se carga directamente en Transformers sin necesidad de adaptadores separados.

El problema que aborda es la brecha de rendimiento en tool calling en turco: el modelo base obtiene un 25,6 % de precisión en BFCL en turco, mientras que este ajuste alcanza el 66,8 %. En inglés la mejora es más moderada (de 64,4 % a 82,8 %). El modelo tiene 752.393.024 parámetros y se distribuye en formato BF16 (safetensors), con un tamaño de repositorio de 1,5 GB.

Es relevante porque demuestra que un ajuste fino pequeño y específico (2.080 ejemplos de entrenamiento, 70 % en turco) puede producir mejoras sustanciales en una capacidad concreta de un modelo de menos de mil millones de parámetros, y porque el autor publica resultados comparativos entre el modelo original, la versión BF16, INT8 y W4W8, además de métricas de inferencia en una NVIDIA L4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer decoder-only, segun el tag del Hub) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); el autor evalua tambien INT8 y W4W8 en sus benchmarks |
| Idiomas soportados | tr, en |
| Licencia | no disponible en el Hub; el modelo base Qwen es Apache-2.0 y el autor indica que se deben conservar los avisos upstream |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura qwen3_5_text del modelo Qwen/Qwen3.5-0.8B, un transformer decoder-only de 752 millones de parámetros. El ajuste se realizó mediante un LoRA de rango 16 sobre 2.080 ejemplos de entrenamiento (1.633 únicos), con un 70 % de los datos en turco. El adaptador se fusionó en los pesos finales, por lo que el checkpoint publicado es un modelo completo listo para cargar con `AutoModelForCausalLM`.

Los datos de entrenamiento combinan datos sintéticos bilingües con tres fuentes públicas: bilalabic/turkish-tool-calling (CC BY 4.0), Dbmaxwell/turkish-function-calling (MIT) y el subconjunto de function calling de NousResearch/hermes-function-calling-v1 (Apache-2.0), filtrados y remuestreados. No se indica en la información disponible si se empleó RLHF, DPO u otra técnica de alineación adicional. El autor menciona que algunos tests de evaluación informaron la selección de checkpoint, lo que implica una posible contaminación parcial de la evaluación.

## Capacidades

- Generación de texto en turco e inglés.
- Tool calling y function calling: selección de herramienta y generación de argumentos, evaluado con BFCL (250 ejemplos por idioma).
- Uso mixto de herramientas (mixed tool use) con prompt por defecto.
- Generalización a dominios nuevos de herramientas (new domains).
- Manejo de pares de comandos y prohibiciones en turco (por ejemplo, distinguir `iptal et` de `iptal etme`).
- Razonamiento y matemáticas básicas (GSM8K: 53,30 % en BF16).
- Seguimiento de instrucciones (IFEval: 57,86 % en BF16).
- Comprensión lectora y conocimiento en turco e inglés (Belebele, XQuAD, TurBLiMP, TurkishMMLU).
- Modo thinking desactivable mediante `enable_thinking=False` en la plantilla de chat.

## Casos de uso

- Asistentes de atención al cliente en turco: el modelo puede gestionar conversaciones multi-turno con tool calling para operaciones como cancelar pedidos, consultar estado o modificar reservas, con una precisión BFCL en turco del 66,8 % frente al 25,6 % del modelo base. Es adecuado porque la mejora en turco es el principal objetivo del ajuste.
- Automatización de comandos con validación de intención: en escenarios donde el usuario puede pedir una acción o prohibirla (por ejemplo, `iptal et` frente a `iptal etme`), el modelo distingue pares de comandos con una tasa de acierto del 53 % en BF16, lo que permite construir flujos con confirmación explícita antes de ejecutar la llamada.
- Integración en pipelines de agentes ligeros: con 752 millones de parámetros y 1,4 GB de memoria residente en L4, el modelo cabe en GPUs de consumo y puede desplegarse en entornos con recursos limitados para agentes de un solo paso o cadenas cortas de tool calling.
- Enrutamiento de funciones en aplicaciones bilingües turco-inglés: el modelo selecciona la herramienta y genera argumentos en ambos idiomas, con un 82,8 % en BFCL inglés y un 66,8 % en BFCL turco, útil para backends que atienden a usuarios de ambos idiomas.
- Prototipado e investigación en comportamiento de modelos pequeños: el autor publica una serie de investigación sobre ingeniería de comportamiento en modelos pequeños, y este checkpoint sirve como referencia reproducible para estudiar el efecto de LoRA de rango 16 en tool calling.
- Evaluación de cuantización en producción: el autor compara BF16, INT8 y W4W8, lo que permite usar el checkpoint como base para decidir el nivel de cuantización según el compromiso entre precisión (BFCL turco 66,8 % en BF16 e INT8 frente a 60,4 % en W4W8) y memoria.
- Clasificación y extracción de argumentos en formularios: el modelo puede mapear texto libre en turco o inglés a esquemas JSON de parámetros, útil para extracción estructurada en dominios nuevos (77,22 % en turco y 98,33 % en inglés en la prueba de dominios nuevos).

## Benchmarks y rendimiento

Resultados de tool calling (porcentaje, salvo la última fila que es menor es mejor):

| Tarea (%) | Qwen original | BF16 | INT8 | W4W8 |
|---|---:|---:|---:|---:|
| BFCL · TR | 25,60 | 66,80 | 66,80 | 60,40 |
| BFCL · EN | 64,40 | 82,80 | 83,20 | 74,00 |
| Mixed tool use · TR | 62,00 | 80,00 | 72,00 | 60,40 |
| Mixed tool use · EN | 93,60 | 94,80 | 90,00 | 80,40 |
| New domains · TR | 47,78 | 77,22 | 73,89 | 62,78 |
| New domains · EN | 81,11 | 98,33 | 93,33 | 100,00 |
| Command pairs · TR | 5,00 | 53,00 | 47,00 | 37,50 |
| Unwanted calls · TR (menor es mejor) | 83,50 | 43,50 | 49,00 | 43,00 |

Resultados de lenguaje y razonamiento:

| Tarea (%) | Qwen original | BF16 | INT8 | W4W8 |
|---|---:|---:|---:|---:|
| TurBLiMP · gramática | 76,31 | 75,12 | 74,67 | 72,11 |
| TurkishMMLU · conocimiento | 24,22 | 23,56 | 23,22 | 24,56 |
| Belebele · TR | 37,56 | 39,11 | 37,44 | 35,33 |
| Belebele · EN | 63,11 | 64,11 | 64,00 | 59,22 |
| XQuAD · TR F1 | 33,91 | 35,57 | 34,47 | 31,97 |
| XQuAD · EN F1 | 67,76 | 70,22 | 69,90 | 61,52 |
| IFEval · seguimiento de instrucciones | 52,50 | 57,86 | 56,19 | 47,50 |
| GSM8K · matemáticas | 51,10 | 53,30 | 51,55 | 30,33 |

Rendimiento de inferencia en NVIDIA L4:

| Batch × tokens de entrada | Memoria residente (MiB) | Pico (MiB) | Primer token (ms) | Decodificación (tokens/s) |
|---|---:|---:|---:|---:|
| 1 × 128 | 1.443,22 | 1.481,52 | 76,00 | 22,62 |
| 8 × 512 | 1.443,25 | 2.100,39 | 388,18 | 174,23 |

La decodificación se mide como total del batch. Las cifras de memoria corresponden a este checkpoint y runtime.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,4 GB de memoria residente en BF16 según las mediciones del autor en NVIDIA L4 (1.443 MiB residentes, pico de 1.481 MiB con batch 1 × 128 y 2.100 MiB con batch 8 × 512).
- GPU recomendadas: NVIDIA L4 es la GPU de referencia medida por el autor. Por tamaño, el modelo cabe en GPUs de consumo con al menos 2-4 GB de VRAM libre en BF16, aunque no se publican mediciones en RTX 4090, A100 ni H100.
- Cabe en GPU de consumo: sí, por el tamaño de 752 millones de parámetros y 1,5 GB de pesos; no se especifican modelos concretos de GPU de consumo en la información disponible.
- Opciones de despliegue: Transformers 5.21.0 con Accelerate (ejemplo oficial de la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: en L4, 76 ms hasta el primer token y 22,62 tokens/s con batch 1 × 128; 388,18 ms hasta el primer token y 174,23 tokens/s con batch 8 × 512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-ToolCalling-TR-EN-BF16 | 752.393.024 | no disponible | BFCL TR 66,8 % / EN 82,8 % | no disponible en el Hub (base Apache-2.0) | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 752.393.024 | no disponible | BFCL TR 25,6 % / EN 64,4 % | Apache-2.0 | Hugging Face |
| ismaildlml/Qwen3.5-0.8B-ToolCalling-TR-EN-INT8 | 752.393.024 (INT8) | no disponible | BFCL TR 66,8 % / EN 83,2 % | no disponible | Hugging Face (colección del autor) |
| ismaildlml/Qwen3.5-0.8B-ToolCalling-TR-EN-W4W8 | 752.393.024 (W4W8) | no disponible | BFCL TR 60,4 % / EN 74,0 % | no disponible | Hugging Face (colección del autor) |

No se dispone de datos de otros modelos de la misma categoría (menos de mil millones de parámetros con tool calling en turco) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: el modelo sigue solicitando una herramienta en 87 de 200 casos (43,5 %) en los que el usuario pidió explícitamente no hacerlo, según la métrica de unwanted calls en turco. El autor recomienda confirmar la intención y validar los argumentos antes de ejecutar cualquier llamada.
- Limitaciones de idioma: el ajuste está orientado a turco e inglés; no se garantiza comportamiento en otros idiomas. El conocimiento en turco es bajo (TurkishMMLU 23,56 % en BF16).
- Limitaciones de contexto: la longitud de contexto no está disponible en la información proporcionada.
- Restricciones de licencia: la licencia del checkpoint no está indicada en el Hub. El modelo base es Apache-2.0 y el autor indica que se deben conservar los avisos upstream y revisar los términos de los datos fuente y sintéticos antes de redistribuir.
- Caveats para producción: algunos tests de evaluación informaron la selección de checkpoint, por lo que los resultados pueden estar parcialmente sesgados. En una comprobación separada de 64 casos, el cargador empaquetado W4W8 cambió tres salidas sin cambiar los juicios de corrección. Las cifras de memoria y latencia corresponden a un runtime y checkpoint concretos en NVIDIA L4 y no son extrapolables sin medir.
- El modelo está marcado como "research" en sus tags, lo que sugiere que no está pensado como release de producción sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ismaildlml/Qwen3.5-0.8B-ToolCalling-TR-EN-BF16
- Colección con los tres checkpoints: https://huggingface.co/collections/ismaildlml/qwen35-08b-toolcalling-tr-en-6b23fea220354b8287381e81
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Revisión concreta del modelo base citada: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Artículo de investigación del autor (turco): https://ismail-konak.com/writing/kucuk-dil-modellerinde-davranis-muhendisligi/
- Dataset bilalabic/turkish-tool-calling: https://huggingface.co/datasets/bilalabic/turkish-tool-calling/tree/bc5c18c7da15811c740682844cdf7a801c7a65f5
- Dataset Dbmaxwell/turkish-function-calling: https://huggingface.co/datasets/Dbmaxwell/turkish-function-calling/tree/46428fa0727ca9b3cf8a64bbe46aba00f0491d78
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1/tree/dae3e1d28cfbcf4b915c04ea1e072030529b4bda
