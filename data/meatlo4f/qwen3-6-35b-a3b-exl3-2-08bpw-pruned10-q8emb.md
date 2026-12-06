# meatlo4f/Qwen3.6-35B-A3B-exl3-2.08bpw-pruned10-q8emb

## Resumen

Jima-35B es una variante podada y cuantizada del modelo Qwen3.6-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen. La ficha corresponde al repositorio `meatlo4f/Qwen3.6-35B-A3B-exl3-2.08bpw-pruned10-q8emb`, publicado por el usuario meatlo4f bajo licencia Apache 2.0. El objetivo del autor es encajar un modelo de gran tamano en un Mac Apple Silicon de 16 GB de memoria unificada, eliminando los expertos menos utilizados de cada capa y comprimiendo la tabla de embeddings, sin recuantizar los tensores restantes.

El modelo parte de la cuantizacion EXL3 a 2,08 bits por peso de `UnstableLlama/Qwen3.6-35B-A3B-exl3-2.08bpw`, a su vez derivada de `Qwen/Qwen3.6-35B-A3B`. Sobre esa base se eliminan 26 de los 256 expertos de cada capa (se conservan 230), se suprime la torre de vision y se guarda la tabla de embeddings en int8 con una escala f16 por fila. El resultado ocupa 8,46 GiB en disco y alcanza un pico de 10,19 GiB a 8k de contexto.

La relevancia de esta ficha es doble: por un lado, demuestra una tecnica de poda guiada por frecuencia de enrutamiento que preserva buena parte de la calidad del modelo original; por otro, documenta con mediciones propias (perplejidad, KL, HumanEval, MMLU y AppWorld) el coste real de esa compresion. No obstante, requiere un fork especifico de MLXL3 y no carga en la version estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_5_moe`), con torre de vision eliminada |
| Parametros totales | 4.764.497.536 (pesos presentes en el repo; el modelo base se denomina 35B-A3B) |
| Parametros activos | no disponible (el nombre del base sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | hasta 65.536 tokens en el servidor MLXL3 (flag `--context-length 65536`) |
| Tipos de cuantizacion | EXL3 a 2,08 bits por peso; embeddings en int8 con escala f16 por fila |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3/MLXL3), 8,46 GiB en disco |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos por capa, del que se conservan 230 tras la poda. La seleccion de expertos se hizo por capa segun la frecuencia de enrutamiento, contabilizada sobre el split de entrenamiento de WikiText-2 mas una muestra de codigo (no el split de test usado en las mediciones). El archivo `pruning.json` del repositorio lista el indice original de cada experto conservado. No se recuantizaron los tensores: se eliminaron los tensores de expertos y las filas correspondientes del router.

Sobre la cuantizacion EXL3 a 2,08 bits del modelo fuente se aplicaron dos transformaciones adicionales: la supresion de la torre de vision y el almacenamiento de la tabla de embeddings como `embed_tokens.q8` (codigos int8) mas `embed_tokens.q8_scale` (una escala f16 por fila). Los scripts `prune_experts.py` y `embed_q8.py` del repositorio trellis-fit reconstruyen estos pesos byte a byte desde la cuantizacion fuente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (la plantilla incluye etiquetas think; el parametro `reasoning_effort` se acepta pero la plantilla lo ignora).
- Generacion de codigo: el modelo base rinde en HumanEval (153/164 en esta variante) y en tareas de copia exacta de codigo a contextos largos.
- Razonamiento multi-paso y uso como agente: evaluado con un agente ReAct de codigo sobre AppWorld.
- Recuperacion de informacion en contexto largo: recall de codigo plantado al 100% a 32k y 64k tokens en las pruebas del autor.
- Soporte de tool calling / function calling a traves de clientes compatibles con la API de OpenAI servida por MLXL3.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision: eliminadas en esta variante (torre de vision suprimida).

## Casos de uso

- Asistencia de codigo en local sobre Mac Apple Silicon: el modelo cabe en 16 GB de memoria unificada y sirve una API compatible con OpenAI, lo que permite integrarlo en editores o CLIs sin conexion a la nube.
- Agentes de codigo con tool calling: la evaluacion AppWorld con un agente ReAct de codigo muestra un 67,9% de tareas resueltas en dos rondas, adecuado para automatizaciones de gestion de cuentas o APIs en entornos de desarrollo.
- Analisis de repositorios y documentos largos: con contexto de hasta 65.536 tokens y buen recall a 32k y 64k, sirve para resumir o buscar informacion en bases de codigo extensas.
- Prototipado de razonamiento con modo thinking: util para experimentar con cadenas de razonamiento en local, aunque el autor advierte de que el modelo fuente entra en bucles de redrafting en algunos problemas.
- Educacion y experimentacion con tecnicas de poda: el repositorio incluye scripts reproducibles que permiten estudiar el impacto de eliminar expertos por frecuencia de enrutamiento.
- Despliegue de bajo consumo en estaciones de trabajo: el pico de 10,19 GiB a 8k de contexto permite ejecutarlo junto a otras aplicaciones en equipos de 16 GB.
- Evaluacion comparativa de cuantizaciones: las mediciones de perplejidad, KL y acuerdo top-1 frente al modelo bf16 permiten usarlo como referencia en estudios de compresion.

## Benchmarks y rendimiento

Mediciones del autor sobre Apple M5 Max. WikiText-2 test, 16 ventanas de 2.048 tokens, segunda mitad puntuada (16.368 tokens), frente a las log-probabilidades guardadas del modelo bf16:

| Modelo | Tamano en disco | Perplejidad | KL vs bf16 (media) | Acuerdo top-1 | Pico de memoria a 8k |
|---|---|---|---|---|---|
| bf16 referencia | 67 GB | 5,903 | 0 | 1 | - |
| EXL3 2,08 bpw (fuente) | 10,57 GiB | 6,303 | 0,1141 | 85,9% | 11,48 GiB |
| pruned10 | 8,94 GiB | 6,353 | 0,1261 | 85,4% | 10,68 GiB |
| pruned10-q8emb | 8,46 GiB | 6,354 | 0,1264 | 85,5% | 10,19 GiB |

Pruebas de tarea (arnes propio, greedy, thinking activado, limite de 12.288 tokens de respuesta):

| Prueba | bf16 | Cuantizacion fuente 2,08 | pruned10 | pruned10-q8emb |
|---|---|---|---|---|
| HumanEval (164) | 159 | 132 | 159 | 153 |
| MMLU muestra (150) | no ejecutado | 124 | 121 | 124 |
| Recall de codigo plantado a 32k y 64k (64 codigos) | no ejecutado | 64 | 64 | 64 |
| Copia exacta de codigo a 32k y 64k (16) | no ejecutado | 14 | 16 | 16 |

AppWorld `test_normal` (168 tareas, agente ReAct de codigo estandar, temperatura 1,0, top-k 20, sin semilla, una ejecucion por celda):

| Configuracion | bf16 (mlx-lm) | pruned10-q8emb (fork MLXL3) |
|---|---|---|
| Ronda uno: thinking previo descartado, limite de 8.192 tokens | 121 (72,0%) | 118 (70,2%) |
| Ronda dos: thinking previo conservado, limite de 24.576 tokens | 123 (73,2%) | 110 (65,5%) |
| Ambas rondas, de 336 | 244 (72,6%) | 228 (67,9%) |

El autor senala que el limite de respuesta de la ronda uno trunco 125 respuestas del modelo bf16 y solo 12 de esta variante, por lo que subestima la diferencia. Ademas, repetir la misma ejecucion sobre las mismas tareas cambio entre 36 y 50 tareas, de modo que una sola ejecucion no resuelve diferencias inferiores a unas 10 tareas. La variante pruned10 sin embeddings de 8 bits no se probo en AppWorld.

## Requisitos de hardware

- VRAM / memoria unificada: 10,19 GiB de pico a 8k de contexto; 8,46 GiB en disco. Disenado para un Mac Apple Silicon de 16 GB.
- GPU recomendadas: Apple Silicon (el autor lo probo en un M5 Max). No hay datos de ejecucion en GPU NVIDIA o AMD en la informacion disponible.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 16 GB de memoria unificada; no hay datos para GPUs de consumo tipo RTX 4090.
- Opciones de despliegue: exclusivamente el fork de MLXL3 del autor (`EnriqueGalindo/mlxl3`), compilado con Rust 1.89 o superior y Python 3.12, con MLX 0.32.2. No carga en MLXL3 estandar (falla con `missing tensor model.language_model.embed_tokens.weight`). Para una version compatible con MLXL3 estandar existe `Jima-35B-stock`.
- Servidor: `mlxl3-rs serve` expone una API compatible con OpenAI en el puerto indicado; acepta `temperature`, `top_k`, `repetition_penalty`, `reasoning_effort` y `chat_template_kwargs`, y rechaza `top_p`, `min_p` y `seed`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (WikiText-2) | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Jima-35B (esta ficha) | 4,76B en repo (base 35B-A3B) | 65.536 | 6,354 | 153/164 | Apache 2.0 | Hugging Face, requiere fork MLXL3 |
| EXL3 2,08 bpw (fuente) | 35B-A3B | no disponible | 6,303 | 132/164 | Apache 2.0 | Hugging Face, MLXL3 |
| Jima-35B-stock | 35B-A3B podado | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, MLXL3 estandar |
| Jima-27B | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face; segun el autor, mas lento pero mejor en tareas de agente |

## Limitaciones y advertencias

- Requiere un fork especifico de MLXL3; no funciona en la version estandar ni en otras herramientas de inferencia como llama.cpp, vLLM u Ollama.
- Una sola ejecucion sin semilla por celda en AppWorld; sin top-p ni min-p porque MLXL3 los rechaza. La variabilidad entre ejecuciones es alta (36 a 50 tareas cambiadas al repetir).
- El modelo fuente pierde buena parte de su puntuacion en HumanEval por bucles de thinking (31 problemas atascados redrafting hasta el limite de tokens); las variantes podadas casi no entran en bucle (2 y 5 problemas), sin explicacion documentada.
- La torre de vision esta eliminada: no admite entrada de imagenes.
- El parametro `reasoning_effort` se acepta pero la plantilla del modelo lo ignora.
- Si el cliente no reenvia el thinking de turnos anteriores, debe ajustarse `preserve_thinking` a `false`; de lo contrario cada turno previo se renderiza con un bloque de thinking vacio.
- Sesgos conocidos, riesgo de alucinacion e idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el autor no documenta garantias de calidad en produccion ni resultados de benchmarks estandarizados fuera de su propio arnes.
- El autor advierte de que Jima-27B, aunque mas lento, puntua mucho mas alto en tareas de agente.

## Enlaces

- Repositorio del modelo: https://huggingface.co/meatlo4f/Qwen3.6-35B-A3B-exl3-2.08bpw-pruned10-q8emb
- Modelo base cuantizado: https://huggingface.co/UnstableLlama/Qwen3.6-35B-A3B-exl3-2.08bpw
- Modelo original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante compatible con MLXL3 estandar: https://huggingface.co/meatlo4f/Jima-35B-stock
- Modelo hermano Jima-27B: https://huggingface.co/meatlo4f/Jima-27B
- Nota tecnica del autor: https://enriquegalindo.github.io/trellis-fit/
- Repositorio de scripts trellis-fit: https://github.com/EnriqueGalindo/trellis-fit
- Fork de MLXL3: https://github.com/EnriqueGalindo/mlxl3
