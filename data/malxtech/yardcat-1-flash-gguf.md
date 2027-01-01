# MalxTech/YardCat-1-Flash-GGUF

## Resumen

YardCat-1-Flash-GGUF es la distribucion en formato GGUF de YardCat-1-Flash, un ajuste fino mediante aprendizaje por refuerzo sobre el modelo MoE zai-org/GLM-5.3-Flash, desarrollado por Mosa Al-Saegh (YardCat AI) y publicado en el repositorio de MalxTech. No se trata de un modelo destilado: conserva la arquitectura completa del base, con 320.759.404.382 parametros totales y 18.000 millones de parametros activos por token.

Su propuesta diferencial es el "razonamiento anti-sobrepensamiento": el entrenamiento RL busca reducir el numero de tokens de razonamiento sin perder precision, de modo que el modelo resulta viable en hardware modesto pese a su tamano. La variante publicada, `UD-Q2_K_XL`, ocupa 102 GiB y el autor indica que puede ejecutarse con 12 GB o mas de VRAM, 16 GB o mas de RAM de sistema y una unidad NVMe SSD, manteniendo una ventana de contexto de 128.000 tokens.

La relevancia actual radica en que combina licencia MIT, pesos abiertos y un perfil de consumo de recursos poco habitual para un modelo de 320.000 millones de parametros, ademas de publicar todos los resultados de benchmark sin editar junto con el codigo de RL y las recetas de fusion y cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con atencion MLA y atencion KDA segun la model card; 288 expertos enrutados |
| Parametros totales | 320.759.404.382 (320,6 B) |
| Parametros activos | 18 B por token |
| Longitud de contexto | 128.000 tokens (128K), con cache KV cuantizada q8_0 |
| Tipos de cuantizacion | GGUF UD-Q2_K_XL (2 bits, 102 GiB, en 4 shards); el autor documenta ablaciones con IQ1_S, IQ3_M y Top-6 routing, no publicadas |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); codigo Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptadores LoRA PEFT en BF16/FP8/NVFP4 en repositorio aparte |

## Arquitectura y entrenamiento

YardCat-1-Flash es un ajuste fino por aprendizaje por refuerzo sobre `zai-org/GLM-5.3-Flash`, un MoE de 320,6 B de parametros totales y 18 B activos con 288 expertos enrutados. El entrenamiento emplea un esquema multi-modo de "Anti-Overthinking RL" que combina Dr. GRPO, DAPO Clip-Higher y MoE Router Replay, orientado a penalizar cadenas de razonamiento excesivamente largas sin degradar la precision. Los adaptadores resultantes son una mezcla de modelos (model soup) de 1.244 tensores, con pesos `0.65 * v4-s6 + 0.35 * v3-frontier`.

La distribucion GGUF se construyo con una fusion especifica: los 1.014 tensores de alta precision (brainstem, KDA, MLA y expertos compartidos) se fusionaron en FP32 y se recuantizaron con la matriz de importancia (imatrix) de Unsloth, mientras que los 288 expertos enrutados se conservaron bit a bit para evitar deriva por doble cuantizacion. El autor documenta que rechazo variantes mas pequenas por degradacion medible: `IQ1_S` redujo AIME al 5,56 %, la poda REAP50 al 50 % provoco bucles del 44-72 % en tareas STEM y la poda HOPE del 33 % dejo la sonda Frontier en el 16,7 %.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, con modo de razonamiento controlado en longitud (etiquetas think) y un promedio declarado de 647 tokens de pensamiento en la evaluacion Frontier.
- Razonamiento matematico: 77,78 % en AIME y resolucion de problemas STEM.
- Generacion de codigo: 88,89 % en HumanEval+ con 181 tokens medios de pensamiento.
- Conocimiento general y cientifico: 77,78 % en la combinacion GPQA + MMLU-Pro.
- Soporte de JSON y tool calling: 100 % en la bateria de 20 tareas OOD segun el autor.
- Seguimiento de instrucciones y manejo de contexto largo: 100 % en las mismas 20 tareas OOD.
- Capacidades de agente: el repositorio incluye `SETUP_FOR_AGENTS.md` con instrucciones de despliegue para agentes; el autor declara ejecucion multi-paso sin bucles de repeticion (0,0 % en la evaluacion Frontier).
- Ajuste opcional de enrutamiento Top-6 para reducir latencia a costa de precision (62,5 % en una sonda de 16 tareas).
- Capacidades multilingues: no disponible (el repositorio no declara idiomas soportados).
- Vision y audio: no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo con 12 GB de VRAM: el modo `--moe-cache-fit` de llama.cpp permite mantener en GPU el brainstem (~6,0 GiB) y la cache KV q8_0 de 128K (~1,4 GiB), derivando los expertos enrutados a CPU y RAM de sistema. Es util para equipos que quieren un razonador de gran escala sin servidor dedicado.
- Agentes autonomos de varios pasos: el modelo declara 100 % de seguimiento de instrucciones y 100 % de salida JSON/tool en tareas OOD, con una media de 9,6 tokens de pensamiento, lo que reduce el coste de cada turno en bucles de agente.
- Generacion de codigo asistida en local: con 88,89 % en HumanEval+ y solo 181 tokens de pensamiento, es adecuado para autocompletado y generacion de funciones dentro de editores o pipelines CI/CD donde no se quiere enviar codigo a la nube.
- Resolucion de problemas matematicos y cientificos: el 77,78 % en AIME y GPQA+MMLU-Pro lo hacen apto para tutoria automatica, verificacion de derivaciones o generacion de ejercicios con explicacion.
- Atencion al cliente y asistentes conversacionales de contexto largo: la ventana de 128.000 tokens permite incluir historial extenso, documentacion de producto y politicas sin truncado.
- Procesamiento de documentos largos con salida estructurada: extraccion de campos en JSON sobre contratos o informes de decenas de miles de tokens, gracias al cumplimiento declarado de formato y contexto largo.
- Despliegue de bajo coste en entornos aislados: la licencia MIT y el formato GGUF facilitan distribucion en instalaciones sin conectividad, con requisitos de red troncal reducidos frente a alternativas en la nube.
- Experimentacion en investigacion sobre RL y eficiencia de razonamiento: el repositorio publica el codigo de RL, el fusionador de GGUF y los JSON de los 92 benchmarks sin editar, lo que sirve de referencia reproducible.

## Benchmarks y rendimiento

Datos publicados por el autor, ejecutados en un entorno Colab A100 con el mismo arnes de 92 tareas. No son mediciones independientes.

| Modelo (mismo arnes de 92 tareas) | Huella | Frontier (72 tareas) | OAA AUC | Tokens de pensamiento Frontier | Bucles | AIME Math | HumanEval+ | GPQA + MMLU-Pro | OOD no vistas (20) | Tokens pensamiento OOD |
|---|---|---|---|---|---|---|---|---|---|---|
| YardCat-1-Flash-288E-UD-Q2_K_XL | 102 GiB | 84,72 % | 68,98 | 647,0 | 0,0 % | 77,78 % | 88,89 % (181 tok) | 77,78 % | 95,0 % | 9,6 |
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL | 15,7 GB | 81,94 % | 43,98 | 1.686,3 | 1,39 % | 77,78 % | 83,33 % (1.931 tok) | 72,22 % | 95,0 % | 558,9 |
| Stock GLM-5.3-Flash-UD-Q2_K_XL (sin RL) | 102 GiB | 79,17 % | 66,67 | 721,1 | 0,0 % | 55,56 % | 88,89 % (282 tok) | 77,78 % | 80,0 % | 12,4 |
| Qwen4-35B-A3B-UD-Q4_K_XL | 36,6 GB | 77,78 % | 68,06 | 757,5 | 1,39 % | 61,11 % | 88,89 % (422 tok) | 66,67 % | 95,0 % | 213,4 |
| Inkling-2-Mini-UD-Q4_K_XL | 17,6 GB | 73,61 % | 47,22 | 1.486,6 | 4,17 % | 55,56 % | 88,89 % (1.400 tok) | 61,11 % | 85,0 % | 401,4 |

El autor indica ademas que el modelo Full FP8 de 320 GB sin ajuste obtuvo 79,17 % en las mismas 72 tareas, frente al 84,72 % de la variante publicada (+5,55 puntos).

Ablaciones de compresion declaradas por el autor:

| Variante | Huella | Resultado medido | Decision |
|---|---|---|---|
| IQ1_S (Maya-XS, 288E) | 73 GB | AIME matematica 5,56 % (control stock IQ1_S: 0/4) | Rechazada |
| Poda REAP50 al 50 % (144E, IQ3_M) | 78 GB | Perdida de quimica/STEM, bucles del 44-72 % por limite de tokens | Rechazada |
| Poda HOPE de segundo orden al 33 % (192E) | 70 GiB | Error relativo medio 8,34 %; sonda Frontier 16,7 % | Rechazada |
| Enrutamiento Top-6 (expert_used_count=6) | 102 GiB | 11-22 % mas rapido (23,3 a 25,8 tok/s en codigo), sonda de 16 tareas al 62,5 % | Solo como opcion de chat rapido |

## Requisitos de hardware

- VRAM: el autor indica un minimo operativo de 12 GB de VRAM para la variante UD-Q2_K_XL, con un brainstem de aproximadamente 6,0 GiB y una cache KV q8_0 de 128K de aproximadamente 1,4 GiB residentes en GPU.
- RAM de sistema: 16 GB o mas, necesarios para alojar los expertos enrutados en CPU con el patron `-ot "\.ffn_(gate|up|down)_exps\.=CPU"`.
- Almacenamiento: 102 GiB para los 4 shards del repositorio; se recomienda NVMe SSD por el acceso continuo a expertos.
- GPU recomendadas: A100 (entorno de benchmark del autor). No se han publicado mediciones con H100, RTX 4090 u otras tarjetas; con 12 GB es ejecutable en tarjetas consumer de esa categoria, aunque el autor no detalla modelos concretos.
- Despliegue: llama.cpp en version mainline con `llama-server`, `-ngl 999`, `--moe-cache-fit` y cache KV `-ctk q8_0 -ctv q8_0`. No se mencionan recetas para vLLM, Ollama o TGI.
- Throughput: 23,3 tok/s en codigo y 21,6 tok/s en razonamiento con enrutamiento Top-8; 25,8 tok/s en codigo y 26,3 tok/s en razonamiento con Top-6 (medido en Colab A100). Latencia no publicada de forma desglosada.
- Alternativa de precision: existen adaptadores LoRA PEFT en BF16/FP8/NVFP4 en `MalxTech/YardCat-1-Flash-LoRA` para quienes dispongan de 320 GB de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Frontier (72 tareas) | Licencia | Huella de ejecucion |
|---|---|---|---|---|---|
| YardCat-1-Flash-288E | 320,6 B totales / 18 B activos | 128K | 84,72 % | MIT | 102 GiB (Q2_K_XL) |
| GLM-5.3-Flash (stock, sin RL) | 320,6 B totales / 18 B activos | no disponible | 79,17 % | no disponible en la informacion | 102 GiB (Q2_K_XL) y 320 GB FP8 |
| Qwen4-35B-A3B | 35 B totales / 3 B activos (A3B) | no disponible | 77,78 % | no disponible en la informacion | 36,6 GB (Q4_K_XL) |
| Muse-Glimmer-1.5-30B | 30 B | no disponible | 81,94 % | no disponible en la informacion | 15,7 GB (Q4_K_XL) |
| Inkling-2-Mini | no disponible | no disponible | 73,61 % | no disponible en la informacion | 17,6 GB (Q4_K_XL) |

Todas las cifras comparativas proceden del arnes del propio autor. YardCat-1-Flash destaca en Frontier y en eficiencia de tokens de pensamiento; Muse-Glimmer-1.5-30B y Qwen4-35B-A3B tienen huellas mucho menores (15,7 y 36,6 GB) y, en AIME Math, Muse-Glimmer iguala el 77,78 %. Los datos de licencia y contexto de los competidores no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks los ha generado el propio autor sobre su arnes de 92 tareas; no hay evaluaciones independientes ni terceros que los reproduzcan, y la metodologia de tareas, prompts y limites puede favorecer la variante propia. Tratar las cifras con cautela en comparaciones externas.
- El modelo declara ausencia de bucles de repeticion (0,0 %), pero su propia tabla de ablaciones muestra que compresiones y podas mas agresivas generan bucles del 44-72 %, lo que indica sensibilidad al tipo de cuantizacion empleada.
- La distribucion publicada es Q2 (102 GiB); no se ofrecen variantes GGUF de mayor precision (Q4, Q8) en el repositorio descrito, lo que limita a los usuarios con mas memoria.
- La cuantizacion Q2 implica perdida de precision frente al FP8 de 320 GB; las equivalencias frente a modelos cuantificados en Q4 no estan establecidas.
- El enrutamiento Top-6, mas rapido, degrada el rendimiento al 62,5 % en la sonda de 16 tareas; no debe usarse por defecto en tareas de razonamiento.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; no se publican evaluaciones de fidelidad factual ni de tasas de alucinacion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; el repositorio no declara cobertura multilingue ni evaluaciones fuera del ingles o del castellano.
- Requisitos de despliegue especificos: las recetas dependen de una version mainline de llama.cpp con `--moe-cache-fit`; versiones antiguas no soportan ese flujo.
- Escasez de validacion comunitaria: 0 descargas y 3 me gusta en el momento de la consulta; el modelo se ha publicado el mismo dia de la consulta, por lo que no hay evidencia externa de estabilidad ni incidencias reportadas.
- Licencia MIT para pesos y Apache-2.0 para codigo permiten uso comercial, pero la procedencia del modelo base (zai-org/GLM-5.3-Flash) no incluye terminos de licencia en la informacion disponible y conviene verificarla antes de un despliegue en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MalxTech/YardCat-1-Flash-GGUF
- Adaptadores LoRA: https://huggingface.co/MalxTech/YardCat-1-Flash-LoRA
- Repositorio GitHub (codigo RL, fusionador GGUF, metodologia y SETUP_FOR_AGENTS.md): https://github.com/YoMosa2009/Yardcat-1-Flash
- Modelo base: zai-org/GLM-5.3-Flash (sin URL directa en la informacion proporcionada)
- Benchmarks sin editar: carpeta `benchmarks/` del repositorio de Hugging Face
