# AutomatosX/AX-Qwen4-35B-A3B-MLX-AXQ-MXFP4-MTP

## Resumen

AX-Qwen4-35B-A3B-MLX-AXQ-MXFP4-MTP es una conversión a formato MLX del modelo Qwen4-35B-A3B, desarrollada por AutomatosX mediante su herramienta AX Quant. El modelo base, de arquitectura MoE (mixture of experts) y publicado por Qwen bajo licencia Apache 2.0, está orientado a generación de texto e imagen (pipeline image-text-to-text) y dispone de una arquitectura multimodal con codificador de visión. Esta conversión empaqueta los pesos en MXFP4 (con tensores protegidos en mayor precisión), alcanzando 6,03 bits por parámetro y un total de 43,90 GB en disco.

El objetivo del checkpoint es habilitar la inferencia del modelo sobre Apple Silicon mediante la librería MLX y la revisión de MLX-VLM que soporta Qwen4. Además, incluye un sidecar MTP (multi-token prediction) nativo y soporte para decodificación especulativa DFlash2 a través de AX Engine, con un drafter BF16 separado publicado por RadixArk.

Se trata de una release de investigación no certificada y de "tier convertible": el autor indica explícitamente que no existen mediciones de rendimiento sostenido, precisión en tareas ni calidad en contexto largo para esta revisión. Es relevante ahora porque permite ejecutar un MoE multimodal de gran tamaño en hardware de Apple, pero debe tratarse como un artefacto en desarrollo y no como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con codificador de visión, multimodal image-text-to-text |
| Parámetros totales | 55.964.637.075 (según safetensors); el nombre comercial indica 35B-A3B |
| Parámetros activos | 3B (según nomenclatura A3B del modelo base; no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 (6,03 bits por parámetro de media), tensores protegidos en mayor precisión, codificador de visión y 31 tensores MTP en precisión original |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), repo de 43,9 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con capacidades multimodales: acepta texto e imágenes como entrada y genera texto. La conversión de AutomatosX no reentrena el modelo, sino que transforma los pesos oficiales BF16 (revisión fijada 849378c8db0d4537b7c6731738147378729d8920) a formato MLX con cuantización AX Quant. La media resultante es de 6,03 bits por parámetro, aplicando MXFP4 a la mayoría de tensores y manteniendo mayor precisión en tensores protegidos; el codificador de visión y 31 tensores MTP conservan su precisión original.

Como innovaciones destacables, el paquete incluye un sidecar MTP (multi-token prediction) nativo para desarrollo de runtimes, y soporte para decodificación especulativa DFlash2 en AX Engine (MLX), que utiliza los embeddings y la cabeza de salida de este modelo junto con un drafter BF16 separado de RadixArk (revisión cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional y respuesta a instrucciones, con plantilla de chat aplicable mediante `apply_chat_template`.
- Comprensión de imágenes y generación de texto a partir de ellas (pipeline image-text-to-text), con codificador de visión incluido.
- Razonamiento aritmético básico verificado en pruebas de desarrollo (por ejemplo, multiplicación simple).
- Modo thinking configurable (parámetro `enable_thinking` en la plantilla de chat), con etiquetas think.
- Predicción multi-token (MTP) mediante sidecar nativo, orientada a desarrollo de runtimes.
- Decodificación especulativa DFlash2 en AX Engine para generación de texto greedy acotada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantización MXFP4 permiten cargar el modelo en equipos Mac con memoria unificada amplia, usando MLX-VLM para generar texto e interpretar imágenes sin depender de GPUs dedicadas.
- Asistente multimodal de escritorio: integración en aplicaciones macOS que reciban capturas de pantalla o imágenes y devuelvan descripciones o respuestas textuales, aprovechando el codificador de visión incluido.
- Prototipado de runtimes de decodificación especulativa: el sidecar MTP y el soporte DFlash2 permiten a desarrolladores de motores de inferencia experimentar con decodificación especulativa comparando tokens greedy directos frente a causales.
- Investigación en cuantización: el paquete sirve como referencia para estudiar el impacto de AX Quant con MXFP4 y tensores protegidos en un MoE multimodal, comparando contra los pesos BF16 originales.
- Evaluación de calidad de conversiones MLX: equipos que necesiten validar si una conversión cuantizada preserva el comportamiento del modelo base pueden usar este checkpoint como caso de prueba reproducible.
- Desarrollo de pipelines image-text-to-text en local: aplicaciones de etiquetado de imágenes, extracción de información visual o respuesta a preguntas sobre documentos escaneados, ejecutadas íntegramente en el dispositivo.
- Base para experimentos de contexto largo y MTP: aunque no hay mediciones publicadas, el sidecar MTP está pensado para que investigadores evalúen la predicción multi-token en este modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no existen mediciones de throughput sostenido, precisión en tareas ni calidad en contexto largo para esta revisión. Las únicas comprobaciones de desarrollo reportadas son cualitativas: MLX-VLM devolvió 42 en una multiplicación y 7 para una imagen generada de ese dígito en un Apple M2 Ultra, y una build de desarrollo de AX Engine produjo IDs de tokens greedy idénticos con decodificación directa y DFlash2 causal en tres prompts de texto cortos.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 43,9 GB en disco; la inferencia requiere al menos esa cantidad de memoria unificada o VRAM, más overhead del runtime. No hay cifras oficiales de memoria pico.
- GPU recomendadas: no disponible para GPUs NVIDIA/AMD; el formato es MLX, específico de Apple Silicon.
- Compatibilidad con consumer GPU: no aplica en el sentido habitual; está pensado para Apple Silicon (el autor verificó en un Apple M2 Ultra). No se indica compatibilidad con RTX 4090 u otras GPUs de consumo.
- Opciones de despliegue: MLX-VLM (revisión concreta del fork de Neywa-Labs, commit f7fcdbe30c6258aee2c4cc0455f61ecfa0bd3c0d) y AX Engine (MLX) para la ruta DFlash2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor declara que no hay mediciones de throughput sostenido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AX-Qwen4-35B-A3B-MLX-AXQ-MXFP4-MTP | 55,96B totales (3B activos según nombre) | no disponible | MLX safetensors, MXFP4 | apache-2.0 | Conversión comunitaria para Apple Silicon, release de investigación no certificada |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (según nombre) | no disponible | BF16 safetensors | apache-2.0 | Modelo original oficial; referencia de precisión frente a la conversión |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | BF16 | no disponible | Drafter para decodificación especulativa, no es un modelo completo comparable en tareas |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Release de investigación no certificada y de "tier convertible": el autor advierte que no hay mediciones de precisión, throughput sostenido ni calidad en contexto largo.
- La cuantización MXFP4 a 6,03 bits por parámetro puede degradar la calidad frente al modelo BF16 original; no se han publicado evaluaciones comparativas.
- El soporte DFlash2 en AX Engine es una ruta de texto greedy acotada y depende de un drafter BF16 descargado por separado; no es una solución general de decodificación.
- El sidecar MTP se ofrece para desarrollo de runtimes; la ejecución MTP nativa no está validada según el propio autor.
- Sesgos conocidos: no disponible en la información proporcionada (dependen del modelo base Qwen4-35B-A3B).
- Riesgo de alucinación: no cuantificado; aplicable el riesgo habitual de los modelos generativos, sin evaluaciones publicadas para esta revisión.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero al ser una conversión comunitaria conviene verificar los términos del modelo base y de las dependencias (MLX-VLM fork, drafter RadixArk).
- Dependencia de revisiones fijadas de código (fork de MLX-VLM y commit concreto) y de versiones específicas de Python (3.12); la reproducibilidad puede romperse si esas revisiones cambian.
- Solo apto para Apple Silicon; no sustituye a despliegues en GPU para producción a escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen4-35B-A3B-MLX-AXQ-MXFP4-MTP
- Modelo base Qwen4-35B-A3B (revisión fijada): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Drafter RadixArk Qwen4-35B-A3B-Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7
- Instrucciones DFlash2 para AX Engine (MLX): https://huggingface.co/AutomatosX/AX-Qwen4-35B-A3B-MLX-DFlash2-Runtime/blob/298767019f76f143f1a10ffa48ff684a9f5dba8e/README.md#mxfp4-mtp
- Fork de MLX-VLM usado: https://github.com/Neywa-Labs/mlx-vlm.git (commit f7fcdbe30c6258aee2c4cc0455f61ecfa0bd3c0d)
