# litert-community/Mimi

## Resumen

Mimi es un códec neuronal de audio en streaming desarrollado originalmente por Kyutai en 2024 como parte de la familia Moshi; opera a 24 kHz con una tasa de tramas de 12,5 Hz y utiliza un esquema de cuantización vectorial residual (RVQ) con 32 codebooks. Esta ficha documenta la conversión a LiteRT publicada por `litert-community`, orientada a ejecución on-device (Android, Raspberry Pi y navegador) mediante grafos `.tflite` separados por componente, en lugar de un único checkpoint monolítico.

La conversión separa el modelo en cinco ficheros: dos mitades convolucionales SEANet (`enc_conv` y `deconly`) asignadas al delegado GPU, dos transformadores de 8 capas (`enc_tx` y `dec_tx`) asignadas a CPU y un volcado binario `mimi_rvq.bin` con los codebooks del RVQ que se ejecuta en el host. El paquete completo ocupa aproximadamente 0,2 GB en el repositorio y se ha validado en un Pixel 8a (Tensor G3) con round-trip completo más rápido que tiempo real.

Su relevancia actual reside en que permite desplegar un códec de audio neural de calidad conversacional en dispositivos sin GPU dedicada ni conectividad, con latencias de milisegundos por grafo según las mediciones publicadas en la model card (por ejemplo, 2,09 ms p50 en NPU QNN/HTP de Galaxy S26 para `mimi_dec_tx_fp16`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Códec neuronal híbrido: encoder/decoder convolucional SEANet + dos transformadores (8 capas) + RVQ dividido de 32 codebooks |
| Parámetros totales | No disponible en la información proporcionada (tamaño del repo 0,2 GB; pesos en fp16 y RVQ en float32) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; grafos de longitud fija construidos por duración (ejemplo: 2 s → Se=50, Tc=25, seq=50) |
| Tipos de cuantización | fp16 para los grafos `.tflite`; float32 little-endian para `mimi_rvq.bin` |
| Idiomas soportados | No aplica / no disponible (modelo de audio, no de texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.tflite` (LiteRT) para los cuatro grafos; `.bin` (float32 LE) para los codebooks RVQ |

## Arquitectura y entrenamiento

La conversión LiteRT mantiene la arquitectura del checkpoint base `kyutai/mimi`: un encoder SEANet convolucional seguido de un transformador de 8 capas que produce embeddings a 512 canales, y un decodificador simétrico (transformador de 8 capas y decoder SEANet). En medio se sitúa un RVQ dividido en un codebook semántico y 31 codebooks acústicos, cada uno de tamaño 2048×256, que codifican la señal a 12,5 Hz de tasa de trama.

La división en LiteRT distribuye la carga entre aceleradores: `mimi_enc_conv_fp16` (24 MB) y `mimi_deconly_fp16` (28 MB) van al delegado GPU (`LITERT_CL`), mientras que `mimi_enc_tx_fp16` (50 MB) y `mimi_dec_tx_fp16` (48 MB) corren en CPU. El componente RVQ (`mimi_rvq.bin`, 69 MB) se ejecuta completamente en el host con código Python/Kotlin propio. El detalle de los datos de entrenamiento originales (número de tokens, composición del corpus, uso de RLHF/DPO) no está disponible en la información proporcionada.

## Capacidades

- Codificación de audio de 24 kHz mono a representaciones discretas (códigos RVQ) en streaming a 12,5 Hz.
- Decodificación de códigos RVQ a forma de onda PCM float32 en el rango [-1, 1].
- Round-trip completo (audio → códigos → audio) con reconstrucción en el suelo de calidad del códec.
- Ejecución on-device fragmentada: grafos fijos por duración, delegados GPU/CPU/NPU seleccionables por componente.
- Ejecución en Android (Kotlin, LiteRT CompiledModel), escritorio (Python, ai_edge_litert) y navegador (LiteRT.js con WebGPU).
- Soporte de delegados GPU (ML Drift), NPU (QNN/HTP) y CPU (XNNPACK multihilo).
- No es un modelo de texto: no ofrece generación, razonamiento, tool calling ni capacidades multilingües.

## Casos de uso

- Llamadas de voz de banda estrecha en streaming: el códec comprime audio a 12,5 Hz de tasa de trama manteniendo calidad conversacional y puede usarse como transporte en aplicaciones VoIP o agentes de voz on-device.
- Asistentes de voz embebidos en Android: con latencias de 2 a 4 ms por grafo en Galaxy S26 (NPU/GPU) y delegado CPU/GPU seleccionable, permite pipelines de voz sin salida a la nube.
- Reconstrucción de audio en Raspberry Pi 5: el round-trip validado (35,4 ms p50 en dec_tx con XNNPACK a 4 hilos) lo hace adecuado para dispositivos edge con audio en tiempo real.
- Códec para agentes conversacionales tipo Moshi: sirve como capa de entrada/salida para modelos de lenguaje de audio que consumen códigos RVQ a 12,5 Hz.
- Aplicaciones web sin servidor: la ruta LiteRT.js + WebGPU permite decodificar audio en el navegador, con la salvedad de que algunos grafos (`mimi_dec_tx_fp16`, `mimi_enc_conv_fp16`) no coinciden bit a bit con CPU.
- Telemetría/captura de audio consistente: la salida determinista en CPU (output matches CPU en WebGPU para `deconly` y `enc_conv`) es útil en pipelines de evaluación o regresión de códecs.
- Prototipado en escritorio: el ejemplo Python con `ai_edge_litert` permite validar la cadena completa (incluido el RVQ en el host) antes de portar a dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de códec (PESQ, ViSQOL, etc.) en la información disponible. La model card incluye mediciones de latencia on-device por componente:

| Grafo | Dispositivo | Delegado | Latencia p50 |
|---|---|---|---|
| `mimi_dec_tx_fp16` | Galaxy S26 · LiteRT 2.2.0 | GPU (ML Drift) | 4,10 ms |
| `mimi_dec_tx_fp16` | Galaxy S26 · LiteRT 2.2.0 | NPU (QNN/HTP) | 2,09 ms |
| `mimi_dec_tx_fp16` | Raspberry Pi 5 · LiteRT 2.2.0.dev20260804 | CPU/XNNPACK, 4 hilos | 35,4 ms |
| `mimi_dec_tx_fp16` | M4 Max · Chromium 151 · LiteRT.js 2.5.3 | WebGPU | 4,68 ms (difiere de CPU, max rel diff 7e+03) |
| `mimi_deconly_fp16` | Galaxy S26 | GPU (ML Drift) | 23,9 ms |
| `mimi_deconly_fp16` | Galaxy S26 | NPU (QNN/HTP) | 69,1 ms |
| `mimi_deconly_fp16` | Raspberry Pi 5 | CPU/XNNPACK, 4 hilos | 586 ms |
| `mimi_deconly_fp16` | M4 Max · WebGPU | WebGPU | 13,5 ms (coincide con CPU) |
| `mimi_enc_conv_fp16` | Galaxy S26 | GPU (ML Drift) | 14,7 ms |
| `mimi_enc_conv_fp16` | Galaxy S26 | NPU (QNN/HTP) | 55,0 ms |
| `mimi_enc_conv_fp16` | Raspberry Pi 5 | CPU/XNNPACK, 4 hilos | 299 ms |
| `mimi_enc_conv_fp16` | M4 Max · WebGPU | WebGPU | 5,96 ms (coincide con CPU) |
| `mimi_enc_tx_fp16` | Galaxy S26 | GPU (ML Drift) | 4,35 ms |
| `mimi_enc_tx_fp16` | Galaxy S26 | NPU (QNN/HTP) | 2,06 ms |
| `mimi_enc_tx_fp16` | Raspberry Pi 5 | CPU/XNNPACK, 4 hilos | 36,6 ms |
| `mimi_enc_tx_fp16` | M4 Max · WebGPU | WebGPU | 4,46 ms (difiere de CPU, max rel diff 6.2e+02) |

## Requisitos de hardware

- Tamaño en disco: aproximadamente 0,2 GB para los cuatro `.tflite` y `mimi_rvq.bin` (24 + 50 + 48 + 28 + 69 MB).
- VRAM/RAM: no se publica un requisito explícito; los grafos son de longitud fija por duración (ejemplo de 2 s con Se=50, Tc=25, seq=50). Con tensores activados en fp16, el pico de memoria es inferior a las decenas de MB por grafo.
- GPU recomendadas: delegado GPU de LiteRT en Galaxy S26 (ML Drift); M4 Max para WebGPU en navegador. En Raspberry Pi 5 se ejecuta en CPU con XNNPACK a 4 hilos.
- Cabe en hardware consumer: sí; validado en Pixel 8a (Tensor G3), Galaxy S26 y Raspberry Pi 5. No hay medición publicada en RTX/GPU de escritorio con LiteRT.
- Opciones de despliegue: LiteRT CompiledModel en Android (Kotlin), `ai_edge_litert.interpreter` en Python para escritorio y LiteRT.js 2.5.3 con WebGPU en navegador. La librería Hugging Face indica `litert`; no se mencionan exportaciones GGUF, ONNX ni vLLM.
- Latencia: ver tabla de benchmarks; el round-trip completo en Pixel 8a se describe como más rápido que tiempo real.
- Advertencia de precisión: en WebGPU, `mimi_enc_tx_fp16` y `mimi_dec_tx_fp16` no coinciden con CPU (max rel diff 6.2e+02 y 7e+03 respectivamente); `enc_conv` y `deconly` sí coinciden.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros códecs neuronales (por ejemplo SoundStream, EnCodec o DAC) ni con otras conversiones LiteRT.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento; cualquier expectativa en ese sentido es incorrecta.
- Grafos de longitud fija: los `.tflite` se construyen para una duración concreta (ejemplo de 2 s); no admiten entradas de longitud variable sin recompilar.
- Dependencia de código host para el RVQ: `mimi_rvq.bin` no se ejecuta en un grafo LiteRT, sino mediante código Python/Kotlin que el usuario debe portar.
- Discrepancias numéricas en el delegado WebGPU para `mimi_enc_tx_fp16` y `mimi_dec_tx_fp16`, con diferencias relativas muy altas respecto a CPU; no adecuado para aplicaciones sensibles sin validación adicional.
- La latencia de `mimi_deconly_fp16` en Raspberry Pi 5 (586 ms p50) puede ser incompatible con streaming tiempo real en ese hardware.
- Licencia CC-BY-4.0 sobre la conversión LiteRT; para uso comercial se debe verificar la licencia del modelo base `kyutai/mimi` y del esquema de pesos original.
- Repositorio con muy baja tracción (116 descargas, 1 like en el momento de la consulta) y sin pipeline declarado en Hugging Face: menor garantía de mantenimiento.
- No hay información sobre sesgos, idiomas ni datos de entrenamiento originales; no se puede evaluar robustez lingüística o de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Mimi
- Modelo base: https://huggingface.co/kyutai/mimi
- LiteRT: https://ai.google.dev/edge/litert
- Registros de medición edge-compat:
  - `mimi_dec_tx_fp16`: https://github.com/john-rocky/edge-compat/blob/main/cards/mimi__mimi_dec_tx_fp16/CARD.md
  - `mimi_deconly_fp16`: https://github.com/john-rocky/edge-compat/blob/main/cards/mimi__mimi_deconly_fp16/CARD.md
  - `mimi_enc_conv_fp16`: https://github.com/john-rocky/edge-compat/blob/main/cards/mimi__mimi_enc_conv_fp16/CARD.md
  - `mimi_enc_tx_fp16`: https://github.com/john-rocky/edge-compat/blob/main/cards/mimi__mimi_enc_tx_fp16/CARD.md
