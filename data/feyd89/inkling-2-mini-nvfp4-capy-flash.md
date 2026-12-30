# Feyd89/Inkling-2-Mini-NVFP4-capy-flash

## Resumen

Inkling-2-Mini-NVFP4-capy-flash es un artefacto listo para servir del modelo Inkling 2 Mini de Thinking Machines, empaquetado por el usuario Feyd89 para el motor de inferencia capy-flash (v0.16.6 o superior). El artefacto permite ejecutar el modelo completo en dos GPU de 16 GB en paralelo de tensores, con decodificación especulativa mediante dos drafters (DSpark y DFlash2) y hasta 253.952 tokens de contexto.

Se trata de un modelo de generación de texto de arquitectura MoE (mixture of experts) en el que los expertos enrutados de las capas 0-19 se almacenan en NVFP4 (escala E4M3), los de las capas 20-23 en MXFP8 y los pesos densos (atención, gates, convoluciones, cabeza de salida y embeddings) en BF16. El modelo base es thinkingmachines/Inkling-2-Mini, licenciado bajo Apache 2.0.

Su relevancia radica en que demuestra que un modelo MoE de gran contexto puede servirse en hardware de consumo (dos RTX 5070 Ti) con cuantización mixta FP4/FP8, manteniendo el texto generado idéntico al del checkpoint original gracias a que los drafters solo proponen tokens que el modelo verifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts); expertos enrutados en NVFP4/MXFP8, pesos densos en BF16; incluye drafters DSpark (mtp) y DFlash2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 253.952 tokens (reducido a 229.376 con LoopCD + drafters; menor si la GPU gestiona pantalla) |
| Tipos de cuantizacion | NVFP4 (capas 0-19, expertos), MXFP8 (capas 20-23, expertos), BF16 (densos), q8_g32_fp16 (proyecciones DFlash2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .ninfer (capy-flash), 20.329.426.176 bytes; revisiones anteriores en .ninfer más pequeño |
| Tamano del repo | 59,7 GB |
| Biblioteca | ninfer |
| Modelo base | thinkingmachines/Inkling-2-Mini |

## Arquitectura y entrenamiento

El modelo es una arquitectura MoE heredada de Inkling 2 Mini (Thinking Machines). Los expertos enrutados de las capas 0-19 conservan los códigos NVFP4 y las escalas E4M3 originales; los de las capas 20-23 se copian verbatim en MXFP8. Los pesos densos (atención, gates, convoluciones, cabeza de salida y embeddings de token) permanecen en BF16. Las activaciones y la caché KV no se cuantizan.

El artefacto incluye dos drafters para decodificación especulativa: el drafter DSpark (componente `mtp`), reentrenado el 26 de noviembre de 2026 manteniendo arquitectura y tamaño, y el drafter DFlash2 de Inco AI (incoai/Inkling-2-Mini-DFlash2, revisión `4f9088ea`), no reentrenado, con sus proyecciones de atención, MLP y características almacenadas en enteros de 8 bits con escala FP16 por grupo de 32 (`q8_g32_fp16`). Ambos solo proponen tokens que el modelo verifica, por lo que el texto generado es idéntico con cualquiera de ellos o sin ninguno. No se dispone de datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto en contextos de hasta 253.952 tokens.
- Decodificación especulativa con dos drafters (DSpark y DFlash2) y modo automático (`NINFER_DRAFTER=auto`) que elige el drafter o ninguno en cada paso.
- Servicio de endpoints compatibles con OpenAI y Anthropic en el puerto 8080.
- Ejecución en paralelo de tensores entre dos GPU de 16 GB (sm_120) sin necesidad de peer-to-peer.
- Soporte de armado de bloques de prefill de 4096 tokens y embedding de token en memoria anfitriona fijada.
- Raisonamiento y capacidades del modelo base (no detalladas en la información proporcionada).

## Casos de uso

- Asistente conversacional de contexto largo: el modelo gestiona conversaciones multi-turno de hasta 253.952 tokens, útil para chat de soporte o análisis de documentos extensos.
- Análisis de código de gran tamaño: carga de repositorios completos en el contexto sin troceado, con respuestas que preservan referencias entre archivos.
- Servicio en hardware de consumo: despliegue en dos RTX 5070 Ti para research o prototipado con inferencia local sin depender de un clúster.
- Evaluación de decodificación especulativa: comparación de throughput con DSpark, DFlash2, ambos o ninguno en el mismo artefacto y la misma GPU.
- Servicio compatible con API OpenAI/Anthropic: integración directa en aplicaciones existentes mediante el launcher de capy-flash en el puerto 8080.
- Inferencia con contexto reducido en equipos con pantalla: ajustando `NINFER_MAX_CONTEXT` para liberar VRAM en una GPU que además muestra escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Únicamente consta la fiabilidad de la implementación: el token más probable coincide en el 98,1 % de las posiciones con la implementación de referencia exacta, a nivel de redondeo BF16. En cuanto a velocidad, la model card incluye una tabla de rendimiento con capy-flash v0.22.1 sobre dos RTX 5070 Ti que aparece truncada en la información proporcionada, por lo que no se ofrecen cifras numéricas de throughput.

## Requisitos de hardware

- Dos GPU NVIDIA `sm_120` (Blackwell) con 16 GB de VRAM cada una; probado en dos RTX 5070 Ti.
- Driver NVIDIA con soporte CUDA 13.1 y Linux x86_64.
- No se requiere peer-to-peer entre GPU.
- Con `NINFER_DRAFTER=auto` quedan ~130 MiB libres por tarjeta a 253.952 tokens; con `mtp` ~580 MiB; con `NINFER_LOOPCD=1` y `auto` se exige reducir el contexto a 229.376 tokens (~70 MiB libres).
- Si una tarjeta gestiona pantalla, es necesario reducir `NINFER_MAX_CONTEXT`.
- CPU y RAM sin requisitos especiales; el launcher usa embedding de token en memoria anfitriona fijada.
- Opciones de despliegue: capy-flash v0.16.6+ (v0.16.7+ recomendado por el modo `auto`), endpoints OpenAI y Anthropic en el puerto 8080.
- Latencia y throughput estimados: no disponibles en la información proporcionada (tabla truncada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-NVFP4-capy-flash | no disponible | 253.952 | NVFP4/MXFP8/BF16 | Apache 2.0 | HF, capy-flash |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | BF16/FP8 según checkpoint | no disponible | HF |
| incoai/Inkling-2-Mini-DFlash2 | no disponible | no disponible | q8_g32_fp16 | no disponible | HF |

No se dispone de datos de benchmarks ni de especificaciones completas de los alternativas para una comparación cuantitativa más allá de la tabla anterior.

## Limitaciones y advertencias

- Los resultados no son bit-idénticos a la implementación de referencia: coincidencia del 98,1 % en el token más probable por redondeo BF16 en el orden de las sumas.
- Requiere estrictamente dos GPU `sm_120` con 16 GB; no funciona en GPU de generaciones anteriores ni en una sola tarjeta, según la model card.
- El contexto máximo de 253.952 tokens se reduce con LoopCD o si una GPU también gestiona pantalla.
- No hay datos de idiomas soportados, sesgos ni alucinaciones publicados.
- La licencia Apache 2.0 cubre el artefacto y el modelo base; se recomienda verificar las condiciones del drafter DFlash2 (Inco AI), cuya licencia no consta en la información proporcionada.
- El formato `.ninfer` es específico de capy-flash; no se ofrece GGUF ni safetensors emitido por este repositorio (aunque el repo mide 59,7 GB, el archivo principal es de ~20,3 GB, lo que sugiere revisión/subida de artefactos adicionales no detallados).
- La tabla de velocidad de la model card está truncada; no debe asumirse throughput sin medir.
- Para reproducir el artefacto desde cero hace falta descargar los dos checkpoints y ejecutar el conversor (solo CPU, ~30 s); el resultado lleva el drafter DSpark del checkpoint original, no el reentrenado.

## Enlaces

- https://huggingface.co/Feyd89/Inkling-2-Mini-NVFP4-capy-flash
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2 (revisión `4f9088ea66c21f2b99ed657d1941c306b03e84d2`)
- Motor capy-flash: https://github.com/ValerioDolci/capy-flash
- Revisión anterior `ceb67a49`: https://huggingface.co/Feyd89/Inkling-2-Mini-NVFP4-capy-flash/tree/ceb67a49691e6cb953527555461123e656bf09ad
- Revisión anterior `7c6104e`: https://huggingface.co/Feyd89/Inkling-2-Mini-NVFP4-capy-flash/tree/7c6104e983567bf4078f64c5b6bb3bbbb3531499
- Instalador: https://raw.githubusercontent.com/ValerioDolci/capy-flash/main/install.sh
