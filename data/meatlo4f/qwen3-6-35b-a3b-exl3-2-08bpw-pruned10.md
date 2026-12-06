# meatlo4f/Qwen3.6-35B-A3B-exl3-2.08bpw-pruned10

## Resumen

Jima-35B-stock (anteriormente `Qwen3.6-35B-A3B-exl3-2.08bpw-pruned10`) es una variante podada y cuantizada del modelo Qwen3.6-35B-A3B, publicada por el usuario meatlo4f. El autor elimina 26 de los 256 expertos de cada capa (los menos utilizados segun la frecuencia de enrutamiento medida sobre WikiText-2 y una muestra de codigo) y suprime la torre de vision, dejando 230 expertos por capa. El resultado parte del cuantizado EXL3 a 2,08 bits por peso de UnstableLlama y no se recuantiza: solo se eliminan tensores de expertos y las filas correspondientes del router.

El objetivo es hacer que un modelo MoE de gran tamano quepa en un Mac de Apple Silicon con 16 GB de memoria unificada. El repositorio ocupa 8,94 GiB en disco y alcanza un pico de 10,68 GiB a 8k de contexto, ejecutandose en MLXL3 estandar sin pasos de compilacion. La licencia es Apache 2.0 y el modelo es solo texto tras eliminar la vision.

Es relevante porque demuestra una via practica de despliegue local en hardware de consumo mediante poda de expertos guiada por enrutamiento sobre un cuantizado extremo, con perdidas medidas y acotadas frente al modelo bf16 de referencia. El autor publica scripts (`prune_experts.py`, `embed_q8.py`) que reconstruyen los pesos byte a byte desde el cuantizado original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), cuantizado EXL3 |
| Parametros totales | 4.764.249.216 (4,76 mil millones, segun safetensors del repo) |
| Parametros activos | no disponible (el modelo base se denomina 35B-A3B, pero el dato de activos no se detalla en la informacion proporcionada) |
| Longitud de contexto | 65.536 tokens (valor usado en el comando de servicio); probado hasta 64k en tareas de recall |
| Tipos de cuantizacion | EXL3 a 2,08 bits por peso; variante con embeddings en 8 bits (q8emb) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3/MLXL3) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) derivada de Qwen3.6-35B-A3B. La intervencion principal es una poda estructurada de expertos: de los 256 expertos por capa del modelo base se conservan 230, seleccionados por frecuencia de enrutamiento contada sobre el split de entrenamiento de WikiText-2 mas una muestra de codigo (no sobre el split de test usado en las mediciones). El fichero `pruning.json` documenta el indice original de cada experto conservado. No hay recuantizacion: se eliminan tensores de expertos y se descartan las filas del router asociadas.

La cuantizacion subyacente es EXL3 a 2,08 bits por peso, realizada por UnstableLlama sobre el modelo original de Qwen. La variante `pruned10-q8emb` aplica ademas embeddings en 8 bits mediante `embed_q8.py`. No se detalla en la informacion proporcionada el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO. El autor indica que el modelo no se ha probado en exllamav3 sobre NVIDIA o AMD, y que el numero de expertos por capa (230) difiere de los 256 de la configuracion base.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado (las pruebas usan thinking on y limite de respuesta de 12.288 tokens).
- Generacion de codigo: HumanEval de 164 problemas con 159 aciertos en la variante podada, igualando al bf16 de referencia.
- Recuperacion de codigo plantado en contexto largo: 64 de 64 aciertos a 32k y 64k; copia exacta de codigo 16 de 16.
- Uso como agente con bucle ReAct sobre AppWorld (168 tareas `test_normal`).
- Conversacion multi-turno mediante API compatible con OpenAI servida por MLXL3.
- Soporte de `chat_template_kwargs: {"preserve_thinking": false}` en builds de MLXL3 posteriores a la engine 2.0.39, para clientes que no reenvian el thinking de turnos anteriores.
- Solo texto: la torre de vision fue eliminada, por lo que no hay capacidades multimodales.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en Mac de 16 GB: el modelo cabe en 8,94 GiB en disco y 10,68 GiB de pico a 8k, y mantiene 159/164 en HumanEval, por lo que sirve para autocompletado y generacion de funciones en un portatil Apple Silicon sin GPU dedicada.
- Agente ReAct para automatizacion de tareas: probado sobre AppWorld con un agente de codigo ReAct estandar, con 70,2% en la primera ronda; adecuado para flujos de varios pasos donde el modelo emite acciones y las ejecuta contra APIs.
- Analisis de repositorios o documentos largos: con contexto de hasta 65.536 tokens y recall perfecto de codigo plantado a 64k, puede localizar fragmentos concretos en ficheros extensos o logs.
- Copia y transformacion exacta de codigo: 16/16 en copia exacta a 32k y 64k, util para tareas de refactorizacion o extraccion literal de bloques.
- Servicio local compatible con OpenAI: se levanta con `mlxl3 serve` en el puerto 8000 y se consume con cualquier cliente OpenAI, lo que permite integrarlo en herramientas existentes sin adaptadores.
- Prototipado de agentes en investigacion: al ser Apache 2.0 y ejecutable en hardware de consumo, sirve para iterar sobre disenos de agentes sin coste de GPU en la nube.
- Despliegue en entornos con memoria limitada: la variante q8emb reduce a 8,46 GiB en disco y 10,19 GiB de pico, con perdida minima de calidad (6,354 de perplejidad frente a 6,353).

## Benchmarks y rendimiento

Mediciones del autor sobre Apple M5 Max. WikiText-2 test, 16 ventanas de 2.048 tokens, segunda mitad puntuada (16.368 tokens), frente a las log-probabilidades guardadas del modelo bf16.

| Modelo | Tamano en disco | Perplejidad | KL vs bf16 (media) | Acuerdo top-1 | Pico de memoria a 8k |
|---|---|---|---|---|---|
| bf16 referencia | 67 GB | 5,903 | 0 | 1 | - |
| EXL3 2,08 bpw (cuantizado fuente) | 10,57 GiB | 6,303 | 0,1141 | 85,9% | 11,48 GiB |
| pruned10 | 8,94 GiB | 6,353 | 0,1261 | 85,4% | 10,68 GiB |
| pruned10-q8emb | 8,46 GiB | 6,354 | 0,1264 | 85,5% | 10,19 GiB |

Pruebas de tarea (arnes propio, greedy, thinking on, limite de respuesta de 12.288 tokens):

| Prueba | bf16 | Cuantizado fuente 2,08 | pruned10 | pruned10-q8emb |
|---|---|---|---|---|
| HumanEval (164) | 159 | 132 | 159 | 153 |
| MMLU muestra (150) | no ejecutado | 124 | 121 | 124 |
| Recall de codigo plantado a 32k y 64k (64 codigos) | no ejecutado | 64 | 64 | 64 |
| Copia exacta de codigo a 32k y 64k (16) | no ejecutado | 14 | 16 | 16 |

AppWorld `test_normal` (168 tareas, agente ReAct de codigo estandar, temperatura 1,0, top-k 20, sin semilla, una ejecucion por celda):

| Configuracion | bf16 (mlx-lm) | pruned10-q8emb (fork MLXL3) |
|---|---|---|
| Ronda uno: thinking anterior descartado, limite de 8.192 tokens | 121 (72,0%) | 118 (70,2%) |
| Ronda dos: thinking anterior conservado, limite de 24.576 tokens | 123 (73,2%) | 110 (65,5%) |
| Ambas rondas, de 336 | 244 (72,6%) | 228 (67,9%) |

El autor advierte que el limite de respuesta de la ronda uno trunco 125 respuestas del bf16 y 12 de este modelo, por lo que subestima la diferencia. Ademas, repetir la misma ejecucion sobre las mismas tareas cambio entre 36 y 50 tareas, de modo que una sola ejecucion no resuelve diferencias inferiores a unas 10 tareas.

## Requisitos de hardware

- VRAM/memoria: 10,68 GiB de pico a 8k de contexto para pruned10; 10,19 GiB para pruned10-q8emb; 11,48 GiB para el cuantizado fuente sin podar.
- Disco: 8,94 GiB (pruned10), 8,46 GiB (pruned10-q8emb), 10,57 GiB (fuente).
- Hardware objetivo: Mac de Apple Silicon con 16 GB de memoria unificada. Mediciones realizadas en un Apple M5 Max de 128 GB; el autor indica que no se ha probado aun en una maquina de 16 GB real.
- GPU NVIDIA o AMD: no probado en exllamav3.
- Despliegue: MLXL3 estandar (engine 2.0.19 verificada), sin pasos de compilacion, con `mlxl3 serve`. La variante Jima-35B (0,47 GiB menor) requiere el fork del autor.
- Variables de entorno: `MLXL3_ALLOCATOR_CACHE_MIB=512` antes de `mlxl3 serve` evita que MLX retenga memoria liberada tras prompts largos.
- Parametros de muestreo aceptados por el servidor MLXL3: `temperature`, `top_k` y `repetition_penalty`. Rechaza `top_p`, `min_p` y `seed`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jima-35B-stock (este) | 4,76 mil millones (safetensors) | 65.536 | 6,353 | Apache 2.0 | Hugging Face, MLXL3 |
| Cuantizado fuente EXL3 2,08 bpw | no disponible | no disponible | 6,303 | Apache 2.0 | Hugging Face |
| bf16 Qwen3.6-35B-A3B | no disponible | no disponible | 5,903 | Apache 2.0 | Hugging Face |
| Jima-27B | no disponible | no disponible | no disponible | no disponible | Hugging Face, MLXL3 |

El modelo fuente y el bf16 de referencia son las comparaciones directas disponibles en la informacion proporcionada. El autor senala que Jima-27B es mas lento pero puntua mucho mas alto en tareas de agente. No se dispone de datos de otros modelos de la misma categoria para una comparativa mas amplia.

## Limitaciones y advertencias

- Una sola ejecucion sin semilla por celda de AppWorld; sin top-p ni min-p porque MLXL3 los rechaza. La variabilidad entre ejecuciones puede superar las 10 tareas.
- No probado en una maquina real de 16 GB; las cifras de memoria proceden de un Mac de 128 GB.
- Solo texto: la torre de vision fue eliminada, por lo que no hay entrada de imagenes.
- No probado en exllamav3 sobre NVIDIA o AMD; el numero de expertos por capa (230) difiere de los 256 de la configuracion base, lo que puede romper herramientas que asuman la configuracion original.
- La poda de expertos se guio por frecuencia de enrutamiento sobre WikiText-2 y codigo, lo que puede sesgar el modelo hacia esos dominios y degradar otros no representados.
- Perdida medible frente al bf16: perplejidad de 6,353 frente a 5,903, KL media de 0,1261 y acuerdo top-1 del 85,4%.
- El cuantizado fuente sin podar sufre bucles de thinking en HumanEval (31 problemas atascados hasta el limite de tokens); el modelo podado casi no los presenta (2 problemas), pero el autor no tiene explicacion para ello.
- El modelo Jima-35B alternativo requiere el fork de MLXL3, no la version estandar.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.6-35B-A3B y del cuantizado intermedio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meatlo4f/Qwen3.6-35B-A3B-exl3-2.08bpw-pruned10
- Cuantizado fuente: https://huggingface.co/UnstableLlama/Qwen3.6-35B-A3B-exl3-2.08bpw
- Modelo base original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante Jima-27B: https://huggingface.co/meatlo4f/Jima-27B
- Variante Jima-35B: https://huggingface.co/meatlo4f/Jima-35B
- Nota tecnica (lab note): https://enriquegalindo.github.io/trellis-fit/
- Repositorio de scripts: https://github.com/EnriqueGalindo/trellis-fit
- Motor MLXL3: https://github.com/0xZKnw/mlxl3
