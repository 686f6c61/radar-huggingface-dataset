# KTibow/Voc_FT_3x

## Resumen

Voc_FT_3x es un modelo de separación de voces (vocal separation) desarrollado por KTibow, parte de la serie Dichroic construida a partir de UVR-MDX-NET Voc_FT. Su tarea es mapear el espectrograma de una mezcla musical al espectrograma de la pista vocal, permitiendo obtener la voz y, por resta, el instrumental. Es un modelo ligero (10 MB en fp16) pensado para inferencia en navegador mediante LiteRT.js sobre WebGPU y para aceleradores NPU.

El modelo aplica una poda agresiva sobre Voc_FT: reduce el techo de frecuencia de 17,6 kHz a 11,8 kHz, recorta canales en las cuatro capas más profundas de la U-Net y comprime los bloques TDF de la capa superior a 1/8. El resultado ejecuta el 42 % de la aritmética del original y corre 2,2 veces más rápido en la GPU de prueba, con una pérdida de 0,8 dB de SDR vocal respecto a Voc_FT, pero todavía 1,3 dB por encima de HTDemucs.

Su relevancia actual radica en que ofrece separación vocal de calidad competitiva con HTDemucs en un paquete de 10 MB desplegable en el navegador vía WebGPU, con un consumo de memoria pico de 682 MB frente a los 1614 MB de HTDemucs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net sobre espectrograma (MDX-Net, derivada de UVR-MDX-NET Voc_FT), con bloques TDF |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio); entrada `[1, 2048, 512, 4]` en LiteRT y `[1, 4, 2048, 512]` en ONNX |
| Tipos de cuantizacion | fp16 (pesos en ONNX fp16 con E/S fp32); LiteRT con `precision: "fp16"` |
| Idiomas soportados | no aplica (procesamiento de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | TFLite (`model.tflite`, 20 MB) y ONNX (`model_fp16.onnx`, 10 MB) |

## Arquitectura y entrenamiento

Voc_FT_3x es una U-Net que procesa el espectrograma de la mezcla como una imagen (tiempo en horizontal, frecuencia en vertical). La red pasa por seis niveles, cada uno con la mitad de detalle que el anterior, y luego reconstruye hacia arriba. Cada nivel combina filtros convolucionales con un bloque TDF que opera sobre todas las frecuencias simultáneamente. Las dos capas superiores concentran aproximadamente tres cuartas partes del cómputo.

La poda aplicada respecto a Voc_FT incluye: techo de frecuencia reducido de 17,6 kHz a 11,8 kHz (un tercio menos de espectrograma por nivel); canales de las cuatro capas más profundas reducidos de 144-288 a 96-144, la segunda capa mantiene 96 y la superior baja de 48 a 32; bloques TDF superiores comprimidos a 1/8 (pasan por 48 valores en lugar de 384); y eliminación de capas de exactamente 40 canales para evitar un fallo de WebGPU en la GPU Adreno de portátiles Snapdragon X1 Elite.

Tras la poda, el modelo se destiló durante 47 000 pasos (aproximadamente 3 horas en una AMD MI355X) imitando la salida de Voc_FT completo ejecutado en paralelo sobre los mismos clips. El pipeline requiere STFT con `n_fft = 7680`, `hop = 1024`, ventana Hann periódica, `center = True`, conservando los 2048 bins más bajos (11,8 kHz), y chunks de 523 264 muestras (11,9 s) sin solapamiento. La salida se multiplica por 1,021 tras la STFT inversa.

## Capacidades

- Separación de fuente vocal a partir de mezclas musicales estéreo a 44,1 kHz.
- Obtención del instrumental por resta de la mezcla menos la voz estimada.
- Procesamiento de audio en tiempo real (11,4× tiempo real en la GPU de prueba).
- Ejecución en navegador mediante LiteRT.js sobre WebGPU en fp16.
- Ejecución en NPU mediante LiteRT.
- Ejecución en ONNX Runtime, OpenVINO, DirectML o CoreML mediante el modelo ONNX.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües (es un modelo puramente de audio).

## Casos de uso

- Karaoke y eliminación de voz en navegador: el modelo puede ejecutarse íntegramente en el cliente vía LiteRT.js sobre WebGPU con 10 MB de descarga, permitiendo separar voz e instrumental sin enviar el audio a un servidor.
- Edición de audio en aplicaciones web: integración en DAWs o editores online para extraer stems vocales de una mezcla antes de aplicar efectos, con 682 MB de memoria pico.
- Aplicaciones móviles y de portátil: al ejecutarse en NPU vía LiteRT y evitar capas de 40 canales problemáticas en WebGPU, es adecuado para dispositivos con Snapdragon X1 Elite y GPUs integradas.
- Procesamiento por lotes de archivos musicales: a 11,4× tiempo real en la GPU de prueba, un catálogo de canciones puede separarse en un tiempo razonable en hardware modesto.
- Extracción de voces para transcripción o análisis: preprocesar audio antes de alimentar un sistema ASR o de análisis musical, eliminando la interferencia instrumental.
- Creación de acapellas para remezclas: obtener pistas vocales limpias a partir de mezclas estéreo para producción musical.
- Investigación en separación de fuentes: modelo ligero y de código abierto (MIT) útil como línea base rápida en experimentos de separación vocal.

## Benchmarks y rendimiento

| Metrica | Voc_FT_3x | HTDemucs |
|---|---:|---:|
| Velocidad | 11,4× tiempo real (2,81× HTDemucs) | 4,0× tiempo real |
| SDR vocal | 12,70 dB | 11,41 dB |
| Memoria pico | 682 MB | 1614 MB |

La velocidad se midió con LiteRT.js sobre WebGPU en fp16, en la GPU integrada Radeon Vega 8 de un Ryzen 5 3501U, sin solapamiento. El SDR vocal es el promedio sobre 50 extractos de MUSDB18-HQ y 50 acapellas de ccMixter mezcladas sobre acompañamientos de MUSDB18-HQ. Respecto a Voc_FT completo, Voc_FT_3x queda 0,8 dB por debajo en SDR vocal.

## Requisitos de hardware

- VRAM estimada para inferencia: 682 MB de memoria pico medida en la GPU de prueba (Radeon Vega 8).
- GPU recomendadas: funciona en GPU integradas (Radeon Vega 8); también soporta NPU vía LiteRT y aceleración por ONNX Runtime, OpenVINO, DirectML o CoreML.
- Cabe en GPU de consumo: sí, con 682 MB de pico cabe en cualquier GPU integrada o dedicada moderna.
- Opciones de despliegue: LiteRT.js sobre WebGPU (navegador), LiteRT para NPU, ONNX Runtime, OpenVINO, DirectML, CoreML.
- Latencia y throughput: 11,4× tiempo real en la GPU de prueba, sin solapamiento de chunks.

## Comparativa con modelos similares

| Modelo | Tipo | Velocidad | SDR vocal | Memoria pico | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Voc_FT_3x | MDX-Net podado | 11,4× RT | 12,70 dB | 682 MB | MIT | Hugging Face (TFLite, ONNX) |
| Voc_FT_2x | MDX-Net podado | no disponible | más limpio que 3x (según autor) | no disponible | MIT | Hugging Face |
| Voc_FT_4x | MDX-Net podado | más rápido que 3x (según autor) | no disponible | no disponible | MIT | Hugging Face |
| HTDemucs | Híbrido transformer | 4,0× RT | 11,41 dB | 1614 MB | no disponible en la información | no disponible en la información |

## Limitaciones y advertencias

- Techo de frecuencia de 11,8 kHz: todo lo que queda por encima se asigna al instrumental, por lo que las voces pierden la parte más aireada de respiraciones y sonidos "s".
- Pérdida de 0,8 dB de SDR vocal respecto a Voc_FT completo tras la destilación.
- El procesamiento requiere chunks de 11,9 s sin solapamiento; no se describe manejo de solapamiento para reducir artefactos en las fronteras.
- La salida vocal debe multiplicarse por 1,021 tras la STFT inversa; omitir este factor degrada el resultado.
- El modelo está entrenado para separación vocal sobre música estéreo a 44,1 kHz; no está diseñado para otros tipos de separación de fuentes ni para audio mono o de otra frecuencia de muestreo.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero conviene verificar las condiciones de los datos de entrenamiento originales (UVR-MDX-NET Voc_FT) si se redistribuye.
- No se han publicado datos sobre sesgos, robustez ante géneros musicales concretos ni comportamiento con idiomas vocales específicos.

## Enlaces

- Hugging Face: https://huggingface.co/KTibow/Voc_FT_3x
- Repositorio Dichroic: https://github.com/KTibow/dichroic
- Código de procesamiento PyTorch: https://github.com/KTibow/dichroic/blob/main/src/vocft_core.py
- Modelo hermano Voc_FT_2x: https://huggingface.co/KTibow/Voc_FT_2x
- Modelo hermano Voc_FT_4x: https://huggingface.co/KTibow/Voc_FT_4x
