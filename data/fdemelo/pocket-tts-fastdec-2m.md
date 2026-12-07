# fdemelo/pocket-tts-fastdec-2m

## Resumen

pocket-tts-fastdec-2m es un decodificador neuronal sustituto del decodificador Mimi del modelo Pocket-TTS de Kyutai, concretamente para la variante `english_2m_refl_2026-10`. Lo desarrolla el usuario independiente fdemelo y su objetivo es hacer que Pocket-TTS funcione en tiempo real en CPUs muy modestas, hasta una Raspberry Pi Zero W. No es un modelo TTS completo: el repositorio contiene unicamente el nuevo decodificador (2,05 M de parametros, 8,2 MB en fp32) mas un pequeno paquete Python que lo conecta al modelo original.

La innovacion consiste en sustituir el decodificador Mimi original (transformador causal de 4 capas a 200 Hz mas un decodificador SEANet de ancho base 24) por una arquitectura convolucional causal que opera directamente a 12,5 Hz, con cinco capas residuales y un SEANet podado en canales. El resultado reduce el coste computacional de 249 MMAC/s a 114 MMAC/s para la variante de 2 millones de parametros, a costa de una perdida medible de calidad (UTMOS22 de 3,83 a 3,57 en 12 frases Harvard con la voz `alba`).

Es relevante porque demuestra que es posible ejecutar un pipeline TTS moderno con clonacion de voz en hardware de menos de 15 euros, manteniendo el flujo LM, el tokenizer, las voces y el encoder Mimi originales intactos. La licencia CC-BY-4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador convolucional causal (5 capas residuales: LayerNorm, conv depthwise causal k=4, LayerNorm, MLP 256-512-256) mas SEANet causal podado en canales |
| Parametros totales | 2,05 M (solo decodificador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (operacion por frames, estado de streaming explicito) |
| Tipos de cuantizacion | Q8_0 documentado en el motor loom/ggml; fp32 en PyTorch |
| Idiomas soportados | ingles (hereda del modelo base Pocket-TTS) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (`decoder.safetensors` + `config.json`) |

## Arquitectura y entrenamiento

El decodificador original de Mimi convierte latentes de 32 dimensiones a 12,5 Hz en audio de 24 kHz mediante una proyeccion de cuantizador (32 a 128), un sobremuestreo de x16 hasta 200 Hz, un transformador causal de 4 capas (d=128, atencion sobre contexto de 50 pasos) y un decodificador SEANet de ancho base 24 (canales 192/96/48/24). La propuesta de fdemelo elimina todo ese bloque y lo reemplaza por una capa lineal de entrada (32 a 256), una cabeza que predice 16 subframes de 128 canales por frame latente con una convolucion depthwise de suavizado, cinco capas residuales que operan a 12,5 Hz y un SEANet causal podado (canales 128/64/32/16, hidden 32/16/8, strides 6/5/4, una unidad residual por etapa).

El decodificador es estrictamente causal y mantiene un estado de streaming explicito, de modo que la decodificacion por trozos produce la misma senal que la decodificacion completa (diferencia maxima de 3e-6, verificada en `tests/`). Se trata de un proceso de destilacion desde el decodificador original de Kyutai; los pesos del cuantizador, sobremuestreador, transformador y SEANet del profesor se descartan al cargar el modelo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO (no aplica a un decodificador de audio).

## Capacidades

- Sintesis de voz en ingles a 24 kHz a partir de texto, integrada en el pipeline Pocket-TTS.
- Clonacion de voz desde un wav de referencia, ya que el encoder Mimi original se mantiene intacto.
- Streaming por trozos con estado explicito, con resultados identicos a la decodificacion completa.
- Compatibilidad con las voces del catalogo Pocket-TTS (por ejemplo `alba`, `marius`, `javert`).
- Funcionamiento en CPU muy limitada mediante el motor loom/ggml con cuantizacion Q8_0.
- Reutilizable con las variantes `english_2m_refl_2026-10` de 2m, 7m y 18m (comparten normalizacion de latentes).
- No soporta tool calling, agentes, vision ni audio de entrada mas alla del encoder Mimi para clonacion.

## Casos de uso

- Asistentes de voz embebidos en Raspberry Pi Zero W: el decodificador permite generar 4,8 s de audio en 3,1 s (GPU VC4) o 3,9 s (CPU) con el modelo de 2m, lo que hace viable un asistente local sin conexion.
- Dispositivos IoT con sintesis de voz bajo demanda: con 8,2 MB de pesos en fp32 y 114 MMAC/s, cabe en microcontroladores de gama alta o SoCs con poca RAM.
- Lectura de notificaciones y alertas en ingles en hardware de bajo coste, usando las voces del catalogo sin entrenamiento adicional.
- Prototipado rapido de interfaces de voz en entornos sin GPU, sustituyendo el decodificador original por este en el pipeline Pocket-TTS existente.
- Clonacion de voz ligera en aplicaciones de accesibilidad, manteniendo el encoder Mimi para extraer el embedding de la voz de referencia.
- Evaluacion comparativa de decodificadores en investigacion de TTS, ya que el paquete permite intercambiar decodificadores sobre el mismo modelo base.
- Despliegue en produccion de bajo consumo para anuncios o mensajes pregrabados generados dinamicamente, donde la perdida de ~0,25 UTMOS es aceptable.

## Benchmarks y rendimiento

| Metrica | Decodificador original | Este decodificador |
|---|---|---|
| UTMOS22 (12 frases Harvard, voz `alba`, fp32) | 3,83 | 3,57 |
| Caida media UTMOS (6 voces, 72 utterances) | referencia | ~0,25 |
| WER (Whisper base.en) | referencia | dentro del ruido |
| MMAC/s (variante 2m) | 249 | 114 |
| MMAC/s (variantes 7m/18m) | 435 | 114 |
| Audio de 4,8 s en Raspberry Pi Zero W, 2m (VC4 GPU / CPU) | no disponible | 3,1 s / 3,9 s |
| Audio de 4,8 s en Raspberry Pi Zero W, 7m (VC4 GPU / CPU) | no disponible | 4,7 s / 5,8 s |
| Audio de 4,8 s en Raspberry Pi Zero W, 18m | no disponible | 8,5-9 s |

Las cifras de velocidad corresponden al motor loom/ggml con pesos Q8_0, no a PyTorch. La variacion por semilla es de aproximadamente ±0,03 UTMOS.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB para el decodificador en fp32 (8,2 MB de pesos); el consumo total depende del modelo Pocket-TTS base (2m, 7m o 18m).
- GPU recomendadas: no requiere GPU; funciona en CPU. En Raspberry Pi Zero W se obtiene aceleracion con la GPU VC4.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y en CPUs ARM de gama baja; el cuello de botella es el modelo de lenguaje base, no el decodificador.
- Opciones de despliegue: PyTorch >= 2.5 con el paquete `pocket-tts-fastdec`, motor loom/ggml con cuantizacion Q8_0, y CLI `pocket-tts-fastdec generate`.
- Latencia y throughput: 3,1-3,9 s para 4,8 s de audio con el modelo 2m en Raspberry Pi Zero W; aproximadamente tiempo real con el 7m; el 18m excede la capacidad de la placa.

## Comparativa con modelos similares

| Modelo | Parametros (decodificador) | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pocket-tts-fastdec-2m | 2,05 M | no aplica (streaming por frames) | UTMOS 3,57 | CC-BY-4.0 | Hugging Face |
| Decodificador Mimi original (Pocket-TTS) | no disponible | no aplica | UTMOS 3,83 | licencia de Kyutai (gated) | Hugging Face (gated) |
| Otros decodificadores TTS ligeros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros decodificadores TTS en la informacion proporcionada.

## Limitaciones y advertencias

- La calidad es deliberadamente inferior a la del decodificador original: caida de ~0,25 UTMOS de media y hasta 0,26 en la voz `alba`; algunas voces como `marius` pierden mas.
- Solo se ha probado con los modelos `english_2m_refl_2026-10` de 2m, 7m y 18m; no se garantiza compatibilidad con otras variantes de Pocket-TTS.
- El idioma es unicamente ingles; no hay soporte multilingue.
- Requiere aceptar los terminos del modelo base `kyutai/pocket-tts` (gated) y disponer de sus pesos, que no se incluyen en este repositorio.
- El decodificador es lossy por diseno; no es adecuado para aplicaciones que exijan maxima fidelidad de audio.
- Riesgo de alucinacion acustica y artefactos en voces no representadas en el catalogo de entrenamiento.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero el uso del modelo base queda sujeto a la licencia de Kyutai.
- No se han publicado datos sobre sesgos demograficos o acusticos del decodificador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fdemelo/pocket-tts-fastdec-2m
- Modelo base Pocket-TTS: https://huggingface.co/kyutai/pocket-tts
- Paper de referencia: https://arxiv.org/abs/2509.06926
- Muestras de audio: https://huggingface.co/fdemelo/pocket-tts-fastdec-2m/tree/main/samples
