# 1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF-loom

## Resumen

Uni-Merge-Qwen3.5-0.8B-General-10in1 es un checkpoint GGUF de 0,8B parámetros derivado de la familia Qwen3.5, publicado por el usuario 1bit-MONSTER y resultado de una fusión ("merge") de diez variantes afinadas del mismo modelo base. Sobre ese checkpoint, el autor publica este repositorio empaquetado como paquete `.loom` (programas `.loom` y una tarjeta `model.json`) para servir el modelo mediante el runtime Loom sobre GPUs AMD, con foco en Ryzen AI Max+ 395 ("Strix Halo", gfx1151).

El interés del repositorio es principalmente de infraestructura: no introduce pesos nuevos ni un entrenamiento adicional, sino que empaqueta los pesos Q8_0 sin modificar junto con kernels de ejecución para Loom y reporta mediciones de motor (tokens/s de decodificación y prefill, coincidencia de continuaciones frente a una referencia HRX). El modelo en sí resuelve tareas generales de generación de texto y chat a muy bajo coste de cómputo y memoria (0,8B parámetros, fichero Q8_0 de 833 592 800 bytes).

La relevancia actual es limitada pero concreta: sirve como caso de prueba reproducible para ejecutar modelos GGUF en hardware AMD con el stack Loom/HRX, y aporta una comparativa cuantizada (BF16 frente a Q8_0 y Q4_K_M) medida con `llama-perplexity --kl-divergence` sobre WikiText-2. El repositorio registra 49 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.5; el paquete es un contenedor de ejecución Loom sobre GGUF) |
| Parametros totales | 0,8B (según el nombre del checkpoint; cifra exacta no disponible) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible (la barrida de rendimiento llega hasta 32 768 tokens de prompt, sin declarar el máximo oficial) |
| Tipos de cuantizacion | Q8_0 (único formato empaquetado en este repo); el checkpoint origen publica BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`Uni-Merge-Qwen3.5-0.8B-General-10in1-Q8_0.gguf`) más paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, la composición del dataset de entrenamiento, el número de tokens entrenados ni la existencia de etapas de RLHF o DPO. El nombre del checkpoint indica que se trata de un modelo de fusión ("Uni-Merge") de diez variantes afinadas de Qwen3.5-0.8B con orientación generalista, construido sobre el checkpoint `1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF`.

La innovación técnica documentada no está en el modelo sino en el paquete de ejecución: el builder de motor usa vistas nativas sobre proyecciones fusionadas y activaciones en coma flotante (`ACT_Q8=0`, registrado como `decode.mv.act_q8` en los overrides del generador). El repositorio fija los pesos en la revisión `c58f736d57d6726b7acc319494c221b92a4792e8` del GGUF origen, con SHA256 `e821c98db352af76ba75e7ffb8072a957eec9c2be6aef43bbf133d1a4a5bcc7f`. Se documenta además una comparación de cuantizaciones medida en CPU (x86-64 AVX2, ocho hilos, sin offload a GPU) con `llama-perplexity --kl-divergence` sobre 2 040 posiciones de WikiText-2 en ocho bloques de 512 tokens: BF16 alcanza un 99,657 % de coincidencia de top-1 frente a la referencia F32, Q8_0 un 98,039 % y Q4_K_M un 83,333 %.

## Capacidades

- Generación de texto y conversación multi-turno mediante API compatible con `/v1/chat/completions`.
- Modo de razonamiento opcional controlable con `chat_template_kwargs.enable_thinking` (en el ejemplo de la model card se desactiva). El modelo card no menciona etiquetas think explícitamente.
- Coincidencia verificada de continuaciones frente a la referencia HRX: 297/297 posiciones por ronda en 24 prompts cortos y 8/8 respuestas largas idénticas en cada ronda.
- Capacidades multilingües: no disponibles (no se declaran idiomas soportados).
- Soporte de tool calling / function calling: no disponible; la propia model card indica que el tool calling en Strix Halo permanece sin verificar.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión, audio u otras modalidades: no disponibles.
- Servicio concurrente: se demuestra un test de 4 flujos en paralelo (845,6 tokens/s agregados de salida), aunque la model card indica que los flujos concurrentes en Strix Halo siguen sin verificar.

## Casos de uso

- Inferencia local en hardware AMD: instalar `hrx-loom[hf]==0.3.0`, descargar con `loom-fetch` y servir con `loom-serve --device=amdgpu://`. El paquete está pensado para GPUs AMD (gfx1151 y gfx1201) y evita compilar kernels propios.
- Asistente de chat ligero en un Ryzen AI Max+ 395: con decodificación medida en 209,93 tokens/s y prefill de 13 171 tokens/s en Q8_0 sin MTP, es adecuado para una interfaz de chat interactiva en un equipo integrado.
- Servicio con varias sesiones simultáneas en Radeon RX 9070 XT: la prueba de 4 flujos arroja 845,6 tokens/s de salida agregados con prompts de unos 2K tokens, suficiente para atender a varios usuarios en un mismo nodo.
- Procesado de prompts largos: la barrida de contexto demuestra 375,6 tokens/s de decodificación y 31 263 tokens/s de prefill a 16 384 tokens de prompt, y 344,4 tokens/s a 32 768 tokens. Sirve para tareas de resumen o extracción sobre documentos extensos, con la cautela de que no se mide calidad de respuesta a contexto largo.
- Validación de cuantización en pipelines de ML: la tabla BF16/Q8_0/Q4_K_M con `kl-divergence` sobre WikiText-2 permite justificar la elección de Q8_0 (98,039 % de coincidencia top-1) frente a Q4_K_M (83,333 %) antes de desplegar en producción.
- Pruebas de regresión de motores de inferencia: el protocolo de comparar continuaciones re-tokenizadas frente a una referencia HRX (297/297 posiciones, 32/32 respuestas) es directamente reutilizable como test de paridad al cambiar de versión del runtime.
- Benchmark reproducido de kernels AMD: las tablas intercaladas de cuatro rondas permiten comparar `loom-serve` directo frente a overrides de 1bit serve y HRX sobre las mismas cargas (cuatro decodificaciones secuenciales de 128 tokens y dos prompts de 2 188 tokens).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos publicados son de motor y de cuantización.

**Rendimiento de motor en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), Q8_0, thinking desactivado, MTP off, mediana de cuatro rondas:**

| Backend | Decodificación (tok/s) | Prefill proxy (tok/s hasta primer token) | MTP |
|---|---:|---:|---|
| loom-serve directo | 209,93 | 13 171 | off |
| 1bit serve con override Loom | 208,57 | 13 026 | off |
| 1bit serve con HRX | 198,19 | 4 083 | off |

**Rendimiento de motor en Radeon RX 9070 XT (gfx1201), mismo Q8_0, parámetros precargados, Loom 0.2.0:**

| Backend | Decodificación (tok/s) | Prefill proxy (tok/s hasta primer token) | MTP |
|---|---:|---:|---|
| loom-serve directo | 458,95 | 34 741 | off |
| 1bit serve con override Loom | 458,78 | 34 558 | off |

**Barrida de contexto en RX 9070 XT (`loom-serve` 0.2.0, `--parameter_mode=preload`, mediana de tres peticiones tras un warmup descartado):**

| Tokens de prompt | Decodificación (tok/s) | Prefill proxy (tok/s) | MTP |
|---:|---:|---:|---|
| 64 | 453,6 | 11 171 | off |
| 1 024 | 449,9 | 38 673 | off |
| 2 048 | 427,2 | 38 502 | off |
| 4 096 | 429,6 | 37 412 | off |
| 8 192 | 409,1 | 35 117 | off |
| 16 384 | 375,6 | 31 263 | off |
| 32 768 | 344,4 | 25 754 | off |

**Cuantización frente a F32 (coincidencia de top-1, WikiText-2, 2 040 tokens, CPU):**

| Formato | Bytes | Top-1 igual vs F32 |
|---|---:|---:|
| BF16 | 1 557 663 200 | 99,657 % |
| Q8_0 | 833 592 800 | 98,039 % |
| Q4_K_M | 547 311 072 | 83,333 % |

## Requisitos de hardware

- VRAM estimada: con pesos Q8_0 de 833 592 800 bytes (aproximadamente 0,83 GB), la inferencia cabría en GPUs integradas; no se publica el consumo total incluyendo caché KV y pool de trabajo. El paquete Loom usa `--pool_backing=fixed` para reservar el pool por adelantado, por lo que la memoria reservada es mayor que el tamaño de los pesos y no se especifica en la model card.
- GPUs validadas: AMD Radeon RX 9070 XT (gfx1201) y GPU integrada de AMD Ryzen AI Max+ 395 (gfx1151). No hay datos para otras GPUs, ni para A100, H100 o RTX 4090.
- GPU de consumo: encaja sin problema en la iGPU de Strix Halo y en la RX 9070 XT según los datos publicados; no se reportan pruebas en GPUs NVIDIA, por lo que la vía sería el GGUF original con llama.cpp y no este paquete Loom.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 en Strix Halo, 0.2.0 en RX 9070 XT), 1bit serve con override de Loom o HRX, y el GGUF origen con llama.cpp en CPU (medidas hechas con `llama-perplexity` en x86-64 AVX2). Ollama, vLLM y TGI no aparecen en la documentación.
- Rendimiento esperado: 209,93 tok/s de decodificación en Strix Halo y 458,95 tok/s en RX 9070 XT; prefill proxy de 13 171 y 34 741 tok/s respectivamente; 4 flujos concurrentes con 845,6 tok/s agregados en RX 9070 XT.
- Nota operativa: `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU y consume CPU mientras hay trabajo en vuelo; es el ajuste usado en todas las mediciones. Los tests de RX 9070 XT usaron un override experimental y el build `418490a38076`.

## Comparativa con modelos similares

No hay datos de benchmarks de calidad que permitan comparar con alternativas. A continuación se compara únicamente lo documentado:

| Modelo | Parámetros | Contexto declarado | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-General-10in1 (Loom, Q8_0) | 0,8B | no disponible (medido hasta 32 768) | Hasta 458,95 tok/s en RX 9070 XT; 98,039 % top-1 vs F32 | Apache-2.0 | Paquete `.loom` + GGUF origen en Hugging Face |
| Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF (checkpoint origen) | 0,8B | no disponible | BF16/Q8_0/Q4_K_M con KL-divergence sobre WikiText-2 | Apache-2.0 | Hugging Face, revisión fijada |
| Qwen3.5 base (familia referenciada en el nombre) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otras alternativas de 0,8B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se ha publicado ninguna evaluación de calidad de respuesta: los únicos números son de motor, de coincidencia de continuaciones y de divergencia de cuantización. No se puede inferir capacidad de razonamiento, código o matemáticas.
- La coincidencia de continuaciones frente a HRX compara texto generado, no logits; la propia model card advierte que no establece igualdad de logits.
- Si el checkpoint es realmente resultado de una fusión de diez variantes afinadas, su comportamiento en tareas específicas puede degradarse frente a las especializadas; no hay datos que lo confirmen ni lo desmientan.
- Alucinación y sesgos: no se documentan ni se miden. Un modelo de 0,8B tiene expectativas limitadas de fiabilidad factual, pero no hay evidencia publicada en este repositorio.
- Contexto: las mediciones llegan a 32 768 tokens de prompt sin reclamar calidad a contexto largo. El contexto máximo oficial no se declara.
- Idiomas: no se declara ningún idioma soportado.
- Tool calling y flujos concurrentes en Strix Halo están explícitamente marcados como no verificados por el autor; no debe asumirse soporte en producción.
- El paquete depende de versiones concretas del runtime (hrx-loom 0.3.0 / 0.2.0), de un override experimental y de un ajuste de espera activa que consume CPU; los resultados no son directamente extrapolables a otras versiones o configuraciones.
- El hash de `model.json` y la ruta de servicio usan el identificador `inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1` en el ejemplo de petición, distinto del ID del repositorio, lo que puede causar confusión al configurar clientes.
- Licencia Apache-2.0 en el repositorio, pero el uso comercial real depende también de los términos del checkpoint original y del modelo base Qwen; no se detallan en la información disponible.
- El repositorio tiene 49 descargas y 0 likes: no hay evidencia de adopción ni de pruebas independientes.
- La model card aparece truncada en la información proporcionada (la sección de comparación de cuantización se corta en el hash de la referencia `wiki-General.kld`), por lo que la metodología completa no es verificable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF-loom
- Checkpoint GGUF origen: https://huggingface.co/1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF
- Ficheros del GGUF en revisión fijada: https://huggingface.co/1bit-MONSTER/Uni-Merge-Qwen3.5-0.8B-General-10in1-GGUF/tree/c58f736d57d6726b7acc319494c221b92a4792e8
- Runtime Loom / HRX: https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Paper o informes técnicos: no disponibles en la búsqueda web realizada
- La búsqueda web realizada no devolvió resultados relacionados con este modelo (únicamente una página ajena sobre seguridad en barbacoas de Weill Cornell Medicine, https://weillcornell.org/news/safety-tips-for-outdoor-grilling, sin relación con el modelo).
