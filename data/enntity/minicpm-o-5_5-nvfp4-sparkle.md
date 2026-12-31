# Enntity/MiniCPM-o-5_5-NVFP4-Sparkle

## Resumen

MiniCPM-o-5_5-NVFP4-Sparkle es un empaquetado cuantizado del modelo multimodal any-to-any MiniCPM-o 5.5 de OpenBMB, publicado por Enntity. Combina el LLM híbrido de 35B parámetros totales con 3B activos (Gated DeltaNet + MoE), un encoder de visión HD nativo (MiniCPMV4_7), un encoder de audio Whisper-24L y una cabeza TTS MiniCPMTTS, todo empaquetado en NVFP4 + FP8 para ejecutarse en un único NVIDIA DGX Spark (GB10 / SM121). Se distribuye con el vocoder causal CosyVoice2 Token2Wav de 24 kHz y un borrador especulativo DSpark-15 bidireccional de 5 capas.

El objetivo del empaquetado es ofrecer inferencia full-duplex omni-a-omni con contexto plano de 262.144 tokens en hardware de escritorio DGX Spark, sin motores TensorRT, de forma portable entre actualizaciones de CUDA y driver. Según las mediciones del autor, alcanza 13.019-13.544 tok/s de prefill y 109,4-122,4 tok/s de decodificación serial K=1 a 256K de contexto (3,51x frente a BF16), y 299-388 tok/s agregados con batching continuo B=8 y B=16.

Es relevante ahora porque demuestra que un modelo omni-modal de 35B-A3B con visión, audio y TTS puede servirse de forma concurrente con latencias de audio por debajo de 50 ms en un equipo de un solo socket GB10, algo reservado hasta hace poco a clústeres multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet + MoE, con encoder de visión MiniCPMV4_7, encoder de audio Whisper-24L y cabeza TTS MiniCPMTTS; vocoder CosyVoice2 Token2Wav causal de 24 kHz; borrador especulativo DSpark-15 de 5 capas bidireccional |
| Parametros totales | 35B (modelo base MiniCPM-o 5.5) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 262.144 tokens (256K), plano; 6/6 en Needle-in-a-Haystack de 16K a 245K |
| Tipos de cuantizacion | NVFP4 para pesos (alineados a 256 bytes), FP8 para la cabeza LM; el pack incluye además el vocoder en PyTorch/ONNX |
| Idiomas soportados | no disponible (la model card no lista idiomas; incluye una voz de referencia en inglés, `ref_audio_en.wav`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.glit` (NVFP4 + FP8), `dspark.safetensors` + `dspark_config.json`, `flow.pt`, `hift.pt`, ONNX para speaker/tokenizer, `tokenizer.json`, `chat_template.jinja`, `config.json`, manifiesto `sparkle.json` |

## Arquitectura y entrenamiento

El modelo base openbmb/MiniCPM-o-5_5 es un transformer híbrido que combina capas Gated DeltaNet (atención lineal con estado recurrente) con capas MoE de 35B parámetros totales y 3B activos. Sobre ese tronco se acoplan tres módulos: un encoder de visión HD nativo (MiniCPMV4_7), un encoder de audio Whisper-24L y una cabeza MiniCPMTTS que genera tokens de habla. La salida de audio la convierte a forma de onda un vocoder causal CosyVoice2 Token2Wav a 24 kHz. El empaquetado añade un borrador especulativo DSpark-15 de 5 capas y carácter bidireccional para decodificación especulativa, y cuantiza los pesos del LLM, los encoders y la cabeza TTS a NVFP4, dejando la cabeza LM en FP8.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable del pack es la cuantización NVFP4 alineada a 256 bytes, que permite servirlo sin TensorRT en SM121, junto con la combinación de atención lineal (Gated DeltaNet) y decodificación especulativa para sostener 256K de contexto con 109-122 tok/s de decodificación serial en un solo GB10.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de 262.144 tokens.
- Entrada y salida any-to-any: texto, imagen (visión HD nativa) y audio, con salida de voz mediante TTS y vocoder de 24 kHz.
- Conversación full-duplex omni-a-omni, con barge-in sin bloqueo en menos de 1 ms.
- Decodificación especulativa mediante el borrador DSpark-15, con ganancias en código Python, C++20 y prosa.
- Servicio concurrente con batching continuo y bancos KV independientes por usuario (262K + 7x32K en B=8; 753K tokens agregados en B=16).
- No se documenta en la información disponible soporte de tool calling, function calling ni modo de razonamiento explícito.
- Idiomas: no disponible.

## Casos de uso

- Asistente de voz full-duplex en local: el modelo recibe audio y vídeo por streaming y responde con voz sintetizada en menos de 48 ms de TTS y 23,1x tiempo real en Token2Wav, con barge-in en menos de 1 ms, adecuado para atención al cliente o interfaces manos libres sin dependencia de la nube.
- Atención al cliente automatizada multi-turno: la ventana de 262.144 tokens permite mantener el historial completo de una conversación larga o un documento de producto extenso sin truncar, y el batching continuo (299 tok/s a B=8) sostiene varios usuarios simultáneos en un solo DGX Spark.
- Análisis de documentos e imágenes con contexto masivo: el encoder de visión MiniCPMV4_7 (46 ms) junto con 256K de contexto permite procesar informes, capturas o diapositivas y responder preguntas cruzadas sobre decenas de páginas, pasando el test de agujas en pajar de 16K a 245K.
- Generación de código asistida en local: la decodificación especulativa DSpark-15 rinde 142-159 tok/s en Python y 130-134 tok/s en C++20, suficiente para autocompletado e integración en editores o pipelines de revisión sin salir del equipo.
- Transcripción y resumen de reuniones: Whisper-24L integrado (6,8 ms por paso) transcribe en streaming y el LLM troncal resume y extrae tareas dentro de la misma sesión, evitando encadenar modelos separados.
- Prototipado de agentes multimodales omni-to-omni: el pack Sparkle incluye manifiesto, chat template y servidor nativo (`sparkomni-server` en `:8018`), de modo que un equipo de investigación puede montar un agente que vea, escuche y hable sin ensamblar cuatro modelos distintos.
- Evaluación de cuantización NVFP4 en hardware Blackwell: el pack permite comparar fidelidad y throughput frente a la versión BF16 upstream (3,51x en decodificación serial), útil para decidir estrategias de despliegue en SM121.

## Benchmarks y rendimiento

Datos medidos por el autor en 1x NVIDIA DGX Spark (GB10):

| Escenario | Resultado |
|---|---|
| Prefill a 262.144 tokens | 13.019-13.544 tok/s |
| Decodificación serial K=1 (256K contexto) | 109,4-122,4 tok/s (3,51x vs BF16) |
| Needle-in-a-Haystack | 6/6 PASS (16K-245K) |
| Decodificación especulativa DSpark-15, Python/Code | 142-159 tok/s |
| Decodificación especulativa DSpark-15, prosa | 138-141 tok/s |
| Decodificación especulativa DSpark-15, C++20 | 130-134 tok/s |
| Batching continuo B=8 | 299 tok/s agregados, ~39 GiB (262K + 7x32K = 491K tokens) |
| Batching continuo B=16 | 388 tok/s agregados, ~47,5 GiB (753K tokens) |
| Whisper-24L | 6,8 ms |
| MiniCPMV4_7 visión HD | 46 ms |
| MiniCPMTTS con CUDA graph | 47,8 ms |
| Token2Wav streaming 24 kHz | 23,1x tiempo real |
| Barge-in | <1 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia objetivo: 1x NVIDIA DGX Spark (GB10, arquitectura Blackwell SM121), única configuración validada en la model card.
- Memoria: el uso medido para bancos KV varía entre aproximadamente 39 GiB (B=8, 491K tokens) y 47,5 GiB (B=16, 753K tokens); el tamaño del repositorio es de 25,2 GB en disco con pesos NVFP4 + FP8.
- No se documenta soporte para GPUs consumer (RTX 4090, etc.) ni para A100/H100; los kernels NVFP4 y las mediciones presentadas son específicos de SM121.
- Despliegue: servidor nativo `sparkomni-server` (puerto 8018) y cliente de demo Live Studio (puerto 8080) mediante `./start.sh` del repositorio Enntity/sparkomni.
- Portabilidad: sin motores TensorRT, de modo que el pack sobrevive a actualizaciones de CUDA y driver en SM121.
- Latencia y throughput: ver tabla de benchmarks (109-122 tok/s seriales, 299-388 tok/s agregados según lote, 47,8 ms TTS, 23,1x tiempo real en vocoder).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM-o-5_5-NVFP4-Sparkle (este) | 35B totales / 3B activos | 262.144 | Apache 2.0 | Hugging Face (Enntity), pesos NVFP4/FP8 para DGX Spark |
| openbmb/MiniCPM-o-5_5 | 35B totales / 3B activos | no disponible en la información entregada | Apache 2.0 | Hugging Face (modelo base upstream) |
| openbmb/MiniCPM-o-5_5-VL-only-DSpark | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base usado para la rama de visión y borrador) |

La información proporcionada no incluye comparativas con otros modelos omni-modales de la misma categoría (por ejemplo, alternativas de 30-40B con audio y visión); por tanto, la comparación con terceros queda como no disponible.

## Limitaciones y advertencias

- El pack está calibrado y validado exclusivamente en NVIDIA DGX Spark (GB10 / SM121); no hay garantía de funcionamiento ni de rendimiento en otras arquitecturas.
- La cuantización NVFP4 + FP8 puede degradar la calidad de generación frente al modelo base BF16; no se aportan evaluaciones de calidad (solo rendimiento y Needle-in-a-Haystack).
- Sesgos conocidos: no disponible; la model card no incluye auditoría de sesgos ni filtros de seguridad.
- Riesgo de alucinación inherente a modelos de 35B-A3B; no se documentan mecanismos específicos de mitigación.
- Idiomas soportados: no disponible; la única voz de referencia incluida es en inglés (`ref_audio_en.wav`), lo que puede limitar la calidad del TTS en castellano.
- No se documenta soporte de tool calling ni de modo de razonamiento explícito, lo que limita su uso en agentes que dependan de llamadas a funciones.
- Licencia Apache 2.0 sin restricciones comerciales explícitas, pero se remite a `LICENSE.md` y `NOTICE` del repositorio; conviene verificar las obligaciones de atribución.
- El paquete incluye código con `custom_code`; es necesario revisar el código antes de llevarlo a producción.
- El servidor de demo (`:8080`) y el servidor nativo (`:8018`) no documentan autenticación ni configuración de seguridad en la información entregada.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/Enntity/MiniCPM-o-5_5-NVFP4-Sparkle
- Modelo base MiniCPM-o 5.5: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Modelo base VL-only DSpark: https://huggingface.co/openbmb/MiniCPM-o-5_5-VL-only-DSpark
- Repositorio SparkOmni: https://github.com/Enntity/sparkomni
- Repositorio Glitter: https://github.com/Enntity/glitter
