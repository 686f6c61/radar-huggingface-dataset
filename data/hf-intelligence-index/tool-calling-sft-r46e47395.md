# hf-intelligence-index/tool-calling-sft-r46e47395

## Resumen

`hf-intelligence-index/tool-calling-sft-r46e47395` es un ajuste fino (SFT) orientado a tool calling derivado de `Qwen/Qwen2.5-3B`, publicado en el Hub por la organizacion `hf-intelligence-index`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, se creo y actualizo el 26 de diciembre de 2026 y ocupa 6,2 GB en el Hub. El modelo base es el Qwen2.5-3B-Instruct de Alibaba Cloud, un transformer causal de 3,09 mil millones de parametros con ventana de contexto completa de 32.768 tokens y generacion de hasta 8.192 tokens.

El modelo resuelve el problema de dotar a un LLM de 3B de la capacidad de invocar herramientas y funciones de forma fiable, una tarea para la que los modelos pequenos necesitan ajuste especifico. Por su tamano, es relevante para despliegues en una sola GPU de consumo con cuantizacion, para escenarios de agentes ligeros y para entornos donde la latencia y el coste importan mas que el razonamiento profundo. La model card disponible es la del modelo base Qwen2.5-3B-Instruct, por lo que no hay documentacion propia del ajuste SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, Attention QKV bias y word embeddings atados (Qwen2) |
| Parametros totales | 3.085.938.688 (3,09B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (generacion hasta 8.192 tokens) |
| Tipos de cuantizacion | No disponible (repositorio en safetensors; el formato GGUF no esta publicado en este repo) |
| Idiomas soportados | Ingles (tag de idioma `en` en el Hub); el modelo base declara soporte multilingue de mas de 29 idiomas |
| Licencia | `other` / `qwen-research` |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repo | 6,2 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de 36 capas con 16 cabezas de atencion para Q y 2 para KV (GQA), 2,77B de parametros sin contar embeddings y embeddings de palabras atados. La arquitectura usa RoPE para codificacion posicional, SwiGLU en las MLP y RMSNorm. El tag `arxiv:2407.10671` corresponde al informe tecnico de Qwen2, y el repositorio declara su origen en `Qwen/Qwen2.5-3B`.

Sobre el proceso de ajuste SFT especifico (tool calling) no hay informacion en la model card proporcionada: se desconoce el numero de tokens de entrenamiento, la composicion del dataset, si se uso RLHF o DPO, y los hiperparametros. La unica evidencia del objetivo del ajuste es el identificador del repositorio (`tool-calling-sft`) y la etiqueta `chat`. No se documenta ninguna innovacion tecnica propia del ajuste.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat (`apply_chat_template`).
- Tool calling y function calling, segun el identificador del repositorio y la etiqueta `chat`.
- Comprension de datos estructurados (tablas) y generacion de salidas JSON, segun la model card del base.
- Seguimiento de instrucciones y generacion de textos largos (mas de 8K tokens), segun la model card del base.
- Capacidades mejoradas de codigo y matematicas respecto a Qwen2, segun la model card del base.
- Soporte multilingue de mas de 29 idiomas en el base; el repositorio declara solo `en`.
- No se documentan modo de pensamiento (thinking), vision ni audio.

## Casos de uso

- Agentes conversacionales con acceso a herramientas: el modelo puede recibir definiciones de funciones en el prompt de sistema y emitir llamadas estructuradas; su ventana de 32.768 tokens permite mantener el historial y los resultados de herramientas en contexto.
- Asistentes de atencion al cliente con integracion en CRM: el modelo llama a funciones de consulta de pedidos o lecturas de base de datos y devuelve respuestas en ingles con seguimiento de multiples turnos.
- Orquestacion de tareas en pipelines internos: un modelo de 3B con tool calling puede encadenar llamadas a APIs de bajo riesgo (calendario, correo, busqueda) con latencia baja.
- Asistente de codigo en el IDE con ejecucion de herramientas: el modelo puede invocar funciones de busqueda en repositorio o de ejecucion de comandos, aprovechando las mejoras en codigo del base.
- Extraccion estructurada a JSON en procesos ETL: la capacidad del base para generar JSON y entender tablas permite convertir texto no estructurado en registros validos.
- Razonamiento con calculadora externa: en lugar de calcular mentalmente, el modelo invoca una funcion de calculo o de ejecucion de Python, reduciendo errores aritmeticos tipicos de modelos pequenos.
- Prototipos de agentes de bajo coste en GPU de consumo: cabe en una unica GPU de 16-24 GB con cuantizacion, lo que permite iterar en local sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones propias y la model card citada remite a las cifras del blog de Qwen2.5 para el modelo base, sin tablas en los datos facilitados.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: unos 6,2 GB solo para pesos, mas cache KV y activaciones; cifra realista de 8-10 GB con contexto moderado.
- VRAM estimada con cuantizacion de 8 bits: en torno a 3,5-4 GB de pesos.
- VRAM estimada con cuantizacion de 4 bits (si se genera GGUF): en torno a 2-2,5 GB de pesos.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superior en bf16 con contexto corto, y en 4-6 GB con cuantizacion.
- GPU recomendadas: cualquier A100, H100, L40S o RTX 4090; tambien RTX 3060 12 GB o RTX 4070 para inferencia cuantizada.
- Opciones de despliegue: transformers (soporte nativo Qwen2), text-generation-inference (tag `text-generation-inference`), vLLM y, si se convierte a GGUF, llama.cpp y Ollama.
- Latencia y throughput: no disponible; la model card del base remite a la tabla de speed benchmark de Qwen, sin cifras en la informacion facilitada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia |
|---|---|---|---|---|
| `hf-intelligence-index/tool-calling-sft-r46e47395` | 3,09B | 32.768 | Si (por identificador del repo) | qwen-research |
| `Qwen/Qwen2.5-3B-Instruct` (base) | 3,09B | 32.768 | Parcial, segun model card | qwen-research |
| `Qwen/Qwen2.5-7B-Instruct` | 7,6B | 128.000 | Si | qwen-research |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,2B | 128.000 | Si (segun documentacion del autor) | Llama 3.2 Community License |

No hay datos de rendimiento comparativo en la informacion disponible; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- La model card incluida es la del modelo base Qwen2.5-3B-Instruct, no la del ajuste SFT; la informacion sobre el proceso de ajuste, el dataset y los resultados es inexistente.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia publica de validacion comunitaria del ajuste.
- El tag de idioma declarado es solo `en`; el rendimiento multilingue del ajuste no esta verificado.
- No se publican benchmarks del base ni del ajuste en la informacion disponible; el riesgo de alucinacion en tool calling (nombre de funcion incorrecto, argumentos invalidos) no esta medido.
- La licencia `qwen-research` restringe el uso comercial: es necesario revisar el enlace de licencia del modelo base antes de desplegar en produccion.
- Los modelos de 3B tienen menor fiabilidad en cadenas largas de razonamiento y en seguimiento de instrucciones complejas que modelos de 7B o superiores.
- No hay garantia de que el plantilla de chat del base funcione igual tras el ajuste; conviene validar el formato de tool calling esperado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hf-intelligence-index/tool-calling-sft-r46e47395
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Repositorio GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Informe tecnico de Qwen2 (arXiv): https://arxiv.org/abs/2407.10671
- Benchmark de velocidad de Qwen: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
