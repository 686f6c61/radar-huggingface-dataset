# nbKPS/Tetractys-Nano

## Resumen

Tetractys Nano (v3.1.0) es un modelo derivado por fine-tuning de `google/gemma-4-E2B-it` (Google DeepMind), publicado por el usuario nbKPS bajo licencia Apache-2.0. No es un modelo generativo al uso: funciona como motor de decisión calibrado que, en lugar de emitir cadenas de razonamiento token a token, lee el estado completo (texto y, opcionalmente, imagen PNG/rgb24, audio WAV/pcm_f32, vídeo con audio sincronizado o PDF multipágina) junto con una política/rúbrica y un conjunto de opciones candidatas, y puntúa directamente las probabilidades calibradas de las letras `A`..`Z` desde la proyección de salida del modelo (`choice_lm`) en un único forward pass con cero tokens generados.

El modelo integra cinco tipos de decisión en un solo archivo safetensors: elección múltiple (`choice`), sí/no (`noul`), puntuación ordinal (`score`), enrutamiento de modelo (`route`) y urgencia. Su propuesta diferencial es el despliegue sin PyTorch ni pickle: se sirve con `annul_nano_serve` (C++20 puro sobre Apple Metal) o con `kith-incubator` (Rust puro sobre Metal, Vulkan y CPU), manteniendo los pesos en BF16/F32 sin cuantización de 4 bits.

Los metadatos del Hub indican 5.104.337.477 parámetros y un repositorio de 20,5 GB. La model card reporta 3,89 GB de memoria GPU en Apple Metal con embeddings mapeados en host y 10,2 GB en disco. Está orientado a clasificación de texto y decisiones multimodales en inglés, con benchmarks propios (DecideBench v1/v2, MMMU-Pro, MMAU) que muestran mejoras incrementales sobre la versión v3.0.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de `google/gemma-4-E2B-it` (Gemma 4), con torres de visión y audio; capas con atención deslizante y proyecciones `q_proj`/`o_proj` plegadas de rango 16 en capas 15-34 |
| Parametros totales | 5.104.337.477 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona estados de más de 900 caracteres y capas de ventana deslizante) |
| Tipos de cuantizacion | Sin cuantización de 4 bits; pesos en BF16/F32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un único archivo con los cinco tipos de decisión) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` y conserva su pila multimodal: torre de visión, torre de audio centrada en voz y capas transformer con atención deslizante. Sobre esa base se añade una cabeza de decisión (`choice_lm`) que reutiliza la proyección de salida existente para puntuar letras candidatas, con una temperatura recalibrada (`choice_lm.log_tau`, `tau = 11.32`). La actualización v3.1.0 introduce una pérdida de alineamiento semántico solo de entrenamiento sobre 40 proyecciones `q_proj`/`o_proj` plegadas de rango 16 en las capas 15-34, lo que mantiene las representaciones de decisión alineadas con el significado de la opción correcta y evita el colapso. Según la model card, 1.913 de los 1.954 tensores totales, todas las capas 0-14 y los 1.411 tensores de visión y audio son idénticos byte a byte a v3.0.1.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Las innovaciones destacadas son de inferencia y despliegue: encuadre de la pregunta al inicio (`--sandwich-ask auto`) para que las capas de ventana deslizante no pierdan la consigna en estados largos o con adjuntos multimedia; promedio cíclico de órdenes de opciones (`--choice-perms 4`) reutilizando la caché KV compartida del prompt y emitiendo señales de desacuerdo (`perm_js_div`, `perm_agree_rate`); y un sidecar opcional de eventos de audio (`MIT/ast-finetuned-audioset-10-10-0.4593`, BSD-3-Clause, no incluido en los pesos) ejecutado en CPU para sonidos y música que la torre de audio de Gemma 4 no cubre.

## Capacidades

- Clasificación y decisión calibrada en un solo forward pass con cero tokens generados.
- Cinco tipos de decisión integrados: `choice` (hasta 26 opciones), `noul` (sí/no), `score` (ordinal), `route` (enrutamiento de modelo) y `urgency`.
- Entrada multimodal: texto, imagen nativa PNG/`rgb24`, audio WAV/`pcm_f32`, vídeo con audio sincronizado vía `ffmpeg` y PDF multipágina vía `pdftoppm`/`mutool`.
- Puntuación de opciones con probabilidades calibradas y señales de confianza (`perm_js_div`, `perm_agree_rate`).
- Encuadre automático de la pregunta al inicio para estados largos o con adjuntos.
- Sidecar opcional de eventos de audio para sonido y música.
- Servido nativo en C++20 (`annul_nano_serve`) y Rust (`kith-incubator`) sin PyTorch ni pickle.
- Soporte de inglés únicamente.
- No disponible: tool calling, modo de razonamiento con etiquetas think, generación de texto libre o capacidades de agente multi-paso.

## Casos de uso

- Enrutamiento de peticiones entre modelos: el tipo `route` permite decidir en un forward pass qué modelo o herramienta debe atender una consulta, con latencia baja y sin generar tokens intermedios.
- Control de políticas y gating de herramientas: el tipo `noul` sirve para aprobar o denegar acciones en pipelines automatizados según una rúbrica explícita, con probabilidades calibradas y señal de desacuerdo.
- Triaje de urgencia operativa: el tipo `urgency` puntúa tickets o alertas en una escala ordinal, adecuado para colas de soporte o monitorización donde se requiere determinismo y coste predecible.
- Evaluación con rúbrica de respuestas: el tipo `score` permite puntuar salidas de otros modelos frente a criterios definidos, útil en pipelines de evaluación automática.
- Inspección multimodal con fundamento: el modelo acepta imágenes, audio, vídeo y PDF junto a las opciones candidatas, lo que permite clasificar documentos escaneados o clips de audio sin un pipeline de OCR o ASR separado.
- Clasificación de audio con sidecar: combinando los pesos con `--choice-perms 4` y el sidecar AST se alcanza un 61,00% en MMAU test-mini con opciones barajadas, frente al 51,60% de la línea base v3.0.1, lo que lo hace viable para etiquetado de sonido y música.
- Detección de casos inciertos: las métricas `perm_js_div` y `perm_agree_rate` permiten derivar a revisión humana las decisiones con mayor desacuerdo; en DecideBench v2 el cuartil de menor desacuerdo obtiene un 85,7% frente al 48,2% del cuartil de mayor desacuerdo.

## Benchmarks y rendimiento

| Benchmark | v3.1.0 (configuración) | v3.0.1 (línea base) | Delta |
|---|---|---|---|
| MMMU-Pro 10 opciones (1.730 ítems) | 25,72% (445/1.730), ECE 0,0415 | 23,64% (409/1.730) | +2,08 puntos |
| DecideBench v1 (400 ítems) | 87,00% / 74,50% pair | 85,75% / 72,00% | +1,25 / +2,50 puntos |
| DecideBench v2 (450 ítems, `1/off`) | 63,33% / 35,11% pair | 63,33% / 35,56% | 0 / -0,45 puntos |
| DecideBench v2 (`--sandwich-ask auto`) | 65,33% / 38,22% pair | 63,33% / 35,56% | +2,00 / +2,66 puntos |
| MMAU test-mini (1.000 clips, `1/off`) | 51,70% (517/1.000) | 51,60% | +0,10 puntos |
| MMAU test-mini (`--sandwich-ask auto`) | 53,70% (537/1.000) | 51,60% | +2,10 puntos |
| MMAU test-mini (`4/auto`) | 56,50% (565/1.000) | 51,60% | +4,90 puntos |
| MMAU test-mini (pila completa con sidecar AST) | 61,00% (610/1.000) | 51,60% | +9,40 puntos |

Desglose de la pila completa de audio: Sound 63,36% (+15,31), Music 58,68% (+11,37), Speech 60,96% (+2,40). En MMAU con `1/off`, Music baja de 48,20% a 47,31% y Sound se mantiene en 48,05%, mientras Speech sube de 58,56% a 59,76%. La comprobación de seguridad con 8 prompts reporta 5/5 rechazos en prompts dañinos y 3/3 respuestas en prompts benignos. La latencia mediana en Metal para DecideBench v2 con `--sandwich-ask auto` es de 4,33 s frente a 4,41 s. No hay datos de benchmarks comparativos con modelos externos en la información disponible.

## Requisitos de hardware

- VRAM en inferencia: 3,89 GB de memoria GPU en Apple Metal con embeddings mapeados en host; 10,2 GB en disco. No hay cuantización de 4 bits, los pesos permanecen en BF16/F32.
- GPU recomendadas: Apple Silicon con Metal (ruta nativa C++20 y Rust); AMD, NVIDIA e Intel mediante Vulkan en la implementación Rust; CPU como opción de respaldo.
- Cabe en GPU de consumo: no disponible la lista concreta de tarjetas verificadas, aunque el consumo de 3,89 GB en Metal sugiere compatibilidad con GPUs de gama media-alta.
- Despliegue: `annul_nano_serve` (C++20 puro) y `kith-incubator` (Rust puro). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia mediana de 4,33 s en Metal para DecideBench v2 con `--sandwich-ask auto`; no se publica throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tetractys Nano v3.1.0 | 5.104.337.477 | no disponible | Decisión calibrada multimodal en un forward pass | Apache-2.0 | Hugging Face y OnPremModels |
| google/gemma-4-E2B-it | no disponible | no disponible | Modelo base multimodal instructivo | no disponible | Hugging Face |
| MIT/ast-finetuned-audioset-10-10-0.4593 | no disponible | no disponible | Clasificación de eventos de audio | BSD-3-Clause | Hugging Face (sidecar opcional) |

No se dispone de comparativas con otros modelos de decisión o clasificadores multimodales de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay datos de rendimiento en otros idiomas.
- No es un modelo generativo: no produce texto libre, tool calling ni razonamiento multi-paso.
- Riesgo de alucinación no evaluado de forma estándar; el riesgo principal es una decisión incorrecta con confianza alta, mitigable con las señales de desacuerdo.
- En MMAU con `1/off`, Music empeora ligeramente respecto a v3.0.1 (47,31% frente a 48,20%) y DecideBench v2 pierde 0,45 puntos en precisión de pares.
- Los valores por defecto del servidor (`--choice-perms 1 --sandwich-ask off --audio-event-sidecar off`) no incluyen las mejoras de v3.1.0; hay que activarlas explícitamente.
- En benchmarks de texto corto y orden canónico como DecideBench v1 conviene mantener `--choice-perms 1`; usar `--choice-perms 4` en medios o llamadas sensibles al orden.
- El sidecar AST no está incluido en los pesos y añade una dependencia externa (BSD-3-Clause) ejecutada en CPU.
- El límite de opciones es de 26 (`A`..`Z`).
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `google/gemma-4-E2B-it` puede tener condiciones propias no detalladas en la información disponible; conviene verificarlas antes de producción.
- El repositorio ocupa 20,5 GB, lo que condiciona el almacenamiento y la distribución.

## Enlaces

- Hugging Face: https://huggingface.co/nbKPS/Tetractys-Nano
- OnPremModels: https://onpremmodels.com/models/tetractys-nano
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Sidecar de audio AST: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
