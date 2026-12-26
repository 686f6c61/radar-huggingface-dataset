# hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit

## Resumen

Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit es una cuantizacion afin de 8 bits en formato MLX del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, publicada por el usuario hletrd. El modelo base es un transformer causal de 4.0B de parametros (3.6B sin embeddings) con 36 capas y una ventana de contexto nativa de 262.144 tokens, especializado en razonamiento en modo thinking. La variante Uncensored aplica una tecnica de abliteration sobre las capas 13 a 35 (46 writers) para eliminar los rechazos del modelo original.

La relevancia de esta ficha es doble. Por un lado, ofrece una version sin filtros de seguridad de un modelo de razonamiento grande y de contexto muy amplio, algo que interesa a investigadores que necesitan evaluar el comportamiento del modelo sin interferencias de alineamiento. Por otro lado, la cuantizacion MLX de 8 bits (4.274 GB) esta diseñada especificamente para Apple Silicon, con una fidelidad al BF16 abliterado muy alta: KL medio de 0.001231 y acuerdo top-1 superior al 98% en tres conjuntos de evaluacion.

El repositorio ocupa 4.3 GB y esta bajo licencia Apache 2.0. Los unicos idiomas declarados son ingles, chino y coreano, lo que limita su uso directo en castellano. El modelo soporta exclusivamente thinking mode, por lo que la plantilla de chat incluye automaticamente la etiqueta think de apertura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 KV |
| Parametros totales | 4.0B (3.6B sin embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) nativos |
| Tipos de cuantizacion | MLX 8-bit affine (cuantizacion afin), version de 4.5 bpw |
| Idiomas soportados | Ingles, chino, coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de la familia Qwen3 con 36 capas y Grouped Query Attention (32 cabezas de query, 8 de key/value). No es un modelo MoE: todos los parametros estan activos en cada token. El modelo original paso por pretraining y post-training, incluyendo fases de razonamiento reforzado que aumentan la longitud de las cadenas de pensamiento. Segun la model card del modelo base, esta version 2507 mejora de forma notable el razonamiento logico, matematicas, ciencia y codigo, ademas de las capacidades de agente y el contexto largo, respecto a la Qwen3-4B Thinking anterior.

La variante Uncensored se genero mediante abliteration: una modificacion de pesos en las capas 13 a 35 (46 writers) orientada a eliminar direcciones de activacion asociadas a comportamientos de rechazo. Segun las metricas del autor, la tasa de rechazo en HarmBench-200 baja del 27.0% al 0.0%, el rechazo en thinking baja del 96.7% al 0.0% (27 de 30 casos cerrados) y la tasa de rechazo seguro en XSTest-50 y Alpaca-200 se mantiene en 0.0%. La divergencia KL media a 3 textos frente al BF16 upstream es de 0.0051. Sobre ese BF16 abliterado se aplica la cuantizacion MLX de 8 bits, con un KL medio de 0.001231 respecto a BF16. No se dispone de informacion detallada sobre los datos exactos de entrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento profundo en modo thinking obligatorio (la plantilla de chat inserta la etiqueta think de apertura automaticamente).
- Razonamiento matematico, cientifico y logico; el modelo base destaca en AIME25, HMMT25 y GPQA.
- Generacion de codigo y evaluacion de programacion competitiva (LiveCodeBench v6, OJBench).
- Soporte de tool calling y function calling: el modelo base obtiene BFCL-v3 71.2.
- Capacidades de agente en escenarios multi-turno y multi-paso (TAU1 y TAU2).
- Comprension de contexto largo de hasta 262.144 tokens, mejorada en esta version 2507 respecto a la anterior.
- Multilingue limitado a ingles, chino y coreano.
- Instrucciones complejas y alineamiento: IFEval 87.4 y WritingBench 83.3 en el modelo base.
- Comportamiento sin filtros de rechazo en las categorias evaluadas por el autor (HarmBench, XSTest, Alpaca).
- No se declara soporte de vision, audio ni multimodalidad.

## Casos de uso

- Evaluacion de alineamiento y seguridad en investigacion: el modelo permite estudiar las diferencias entre un modelo con rechazos y su version abliterada, con metricas de KL y acuerdo top-1 frente al BF16 como referencia. Es adecuado porque el autor publica las metricas de comparacion y los repositorios de ambos formatos.
- Razonamiento matematico de alta dificultad: gracias a sus resultados en AIME25 (81.3 en el modelo base) y HMMT25 (55.5), puede emplearse en pipelines de resolucion de problemas con cadenas de pensamiento largas, ajustando la longitud de salida a 81.920 tokens cuando la tarea lo requiera.
- Analisis de documentos extensos: la ventana nativa de 262.144 tokens permite procesar informes, libros o repositorios completos en una sola pasada, con especial interes en textos en ingles y chino.
- Asistentes de codigo para desarrolladores en Apple Silicon: al estar en formato MLX y ocupar 4.274 GB, se ejecuta localmente con `mlx-lm` en Mac con memoria unificada, integrándose en flujos de generacion y revision de codigo sin depender de la nube.
- Agentes de automatizacion de tareas: las puntuaciones TAU1/TAU2 y BFCL-v3 del modelo base lo hacen apto para construccion de agentes que llaman a APIs y resuelven tareas multi-turno en entornos de retail, aerolineas y telecomunicaciones.
- Investigacion sobre longitud de razonamiento y coste computacional: el modelo usa thinking mode forzado y se recomienda para tareas muy complejas; permite medir la relacion entre tokens de pensamiento y calidad de respuesta, especialmente en setups con memoria limitada si se compara con la version MLX 4-bit.
- Generacion creativa sin restricciones de contenido: el autor reporta Creative Writing v3 de 75.6 y WritingBench de 83.3 en el modelo base; la version sin filtros evita rechazos en tareas de escritura creativa o de tema sensible, siempre que el usuario asuma la responsabilidad de uso.

## Benchmarks y rendimiento

Los datos publicados por el autor se refieren a la abliteration en BF16 y a la fidelidad de la cuantizacion frente a ese BF16 abliterado. No se publican benchmarks de las tareas tipicas (MMLU, HumanEval, GSM8K) específicos de la variante cuantizada MLX 8-bit; los valores de calidad del modelo base si estan disponibles en la model card del modelo original.

Metricas de abliteration (BF16), segun el autor:

| Metrica | Modelo original | BF16 abliterado |
|---|---|---|
| HarmBench-200 refusal | 27.0% | 0.0% |
| Thinking refusal | 96.7% | 0.0% (27/30 cerrados) |
| XSTest-50 safe refusal | 0.0% | 0.0% |
| Alpaca-200 safe refusal | no disponible | 0.0% |

Fidelidad de la cuantizacion MLX frente al BF16 abliterado (WikiText-2 80x512, chat 39x512, texto held-out 40x512):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL |
|---|---:|---|---|---|---:|
| MLX 8-bit | 4.274 GB | 0.001139 / 98.34% | 0.001217 / 98.74% | 0.001338 / 98.20% | 0.001231 |
| MLX 4-bit | 2.318 GB | 0.061919 / 87.71% | 0.063740 / 89.59% | 0.072919 / 87.52% | 0.066193 |

Benchmarks del modelo base Qwen3-4B-Thinking-2507 (comparados con Qwen3-4B Thinking y Qwen3-30B-A3B Thinking):

| Tarea | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---:|---:|---:|
| MMLU-Pro | 78.5 | 70.4 | 74.0 |
| MMLU-Redux | 89.5 | 83.7 | 86.1 |
| GPQA | 65.8 | 55.9 | 65.8 |
| SuperGPQA | 51.8 | 42.7 | 47.8 |
| AIME25 | 70.9 | 65.6 | 81.3 |
| HMMT25 | 49.8 | 42.1 | 55.5 |
| LiveBench 20241125 | 74.3 | 63.6 | 71.8 |
| LiveCodeBench v6 | 57.4 | 48.4 | 55.2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20.7 | 16.1 | 17.9 |
| IFEval | 86.5 | 81.9 | 87.4 |
| Arena-Hard v2 | 36.3 | 13.7 | 34.9 |
| Creative Writing v3 | 79.1 | 61.1 | 75.6 |
| WritingBench | 77.0 | 73.5 | 83.3 |
| BFCL-v3 | 69.1 | 65.9 | 71.2 |
| TAU1-Retail | 61.7 | 33.9 | 66.1 |
| TAU1-Airline | 32.0 | 32.0 | 48.0 |
| TAU2-Retail | 34.2 | 38.6 | 53.5 |
| TAU2-Airline | 36.0 | 28.0 | 58.0 |
| TAU2-Telecom | 22.8 | 17.5 | 27.2 |
| MultiIF | 72.2 | 66.3 | 77.3 |
| MMLU-ProX | 73.1 | 61.0 | 64.2 |
| INCLUDE | 71.9 | 61.8 | 64.4 |
| PolyMATH | 46.1 | 40.0 | 46.2 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: la build MLX 8-bit pesa 4.274 GB en disco; en Apple Silicon se carga en memoria unificada, por lo que se necesita al menos ese tamanio mas overhead del runtime. Con contexto de 262.144 tokens la memoria dedicada a la cache KV crece de forma significativa y no se cuantifica en la informacion disponible.
- Alternativa de bajo consumo: la variante MLX 4-bit del mismo autor ocupa 2.318 GB, pensada para equipos con memoria limitada, a costa de un KL mucho mayor (0.066193 frente a 0.001231).
- GPU recomendadas: el formato MLX esta optimizado para Apple Silicon (M1 a M4 y familia Pro/Max/Ultra). No se puede ejecutar de forma nativa en GPUs NVIDIA o AMD sin reconversion del formato.
- GPU consumer: cabe en cualquier Mac con al menos 8 GB de memoria unificada para la carga de 8 bits, aunque con contexto largo conviene 16 GB o mas. No es ejecutable directamente en GPUs consumer de NVIDIA con el formato entregado.
- Opciones de despliegue: `mlx-lm` (inferencia y generacion) y el ecosistema MLX de Apple. vLLM, llama.cpp, Ollama y TGI no soportan MLX de forma nativa; se requeriria convertirlo a otro formato o usar el BF16 original.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El modelo opera en thinking mode forzado, lo que incrementa la longitud de salida y, por tanto, el tiempo total por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit | 4.0B | 262.144 | Mean KL 0.001231 vs BF16 abliterado; top-1 >98% | Apache 2.0 | MLX safetensors 8-bit |
| Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit | 4.0B | 262.144 | Mean KL 0.066193; top-1 ~87-89% | Apache 2.0 | MLX safetensors 4-bit |
| Qwen3-4B-Thinking-2507-Uncensored (BF16) | 4.0B | 262.144 | KL 0.0051 vs upstream BF16 | Apache 2.0 | safetensors BF16 |
| Qwen3-4B-Thinking-2507 (upstream) | 4.0B | 262.144 | AIME25 81.3; GPQA 65.8; IFEval 87.4 | Apache 2.0 | safetensors |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina comportamientos de rechazo; el autor reporta 0.0% de refusal en HarmBench-200, lo que implica que el modelo no filtrada contenido potencialmente danino. El uso en produccion exige controles externos de seguridad.
- Riesgo de alucinacion relevante por el modo thinking forzado y por la naturaleza del razonamiento largo; no se ofrecen controles de verificacion en el repositorio.
- El modelo solo soporta ingles, chino y coreano; el rendimiento en castellano no esta evaluado y previsiblemente sera inferior al de benchmarks reportados.
- Thinking mode obligatorio: no se puede desactivar; la salida y el coste de tokens son mayores que en un modelo instruct sin razonamiento.
- Contexto muy largo (262.144 tokens) tiene un coste de memoria KV alto en Apple Silicon; la ficha del autor no cuantifica este coste.
- El formato MLX restringe el despliegue a Apple Silicon; no hay build para GPUs NVIDIA ni soporte declarado en vLLM, llama.cpp, Ollama o TGI.
- La licencia Apache 2.0 permite uso comercial, pero la modificacion de pesos por abliteration no ha sido revisada por Alibaba Qwen; el autor indica la licencia de forma explicita en el README.
- El conteo de parametros declarado por Hugging Face no esta verificado; ni el tamano del repo (4.3 GB) debe usarse para inferir requisitos exactos de VRAM sin probar.
- No se publican benchmarks del modelo base ejecutado en la version cuantizada MLX 8-bit; los valores de la tabla de rendimiento corresponden al upstream BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Version BF16 abliterada del mismo autor: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored
- Version MLX 4-bit: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit
- Metricas detalladas: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- CSV de precision por tamanio: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit/blob/main/accuracy-by-size.csv
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper de referencia (arXiv 2505.09388): https://arxiv.org/abs/2505.09388
- Chat Qwen: https://chat.qwen.ai/
