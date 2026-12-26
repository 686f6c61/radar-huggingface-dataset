# hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit

## Resumen

Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit es una cuantizacion afina de 4 bits en formato MLX del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, publicada por el usuario hletrd (repositorio de 2,3 GB, 118 descargas). El modelo base es un transformer causal de 4.000 millones de parametros (3.600 millones sin embeddings), 36 capas y atencion GQA con 32 cabezas de consulta y 8 de clave-valor, con 262.144 tokens de contexto nativo en modo thinking. La variante de hletrd aplica "abliteration": una intervencion sobre 46 matrices de escritura en las capas 13 a 35 del modelo en BF16 que elimina los rechazos de seguridad, segun la model card reduce del 27,0 % al 0,0 % en HarmBench-200.

Es relevante para desarrolladores en Apple Silicon porque permite ejecutar localmente un modelo de razonamiento de 4B con contexto largo en aproximadamente 2,3 GB de disco, usando mlx-lm, sin infraestructura de GPU NVIDIA. Frente al BF16 ablacionado, la cuantizacion de 4 bits introduce una divergencia KL media de 0,0662 y una coincidencia top-1 de 87,5-89,6 % (medida sobre WikiText-2, chat y texto reservado), frente a 0,00123 y 98,2-98,7 % del build MLX de 8 bits. Es, por tanto, un build orientado a equipos con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decodificador denso) con GQA, 36 capas |
| Parametros totales | 4.000 millones (3.600 millones sin embeddings) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens en el modelo base; no disponible el contexto efectivo tras cuantizar |
| Tipos de cuantizacion | 4-bit afin cuantizado, por debajo de 4,5 bits por peso (bpw); existe tambien un build MLX de 8 bits de 4,274 GB |
| Idiomas soportados | en, zh, ko (segun metadatos de la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`), tamanio de repo 2,3 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B-Thinking-2507 de Alibaba Qwen, un transformer causal denso de 4.000 millones de parametros, 36 capas y atencion GQA (32 cabezas de consulta y 8 de clave-valor). El contexto nativo es de 262.144 tokens y el modelo opera exclusivamente en modo thinking: la plantilla de chat inyecta la etiqueta de pensamiento de apertura, por lo que las salidas muestran solo la etiqueta de cierre. Se recomienda usarlo en tareas de razonamiento complejas por su longitud de pensamiento ampliada; se evaluo con longitudes de salida de 81.920 tokens en tareas de razonamiento y programacion, y de 32.768 en el resto.

Durante la pretraining y post-training del base se escalo la capacidad de think; no se aportan en la model card el numero de tokens de entrenamiento ni la composicion del dataset, y no se especifica si hubo RLHF o DPO. La intervencion de hletrd consiste en una ablacion de direcciones de rechazo aplicada en BF16 sobre las capas 13 a 35 (46 matrices de escritura), seguida de una cuantizacion afin de 4 bits para MLX. Los datos de la tarjeta indican una divergencia KL media de 0,0051 frente a Qwen3-4B-Thinking-2507 en BF16 tras la ablacion, y de 0,0662 tras la cuantizacion a 4 bits.

## Capacidades

- Generacion de texto y razonamiento encadenado en modo thinking obligatorio (sin modo instruct puro).
- Matematicas de competicion: AIME25 con 81,3 puntos en el base.
- Programacion: generacion de codigo con LiveCodeBench v6 de 55,2 y CFEval de 1852 en el base.
- Conocimiento academico: MMLU-Pro 74,0, MMLU-Redux 86,1, GPQA 65,8, SuperGPQA 47,8 en el base.
- Uso de herramientas y function calling, con BFCL-v3 de 71,2 y resultados TAU1/TAU2 entre 27,2 y 66,1 en el base.
- Capacidades de agente y razonamiento multietapa, con seguimiento de instrucciones (IFEval 87,4 en el base).
- Escritura creativa y generacion de texto largo: Creative Writing v3 de 75,6 y WritingBench de 83,3 en el base.
- Comprension de contexto largo: hasta 262.144 tokens nativos en el base.
- Multilinguismo limitado a ingles, chino y coreano, con MultiIF 77,3, MMLU-ProX 64,2 e INCLUDE 64,4 en el base.
- La variante uncensored elimina los rechazos de seguridad: 0,0 % de rechazo en HarmBench-200, XSTest-50 y Alpaca-200 segun la tarjeta.

## Casos de uso

- Razonamiento matematico asistido en local: para resolver problemas de tipo olimpiada o verificacion de demostraciones en un portatil Apple Silicon, con el modelo escribiendo una cadena de pensamiento y una respuesta final; su AIME25 de 81,3 en el base lo hace adecuado frente a modelos de su tamanio.
- Agente de codigo en entornos de desarrollo: usar function calling y BFCL-v3 71,2 para conectar el modelo con herramientas de edicion de ficheros o ejecucion de pruebas mediante mlx-lm, sin dependencias de CUDA.
- Analisis de documentos largos: aprovechar el contexto de 262.144 tokens para resumir o consultar repositorios, contratos o registros extensos en una sola pasada, aunque la cuantizacion a 4 bits reduce la fidelidad (KL media de 0,0662).
- Investigacion de seguridad y red-teaming en IA: por su tasa de rechazo de 0,0 % en HarmBench-200, es util para evaluar respuestas a peticiones adversarias o medir la utilidad de protocolos de filtrado externos.
- Prototipado de asistentes conversacionales en ingles y chino: con MultiIF de 77,3 y IFEval de 87,4 en el base, sirve para validar flujos de dialogo de varios turnos antes de migrar a un modelo mayor.
- Generacion de codigo en pipelines automatizados offline: por su formato MLX y su tamanio reducido, se puede integrar en scripts de transformacion de codigo o generacion de tests en equipos sin GPU, aceptando la perdida de acierto top-1 (87,5-89,6 % frente al BF16).
- Educacion y tutoria en matematica y ciencias: el modo thinking con salida extensa y GPQA de 65,8 en el base lo hace apropiado para explicar pasos intermedios en entornos con memoria limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de evaluacion del build MLX-4bit en la informacion disponible; la tarjeta solo reporta metricas de fidelidad frente al BF16 ablacionado. Los valores siguientes corresponden al modelo base Qwen3-4B-Thinking-2507 y a modelos de la propia familia Qwen3, segun la tabla de la model card:

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---:|---:|---:|
| MMLU-Pro | 78,5 | 70,4 | 74,0 |
| MMLU-Redux | 89,5 | 83,7 | 86,1 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 51,8 | 42,7 | 47,8 |
| AIME25 | 70,9 | 65,6 | 81,3 |
| HMMT25 | 49,8 | 42,1 | 55,5 |
| LiveBench 20241125 | 74,3 | 63,6 | 71,8 |
| LiveCodeBench v6 | 57,4 | 48,4 | 55,2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20,7 | 16,1 | 17,9 |
| IFEval | 86,5 | 81,9 | 87,4 |
| Arena-Hard v2 | 36,3 | 13,7 | 34,9 |
| Creative Writing v3 | 79,1 | 61,1 | 75,6 |
| WritingBench | 77,0 | 73,5 | 83,3 |
| BFCL-v3 | 69,1 | 65,9 | 71,2 |
| TAU1-Retail | 61,7 | 33,9 | 66,1 |
| TAU1-Airline | 32,0 | 32,0 | 48,0 |
| TAU2-Retail | 34,2 | 38,6 | 53,5 |
| TAU2-Airline | 36,0 | 28,0 | 58,0 |
| TAU2-Telecom | 22,8 | 17,5 | 27,2 |
| MultiIF | 72,2 | 66,3 | 77,3 |
| MMLU-ProX | 73,1 | 61,0 | 64,2 |
| INCLUDE | 71,9 | 61,8 | 64,4 |
| PolyMATH | 46,1 | 40,0 | 46,2 |

Metricas de fidelidad de la cuantizacion (frente al BF16 ablacionado, 80x512 WikiText-2, 39x512 chat y 40x512 de texto reservado):

| Build | Tamanio | Wiki KL / top-1 | Chat KL / top-1 | Reservado KL / top-1 | KL media |
|---|---:|---|---|---|---:|
| MLX 8-bit | 4,274 GB | 0,001139 / 98,34 % | 0,001217 / 98,74 % | 0,001338 / 98,20 % | 0,001231 |
| MLX 4-bit | 2,318 GB | 0,061919 / 87,71 % | 0,063740 / 89,59 % | 0,072919 / 87,52 % | 0,066193 |

## Requisitos de hardware

- VRAM/RAM unificada: el repositorio pesa 2,3 GB en disco, por lo que la inferencia exige del orden de esa cantidad mas el margen de la cache KV; el contexto de 262.144 tokens puede elevar enormemente ese margen en funcion de la longitud efectiva de la conversacion.
- GPU recomendadas: el formato es MLX, diseniado para Apple Silicon (serie M); no es ejecutable de forma nativa en A100, H100 ni RTX 4090 sin conversion a otro formato.
- Cabe en GPU de consumo: si en Macs con memoria unificada de 8 GB o superior; no disponible en GPUs de NVIDIA en este formato.
- Opciones de despliegue: mlx-lm (`python -m mlx_lm.generate --model hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit --prompt ...`); el repositorio es de tipo `mlx`, no GGUF, por lo que no se ofrece soporte directo en llama.cpp, Ollama o vLLM sin reconversion.
- Latencia y throughput estimados: no disponible; la tarjeta no publica medidas de velocidad, solo fidelidad y tamanio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit | 4,0B | 262.144 (base) | safetensors MLX 4-bit | Apache 2.0 | 2,3 GB; KL media 0,0662 frente al BF16 |
| hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit | 4,0B | 262.144 (base) | safetensors MLX 8-bit | Apache 2.0 | 4,274 GB; KL media 0,001231; top-1 98,2-98,7 % |
| hletrd/Qwen3-4B-Thinking-2507-Uncensored (BF16) | 4,0B | 262.144 (base) | safetensors (presumiblemente) | Apache 2.0 | Variante sin cuantizar, base de referencia de las metricas |
| Qwen/Qwen3-4B-Thinking-2507 | 4,0B | 262.144 | safetensors | Apache 2.0 | Original con filtros de seguridad intactos; referencia de los benchmarks |

## Limitaciones y advertencias

- La abliteracion elimina los rechazos de seguridad (0,0 % en HarmBench-200, XSTest-50 y Alpaca-200 segun la tarjeta); el modelo respondera a peticiones que el original rechazaba, con implicaciones legales y de seguridad en cualquier uso publico o comercial.
- La cuantizacion a 4 bits tiene una perdida medible: KL media de 0,0662 frente al BF16 y coincidencia top-1 de 87,5-89,6 %, frente a 98,2-98,7 % del build de 8 bits. Para tareas de precision (matematicas, codigo) conviene usar el build de 8 bits si la memoria lo permite.
- El modelo solo funciona en modo thinking; no se puede desactivar el razonamiento, lo que incrementa la latencia y el consumo de tokens de salida en tareas sencillas.
- Idiomas limitados a ingles, chino y coreano; no hay evaluacion publicada en espaniol y el rendimiento multilingue del base es inferior al de modelos mayores (MMLU-ProX 64,2 frente a 73,1 de Qwen3-30B-A3B Thinking).
- Riesgo de alucinacion propio de un modelo de 4B, agravado por el contexto largo; los datos de benchmarks son del base sin cuantizar ni ablacionar.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero la responsabilidad por las salidas sin filtro recae en el usuario.
- No es compatible con ecosistemas CUDA (vLLM, TGI, llama.cpp, Ollama) sin conversion previa desde MLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Variante BF16 sin cuantizar: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored
- Variante MLX 8-bit: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-8bit
- Metricas completas: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- CSV de precision por tamanio: https://huggingface.co/hletrd/Qwen3-4B-Thinking-2507-Uncensored-MLX-4bit/blob/main/accuracy-by-size.csv
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper referenciado (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
