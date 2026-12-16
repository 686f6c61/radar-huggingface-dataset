# gihyeon2/gemma-4-26b-a4b-it-heretic-mlx-4bit

## Resumen

`gemma-4-26b-a4b-it-heretic-mlx-4bit` es una cuantizacion uniforme en 4 bits para MLX del modelo `ynaru1203/gemma-4-26b-a4b-it-heretic`, a su vez una variante modificada de `google/gemma-4-26B-A4B-it`. El autor, `gihyeon2`, lo ha convertido con `mlx_vlm.convert` para su uso en Apple Silicon mediante `mlx-vlm` y oMLX. El sufijo "heretic" indica una modificacion del modelo base orientada a reducir rechazos o restricciones de contenido, aunque la model card no detalla el procedimiento aplicado.

Se trata de un modelo de arquitectura MoE (mixture of experts) con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, segun la nomenclatura "26B-A4B". El checkpoint ocupa 14,29 GiB en tres shards de safetensors y conserva la capacidad de vision (pipeline `image-text-to-text`). La cuantizacion aplica 4 bits con `group_size=64` y modo `affine` a todas las proyecciones lineales y de expertos, mientras que los routers MoE se mantienen en 8 bits para preservar la calidad de enrutamiento.

Su relevancia practica radica en que permite ejecutar un modelo MoE multimodal de 26B en equipos Apple Silicon de 24 GiB de memoria unificada mediante offloading parcial de expertos, con velocidades de decodificacion de entre 20 y 36 tokens por segundo y soporte de ventanas de contexto de hasta 65.536 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) multimodal |
| Parametros totales | 26B (segun nomenclatura del modelo base) |
| Parametros activos | 4B (segun nomenclatura A4B) |
| Longitud de contexto | Hasta 65.536 tokens (probado en 24 GiB con cache de prefijo en SSD) |
| Tipos de cuantizacion | MLX 4-bit affine, `group_size=64`; routers MoE en 8-bit |
| Idiomas soportados | No disponible (la model card no lista idiomas; los benchmarks incluyen tareas en coreano e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (3 shards, 14,29 GiB) |

## Arquitectura y entrenamiento

El modelo deriva de `google/gemma-4-26B-A4B-it`, un transformer con capas de mezcla de expertos (MoE) que activa aproximadamente 4.000 millones de parametros por token de un total de 26.000 millones. La cuantizacion del checkpoint aqui descrito mantiene los 30 modulos de router MoE en 8 bits (`group_size=64`, affine) y aplica 4 bits a los 296 modulos lineales y de expertos restantes. El ancho de bits efectivo es de 4,0017 bpw empaquetado y 4,7572 bpw fisico contando escalas, sesgos y routers.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Tampoco se detalla el procedimiento "heretic" aplicado por `ynaru1203` para modificar el modelo original. La model card indica que la funcionalidad de vision se conserva en el checkpoint, aunque no se evaluo su precision de forma separada.

## Capacidades

- Generacion de texto conversacional en formato instruct (`-it`).
- Razonamiento multimodal de imagen y texto (pipeline `image-text-to-text`), con vision preservada en el checkpoint.
- Tool calling y function calling: evaluado con un catalogo de 40 herramientas, con 10/10 respuestas JSON validas y 9/10 con nombre, claves, tipos y valores exactos.
- Cadenas multi-paso de herramientas (multi-step tool chains): 2/2 superadas en las pruebas del autor.
- Generacion de codigo ejecutable en Python y SQL, con resultados parciales (2/4 tareas en la evaluacion del autor).
- Modo de razonamiento configurable mediante `enable_thinking` (desactivado en los benchmarks publicados).
- Capacidades multilingues: se evaluaron tareas en coreano con 3/4 superadas, pero no hay lista oficial de idiomas soportados.
- Compatibilidad con cache de prefijo paginada en SSD para reutilizacion de contexto largo en oMLX.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 65.536 tokens en un Mac de 24 GiB, usando cache de prefijo en SSD para reducir el TTFT en turnos repetidos (0,85 s con cache frente a 33,48 s en frio para 8.871 tokens de entrada).
- Automatizacion de agentes con tool calling: con 10/10 respuestas JSON validas en un catalogo de 40 herramientas y cadenas multi-paso verificadas, es adecuado para agentes que encadenan llamadas a APIs en entornos de desarrollo local.
- Generacion y explicacion de codigo en flujos de desarrollo: soporta Python y SQL con ventanas de contexto largas (probado con 1.387 tokens de entrada y 160 de salida a 29,27 tok/s), util para revision de codigo y generacion de consultas en editores locales.
- Procesamiento de documentos con imagenes: al conservar la vision y el pipeline `image-text-to-text`, puede emplearse para extraer informacion de capturas, diagramas o documentos escaneados en flujos offline.
- Prototipado de investigacion en Apple Silicon: permite experimentar con un MoE de 26B cuantizado a 4 bits sin GPU dedicada, con metricas reproducibles de velocidad y huella de memoria (pico de 10,85 GiB en el bucle de agente de 19k tokens).
- Evaluacion de variantes "heretic": sirve como referencia para comparar el efecto de la modificacion heretic frente al modelo base de Google en tareas de instruccion y rechazo de contenido.
- Servicio local de resumen y redaccion en coreano o ingles: los benchmarks muestran prosa limpia en coreano (3/4 tareas) y velocidades de 23-36 tok/s en generacion de texto largo, adecuado para resumenes y redaccion asistida en local.

## Benchmarks y rendimiento

Resultados publicados por el autor en un Apple M4 Mac mini con 24 GiB de memoria unificada, oMLX 0.8.6rc1, `moe_expert_offload_resident_fraction=0.5`, cache de prefijo de 6 GB en SSD, `temperature=0` y `enable_thinking=false`. Son evaluaciones de una sola ejecucion y solo texto, no puntuaciones academicas generales.

| Tarea | RTN 4-bit (0.5) | oQ3.5 (0.5) referencia |
|---|---:|---:|
| Instrucciones en coreano y JSON (limite 384) | 3/4 | 4/4 |
| Codigo Python/SQL ejecutable (limite 620) | 2/4 | 3/4 |
| Catalogo de 40 herramientas: JSON valido | 10/10 | 10/10 |
| Catalogo de 40 herramientas: exactitud completa | 9/10 | 9/10 |
| Respuestas directas sin herramientas | 3/3 | 3/3 |
| Cadenas multi-paso de herramientas | 2/2 | 2/2 |

| Carga de trabajo | TTFT / decodificacion (RTN 4-bit) | TTFT / decodificacion (oQ3.5) |
|---|---:|---:|
| Explicacion en coreano (160 salida) | 0,90 s / 28,29 tok/s | 0,85 s / 28,30 tok/s |
| Itinerario de viaje (400 salida) | 0,87 s / 35,83 tok/s | 0,73 s / 32,57 tok/s |
| Explicacion de codigo (1.387 entrada / 160 salida) | 5,97 s / 29,27 tok/s | 5,33 s / 27,91 tok/s |
| Bucle de herramientas 9k en frio (8.871 entrada) | 33,48 s / 22,20 tok/s | 31,86 s / 21,83 tok/s |
| Bucle de agentes 19k en frio (18.841 entrada) | 74,49 s / 19,67 tok/s | 71,07 s / 19,84 tok/s |
| Prosa larga 19k (~359 salida) | 0,98 s / 23,23 tok/s | 0,91 s / 22,35 tok/s |

| Suite | Pico / reposo (memoria fisica) | RAM libre minima |
|---|---:|---:|
| Cortas y codigo | 10,47 / 9,01 GiB | 38% |
| Bucle de herramientas 9k | 10,84 / 9,01 GiB | 36% |
| Bucle de agentes 19k | 10,85 / 9,01 GiB | 35% |

| Tokens de entrada | Prefijo cacheado | TTFT | Decodificacion | Pico de memoria |
|---:|---:|---:|---:|---:|
| 32.768 | 0 (frio) | 140,57 s | 20,50 tok/s | 12,37 GiB |
| 65.536 | 31.744 | 207,06 s | 15,12 tok/s | 13,97 GiB |

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint pesa 14,29 GiB en disco. Con offloading de expertos al 50% la huella en reposo es de aproximadamente 9,01 GiB y el pico medido de 10,85 GiB en bucles de 19k tokens; con contexto de 65.536 tokens el pico sube a 13,97 GiB.
- Apple Silicon de 24 GiB: configuracion recomendada por el autor con `moe_expert_offload_resident_fraction=0.5` y `max_context_window` de 32.768 (o 65.536 con cache de prefijo ampliada en SSD).
- Apple Silicon de 32 GiB o mas: permite ejecutar todos los expertos residentes sin offloading, con velocidades de decodificacion superiores.
- GPU dedicadas: no hay datos publicados para CUDA; el formato MLX esta orientado a Apple Silicon y no se distribuye en GGUF ni safetensors estandar para vLLM o TGI.
- Opciones de despliegue: `mlx-vlm` y oMLX (0.8.6rc1 en los benchmarks). No se mencionan llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: TTFT de 0,81-0,98 s con cache de prefijo en turnos cortos; 33,48 s en frio para 8.871 tokens de entrada; decodificacion de 19,67 a 35,83 tok/s segun la carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| `gihyeon2/gemma-4-26b-a4b-it-heretic-mlx-4bit` | 26B totales / 4B activos | Hasta 65.536 tokens | MLX safetensors, Apple Silicon | Apache 2.0 | 14,29 GiB; 4-bit uniforme con routers 8-bit |
| `gihyeon2/gemma-4-26b-a4b-it-heretic-oQ3.5` | 26B totales / 4B activos | No disponible | MLX / oMLX, Apple Silicon | Apache 2.0 | 12,83 GiB; mejores puntuaciones en coreano y codigo segun el autor |
| `ynaru1203/gemma-4-26b-a4b-it-heretic` | 26B totales / 4B activos | No disponible | BF16 sin cuantizar | Apache 2.0 | Modelo padre de la variante heretic |
| `google/gemma-4-26B-A4B-it` | 26B totales / 4B activos | No disponible | Pesos originales de Google | Apache 2.0 | Modelo base oficial sin modificacion heretic |

## Limitaciones y advertencias

- Los benchmarks publicados son ejecuciones unicas en un unico equipo (M4 Mac mini de 24 GiB) y solo con texto; no equivalen a puntuaciones academicas estandar y no deben extrapolarse a otros entornos.
- El autor no evaluo por separado la precision de vision, pese a que la funcionalidad se conserva en el checkpoint.
- La modificacion "heretic" no esta documentada en la model card: se desconoce que restricciones de contenido se han alterado y con que metodo, lo que supone un riesgo para despliegues en produccion con requisitos de moderacion.
- La cuantizacion a 4 bits degrada la calidad frente a la referencia oQ3.5 en coreano (3/4 frente a 4/4) y en codigo ejecutable (2/4 frente a 3/4).
- Riesgo de alucinacion no cuantificado: no hay evaluaciones de fidelidad factual ni de tasas de alucinacion.
- La lista de idiomas soportados no esta disponible; los benchmarks solo cubren coreano e ingles.
- Restriccion de plataforma: el formato MLX solo es utilizable en Apple Silicon con `mlx-vlm` u oMLX; no hay conversion a GGUF ni soporte en vLLM o TGI.
- En equipos de 24 GiB es necesario el offloading de expertos; sin el, el modelo no cabe residente y el rendimiento caeria por swapping.
- El contexto maximo probado (65.536 tokens) requiere cache de prefijo en SSD y presenta TTFT de 207 s en frio, poco adecuado para cargas interactivas.
- El modelo tiene 2 descargas y 0 likes en el momento de la consulta: es un artefacto reciente sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gihyeon2/gemma-4-26b-a4b-it-heretic-mlx-4bit
- Modelo padre heretic: https://huggingface.co/ynaru1203/gemma-4-26b-a4b-it-heretic
- Modelo base de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante oQ3.5 del mismo autor: https://huggingface.co/gihyeon2/gemma-4-26b-a4b-it-heretic-oQ3.5
