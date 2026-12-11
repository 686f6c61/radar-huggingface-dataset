# bpx03/Qwen3.8-Flash-Next-QEngine

## Resumen

Qwen3.8-Flash-Next-QEngine es un checkpoint de pesos reempaquetados del modelo Qwen3.8-Flash-Next, publicado por el usuario bpx03 para su uso exclusivo con QEngine, un motor de inferencia open source (MIT) orientado a configuraciones multi-GPU de consumo. El punto de partida es la cuantización INT4 AutoRound de Intel (Intel/Qwen3.8-Flash-Next-W4A16-AutoRound), que a su vez deriva del modelo original de Qwen. El repositorio no entrena nada nuevo: reorganiza los pesos por capas en un formato propietario de QEngine y añade artefactos auxiliares (cabeza de predicción multi-token, tabla de embeddings n-gram en INT8, estadísticas de routing).

El modelo cuenta con 75.054.203.539 parámetros totales según los safetensors, lo que lo sitúa en la categoría de modelos grandes con arquitectura híbrida: mezcla de expertos (MoE) con atención QSA y proyecciones DeltaNet, según los nombres de tensores descritos en la model card. El contexto es especialmente relevante: QEngine ofrece una ventana opcional de hasta 1M de tokens, con caché KV en RAM de host.

Su relevancia práctica es acotada pero clara: permite ejecutar un modelo de 75B en INT4 sobre 2-3 RTX 3090 (24 GB cada una) con velocidades declaradas de unos 450 tok/s en código y 320 tok/s en narrativa en modo single-stream. El precio es la dependencia total del motor QEngine: los pesos no cargan en llama.cpp, vLLM ni otros motores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE, atención QSA y proyecciones DeltaNet (según nombres de tensores de la model card) |
| Parametros totales | 75.054.203.539 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens (opcional en QEngine 1.3+); valor nativo del modelo base no disponible |
| Tipos de cuantizacion | W4A16 mixta: expertos enrutados INT4 (AutoRound, repack bit-exact), experto compartido y proyecciones DeltaNet/n-gram INT4 (RTN, grupo 128), atención QSA y lm_head BF16 en disco e INT8 en motor, tabla n-gram INT8, resto BF16 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (license_name: qwen-community-1.0) |
| Formato de pesos | safetensors con layout propio de QEngine (base.safetensors, layer-00 a layer-47, mtp.safetensors, mtp-int4.safetensors, ngram_int8.safetensors, expert_prior.bin, cold_experts.json, token_rank.bin) |

## Arquitectura y entrenamiento

La model card no documenta el entrenamiento del modelo original; este checkpoint es una conversión de pesos, no un entrenamiento. Lo que sí se deduce de los artefactos es una arquitectura híbrida: 48 capas (layer-00 a layer-47), mezcla de expertos con expertos enrutados y un experto compartido, proyecciones DeltaNet (in_proj_qkv, in_proj_z, out_proj) que sugieren componentes de estado lineal o atención lineal, atención QSA con proyecciones q/k/v/o, hyper-connections, un router con gates y un indexer. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica de este repositorio es el reempaquetado para QEngine: los expertos enrutados conservan la cuantización INT4 AutoRound del checkpoint de Intel de forma bit-exact, mientras que el experto compartido y las proyecciones DeltaNet se recuantizan a INT4 con RTN en grupos de 128. La atención QSA y el lm_head se guardan en BF16 y se convierten a INT8 en carga. Se incluye una cabeza de predicción multi-token (MTP) para decodificación especulativa y una tabla de embeddings n-gram en INT8 que reduce su tamaño de 102,4 GB en BF16 a 51,8 GB, con una KL de siguiente token frente a la tabla BF16 por debajo del ruido entre ejecuciones del propio motor, según el autor.

## Capacidades

- Generación de texto y razonamiento, con un modo de pensamiento (thinking) controlable y un presupuesto duro de thinking en QEngine 1.3.4.
- Generación de código, con velocidades declaradas de unos 450 tok/s en cargas de código.
- Entrada de imagen mediante el flag `--vision 1` del motor (soporte de visión a través de QEngine, no descrito en detalle).
- Decodificación especulativa mediante la cabeza MTP incluida (mtp.safetensors y mtp-int4.safetensors).
- Procesamiento de contexto largo: ventana opcional de hasta 1M de tokens con caché KV en RAM de host.
- Soporte de agentes: prompts de sistema fijados en memoria (pinned system prompts) y presupuesto de thinking, orientado a flujos multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local: el modelo puede generar y completar código a alta velocidad (unos 450 tok/s declarados en RTX 3090) sobre 2-3 GPUs de consumo, adecuado para equipos que no quieren depender de APIs externas.
- Agentes autónomos con contexto largo: la ventana opcional de 1M tokens y los prompts de sistema fijados permiten mantener instrucciones persistentes y largos historiales de herramientas en memoria, útil para flujos multi-paso.
- Análisis de documentos extensos: con contexto de hasta 1M tokens se pueden procesar informes completos, bases de código o expedientes sin trocear, siempre que la RAM de host acompañe (140-160 GB recomendados).
- Generación narrativa y redacción larga: el rendimiento declarado de 320 tok/s en narrativa lo hace viable para borradores extensos y reescritura interactiva.
- Procesamiento por lotes en una estación de trabajo: con 3× RTX 3090 y el archivo de conversación de 48 GB que gestiona QEngine, se pueden encadenar tareas de clasificación, resumen o extracción sobre muchos documentos.
- Evaluación e investigación de cuantización: al ser un checkpoint INT4 mixto con artefactos de routing (expert_prior.bin, cold_experts.json), sirve para estudiar el comportamiento de MoE cuantizados y el impacto de la precisión mixta en la calidad.
- Prototipado con entrada de imagen: el modo `--vision 1` permite experimentar con tareas que combinan texto e imagen sin salir del stack local.

## Benchmarks y rendimiento

La model card solo aporta resultados del motor, no del modelo frente a otros modelos. Se recogen a continuación los datos declarados:

| Metrica | Valor declarado |
|---|---|
| Throughput single-stream, código (3× RTX 3090) | ~450 tok/s |
| Throughput single-stream, narrativa (3× RTX 3090) | ~320 tok/s |
| club-3090 8-pack, thinking off (QEngine 1.3.4) | 114,7 de media (150 escenarios, 3 ejecuciones) |
| club-3090 8-pack, thinking on (QEngine 1.3.4) | 128,7 de media |
| club-3090 8-pack, thinking off (QEngine 1.3.1) | 110 de media |
| club-3090 8-pack, thinking on (QEngine 1.3.1) | 126 de media |
| Prefill 90K tokens, sin P2P (3 tarjetas) | 17,0 s |
| Prefill 90K tokens, con P2P (3 tarjetas) | 13,1 s |
| Modo page-cache con 12 GB de RAM, peticiones cortas | ~127 tok/s frente a 262 tok/s en modo pinned |
| Time to first token mediano, modo page-cache | 1,7 s frente a 0,22 s en modo pinned |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el modelo requiere 2 o 3 GPUs NVIDIA RTX 3090 de 24 GB; está ajustado para configuraciones de dos y tres tarjetas. No se indica VRAM total exacta, pero el repo ocupa 195,2 GB y el motor reparte pesos y caché entre GPUs y RAM de host.
- GPUs recomendadas: RTX 3090 (configuración de referencia); compatible con series GeForce RTX 3000, 4000 y 5000.
- RAM de host: unos 140 GB con 3 tarjetas y 160 GB con 2 para usar los valores por defecto completos (tabla n-gram INT8 pinned de ~52 GB, archivo de conversación de 48 GB, 8 GB de prompts de sistema pinned). Desde QEngine 1.3.4, hosts desde 64 GB reciben un plan dimensionado al arranque sin swapping.
- Hosts con poca RAM: modo page-cache (`FLASH_NGRAM_PIN=0`), que mantiene la tabla en disco y lee las filas necesarias; medido con 12 GB de RAM totales y SSD NVMe.
- Disco: unos 120 GB.
- Despliegue: exclusivamente QEngine (Linux con Docker o Windows con instalador one-click); no compatible con llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: ver tabla de benchmarks; P2P entre GPUs mejora el prefill (17,0 s a 13,1 s en 90K tokens) y apenas afecta al decode (dentro de un 4 %).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-QEngine (este) | 75.054.203.539 | hasta 1M (opcional en QEngine) | safetensors layout QEngine, solo QEngine | Qwen Community License 1.0 | Hugging Face, 842 descargas |
| Intel/Qwen3.8-Flash-Next-W4A16-AutoRound (base) | no disponible | no disponible | AutoRound W4A16, presumiblemente compatible con stacks estándar | no disponible | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (original) | no disponible | no disponible | safetensors BF16 | Qwen Community License 1.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos base ni de alternativas de otros fabricantes en la información proporcionada, por lo que no es posible una comparación cuantitativa de calidad.

## Limitaciones y advertencias

- Dependencia total del motor: los pesos usan el layout propio de QEngine y no cargan en llama.cpp, vLLM ni otros motores; migrar a otro stack exige volver al checkpoint de Intel o al original de Qwen.
- Licencia: Qwen Community License 1.0, no una licencia OSI estándar; conviene revisar sus condiciones antes de uso comercial. QEngine tiene su propia licencia, distinta de la de los pesos.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe ni calidad por idioma.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, requiere verificación en producción.
- Sesgos: no documentados en la model card.
- Requisitos de hardware elevados: 2-3 RTX 3090, 120 GB de disco y hasta 160 GB de RAM de host para el modo completo; en hosts pequeños el modo page-cache duplica la latencia en peticiones cortas y multiplica por casi 8 el time to first token.
- Calidad de la cuantización: la mayor parte de los pesos está en INT4 (expertos y proyecciones), lo que puede degradar tareas sensibles a precisión; no se publican evaluaciones de calidad frente al modelo BF16.
- Madurez del motor: la propia model card menciona correcciones recientes (1.3.3.1 para respuestas que podían recoger texto de otra conversación concurrente), lo que indica un ecosistema joven.
- Sin datos de benchmarks estándar ni de tool calling: no se puede validar su rendimiento en tareas agénticas frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/bpx03/Qwen3.8-Flash-Next-QEngine
- Modelo base de la cuantización: https://huggingface.co/Intel/Qwen3.8-Flash-Next-W4A16-AutoRound
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor QEngine: https://github.com/bpx03/QEngine
- Instalador de Windows de QEngine: https://github.com/bpx03/QEngine/blob/main/docs/windows.md
- Licencia: https://huggingface.co/bpx03/Qwen3.8-Flash-Next-QEngine/blob/main/LICENSE
