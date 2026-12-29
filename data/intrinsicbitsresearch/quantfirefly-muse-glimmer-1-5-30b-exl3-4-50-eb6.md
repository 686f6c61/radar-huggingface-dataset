# IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.50-eb6

## Resumen

QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.50-eb6 es un checkpoint cuantizado en formato EXL3 del modelo base meta-models/Muse-Glimmer-1.5-30B, publicado por Intrinsic Bits Research (IBR) el 24 de diciembre de 2026. La cuantizacion se realizo con ExLlamaV3 1.7.0 y aplica 4.50 bits por peso (bpw) al tronco de lenguaje, 6 bpw a embed_tokens y lm_head, y 6 bpw al codificador de vision incluido. El objetivo es ofrecer una version de alta fidelidad que quepa en una unica GPU RTX 4090 de 24 GB: los pesos de lenguaje ocupan 15,08 GiB y el total de safetensors 16,44 GiB.

El modelo esta orientado a tareas de razonamiento, generacion de codigo, contexto largo y uso agentico, con soporte de decodificacion especulativa DFlash-2. Las evaluaciones publicadas por el autor cubren unicamente texto; la parte multimodal aun no ha sido validada. En la prueba de servidor del 28 de diciembre de 2026, el modelo obtiene 1.138/1.400 en MMLU-Pro, 100/182 en LiveCodeBench y 33/50 en un subconjunto de SWE-bench Verified, resultados cercanos al modelo nativo en BF16 (1.141, 99 y 32 respectivamente).

Es relevante ahora porque demuestra que es posible mantener una fidelidad alta respecto al BF16 original en un presupuesto de 24 GB, con una perdida minima de precision medible (P99 KL un 14,9% inferior frente al checkpoint aktor 4.00 y un 97,75% de acuerdo Top-1). La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision-lenguaje (pipeline image-text-to-text); arquitectura interna detallada no disponible en la informacion proporcionada |
| Parametros totales | 8.823.852.032 segun metadatos del Hub (el nombre indica modelo base de 30B; la discrepancia no se explica en la model card) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 128.000 tokens (probado en ventana de 128K); contexto maximo oficial no disponible |
| Tipos de cuantizacion | EXL3 4.50 bpw (tronco de lenguaje), 6 bpw (embed_tokens, lm_head y codificador de vision) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards, 16,44 GiB / 17,65 GB en total) |

Datos adicionales: tamano del repositorio de 17,7 GB; tamano de pesos de lenguaje de 15,08 GiB (ratio de compresion 3,44x frente a BF16); parametros de embedding de entrada comprimidos de 1,345B a 6 bits, lo que libera 1,566 GiB.

## Arquitectura y entrenamiento

El modelo es un checkpoint cuantizado de un modelo multimodal de tipo vision-lenguaje (pipeline image-text-to-text), con un tronco de lenguaje y un codificador de vision integrado. La cuantizacion EXL3 se aplico con ExLlamaV3 1.7.0 en un perfil 4.50-eb6: el tronco de lenguaje usa 4,50 bpw y los tensores sensibles (embed_tokens, lm_head y vision encoder) se mantienen a 6 bpw para preservar fidelidad. Segun el autor, comprimir 1,345B parametros de embedding de BF16 a 6 bits libera 1,566 GiB, lo que permite subir el tronco completo de atencion y feedforward en +0,50 bpw quedando 0,10 GiB por debajo del checkpoint aktor 4.00 (15,08 frente a 15,18 GiB).

No se dispone de informacion sobre datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). En cuanto a innovaciones, la model card destaca la decodificacion especulativa DFlash-2 como mecanismo de aceleracion: en una prueba con 16 peticiones, ventana reservada de 128K y DFlash-2 activado, el checkpoint completo en 40,99 segundos con pico de 20,09 GiB en una RTX 4090. Se reporta 80/80 coincidencia exacta codiciosa entre DFlash-2 activado y desactivado en un barrido de 16 prompts x 5 contextos (8K-128K) con max_new=256; en ejecuciones separadas de 4 GPU con salidas mas largas (max_new=512/1024) la coincidencia fue de 10-14 sobre 32. Esto indica que la decodificacion especulativa no degrada la salida en las configuraciones probadas.

## Capacidades

- Generacion de texto, razonamiento y conversacion multirrogas de tipo chatbot.
- Generacion de codigo y resolucion de tareas de ingenieria de software, segun las evaluaciones de LiveCodeBench y SWE-bench Verified.
- Razonamiento de contexto largo: venta de hasta 128K tokens verificada en pruebas de recuperacion de aguja unica.
- Capacidades multimodales (image-text-to-text) presentes en la arquitectura y con codificador de vision incluido a 6 bpw, pero no validadas segun el autor.
- Soporte de decodificacion especulativa DFlash-2.
- Orientado a cargas de trabajo agenticas y de codigo, segun los tags de la model card.
- Tool calling / function calling: no disponible (no se documenta explicitamente).
- Soporte multilingue: no disponible.

## Casos de uso

- Servicio local de chat con contexto largo en una sola RTX 4090: el modelo mantiene 128K de ventana con un pico de 20,09 GiB, lo que permite desplegar conversaciones de larga duracion o procesar documentos extensos sin bajar de una unica GPU de consumo.
- Asistencia de codigo en pipelines de CI/CD: con 100/182 en LiveCodeBench y 33/50 en SWE-bench Verified (subconjunto de 50 tareas, un intento por tarea con timeouts), puede usarse para revisiones automaticas de parches, generacion de tests o resolucion de incidencias acotadas.
- Agentes de edicion de repositorios: el tageado agentic y el rendimiento en SWE-bench lo hacen adecuado para bucles de planificacion y edicion de codigo multi-paso sobre repositorios, siempre que se controle el numero de intentos y los timeouts.
- Razonamiento de largo alcance sobre documentacion tecnica: la ventana de 128K permite hacer preguntas sobre manuales, especificaciones o codigos legislativos completos con un unico prompt.
- Generacion asistida con decodificacion especulativa: DFlash-2 mantiene la salida exacta (80/80 en la prueba greedy) mientras acelera la generacion, lo que encaja en aplicaciones interactivas con baja latencia percibida.
- Despliegue en estaciones de trabajo con 16 GB (solo variante Q30S): una RTX 5060 Ti completo una prueba sintetica de aguja unica en 128K con KV de 4 y 8 bits, aunque el Q30 de esta ficha no tiene validacion en 16 GB.
- Prototipado multimodal condicionado: al incluir codificador de vision, sirve para experimentar con entrada imagen-texto, pero no debe usarse en produccion multimodal sin validacion propia.

## Benchmarks y rendimiento

Resultados publicados por el autor (evaluacion actualizada el 28-12-2026; solo texto):

| Prueba | BF16 nativo | Q30S | Q30 (esta ficha) | aktor 4.0 |
|---|---:|---:|---:|---:|
| MMLU-Pro (8.192 tokens max) | 1.141/1.400 | 1.140/1.400 | 1.138/1.400 | 1.117/1.400 |
| LiveCodeBench (32.768 tokens max) | 99/182 | 105/182 | 100/182 | 96/182 |
| SWE-bench Verified (subconjunto de 50) | 32/50 | 36/50 | 33/50 | no disponible (5 tareas piloto) |

El BF16 nativo se evaluo con vLLM; los modelos EXL3 con ExLlamaV3. La diferencia en codigo entre Q30S y aktor tiene un intervalo de confianza apareado del 95% de -0,55 a +10,99 puntos porcentuales. En el subconjunto de SWE-bench se uso un intento por tarea incluyendo timeouts en el denominador. Tambien se reporta LCB182@16K de 58,79% para este checkpoint.

Rendimiento en RTX 4090 24 GB (ventana de 128K, DFlash-2 activado, 16 peticiones cortas):

| Checkpoint | Pesos de lenguaje | Total safetensors | Pico VRAM 128K | Tiempo 16 prompts |
|---|---:|---:|---:|---:|
| Q30 4.50-eb6 (esta ficha) | 15,08 GiB | 16,44 GiB (17,65 GB) | 20,09 GiB | 40,99 s |
| Q30S 4.00-eb6 | 13,62 GiB | 14,97 GiB (16,08 GB) | 18,79 GiB | 38,47 s |

Fidelidad frente a BF16: el autor reporta un P99 KL un 14,9% inferior respecto a aktor 4.00, 97,75% de acuerdo Top-1 y desplazamiento de entropia cruzada de +0,00264.

## Requisitos de hardware

- VRAM estimada: pesos de lenguaje 15,08 GiB y total safetensors 16,44 GiB (incluye vision encoder). Con ventana de 128K y DFlash-2 activado, pico de 20,09 GiB en RTX 4090.
- GPU recomendada: una RTX 4090 de 24 GB para uso habitual, segun el autor.
- En GPU de consumo: cabe en RTX 4090 24 GB. En 16 GB solo existe validacion para la variante Q30S (RTX 5060 Ti con KV de 4 y 8 bits, pico de 14.378 y 14.818 MiB en una prueba sintetica de 128K con aguja unica, batch 1 y DFlash-2 desactivado); este checkpoint Q30 no tiene validacion en 16 GB.
- Opciones de despliegue: ExLlamaV3 (obligatorio para este checkpoint, configuracion recomendada por el autor), vLLM para el modelo nativo BF16, y la preview QuantAll Runtime con Q30S para API local en streaming en RTX 4090 24 GB. El servicio completo de Q30 mediante QuantAll Runtime no esta validado.
- Latencia y throughput: 40,99 segundos para 16 peticiones cortas con 128K reservados y DFlash-2 activado (RTX 4090). Con DFlash-2 desactivado no se reporta tiempo. El rendimiento de la decodificacion especulativa mejora frente al modelo sin DFlash-2, pero no se publica el factor de aceleracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MMLU-Pro / LCB / SWE-bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.50-eb6 (esta ficha) | 8.823.852.032 segun metadatos (base 30B) | 128K probado | 1.138 / 100 / 33/50 | Apache 2.0 | Hugging Face, EXL3 |
| QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.00-eb6 (Q30S) | Mismo modelo base, menos bits | 128K probado (16 GB) | 1.140 / 105 / 36/50 | Apache 2.0 | Hugging Face, EXL3 |
| Muse-Glimmer-1.5-30B (BF16 nativo) | 30B segun nombre | No disponible | 1.141 / 99 / 32/50 | No disponible | Hugging Face, vLLM |
| aktor 4.0 | No disponible | No disponible | 1.117 / 96 / no disponible | No disponible | Checkpoint EXL3 comparado en la model card |

Al no existir una categoria estandar de modelos comparables del mismo autor, la comparativa se limita a los checkpoints con los que el autor publica evaluaciones directas. Los tres modelos de Muse-Glimmer comparten modelo base y difieren en el perfil de cuantizacion y en el presupuesto de memoria.

## Limitaciones y advertencias

- La validacion publicada es solo para texto; las capacidades multimodales no estan testeadas en este checkpoint.
- Los datos de idiomas no estan disponibles; no se confirma el soporte multilingue.
- Existe una discrepancia entre el nombre del modelo (30B) y los parametros de los metadatos del Hub (8.823.852.032), que debe verificarse antes de considerar el tamano en planificacion de memoria.
- Los benchmarks provienen del propio autor, con evaluaciones de servidor y sin replicacion independiente reportada; el subconjunto de SWE-bench es de 50 tareas y puede tener sesgo de seleccion.
- El servicio completo de Q30 mediante la preview QuantAll Runtime no esta validado; para servicio local en streaming se recomienda Q30S.
- La decodificacion especulativa DFlash-2 no se ha validado en todas las configuraciones: en salidas largas (max_new=512/1024) la coincidencia exacta fue de 10-14 sobre 32, lo que sugiere comportamiento no determinista fuera del barrido principal.
- La cuantizacion introduce perdida de fidelidad respecto a BF16, aunque se mida pequena en las pruebas del autor; para tareas de alta sensibilidad debe validarse con evaluaciones propias.
- Riesgo de alucinacion y sesgos: no disponibles, no se documentan en la informacion proporcionada.
- Uso comercial permitido por licencia Apache 2.0, pero conviene revisar las condiciones del modelo base meta-models/Muse-Glimmer-1.5-30B, cuyo termino de licencia no se detalla en esta model card.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.50-eb6
- Checkpoint Q30S 4.00-eb6: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly-Muse-Glimmer-1.5-30B-EXL3-4.00-eb6
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Proyecto QuantFirefly: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/#q30
- Informe bilingue (PDF): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/QuantFirefly-Report.pdf
- QuantAll Runtime (quickstart): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/?lang=en#quickstart
- QuantAll Runtime (quickstart en chino): https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantAll-Runtime/?lang=zh#quickstart
