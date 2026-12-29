# Nanthasit/sakthai-context-7b-merged-GGUF

## Resumen
SakThai Context 7B merged (GGUF) es la version cuantizada en formato GGUF del checkpoint fusionado `Nanthasit/sakthai-context-7b-merged`, desarrollado por Nanthasit (Nanthasit Burankum) como parte de la familia SakThai. Se trata de un modelo de lenguaje de 7.615.616.512 parametros derivado de Qwen2.5-7B-Instruct, que combina el comportamiento de uso de herramientas (tool calling) procedente de `sakthai-context-7b-tools` con la capacidad de contexto largo de `sakthai-context-7b-128k`.

El modelo se distribuye exclusivamente como un unico fichero `sakthai-context-7b-merged-Q8_0.gguf` de 8,10 GB (8.098.526.816 bytes), pensado para inferencia en llama.cpp y Ollama, tanto en CPU como en GPU. Es relevante porque permite ejecutar un modelo de 7B con soporte de function calling y contexto largo en hardware de consumo, con licencia Apache 2.0 heredada de Qwen2.5-7B-Instruct.

El repositorio tiene 488 descargas y 1 like, fue creado el 26 de diciembre de 2026 y actualizado el 29 de diciembre de 2026. Los pesos completos en safetensors, el tokenizer y los ficheros de evaluacion residen en el repositorio principal; este repositorio hermano contiene solo los ficheros GGUF comprimidos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen2.5-7B-Instruct (no se detallan capas ni dimensiones en la informacion disponible) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | El repositorio no especifica la ventana nativa; los ejemplos de uso emplean `-c 4096` / `n_ctx=4096`. La variante de origen se denomina `sakthai-context-7b-128k`, pero no se confirma aqui que la ventana sea de 128.000 tokens |
| Tipos de cuantizacion | Unica cuantizacion disponible: Q8_0 (8.098.526.816 bytes) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (heredada de Qwen2.5-7B-Instruct) |
| Formato de pesos | GGUF (llama.cpp / Ollama); los pesos originales safetensors estan en el repositorio base |

## Arquitectura y entrenamiento
El modelo es un checkpoint fusionado (merged) construido sobre Qwen2.5-7B-Instruct. Segun la model card, fusiona dos variantes del autor: el comportamiento de tool use de `sakthai-context-7b-tools` y la capacidad de contexto largo de `sakthai-context-7b-128k`. No se detallan en la informacion disponible el metodo de fusion exacto (por ejemplo, weight merging o model soup), el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

Los datasets declarados en las etiquetas del Hub son `Nanthasit/sakthai-combined-v6`, `Nanthasit/sakthai-combined-v7` y `Nanthasit/sakthai-irrelevance-supplement`. Este ultimo sugiere un tratamiento especifico de datos irrelevantes, orientado probablemente a mejorar la deteccion de consultas que no requieren invocar herramientas, aunque no se aportan detalles tecnicos al respecto. El checkpoint base tiene una identidad definida en la model card (SakThai, valor "Dream") dentro de la familia Sak Family de seis modelos del autor.

## Capacidades
- Generacion de texto conversacional en ingles (`pipeline: text-generation`).
- Soporte de tool calling y function calling (etiquetas `tool-calling` y `function-calling`).
- Uso en flujos de agentes y razonamiento multi-paso (etiqueta `agent`).
- Capacidad de contexto largo heredada de la variante `sakthai-context-7b-128k` (sin cifra de ventana confirmada en este repositorio).
- Inferencia en CPU y GPU mediante llama.cpp y Ollama.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con `llama-cpp-python`.
- Capacidades multilingues: limitado al ingles segun el campo `language` del Hub.

## Casos de uso
- Asistente de function calling en local: el modelo invoca funciones definidas por el desarrollador (por ejemplo, consultas meteorologicas) mediante `create_chat_completion` o `llama-server --jinja`, sin necesidad de API en la nube, lo que encaja en entornos con datos sensibles.
- Agentes sobre documentos largos: combinando un contexto amplio con tool calling, puede leerse un documento extenso y llamar a herramientas de busqueda o extraccion dentro de la misma sesion; es adecuado por su origen en la variante de 128k, siempre que se verifique la ventana real con `llama.cpp`.
- Automatizacion de escritorio o CLI: en una maquina sin GPU potente, la unica cuantizacion Q8_0 permite ejecutar el modelo en CPU con llama.cpp para tareas de clasificacion, redaccion y llamadas a scripts locales.
- Prototipado rapido con Ollama: con `ollama run hf.co/Nanthasit/sakthai-context-7b-merged-GGUF:Q8_0` se despliega un endpoint conversacional en minutos para pruebas de concepto de agentes.
- Procesamiento de informacion irrelevante en pipelines de agentes: el dataset `sakthai-irrelevance-supplement` apunta a filtrar consultas que no deben disparar llamadas a herramientas, util en sistemas donde hay que decidir cuando invocar una API y cuando responder directamente.
- Servidor de chat autoalojado para equipos pequenos: al ser un GGUF unico de 8,1 GB con licencia Apache 2.0, puede servirse con `llama-server` o integrarse en aplicaciones Python con `llama-cpp-python`.
- Evaluacion comparativa de modelos de la familia SakThai: el autor mantiene un leaderboard y la coleccion de la familia, por lo que el modelo sirve como punto de referencia reproducible para comparar versiones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el fichero Q8_0 ocupa 8,10 GB, por lo que requiere aproximadamente 9-10 GB de memoria (VRAM o RAM mas overhead de KV cache) para cargarlo completo. La model card no publica cifras de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del fichero, son adecuadas GPU con 12 GB o mas de VRAM.
- Cabe en consumer GPU: si el fichero completo se carga en VRAM, encaja en GPU de 12 GB o superiores; en GPU de 8 GB habria que repartir capas entre GPU y CPU (`n_gpu_layers`) o ejecutar en CPU, opcion contemplada por la etiqueta `cpu-inference`. No se listan modelos concretos de GPU en la model card.
- Opciones de despliegue: llama.cpp (`llama serve`, `llama-server`), Ollama y `llama-cpp-python`. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La ventana de contexto usada en los ejemplos es de 4096 tokens (`-c 4096`, `n_ctx=4096`).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanthasit/sakthai-context-7b-merged-GGUF | 7,62B | no disponible en este repo (variante de origen 128k) | GGUF Q8_0 | Apache 2.0 | Hugging Face (488 descargas) |
| Nanthasit/sakthai-context-7b-merged | no disponible | no disponible | safetensors | Apache 2.0 | Hugging Face (repositorio base) |
| Qwen2.5-7B-Instruct | 7B | 131.072 tokens (segun Qwen2.5; dato no presente en la informacion proporcionada) | safetensors / GGUF en terceros | Apache 2.0 | Hugging Face |
| sakthai-context-7b-tools | no disponible | no disponible | no disponible | Apache 2.0 | Repositorio del autor |

La comparacion se limita a los datos disponibles: no hay cifras de rendimiento para ninguno de los modelos en la informacion proporcionada, y los detalles de contexto y formato de las variantes `tools` y `128k` no estan documentados en este repositorio.

## Limitaciones y advertencias
- Idiomas: el campo `language` del Hub solo declara ingles; no hay soporte documentado de espanol ni de tailandes, pese al nombre "SakThai".
- Unica cuantizacion disponible: solo existe Q8_0, por lo que no se puede reducir el peso por debajo de ~8,1 GB sin recurrir a cuantizaciones de terceros.
- Contexto: la ventana real del checkpoint fusionado no se especifica en el repositorio; los ejemplos usan 4096 tokens. Hay que verificar el limite con el parametro `-c` o `n_ctx` antes de usarlo en tareas de contexto largo.
- Dataset de irrelevancia: el uso de `sakthai-irrelevance-supplement` implica un entrenamiento orientado a descartar consultas irrelevantes; conviene validar que no incremente rechazos en dominios legitimos.
- Riesgo de alucinacion: no se documenta en la model card; es un riesgo habitual en modelos de 7B fusionados sin evaluacion publica.
- Fusion sin evaluacion publicada: no hay benchmarks en la informacion disponible para verificar que la fusion de tool use y contexto largo no degrade ninguna de las dos capacidades.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribucion heredadas de Qwen2.5-7B-Instruct.
- Repositorio con escasa traccion (488 descargas, 1 like, creado el 26-12-2026): el soporte y las actualizaciones son limitados, y el contenido de la model card incluye texto personal del autor que no aporta informacion tecnica.
- No se han publicado resultados de benchmarks; cualquier decision de produccion debe basarse en evaluaciones propias.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Nanthasit/sakthai-context-7b-merged-GGUF
- Repositorio base: https://huggingface.co/Nanthasit/sakthai-context-7b-merged
- Fichero Q8_0: https://huggingface.co/Nanthasit/sakthai-context-7b-merged-GGUF/resolve/main/sakthai-context-7b-merged-Q8_0.gguf
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
