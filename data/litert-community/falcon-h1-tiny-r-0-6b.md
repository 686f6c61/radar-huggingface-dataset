# litert-community/Falcon-H1-Tiny-R-0.6B

## Resumen

Falcon-H1-Tiny-R-0.6B es la version de razonamiento del modelo Falcon-H1-Tiny-0.6B de TII (Instituto de Innovacion Tecnologica de Abu Dabi), un modelo hibrido de arquitectura Mamba2 y atencion con query agrupada (GQA) de 0,6 mil millones de parametros y 44 capas. La conversion que nos ocupa, publicada por la comunidad litert-community, empaqueta los pesos en formato LiteRT-LM (`.litertlm`) para ejecucion en dispositivos de borde (moviles, portatiles) con el runtime LiteRT-LM de Google.

El modelo es relevante porque demuestra que un LLM de razonamiento con etiquetas think puede ejecutarse en un telefono actual a velocidades de decodificacion de 16 a 23 tokens por segundo, con una huella de memoria de unos 3 GB, lo que abre la puerta a asistentes locales sin conexion a la nube. La cuantizacion int8 aplicada solo a las capas lineales (FC), manteniendo la tabla de embedding en float, es una decision tecnica documentada para evitar inestabilidad en el bloque de razonamiento.

El archivo ocupa 873 MB y requiere LiteRT-LM 0.16 o superior. No se dispone de datos publicados sobre la longitud exacta del contexto de esta conversion, aunque el prefill exportado cubre longitudes de 1 a 1024 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Mamba2 (selective scan) + atencion GQA en paralelo en las 44 capas |
| Parametros totales | 0,6 mil millones (600M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (prefill exportado de 1 a 1024 tokens) |
| Tipos de cuantizacion | int8 dinamico en capas lineales (FC); embedding en float; conv y scan en float; activaciones fp32 en GPU |
| Idiomas soportados | No disponibles |
| Licencia | Falcon LLM License (terminos en falconllm.tii.ae) |
| Formato de pesos | `.litertlm` (LiteRT-LM) |
| Tamano del archivo | 873 MB |
| Tamano del repositorio | 2,6 GB |
| Runtime requerido | LiteRT-LM >= 0.16 |
| Tokens de parada | `<\|end_of_text\|>` (11) y `<\|im_end\|>` (228) |

## Arquitectura y entrenamiento

El modelo base, `tiiuae/Falcon-H1-Tiny-R-0.6B`, es un modelo hibrido de 44 capas en el que cada capa ejecuta simultaneamente una rama de atencion con query agrupada (GQA) y una rama Mamba2 con selective scan. Cada capa mantiene estado KV ademas de un estado conv/SSM de tamano constante, lo que reduce el crecimiento de memoria a medida que aumenta la longitud de la secuencia frente a un transformer puro. Es la version "R" (reasoning) de la familia Falcon-H1-Tiny: el modelo abre de forma autonoma un bloque delimitado por etiquetas think antes de responder, y el archivo declara el canal `thought` para que el runtime separe el razonamiento de la respuesta final.

No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La conversion de litert-community aplica una receta concreta: cuantizacion int8 dinamica exclusivamente sobre las capas lineales (FC), con la tabla de embedding externalizada y mantenida en float. El motivo documentado es que una tabla de embedding en int8, incluso con cuantizacion por fila, desestabiliza el razonamiento en este checkpoint (razonamiento desbocado y cambios en generacion greedy). El embedder se separa en una seccion CPU para que el grafo del decodificador permanezca totalmente delegable a GPU. Ademas, se exportan firmas de prefill de multiples longitudes (1 a 1024) para que el runtime seleccione fragmentos ajustados.

## Capacidades

- Generacion de texto con modo de razonamiento explicito mediante etiquetas think, controlable con el parametro `--thinking-budget`.
- Razonamiento matematico basico y resolucion de problemas aritmeticos (validado con GSM8K).
- Razonamiento logico elemental segun las pruebas de sanity check publicadas.
- Recuperacion de hechos simples (capitales, traducciones basicas), aunque con fiabilidad limitada a esta escala.
- Capacidad multilingue: no disponible como dato formal; en las pruebas se incluye una pregunta de traduccion al frances.
- Sin soporte documentado de tool calling, function calling ni uso de agentes.
- Sin soporte documentado de vision ni audio (pipeline text-generation).
- Ejecucion en modo offline en dispositivos de borde (GPU Metal en iOS, GPU y CPU en macOS, GPU en Android).

## Casos de uso

- Asistentes conversacionales locales en movil: un chatbot que funcione sin conexion a la nube y muestre al usuario solo la respuesta final, ocultando el razonamiento del canal `thought`, con la velocidad de 16 a 23 tok/s medida en Galaxy S26 e iPhone 17 Pro.
- Tutor de matematicas en aplicaciones educativas: el modelo resuelve problemas aritmeticos paso a paso (obtuvo 76/100 en GSM8K con 100 preguntas) y el canal de razonamiento puede mostrarse como explicacion pedagogica o limitarse con `--thinking-budget`.
- Automatizacion de tareas de razonamiento ligero en entornos sin red: clasificacion con justificacion, comprobacion de coherencia de respuestas cortas y analisis de logicas simples en aplicaciones de campo o industriales.
- Prototipado de pipelines de inferencia en borde: investigadores y desarrolladores que quieran evaluar arquitecturas hibridas Mamba2+atencion sobre hardware movil antes de escalar a un modelo mayor de la misma familia (0.5B, 1.5B, 3B).
- Filtrado y preprocesamiento de texto en el cliente: resumen o reformulacion de notas antes de enviarlas a un servidor, aprovechando la privacidad de la inferencia local y la huella de 3 GB de memoria pico.
- Estudios de cuantizacion: el archivo sirve como referencia reproducible para medir el impacto de int8 en capas FC frente a embedding en float sobre un modelo de razonamiento, con datos de GSM8K y flips por pregunta documentados.
- Integracion en aplicaciones web en local o PWA: ejecucion via LiteRT-LM en Mac o dispositivos compatibles para tareas de generacion de texto breve con latencias de prefill de 2,2k tok/s en M4 Max (GPU).

## Benchmarks y rendimiento

| Test | Configuracion | Resultado |
|---|---|---|
| GSM8K | 100 preguntas, greedy, presupuesto 2048 tokens, puntuado tras etiqueta de cierre think; archivo int8 LiteRT-LM | 76/100 |
| GSM8K | Mismo protocolo y flujo de prompt; modelo bf16 PyTorch | 71/100 |
| Sanity check 8 preguntas | litert-lm 0.16.0, 2048 tokens; Mac CPU / Mac GPU / iPhone CPU / iPhone Metal | 6/8, 7/8, 6/8, 6/8 |
| Fidelidad del flujo de prompt | Plantilla y tokenizador del archivo frente a `apply_chat_template` upstream | Byte a byte desde BOS |
| Canal de razonamiento | `--thinking-budget 16` | Razonamiento cortado en exactamente 16 tokens |

Rendimiento medido con `litert-lm benchmark` en Apple M4 Max (`-p 256 -d 256 --runs 3 --cache no`):

| Backend | Prefill (256) | Decode | TTFT |
|---|---|---|---|
| GPU | 2216 tok/s | 97,8 tok/s | 0,13 s |
| CPU | 381 tok/s | 47,8 tok/s | 0,69 s |

Rendimiento en dispositivos (arranque en frio, ejecucion unica, prompt compuesto de 148 tokens):

| Dispositivo | Backend | Prefill | Decode | TTFT (frio) | Memoria pico |
|---|---|---|---|---|---|
| Galaxy S26 | GPU | 310 tok/s | 16,1 tok/s | 760 ms | no disponible |
| iPhone 17 Pro | GPU (Metal) | 259,8 tok/s | 22,8 tok/s | 12,9 s | 3,01 GB |
| Pixel 8a | GPU | no disponible | no disponible | no disponible | no disponible (6566 ops delegadas) |

No se han publicado resultados de benchmarks como MMLU, HumanEval ni otros en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo `.litertlm` ocupa 873 MB; en iPhone 17 Pro se midio una memoria pico de 3,01 GB con backend Metal, por lo que conviene disponer de al menos 3 GB libres de memoria unificada o de dispositivo.
- GPU recomendadas: no hay catalogo publicado; se ha validado en Apple M4 Max (GPU y CPU), Galaxy S26, Pixel 8a e iPhone 17 Pro.
- Compatibilidad con GPU de consumo: por tamano (873 MB) es apto para moviles de gama alta y para cualquier GPU integrada o dedicada con al menos 3 GB disponibles; no requiere GPU de datacenter.
- Opciones de despliegue: LiteRT-LM 0.16 o superior (`litert-lm run`, `litert-lm benchmark`). No hay formato GGUF, vLLM, TGI ni Ollama documentado para esta conversion.
- Latencia y throughput: en Apple M4 Max con GPU, prefill de 2216 tok/s y decodificacion de 97,8 tok/s con TTFT de 0,13 s; en moviles, entre 16,1 y 22,8 tok/s de decodificacion y TTFT frio entre 760 ms y 12,9 s segun dispositivo.
- Delegacion a GPU: 6566 de 6566 operaciones delegadas en Galaxy S26 y Pixel 8a. El embedding se ejecuta en CPU por separado para no romper la delegacion del decodificador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Falcon-H1-Tiny-R-0.6B (LiteRT-LM, este) | 0,6B | No disponible (prefill 1-1024) | `.litertlm` | Falcon LLM License | GSM8K 76/100 (int8), 22,8 tok/s en iPhone 17 Pro |
| Falcon-H1-Tiny-R-0.6B (upstream bf16) | 0,6B | No disponible | safetensors/PyTorch | Falcon LLM License | GSM8K 71/100 |
| Falcon-H1-0.5B / 1.5B / 1.5B-Deep / 3B-Instruct (conversiones LiteRT-LM) | 0,5B a 3B | No disponible | `.litertlm` | Falcon LLM License | no disponible en esta informacion |

No se dispone de datos comparativos publicados frente a otros modelos de 0,6B en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo pequeno (0,6B): la recuperacion de hechos es fragil. En el sanity check fallan dos preguntas de recuerdo factico ("capital de Japon", "gracias en frances") que el modelo bf16 tambien falla bajo perturbaciones de un token en el prompt.
- Riesgo de bloque de razonamiento desbocado: con embedding en int8 se observaron modos de fallo; la receta FC-only int8 con embedding en float esta documentada como mitigacion, pero conviene acotar el razonamiento con `--thinking-budget`.
- Bug de runtime con Engine compartido: en litert-lm 0.18.0, reutilizar un Engine para varias conversaciones reutiliza estado recurrente y no lo reinicia, lo que puede dar respuestas incorrectas (por ejemplo, "white" en lugar de "blue" sobre el color del cielo). Se recomienda crear un Engine nuevo por conversacion. El arreglo esta en `e1f86b05` (2026-11-03) y en la version v0.20.0, pero este modelo no se ha probado con Engine compartido en v0.20.0.
- Requiere LiteRT-LM >= 0.16; no funciona con versiones anteriores ni con otros runtimes.
- Licencia Falcon LLM License: revisar los terminos en falconllm.tii.ae antes de uso comercial; no es una licencia permisiva tipo Apache o MIT.
- Idiomas oficialmente soportados: no disponibles; no asumir cobertura multilingue amplia.
- Longitud de contexto efectiva: no publicada; las firmas de prefill exportadas solo cubren hasta 1024 tokens.
- Los datos de rendimiento en moviles son ejecuciones unicas en frio; no se han publicado medias con repeticiones para esos dispositivos.
- Sin soporte documentado de tool calling ni agentes: no apto para flujos que dependan de function calling estructurado.

## Enlaces

- Repositorio Hugging Face de la conversion: https://huggingface.co/litert-community/Falcon-H1-Tiny-R-0.6B
- Modelo base upstream: https://huggingface.co/tiiuae/Falcon-H1-Tiny-R-0.6B
- Conversiones de la familia Falcon-H1 en LiteRT-LM: https://huggingface.co/litert-community/Falcon-H1-3B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Ficha de compatibilidad en dispositivo (edge-compat): https://github.com/john-rocky/edge-compat/blob/main/cards/falcon-h1-tiny-r-0.6b-int8/CARD.md
- Terminos de licencia Falcon LLM: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Informe del bug de Engine compartido: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Commit con el arreglo: https://github.com/google-ai-edge/LiteRT-LM/commit/e1f86b05bf8a731331622a2622440e9f93d9a9f5
- Release LiteRT-LM v0.20.0: https://github.com/google-ai-edge/LiteRT-LM/releases/tag/v0.20.0
