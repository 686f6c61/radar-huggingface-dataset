# kingjones777/Inkling-2-Mini-ROCmFP4-GGUF

## Resumen

Inkling 2 Mini ROCmFP4 GGUF es una cuantización en formato GGUF del modelo multimodal thinkingmachines/Inkling-2-Mini (26,07 mil millones de parámetros totales según los metadatos del Hub, aproximadamente 3,4 mil millones activos) realizada por el usuario kingjones777. El modelo base es un mixture-of-experts con visión ("looped mixture-of-experts with vision") de arquitectura propietaria de Thinking Machines, y esta versión está optimizada específicamente para hardware AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, gfx1151) mediante el tipo de tensor ROCmFP4 A4H8X, que requiere el motor de inferencia Super Roc.

La relevancia de esta ficha radica en que demuestra que un modelo MoE multimodal de más de 26 mil millones de parámetros puede ejecutarse íntegramente en un chip de consumo con memoria unificada de 128 GB, alcanzando hasta 2.651 tok/s en procesamiento de prompt y 107 tok/s en generación con el drafter DFlash2. El repo pesa 62,2 GB y contiene tres variantes de cuantización (LEAN, FAST y COHERENT) con distintos compromisos entre tamaño, velocidad y fidelidad respecto al modelo original. La licencia del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts con vision y "loop controllers" (MoE con bucles), transformer multimodal |
| Parametros totales | 26.070.385.152 (~26,07B) |
| Parametros activos | ~3,4B (aproximado, según model card) |
| Longitud de contexto | 131.072 tokens en la configuración de ejemplo; la model card menciona un máximo de 1.048.576 tokens en una medición anterior |
| Tipos de cuantizacion | ROCmFP4 (A4H8X) para expertos y proyecciones de atención; Q8_0 para embeddings, cabeza de salida y proyecciones pequeñas; F32 para controladores de bucle, router y normalizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tipo de tensor ROCmFP4 específico de Super Roc; no cargable en otros motores) |

## Arquitectura y entrenamiento

El modelo base, thinkingmachines/Inkling-2-Mini, es un mixture-of-experts multimodal que combina vision y texto (pipeline image-text-to-text). Según la model card de la cuantización, la arquitectura incluye "loop controllers", router, normalizaciones en F32, proyecciones de atención y expertos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica de esta ficha concreta reside en la cuantización ROCmFP4 A4H8X, un tipo de tensor propio de Super Roc diseñado para GPUs AMD con arquitectura gfx1151 (Strix Halo). Se ofrecen tres variantes: LEAN (15,3 GB), FAST (15,6 GB) y COHERENT (16,0 GB), con tasas de coincidencia con el siguiente token del modelo original del 96,4 %, 97,5 % y 98,0 % respectivamente. La model card indica que para acelerar la generación se emplea un drafter DFlash2 público (loom-fun/Inkling-2-Mini-inco-dflash2-GGUF), además de decodificación especulativa. El texto cita también un "DSpark drafter" con 7 tokens de draft en una medición anterior.

## Capacidades

- Generación de texto y razonamiento: el modelo "siempre piensa" según la model card, es decir, activa modo de razonamiento con etiquetas think en cada respuesta.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj-F16.gguf.
- Generación de código, con mejor rendimiento relativo en prompts de código que de prosa según las mediciones de la model card.
- Conversaciones multi-turno con contexto muy largo: della hasta 131.072 tokens configurados en el ejemplo y se mencionan hasta 1.048.576 tokens de contexto máximo en una medición previa.
- Capacidad de cuantización únicamente viable en Super Roc; no es posible cargar el fichero en llama.cpp, vLLM ni otros motores que no sean Super Roc.
- Compatibilidad con endpoints estándar (etiqueta endpoints_compatible) mediante `superroc serve`.
- No se documenta soporte explícito de tool calling, agentes o capacidades de audio en la información disponible.

## Casos de uso

- Inferencia local en AMD Strix Halo: el caso de uso principal es ejecutar un MoE multimodal de 26B con ~3,4B activos en un Ryzen AI Max+ 395 con 128 GB de memoria unificada, sin GPU dedicada externa. Las variantes LEAN y FAST permiten hasta 107 tok/s de generación, suficiente para asistentes interactivos locales.
- Procesamiento de prompts muy largos: con hasta 2.651 tok/s en lectura de prompt y contexto de 131K-1M tokens, es adecuado para analizar documentos extensos, bases de código o transcripciones largas en una sola petición.
- Asistencia de programación local: la model card mide 2.591/90,3 tok/s en tareas de código de 4K y 2.298/68,5 en código de 32K con la variante FAST, lo que permite integraciones con editores (la model card menciona Lemonade como cliente compatible).
- Descripción y análisis de imágenes: el pipeline image-text-to-text con el proyector mmproj-F16 permite tareas de captioning, pregunta-respuesta sobre imágenes y extracción de información visual en local.
- Investigación en cuantización de precisión mixta: el repo sirve como referencia para evaluar técnicas ROCmFP4 A4H8X frente a Q8_0/F32 y medir la degradación de coherencia (96,4 %-98,0 % de coincidencia de siguiente palabra).
- Prototipado de agentes conversacionales con razonamiento explícito: el modo think forzado del modelo facilita tareas de razonamiento multi-paso en entornos restringidos sin dependencia de la nube.
- Evaluación de decodificación especulativa: los ficheros recipes y el drafter DFlash2 permiten reproducir experimentos de aceleración de generación por bloques con contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí ofrece mediciones de velocidad en Ryzen AI Max+ 395 (gfx1151, 128 GB, perfil "performance", ~140 W) con Super Roc 0.27.3 y DFlash2:

| Variante | Tamano | Prompt processing max (tok/s) | Generacion max (tok/s) | Coincidencia siguiente token |
|---|---:|---:|---:|---:|
| LEAN (w3) | 15,3 GB | 2.651 | 107,0 | 96,4 % |
| FAST (w3) | 15,6 GB | 2.591 | 90,3 | 97,5 % |
| COHERENT (w3) | 16,0 GB | 2.559 | 86,0 | 98,0 % |

Detalle de una ejecución sobre cuatro textos (prompt/generación en tok/s):

| Texto | LEAN | FAST | COHERENT |
|---|---:|---:|---:|
| Prosa 4K | 2.568 / 77,3 | 2.532 / 73,5 | 2.474 / 68,2 |
| Codigo 4K | 2.651 / 80,7 | 2.591 / 90,3 | 2.559 / 85,1 |
| Prosa 32K | 2.435 / 65,0 | 2.407 / 58,5 | 2.369 / 56,7 |
| Codigo 32K | 2.327 / 78,8 | 2.298 / 68,5 | 2.260 / 66,3 |

Mediciones anteriores citadas: Super Roc 0.27.1 (2.505 tok/s de media en prompt, 92,8 tok/s de generación); Super Roc 0.26.6 en Lemonade (2.427 tok/s de prompt, 69,9 tok/s de generación con DSpark drafter); Super Roc 0.26.0 (1.880-1.986 tok/s de prompt, 42,4-55,5 tok/s de generación, 68,7 tok/s en código).

## Requisitos de hardware

- VRAM/memoria estimada: entre 15,3 GB (LEAN) y 16,0 GB (COHERENT) solo para los pesos; hay que añadir el proyector mmproj-F16, el drafter dflash2-inco-Q8_0 y la caché de contexto (la model card advierte que un `--context` menor reduce la memoria).
- GPU objetivo: AMD Radeon 8060S integrada en Ryzen AI Max+ 395 (gfx1151) con 128 GB de memoria unificada. Es el único hardware validado en la model card.
- No es compatible con GPU NVIDIA ni con CUDA, ya que el tipo de tensor ROCmFP4 es específico de Super Roc/ROCm.
- Cabe en APUs de consumo con 128 GB de memoria unificada; no cabe en GPUs de consumo con 24-48 GB de VRAM.
- Opciones de despliegue: únicamente Super Roc 0.27.3 o posterior (`superroc serve`), que exige `--recipe`, `--dflash-model` y `--mmproj`. No carga en llama.cpp, Ollama, vLLM, TGI ni LM Studio.
- Latencias y throughput documentados: ver la tabla de benchmarks; la model card indica que el código suele ser más rápido que la prosa y que el rendimiento depende del texto y del límite de potencia (con un límite bajo, el chip es más lento).

## Comparativa con modelos similares

No se dispone de datos sobreINKling-2-Mini en formato BF16 ni de cuantizaciones GGUF estándar (por ejemplo Q4_0/Q8_0 de llama.cpp) en la información proporcionada, por lo que la comparación se limita a las tres variantes del propio repo:

| Modelo | Tamano | Contexto | Velocidad generacion (4K codigo) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Inkling-2-Mini ROCmFP4 LEAN | 15,3 GB | 131K (ejemplo) | 80,7 tok/s | Apache 2.0 | Solo Super Roc/ROCm |
| Inkling-2-Mini ROCmFP4 FAST | 15,6 GB | 131K (ejemplo) | 90,3 tok/s | Apache 2.0 | Solo Super Roc/ROCm |
| Inkling-2-Mini ROCmFP4 COHERENT | 16,0 GB | 131K (ejemplo) | 85,1 tok/s | Apache 2.0 | Solo Super Roc/ROCm |

Modelos comparables de terceros en la misma categoría (MoE multimodal de ~26B con ~3B activos): no disponible.

## Limitaciones y advertencias

- Compatibilidad restringida: el tipo de tensor ROCmFP4 solo funciona en Super Roc 0.27.3 o posterior; releases anteriores a 0.22.6 tenían problemas (la model card corta el texto). No es portable a otros motores ni a hardware NVIDIA.
- El contexto máximo por defecto reserva la ventana completa del modelo (hasta 1.048.576 tokens según una medición), lo que puede consumir memoria; hay que fijar `--context` explícitamente.
- El modelo siempre atenúa el modo de razonamiento (etiquetas think), lo que incrementa la longitud de las respuestas y el coste de generación.
- Riesgo de alucinación: no se documenta evaluación de alucinaciones; la cuantización reduce la fidelidad al modelo original (96,4 % en LEAN frente a 98,0 % en COHERENT).
- Idiomas soportados: no disponible; no se garantiza un comportamiento multilingüe específico.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial del fichero cuantizado; sin embargo, las mediciones se limitan a una única plataforma (Strix Halo) y no hay validación oficial de Thinking Machines sobre esta cuantización.
- No se documentan capacidades de tool calling, función calling ni uso en agentes; las afirmaciones sobre estas capacidades no están respaldadas por la model card.
- La fecha de creación es 2026-11-30 y la última actualización 2026-12-29; los ficheros se han regenerado varias veces, por lo que el sha256 de la variante principal (`a0e30fb56ca742a32413832316c53497676018ff4cd9e6463f365d4c0fee66e4` para `Inkling-2-Mini-Q4_0-ROCmFP4-A4H8X.gguf`) conviene verificarlo antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Inkling-2-Mini-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Super Roc (motor): https://github.com/kingjones30/superroc
- Release Super Roc 0.27.3: https://github.com/kingjones30/superroc/releases/tag/v0.27.3
- Drafter DFlash2: https://huggingface.co/loom-fun/Inkling-2-Mini-inco-dflash2-GGUF
- Proyector mmproj (cuantización de terceros): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Strix Benchmarks: https://github.com/JohannesBertens/strix-benchmarks
- Video de rendimiento: https://huggingface.co/kingjones777/Inkling-2-Mini-ROCmFP4-GGUF/resolve/main/media/inkling-2-mini.mp4
