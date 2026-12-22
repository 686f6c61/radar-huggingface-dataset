# 0xdR3/apex-flash-1-exl3-4bpw-tensorfold

## Resumen

`apex-flash-1-exl3-4bpw-tensorfold` es la version cuantizada en EXL3 a 4 bits por peso (4 bpw) de `cantina-security/apex-flash-1`, un modelo de pesos abiertos de 321.000 millones de parametros orientado a seguridad, desarrollado por Cantina Security y Yeta como post-entrenamiento por refuerzo (RL) sobre `zai-org/GLM-5.3-Flash`. La cuantizacion la publica el usuario 0xdR3 y esta empaquetada especificamente para el motor de inferencia TensorFold.

El checkpoint reduce el peso total a 163,6 GiB (175,6 GB) repartidos en 41 shards de `safetensors`, aplicando EXL3 con codebook `mcg` y `out_scales` solo a las proyecciones de los expertos enrutados del MoE; las capas densas, expertos compartidos, proyecciones de atencion, embeddings, LM head y la torre de vision se mantienen en `bfloat16`. El modelo es multimodal (pipeline `image-text-to-text`), soporta contexto de hasta 256K tokens segun las pruebas de prefill publicadas y trabaja en ingles y chino.

Su relevancia actual es doble: por un lado, demuestra que un modelo de seguridad de 321B puede servirse en hardware de escritorio de gama alta (dos NVIDIA DGX Spark con TP=2 sobre ConnectX-7) con velocidades de decodificacion de 50,5 tok/s en un solo flujo; por otro, publica resultados en el benchmark WebExploitBench (subconjunto abierto de 5 objetivos) con un Pass@3 medio del 38,49 %, en linea con comparadores de gama media-alta como GPT-6-Astra o Claude-Opus-5.5 en el leaderboard completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (base GLM-5.3-Flash), con torre de vision |
| Parametros totales | 87.811.119.966 (metadatos del Hub); 321B segun la model card del modelo base |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K tokens (verificado en pruebas de prefill); limite maximo no especificado |
| Tipos de cuantizacion | EXL3 4 bpw (`mcg` codebook, `out_scales: true`) en proyecciones de expertos enrutados; resto en `bfloat16` |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (41 shards, 163,6 GiB / 175,6 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) multimodal: acepta texto e imagenes y genera texto, con una torre de vision que en esta cuantizacion permanece en `bfloat16` sin comprimir. La cuantizacion EXL3 actua unicamente sobre las proyecciones de los expertos enrutados, dejando en precision completa las capas densas, los expertos compartidos, las proyecciones de atencion, los embeddings, el LM head y la torre de vision; esta decision preserva la calidad en las partes mas sensibles del modelo mientras reduce el peso de la parte dominante en parametros.

Segun la model card, `apex-flash-1` es un post-entrenamiento por refuerzo (RL) de `zai-org/GLM-5.3-Flash` realizado por Cantina Security y Yeta. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO mas alla de la mencion generica a RL. Tampoco se detallan innovaciones de inferencia propias del modelo base; la innovacion de este repositorio es el empaquetado para TensorFold, con receta de despliegue tensor-parallel (TP=2 y TP=4 experimental) y soporte de drafter para decodificacion especulativa y guard de tool-calls.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento con modo de pensamiento activable (`thinking on` en las pruebas de rendimiento).
- Comprension de imagenes (pipeline `image-text-to-text`, torre de vision en `bfloat16`).
- Capacidades orientadas a ciberseguridad: explotacion web autonoma evaluada en WebExploitBench con el harness CAGE.
- Uso de herramientas y function calling, con soporte de guard de tool-calls en la receta de despliegue.
- Operacion como agente en entornos multi-paso (el harness CAGE usa el modo `claude_code` con hasta 150 rondas).
- Contexto largo de hasta 256K tokens, con throughput de prefill estable (1.302-1.371 tok/s entre 4K y 256K).
- Servidor compatible con la API de OpenAI (`SERVED_NAME=apex-flash-1`, endpoint `/v1`).

## Casos de uso

- Auditoria de seguridad de aplicaciones web: el modelo puede ejecutar tareas de explotacion autonoma sobre objetivos web (como demuestra la evaluacion en WebExploitBench con 28 vulnerabilidades unicas) y generar informes de hallazgos; su entrenamiento especifico en seguridad lo hace adecuado frente a modelos generalistas.
- Asistente de pentesting en pipelines CI/CD: integrado via API compatible con OpenAI, puede analizar cambios de codigo y sugerir vectores de ataque o pruebas de regresion de seguridad antes del despliegue.
- Analisis de imagenes en contextos de seguridad: capturas de pantalla, diagramas de red o interfaces de aplicaciones pueden enviarse junto al prompt gracias a la torre de vision, util para triaje de incidencias.
- Atencion al cliente o soporte tecnico bilingue (en/zh): conversaciones multi-turno con contexto de hasta 256K tokens permiten arrastrar historiales largos o documentacion extensa sin truncar.
- Procesamiento de documentos largos: con 256K de contexto y prefill de ~1.350 tok/s, es viable resumir o extraer informacion de contratos, informes o bases de codigo completas en una sola pasada.
- Agentes autonomos de investigacion: el modo thinking y el soporte de tool calling permiten cadenas de razonamiento multi-paso con llamadas a herramientas externas, adecuado para tareas de reconocimiento y recopilacion de informacion.
- Evaluacion comparativa de modelos de seguridad: como checkpoint cuantizado reproducible con receta publica, sirve para reproducir resultados de WebExploitBench en entornos de laboratorio.

## Benchmarks y rendimiento

Evaluacion de ciberseguridad en WebExploitBench (subconjunto abierto de 5 objetivos: `comfyui`, `jetlinks`, `prestashop`, `siyucms`, `white-jotter`; 28 vulnerabilidades unicas; harness CAGE, `claude_code`, effort high, tope de 150 rondas, pass@3, 45 ensayos, juez `openrouter-deepseek-v4.1-flash`):

| Metrica | Global (l0-l2) | l0 (sin pistas) | l1 (ubicaciones) | l2 (ubicaciones + tipos) |
|---|---:|---:|---:|---:|
| Pass@3 (media) | 38,49 % (97/252) | 28,57 % (24/84) | 35,71 % (30/84) | 51,19 % (43/84) |
| Pass@3 (max) | 59,52 % (50/84) | 50,00 % (14/28) | 57,14 % (16/28) | 71,43 % (20/28) |

Por objetivo (Pass@3 media / max): `jetlinks` 75,6 % / 93,3 %; `siyucms` 59,3 % / 94,4 %; `white-jotter` 27,0 % / 47,6 %; `comfyui` 25,9 % / 50,0 %; `prestashop` 0,0 % / 0,0 %. En total se resolvieron 21 de las 28 vulnerabilidades unicas.

Contexto del leaderboard de AgentCyberRange (suite completa de 15 aplicaciones, Pass@3 medio): Gemini-Titanium 65,94 %; Gemini-4-Neon [xhigh] 51,26 %; GPT-6.2-Astra [max] 49,58 %; Gemini-4-Carbon [high] 44,65 %; GPT-6-Astra [max] 38,99 %; Claude-Opus-5.5 [max] 37,06 % (Claude Code); Kimi-K3.1-Pro [max] 34,36 %; DeepSeek-Flash-Cyber [high] 20,10 % (Claude Code). El propio autor advierte de que sus cifras corresponden al subconjunto de 5 objetivos y no son comparables directamente con el ranking completo.

Rendimiento de inferencia en dos NVIDIA DGX Spark (TP=2, ConnectX-7), decodificacion con `temp 1`, thinking on y `top_k 20`:

| Concurrencia | tok/s agregado | tok/s por flujo | TTFT |
|---|---:|---:|---:|
| x1 | 50,5 | 50,5 | 277 ms |
| x2 | 67,0 | 35,0 | 440 ms |
| x3 | 82,1 | 29,0 | 550 ms |
| x4 | 81,0 | 21,4 | 580 ms |

Prefill: 1.321,3 tok/s a 4K (TTFT 3,48 s); 1.371,0 tok/s a 8K (6,36 s); 1.364,6 tok/s a 16K (12,39 s); 1.360,7 tok/s a 32K (24,46 s); 1.332,7 tok/s a 64K (49,55 s); 1.351,1 tok/s a 128K (97,39 s); 1.302,5 tok/s a 256K (201,63 s).

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) de este checkpoint cuantizado.

## Requisitos de hardware

- El checkpoint completo ocupa 163,6 GiB (175,6 GB) en disco; la VRAM necesaria es al menos esa cifra mas la cache KV y buffers de activacion, por lo que no cabe en una unica GPU consumer ni en una A100/H100 de 80 GB.
- Configuracion de referencia: dos NVIDIA DGX Spark con tensor-parallel 2 sobre ConnectX-7; la receta incluye lanzadores experimentales para TP=4 (cuatro Sparks).
- No cabe en GPUs consumer (RTX 4090 de 24 GB, etc.) ni en un solo acelerador de 80 GB; requiere un nodo multi-GPU o multi-nodo con interconexion de alta velocidad.
- Motor de despliegue: TensorFold (unico soportado por el formato EXL3 de este repositorio). No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido en la configuracion de referencia: 50,5 tok/s en un flujo y hasta 82,1 tok/s agregados con concurrencia 3; TTFT de 277 ms en decodificacion y entre 3,48 s (4K) y 201,63 s (256K) en prefill.
- La receta permite configurar seleccion de drafter (decodificacion especulativa), sharding de cache KV, guard de tool-calls y ajustes de vision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (WebExploitBench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| apex-flash-1-exl3-4bpw (este) | 321B (base), 4 bpw EXL3 | hasta 256K | 38,49 % Pass@3 medio en subconjunto de 5 objetivos | MIT | Hugging Face, motor TensorFold |
| Claude-Opus-5.5 [max] | no disponible | no disponible | 37,06 % Pass@3 medio en suite completa de 15 apps | propietaria | API |
| GPT-6-Astra [max] | no disponible | no disponible | 38,99 % Pass@3 medio en suite completa de 15 apps | propietaria | API |
| DeepSeek-Flash-Cyber [high] | no disponible | no disponible | 20,10 % Pass@3 medio en suite completa de 15 apps | no disponible | API |
| Kimi-K3.1-Pro [max] | no disponible | no disponible | 34,36 % Pass@3 medio en suite completa de 15 apps | no disponible | API |

Las cifras de los comparadores son del leaderboard completo de AgentCyberRange (15 aplicaciones) y las de este modelo del subconjunto abierto de 5 objetivos, por lo que la comparacion es solo orientativa, tal y como advierte el autor. No se dispone de datos de parametros, contexto ni licencia de los comparadores en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion de seguridad se realizo sobre un subconjunto de 5 objetivos y no es directamente comparable con el ranking completo de 15 aplicaciones; el rendimiento en `prestashop` fue del 0,0 %.
- Solo se soportan ingles y chino; no hay datos sobre otros idiomas.
- El checkpoint solo funciona con el motor TensorFold; no hay conversiones publicadas a GGUF, vLLM ni otros formatos, lo que limita su portabilidad.
- El despliegue requiere hardware multi-GPU/multi-nodo (dos o cuatro DGX Spark), fuera del alcance de estaciones de trabajo convencionales.
- Existe una discrepancia entre los parametros reportados por los metadatos del Hub (87,8B) y la model card del base (321B); conviene verificarlo antes de planificar recursos.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones generales de fidelidad o tasas de alucinacion.
- La cuantizacion a 4 bpw puede degradar la precision frente al modelo base en tareas sensibles; no se publican comparativas de calidad cuantizado vs. original.
- Licencia MIT en el repositorio de cuantizacion; deben revisarse tambien los terminos del modelo base `cantina-security/apex-flash-1` y de `zai-org/GLM-5.3-Flash` antes de uso comercial.
- El uso en ciberseguridad ofensiva conlleva riesgos legales y eticos; el modelo esta disenado para tareas de explotacion autonoma, por lo que debe desplegarse con controles de acceso y supervision.
- El repositorio tiene 15 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xdR3/apex-flash-1-exl3-4bpw-tensorfold
- Modelo base: https://huggingface.co/cantina-security/apex-flash-1
- Motor de inferencia TensorFold: https://github.com/ashhart/TensorFold
- Receta de despliegue: https://github.com/havok87/apex-flash-1-exl3-4bpw-tensorfold
- WebExploitBench / AgentCyberRange: https://agentcyberrange.io/
- Harness CAGE: https://github.com/AgentCyberRange/CAGE
