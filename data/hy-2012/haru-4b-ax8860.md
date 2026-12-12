# HY-2012/Haru-4B-AX8860

## Resumen

Haru-4B-AX8860 es un modelo de voz full-duplex publicado por el usuario HY-2012 en Hugging Face, concebido como un port para la NPU AXERA AX8860 del modelo Haru-4B. El sistema combina un backbone de texto Qwen3.5-4B (32 capas, dimensión oculta 2560, atención completa cada cuarta capa junto a capas GDN, M-RoPE con configuración [11,11,10], vocabulario de 248.320 tokens y embeddings atados) con un códec de voz VibeVoice, una cabeza de audio MeanFlow y dos proyectores de audio. El repositorio incluye los kernels MXFP8 del LM, los modelos AXModel de audio, los ficheros GGUF y las herramientas de adaptación sobre una rama de llama.cpp.

El interés técnico del modelo reside en la cuantización selectiva del backbone: el autor documenta que MXFP4 es suficiente para el muestreo de texto pero destruye el estado oculto que consume MeanFlow, de modo que todo el backbone se cuantiza a MXFP8 y solo la cabeza podría haberse mantenido en menor precisión. El repositorio está orientado a la ejecución en placa (AX8860, SDK V0.11.0, kernels axnn 9.0) y no a inferencia genérica en GPU, con resultados de sesión full-duplex medidos en coseno de audio de 0,99169 y SNR de 17,63 dB.

A pesar del nombre comercial "4B", los pesos en safetensors suman 1.064.249.603 parámetros, un dato que conviene tener presente al planificar el despliegue. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (Qwen3.5-4B: 32 capas, GDN + atención completa cada 4ª capa, M-RoPE [11,11,10]) + códec VibeVoice + cabeza MeanFlow + proyectores de audio |
| Parámetros totales | 1.064.249.603 (safetensors); el autor denomina al backbone "Qwen3.5-4B" |
| Parámetros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP8 (backbone LM), Q8_0 (GGUF de texto), BF16 (GGUF auxiliar), S8 y U16/S8 (modelos de audio) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (haru-text-q8_0.gguf, haru-aux-bf16.gguf), AXModel (audio), kernels MXFP8 en tar, safetensors (pesos originales) |

## Arquitectura y entrenamiento

La arquitectura es un sistema de voz full-duplex compuesto por etapas encadenadas: un encoder de audio (S8), el LM de texto Qwen3.5-4B con arquitectura `qwen35` (32 capas, dimensión oculta 2560, vocabulario 248.320 con embeddings atados, M-RoPE [11,11,10] y atención completa cada cuarta capa combinada con capas GDN), un proyector de usuario, un proyector de modelo, la cabeza MeanFlow y un decoder de códec (S8). El LM se ejecuta con kernels MXFP8 (prefill256, decode group16, cabeza MXFP8) y el resto de etapas como modelos AXModel compilados con Pulsar2 (axnn 9.0).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica documentada es la cuantización MXFP8 integral del backbone, justificada por la sensibilidad del estado oculto que consume MeanFlow: con MXFP4 el coseno del estado oculto cae a 0,5790 y el audio se recorta (cos 0,0009), mientras que con MXFP8 se mantiene en 0,9820 de estado oculto y 0,9984 de audio. El port corrige además el agrupamiento del estado recurrente delta-net en el pool de decodificación (phase-major `p*8+b` en lugar de block-major `3b+p`), un fallo que arruinaba las primeras tramas de audio.

## Capacidades

- Generación de voz full-duplex: el pipeline encoder → LM → MeanFlow → decoder produce audio en una sesión continua con entrada de usuario y referencia.
- Comprensión y generación de habla en inglés y chino.
- Backbone de texto Qwen3.5-4B con capacidad de generación de texto y razonamiento (heredada del modelo base, aunque no se documentan evaluaciones).
- Procesamiento de PCM de usuario mediante encoder S8 (coseno medio 0,94032 en 60 tramas).
- Síntesis de audio mediante códec VibeVoice y cabeza MeanFlow (coseno 0,9978 / SNR 23,6 dB en la ruta LM → MeanFlow → decoder).
- Ejecución en NPU AXERA AX8860 con kernels MXFP8 y modelos AXModel.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta soporte de visión ni de audio de entrada más allá del encoder de voz.

## Casos de uso

- Asistentes de voz conversacionales en dispositivo: el pipeline full-duplex encoder-LM-MeanFlow-decoder permite mantener una conversación hablada continua en inglés o chino sobre una NPU AX8860, sin depender de la nube.
- Atención al cliente telefónica embebida: la etapa de encoder S8 procesa PCM de usuario y el LM mantiene el turno conversacional; la latencia queda determinada por la NPU y no por un servidor remoto.
- Interfaces de voz para robótica o electrodomésticos: al ejecutarse en una NPU de bajo consumo, el modelo puede integrarse en dispositivos con restricciones térmicas y energéticas.
- Traducción oral inglés-chino en tiempo real: el soporte bilingüe declarado y la naturaleza full-duplex permiten plantear interpretación simultánea de conversaciones.
- Investigación en cuantización de sistemas multimodales: el repositorio documenta con trazas doradas el impacto de MXFP8 frente a MXFP4 en el estado oculto, lo que sirve como caso de estudio reproducible para quienes cuantizan modelos de audio.
- Validación de portabilidad a NPU: los scripts `llama-haru-session` y `llama-haru-lm-test` permiten verificar la fidelidad de la implementación frente a la traza de PyTorch, útil en equipos que portan modelos a aceleradores propietarios.
- Generación de audio sintético para pruebas de pipelines de voz: la cabeza MeanFlow y el códec permiten producir audio de referencia para evaluar otros sistemas ASR o TTS.

## Benchmarks y rendimiento

Resultados de placa publicados por el autor (AX8860, SDK V0.11.0):

| Etapa | Métrica |
|---|---|
| Estado oculto del LM (prefill 36 + group 60) | cos 0,99605 frente a la traza de PyTorch |
| LM oculto → MeanFlow → decoder | cos de audio 0,9978 / SNR 23,6 dB |
| Sesión full-duplex completa (encoder → LM → MeanFlow → decoder) | cos de audio 0,99169 / SNR 17,63 dB |
| Encoder S8 sobre 60 tramas PCM de usuario | cos medio 0,94032 |
| Decoder / MeanFlow / proyectores | cos 0,9978 / 0,9909 / 0,9999 |

Comparativa de cuantización del backbone (traza dorada `train01`, 96 embeddings de trama, simulación en host):

| Cuerpo del LM | cos del estado oculto vs dorado | cos de audio MeanFlow+códec |
|---|---|---|
| BF16 | 0,9996 | 0,9999 |
| MXFP8 | 0,9820 | 0,9984 |
| MXFP4 | 0,5790 | 0,0009 (recortado) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Destino principal: NPU AXERA AX8860 con SDK V0.11.0 y kernels axnn 9.0 (Pulsar2) para las etapas de audio.
- El repositorio ocupa 7,7 GB e incluye GGUF de texto en Q8_0 y auxiliar en BF16, kernels MXFP8 y modelos AXModel de audio.
- No se documenta ejecución en GPU de consumo (RTX 4090, etc.) ni en A100/H100; el adaptador es una rama de llama.cpp orientada a ggml-axera.
- Despliegue: `llama-haru-session` (sesión completa) y `llama-haru-lm-test` (volcado del estado oculto del LM) sobre la rama `haru` de `ZHEQIUSHUI/llama.cpp`.
- VRAM estimada para inferencia en GPU: no disponible.
- Latencia y throughput: no disponibles; solo se publican métricas de fidelidad (coseno y SNR), no de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haru-4B-AX8860 | 1.064.249.603 (safetensors) | no disponible | Voz full-duplex sobre NPU AX8860 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3.5-4B (backbone base) | no disponible en la información | no disponible | Texto | no disponible | no disponible |
| Alternativas full-duplex comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo está diseñado y validado exclusivamente para la NPU AXERA AX8860; no se documenta su funcionamiento en GPU ni en CPU genérica.
- Solo soporta inglés y chino; no hay evidencia de otros idiomas.
- No se documentan evaluaciones estándar de calidad (MMLU, HumanEval, GSM8K), por lo que el rendimiento del backbone de texto no está verificado de forma independiente.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-12): no hay validación de la comunidad.
- La cuantización MXFP8 del backbone es sensible al agrupamiento del estado recurrente; un error en el pool (block-major frente a phase-major) degrada las primeras tramas de audio, según advierte el autor.
- Los kernels de audio requieren axnn 9.0 (97f9f641c); compiladores anteriores producen códecs que se cuelgan en `RunSync` en esta placa.
- Riesgo de alucinación en el LM de texto: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de validación externa desaconseja su uso en producción sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/HY-2012/Haru-4B-AX8860
- Rama de llama.cpp con el adaptador: `ZHEQIUSHUI/llama.cpp` (rama `haru`)
- Repositorio de kernels y notas de compilación: `ZHEQIUSHUI/ax-dsl-kernels` (`models/haru/README.md`, `models/haru/prefill/build.py`)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
