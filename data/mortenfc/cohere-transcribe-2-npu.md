# mortenfc/cohere-transcribe-2-npu

## Resumen

`mortenfc/cohere-transcribe-2-npu` es un paquete de artefactos precompilados para reconocimiento automático del habla (ASR) en dispositivo, derivado de `CohereLabs/cohere-transcribe-2.0` y de la variante nórdica `mortenfc/cohere-transcribe-2-nordic`. El autor, `mortenfc`, lo publica bajo licencia Apache-2.0 y orientado a la aplicación "Auto Record Moments", con el objetivo de ejecutar transcripción multilingüe en aceleradores NPU de móviles y SoCs de Qualcomm, Samsung, MediaTek y Google.

El paquete no es un único modelo, sino un conjunto de binarios de inferencia: un decodificador unificado en CPU (bundle de 674 MiB con GGUF q8_0, un puente ONNX de 8 bits, un decodificador Qwen3 0.6B cuantizado a Q8_0 y una cabeza CTC int8 de alineamiento) más contextos NPU precompilados en formato Qualcomm QAIRT y LiteRT. El encoder se divide en chunks y se descarga al NPU, mientras que el decodificador y las cabezas de alineamiento se ejecutan en CPU.

Su relevancia radica en que demuestra un patrón de despliegue real de ASR de 322 millones de parámetros en NPU heterogéneas, con soporte para 18 idiomas (incluidos danés, sueco, noruego y finés añadidos sobre el modelo base) y marcas de tiempo a nivel de palabra mediante CTC forzado. El repositorio ocupa 58,1 GB, lo que refleja la multiplicidad de variantes de hardware incluidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Split-encoder con decodificador acoplado; encoder descargado a NPU en chunks y decodificador en CPU (GGUF/ONNX) |
| Parametros totales | 322.255.360 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | w4fp16 (pesos 4 bits, activaciones FP16) en NPU; Q8_0 e int8 en CPU; FP16 en LiteRT |
| Idiomas soportados | da, sv, nb, no, fi, en, de, nl, fr, es, it, pt, pl, ar, el, ja, ko, vi, zh (18) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, ONNX, binarios QAIRT HTP (context binaries), LiteRT |

## Arquitectura y entrenamiento

El modelo base `CohereLabs/cohere-transcribe-2.0` es un sistema ASR de 322 millones de parámetros con un encoder dividido que expone taps en las capas L8, L24 y L48. El paquete NPU reorganiza estos taps mediante un puente ONNX de 8 bits (`cohere_nordic_bridge_n8b32.onnx`, 58 MiB) que fusiona las tres salidas a una tasa de 13 Hz, adecuada para el decodificador.

El decodificador es un bundle de cuatro ficheros: un GGUF q8_0 de 200 MiB con el decodificador nativo de Cohere 2.0 para 14 idiomas, filtro mel, puente y cabezas de alineamiento CTC/WB a 10 ms; un decodificador Qwen3 0.6B cuantizado a Q8_0 (331 MiB) para los idiomas nórdicos con una mezcla anti-alucinación calibrada con α=0.65; y una cabeza CTC int8 (86 MiB) para alineamiento forzado a 13 Hz y marcas de tiempo por palabra. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

Las innovaciones técnicas destacables son la descarga completa del encoder a NPU en una sola partición (100% single-partition NPU offload en las variantes LiteRT), el uso de contextos QAIRT 2.52 HTP con pesos de 4 bits y activaciones FP16 en cinco chunks, y la combinación de dos decodificadores (nativo y Qwen3) con una mezcla calibrada para mitigar alucinaciones en lenguas nórdicas de baja representación.

## Capacidades

- Reconocimiento automático del habla multilingüe en 18 idiomas, con énfasis en danés, sueco, noruego y finés.
- Transcripción con marcas de tiempo a nivel de palabra mediante cabeza CTC int8 de alineamiento forzado a 13 Hz.
- Alineamiento CTC/WB a 10 ms en el decodificador nativo.
- Inferencia en dispositivo sobre NPU de Qualcomm (sm8850, sm8750, sm8650, sm8450), Samsung Exynos 2600 (s5e9965), MediaTek MT6989 y Google Tensor G5/G6.
- Ejecución híbrida NPU (encoder) + CPU (decodificador y cabezas).
- Mezcla anti-alucinación calibrada (α=0.65) para el decodificador nórdico Qwen3.
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento.

## Casos de uso

- Grabación y transcripción en móvil: el paquete está diseñado para "Auto Record Moments", donde el encoder se ejecuta en la NPU del teléfono y el decodificador en CPU, permitiendo transcribir notas de voz sin conexión con marcas de tiempo por palabra.
- Subtitulado y actas de reuniones en lenguas nórdicas: el decodificador Qwen3 0.6B con mezcla anti-alucinación está pensado para reducir transcripciones inventadas en danés, sueco, noruego y finés, idiomas con menos datos que el inglés.
- Búsqueda indexada de audio: las marcas de tiempo a 13 Hz generadas por la cabeza CTC permiten segmentar y alinear transcripciones con el audio para construir índices de búsqueda por palabra.
- Aplicaciones de accesibilidad en dispositivo: la ejecución 100% en NPU en Exynos 2600, MT6989 y Tensor G5/G6 permite transcripción en tiempo real sin enviar audio a la nube, útil para personas con discapacidad auditiva.
- Procesamiento por lotes en servidores con CPU: el bundle GGUF q8_0 de 200 MiB puede ejecutarse en CPU con llama.cpp u ONNX Runtime para transcripción offline de archivos largos sin GPU.
- Integración en pipelines de datos: el puente ONNX de 8 bits y las cabezas CTC permiten extraer representaciones a 13 Hz para tareas posteriores de diarización o clasificación de audio.
- Evaluación comparativa de ASR en dispositivo: el repositorio permite medir latencia y precisión en distintas NPU con los mismos pesos cuantizados, útil para benchmarking de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el decodificador en CPU ocupa 674 MiB (200 MiB GGUF nativo + 58 MiB puente ONNX + 331 MiB Qwen3 Q8_0 + 86 MiB cabeza CTC); el encoder en NPU usa pesos de 4 bits con activaciones FP16 en cinco chunks (Qualcomm) o FP16 en seis/nueve chunks (LiteRT).
- GPU/NPU recomendadas: Qualcomm sm8850, sm8750, sm8650 y sm8450 con QAIRT 2.52 HTP; Samsung Exynos 2600 (s5e9965); MediaTek MT6989; Google Tensor G5 y Tensor G6 con LiteRT 2.3.
- No está orientado a GPU de escritorio ni a consumer GPU convencionales; el despliegue previsto es NPU móvil más CPU.
- Opciones de despliegue: Qualcomm QAIRT 2.52 (contextos HTP), LiteRT 2.3 con ORT EPContext, ONNX Runtime para el puente y llama.cpp/GGUF para el decodificador en CPU.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| mortenfc/cohere-transcribe-2-npu | 322 M | no disponible | 18 | Apache-2.0 | NPU móvil + CPU |
| CohereLabs/cohere-transcribe-2.0 | 322 M (base) | no disponible | 14 (nativo) | Apache-2.0 | GPU/CPU |
| mortenfc/cohere-transcribe-2-nordic | 322 M (base) | no disponible | 18 | Apache-2.0 | GPU/CPU |
| Whisper large-v3 | ~1.550 M | 30 s de audio | ~99 | MIT | GPU/CPU |

La comparativa se limita a los modelos enlazados en la información disponible; no se dispone de datos de rendimiento para contrastar precisión entre ellos.

## Limitaciones y advertencias

- No se han publicado métricas de precisión (WER) ni benchmarks; no es posible validar la calidad de transcripción frente a alternativas.
- El decodificador nórdico Qwen3 0.6B con mezcla α=0.65 es una calibración heurística anti-alucinación; su comportamiento fuera de los idiomas nórdicos no está documentado.
- El paquete está acoplado a versiones concretas de runtime (QAIRT 2.52, LiteRT 2.3) y a SoCs específicos; no es portable a NPU no listadas.
- El repositorio ocupa 58,1 GB por la multiplicidad de variantes de hardware, lo que complica su distribución y almacenamiento.
- No se documentan sesgos, comportamiento con audio ruidoso, ni límites de duración de audio o de longitud de contexto.
- Aunque la licencia es Apache-2.0, el uso comercial debe verificar las condiciones de los runtimes propietarios de Qualcomm, Samsung, MediaTek y Google necesarios para ejecutar los contextos NPU.
- No se dispone de información sobre el entrenamiento (datos, tokens, alineamiento) del modelo base más allá de lo indicado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/mortenfc/cohere-transcribe-2-npu
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Variante nórdica: https://huggingface.co/mortenfc/cohere-transcribe-2-nordic
