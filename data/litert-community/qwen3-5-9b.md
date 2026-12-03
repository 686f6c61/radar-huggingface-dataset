# litert-community/Qwen3.5-9B

## Resumen

Qwen3.5-9B en formato LiteRT-LM es la conversión del modelo Qwen/Qwen3.5-9B de Alibaba Qwen al runtime LiteRT-LM de Google, empaquetada en archivos `.litertlm` listos para inferencia en dispositivo (on-device). La conversión la mantiene la comunidad `litert-community` y emplea la misma ruta de conversión que las variantes Qwen3.5-4B, 2B y 0.8B, con la plantilla de chat y el interruptor de razonamiento de los archivos de 4B. El objetivo es claro: llevar un modelo de 9B parámetros a GPUs y CPUs de consumo, portátiles y dispositivos móviles mediante cuantización INT8 e INT4 mixta.

El modelo subyacente es un transformer híbrido de 32 capas que combina 24 capas de atención lineal GatedDeltaNet con 8 capas de atención completa (una de cada cuatro), tamaño oculto 4096 y FFN densa de 12288 en todas las capas. Qwen lo publicita como un modelo con entrenamiento temprano de visión-lenguaje y soporte de 201 idiomas, pero **estos archivos contienen únicamente el decodificador de texto** (8.953.803.264 de los 9.653.104.368 parámetros del release): la torre de visión y la cabeza de predicción multi-token no están incluidas, por lo que la entrada de imagen y vídeo no está disponible en esta conversión.

La relevancia actual es práctica: permite ejecutar un modelo de 9B con contexto de 4096 tokens en hardware modesto, con archivos de 6,02 GB (INT4 mixto) y 9,17 GB (INT8), y un rendimiento medido de 46,1 tok/s de decodificación en la GPU de un Mac Studio M4 Max con la versión 0.18.0 del runtime. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas GatedDeltaNet (atención lineal) + 8 capas de atención completa (una de cada cuatro), 32 capas totales, hidden size 4096, FFN densa de 12288, 16 cabezas de atención con 4 KV heads de 256, atención lineal con 16 key heads y 32 value heads de 128, embeddings no atados |
| Parametros totales | 9.653.104.368 en el release original; 8.953.803.264 en estos archivos (solo decodificador de texto) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos en el modelo original; 4.096 tokens en estos archivos |
| Tipos de cuantizacion | INT8 dinámico (pesos FC y embedding) e INT4 mixto blockwise-32 en pesos FC con INT8 en embedding y lm_head; en ambos casos las 48 proyecciones de decay/gate de GatedDeltaNet quedan en float |
| Idiomas soportados | No disponible en esta conversión (Qwen declara 201 idiomas y dialectos para el modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

La arquitectura es la híbrida de Qwen3.5: 32 capas donde 24 usan GatedDeltaNet, una forma de atención lineal con estado recurrente y convolución de tamaño constante, y 8 usan atención completa tradicional. Solo esas 8 capas de atención completa mantienen una caché KV creciente, limitada aquí a un presupuesto de 4096 tokens; las 24 capas lineales mantienen un estado conv y recurrente de tamaño fijo, lo que reduce drásticamente el coste de memoria en contextos largos. El vocabulario es de 248.320 tokens con embeddings no atados. El checkpoint upstream es multimodal (Causal Language Model with Vision Encoder), pero la conversión descarta la torre de visión y la cabeza de predicción multi-token, cargando solo el decodificador de texto equivalente a `Qwen3_5ForCausalLM`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO en la información proporcionada. La conversión se realizó con `litert-torch` (commit 115a1360 con el parche híbrido de Qwen3.5) y se probó con `litert-lm` 0.18.0. Los archivos `_v0190` declaran `min_runtime_version` 0.19.0 y los `_v0200` están optimizados para LiteRT-LM 0.20.0 con nodos `odml.short_conv_step` en formato channels-last, lo que mejora el prefill y la decodificación en GPU. La plantilla de chat es la de los archivos de 4B: el razonamiento está desactivado por defecto (escribe un bloque `` vacío) y solo se activa con `ThinkingConfig(enable_thinking=True)` o `--thinking true`.

## Capacidades

- Generación de texto en modo respuesta directa y en modo razonamiento (thinking) opt-in con presupuesto de tokens.
- Razonamiento multi-paso cuando se activa el modo thinking, con la cadena de razonamiento devuelta en el canal declarado `thought`.
- Capacidades multilingües heredadas del modelo base (201 idiomas según Qwen), aunque no verificadas en esta conversión.
- Ejecución on-device en GPU y CPU mediante el runtime LiteRT-LM.
- Contexto efectivo de 4096 tokens en estos archivos.
- No soporta entrada de imagen ni vídeo: la torre de visión no está incluida.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte explícito de agentes o multi-step tool use más allá del razonamiento interno.

## Casos de uso

- Asistentes locales en portátil: con el archivo INT4 mixto de 6,02 GB, el modelo cabe en GPUs de consumo y permite un asistente de texto privado sin conexión, con 4096 tokens de contexto suficientes para conversaciones multi-turno moderadas.
- Procesamiento de texto en movilidad: los archivos están pensados para el runtime LiteRT-LM en dispositivos edge; un Galaxy S26 se probó con una versión anterior del archivo INT4 mixto (el motor GPU no compiló en esa prueba), por lo que el despliegue móvil requiere validar la versión de runtime y el backend.
- Resumen y extracción de información en local: la ventana de 4096 tokens permite resumir documentos cortos o extraer campos estructurados de correos y fichas sin enviar datos a la nube.
- Generación de texto asistida en editores: integración en herramientas de escritorio mediante LiteRT-LM para autocompletado y reescritura de párrafos con baja latencia en GPU.
- Razonamiento con presupuesto controlado: activando el modo thinking se puede usar para problemas de lógica o matemáticas sencillas, devolviendo la traza de razonamiento por el canal `thought` para auditoría.
- Prototipado e investigación de modelos híbridos: útil para estudiar el comportamiento de la combinación GatedDeltaNet + atención completa en hardware de consumo y comparar el rendimiento de las variantes INT4 e INT8.
- Despliegue en entornos sin GPU dedicada: el archivo INT8 de 9,17 GB funciona en CPU con LiteRT-LM 0.19.x, adecuado para servidores modestos o estaciones de trabajo sin acelerador.

## Benchmarks y rendimiento

Datos de rendimiento medidos por el autor de la conversión (no son benchmarks académicos):

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificacion | 46,1 tok/s | Mixed INT4, GPU de Mac Studio M4 Max, litert-lm 0.18.0, medido el 2026-10-15 |
| Prefill (mejora) | +28,7 % | `mixed_int4_gpu_composite_v0190` frente a `mixed_int4`, GPU Mac, litert-lm 0.19.2, 2026-11-14 |
| Decodificacion (mejora) | +24,4 % | `mixed_int4_gpu_composite_v0190` frente a `mixed_int4`, GPU Mac, litert-lm 0.19.2, 2026-11-14 |
| Prueba funcional | Respuesta "Paris" | Ambos archivos, CPU de Mac, litert-lm 0.17.1 |

Benchmarks del modelo base reportados por Qwen (no ejecutados en esta conversión): MMLU-Pro 82,5 e IFEval 91,5.

## Requisitos de hardware

- VRAM/RAM para INT4 mixto: archivo de 6,02 GB; se recomienda al menos 8 GB de memoria disponible para el modelo más estado y activaciones.
- VRAM/RAM para INT8: archivo de 9,17 GB; se recomienda al menos 12 GB de memoria disponible.
- GPU recomendadas: GPU de Apple Silicon (probado en Mac Studio M4 Max), GPUs de consumo con suficiente VRAM para el archivo INT4; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí con el archivo INT4 mixto si la GPU dispone de 8 GB o más; el INT8 requiere GPUs de gama alta o CPU.
- Opciones de despliegue: exclusivamente el runtime LiteRT-LM (versiones 0.18.x, 0.19.x y 0.20.0 según el archivo); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 46,1 tok/s de decodificación en GPU de Mac Studio M4 Max con litert-lm 0.18.0; sin datos de latencia de prefill absoluta ni de throughput en otras plataformas.
- Advertencia de compatibilidad: los archivos `_v0190` requieren runtime 0.19.0 o superior; en la GPU de 0.18.1 responden con `!!!…`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B (LiteRT-LM, este) | 8,95B (texto) | 4.096 | `.litertlm` | Apache 2.0 | Conversion on-device, sin vision |
| Qwen3.5-4B (LiteRT-LM) | No disponible | No disponible | `.litertlm` | Apache 2.0 | Misma ruta de conversion, plantilla de chat compartida |
| Qwen3.5-2B (LiteRT-LM) | No disponible | No disponible | `.litertlm` | Apache 2.0 | Variante menor de la misma familia |
| Qwen3.5-0.8B (LiteRT-LM) | No disponible | No disponible | `.litertlm` | Apache 2.0 | Variante minima para edge |
| Qwen/Qwen3.5-9B (original) | 9,65B | 262.144 | No disponible | Apache 2.0 | Multimodal completo, MMLU-Pro 82,5, IFEval 91,5 |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: la torre de visión y la cabeza de predicción multi-token no están incluidas, por lo que no hay entrada de imagen ni vídeo pese a que el modelo base es multimodal.
- Contexto reducido: 4.096 tokens frente a los 262.144 nativos del modelo original, lo que limita tareas de contexto largo.
- Razonamiento desactivado por defecto: si se necesita thinking hay que activarlo explícitamente con `ThinkingConfig(enable_thinking=True)` o `--thinking true`.
- Dependencia estricta del runtime: cada archivo exige una versión concreta de LiteRT-LM; usar la versión incorrecta produce salidas erróneas (`!!!…`).
- Sin datos verificados de sesgos, alucinación o calidad multilingüe en esta conversión; los benchmarks citados son del modelo base y reportados por el proveedor, no ejecutados por el autor de la conversión.
- Sin soporte documentado para tool calling, function calling ni frameworks de agentes.
- La prueba en dispositivo móvil (Galaxy S26) falló al compilar el motor GPU con una versión anterior del archivo INT4 mixto; el despliegue móvil requiere validación previa.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen3.5-9B por si añaden condiciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4B: https://huggingface.co/litert-community/Qwen3.5-4B
- Variante 2B: https://huggingface.co/litert-community/Qwen3.5-2B
- Variante 0.8B: https://huggingface.co/litert-community/Qwen3.5-0.8B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
