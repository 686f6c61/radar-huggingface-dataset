# KTibow/Voc_FT_5x

## Resumen

Voc_FT_5x es un modelo de separación de fuentes de audio centrado en la extracción de la pista vocal, desarrollado por KTibow como parte del proyecto Dichroic. No es un modelo de lenguaje: se trata de una red neuronal convolucional de tipo U-Net (arquitectura TFC-TDF) derivada de UVR-MDX-NET-Voc_FT, optimizada para ejecutarse a alta velocidad en entornos web y dispositivos de borde. Resuelve el problema del karaoke y la postproducción de audio: aislar la voz de una mezcla musical estéreo a 44,1 kHz.

Su relevancia radica en la relación calidad/velocidad: según la model card, alcanza 11,607 dB de uSDR vocal en la media pública (musdb30 + cc30) frente a los 11,41 dB de HTDemucs, pero a 5,0× la velocidad de este último (20× tiempo real), con un consumo de memoria WebGPU de aproximadamente 653 MB frente a 1614 MB. El modelo se distribuye en formatos LiteRT (TFLite) y ONNX fp16, con un peso de repositorio de 0,0 GB (artefactos muy compactos, en torno a 16 MB según la model card).

La ficha siguiente se basa exclusivamente en la información disponible en la model card y los metadatos de Hugging Face; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TFC-TDF U-Net (MDX-Net), variante `K1536_e16_noL0TDF` |
| Parametros totales | no disponible (modelo de ~16 MB según model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa chunks de 11,865 s a 44,1 kHz |
| Tipos de cuantizacion | fp16 (ONNX y LiteRT WebGPU); fp32 en E/S del ONNX |
| Idiomas soportados | no disponible (tarea de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | `model.tflite` (LiteRT), `model_fp16.onnx`, `config.json` |
| Frecuencia de muestreo | 44.100 Hz, estéreo |
| STFT | `n_fft = 7680`, `hop = 1024`, ventana Hann periódica, `center = True` |
| Tensor de entrada/salida | `[1, 4, 1536, 512]` (estéreo × real/imag, corte a 8,8 kHz) |
| Overlap recomendado | 1,0 (sin solapamiento) |
| Compensación de salida | 1,021 |
| Layout de capas | L0 16/48/32/16, L1 96/96, p70 deep (104/96/120/144), sin TDF en L0 |

## Arquitectura y entrenamiento

El modelo es una U-Net convolucional con bloques TFC-TDF (time-frequency convolutional con transformada diferencial de frecuencias), la misma familia que UVR-MDX-NET-Voc_FT. Opera sobre representaciones STFT de la mezcla estéreo: la entrada es un tensor de 4 canales (parte real e imaginaria por canal) con 1536 bins de frecuencia y 512 frames temporales, lo que corresponde a un corte de banda de 8,8 kHz y chunks de 11,865 s. La salida es la máscara/espectrograma de la voz separada, con un factor de compensación de 1,021.

La variante `K1536_e16_noL0TDF` reduce el ancho de las capas del primer nivel (16/48/32/16), elimina las capas de 40 canales y suprime la TDF en L0, lo que la hace apta para WebGPU en GPUs Adreno y para ejecución en NPU. Según la model card, el modelo se obtuvo por autodestilación durante 50.000 pasos a partir del modelo base. No se detalla la composición exacta del dataset de entrenamiento ni el número de tokens (no aplica); los conjuntos de evaluación citados son musdb30, cc30 y splice30.

## Capacidades

- Separación de la pista vocal de una mezcla musical estéreo a 44,1 kHz.
- Procesamiento por chunks de 11,865 s con overlap configurable (recomendado 1,0, es decir, sin solapamiento).
- Inferencia acelerada en navegador mediante LiteRT.js con WebGPU y precisión fp16.
- Ejecución en NPU y GPUs integradas (perfil Adreno-friendly, sin capas de 40 canales).
- Exportación a ONNX fp16 compatible con ONNX Runtime, OpenVINO, DirectML y CoreML.
- Salida limitada a la banda de 8,8 kHz (corte del espectro superior), adecuada para voz pero no para reconstrucción completa de alta fidelidad.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de audio.

## Casos de uso

- Karaoke y eliminación de voz en el navegador: el modelo puede ejecutarse con LiteRT.js y WebGPU directamente en el cliente, procesando chunks de 11,865 s con unos 593 ms por chunk en una Vega 8, lo que permite una experiencia interactiva sin subir el audio a un servidor.
- Postproducción de audio en aplicaciones de escritorio: la exportación ONNX fp16 permite integrarlo en pipelines con ONNX Runtime, OpenVINO o CoreML para separar voces de pistas musicales antes de remezclar o doblar.
- Creación de instrumentales para vídeo y streaming: al aislar la voz con 11,607 dB de uSDR en la media pública, la pista instrumental resultante es utilizable en montajes donde no se dispone de la multitrack original.
- Transcripción y análisis de letras: separar la voz antes de pasarla a un sistema ASR mejora la relación señal/ruido en grabaciones musicales, un caso típico en investigación de música y en catalogación de archivos.
- Aplicaciones móviles y de borde: el tamaño compacto (~16 MB) y la compatibilidad con NPU permiten embeber el separador en apps Android o dispositivos con recursos limitados sin depender de la nube.
- Procesamiento por lotes a gran escala: con 20× tiempo real y un consumo de memoria de ~653 MB en WebGPU, es viable procesar catálogos completos de audio en servidores modestos o en flotas de navegadores.
- Educación musical y práctica: aislar la voz de una canción permite a estudiantes analizar interpretación vocal, afinación y dicción sobre la grabación original.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| uSDR vocal `musdb30` (50 clips) | 9,729 dB |
| uSDR vocal `cc30` (50 clips) | 13,486 dB |
| uSDR vocal `splice30` | 9,872 dB |
| Media pública (`musdb30 + cc30`, 100 clips) | 11,607 dB (HTDemucs: 11,41 dB) |
| Media de 3 conjuntos (`Q3`, 150 clips) | 11,029 dB |
| Velocidad LiteRT.js WebGPU fp16 (Vega 8) | 4,99× HTDemucs (20,01× tiempo real, 593 ms/chunk) |
| SNR fp16 | 44,52 dB |
| Memoria de proceso WebGPU pico | ~653 MB (HTDemucs: ~1614 MB) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, SDR por fuente en musdb completo) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la model card reporta ~653 MB de memoria de proceso WebGPU en fp16, muy por debajo de los ~1614 MB de HTDemucs.
- GPU recomendadas: GPUs integradas Adreno (perfil objetivo), AMD Vega 8 (medido), y por extensión GPUs de escritorio con soporte WebGPU; para ONNX, cualquier GPU compatible con DirectML, CoreML o CUDA a través de ONNX Runtime.
- Cabe en GPU de consumo: sí; el modelo (~16 MB) y su huella de memoria (~653 MB) son compatibles con iGPU y GPUs de gama baja.
- Opciones de despliegue: LiteRT.js con WebGPU (`precision: "fp16"`), ONNX Runtime, OpenVINO, DirectML, CoreML y ejecución en NPU.
- Latencia y throughput: 593 ms por chunk de 11,865 s en Vega 8, equivalente a 20,01× tiempo real y 4,99× la velocidad de HTDemucs; no se dispone de cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Tipo | uSDR vocal (media pública) | Velocidad relativa | Memoria WebGPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Voc_FT_5x (este) | MDX-Net TFC-TDF | 11,607 dB | 5,0× HTDemucs (20× RT) | ~653 MB | MIT | Hugging Face (LiteRT, ONNX) |
| HTDemucs | Híbrido transformer/CNN | 11,41 dB | 1,00× | ~1614 MB | no disponible en la información | Referencia comparativa citada en la model card |
| UVR-MDX-NET-Voc_FT | MDX-Net TFC-TDF | no disponible | no disponible | no disponible | no disponible | Modelo base citado en la model card |

La model card sitúa a Voc_FT_5x en la frontera de Pareto del proyecto Dichroic, superando a HTDemucs desde 1,3× hasta 5,0× de velocidad sin solapamiento. No se aportan datos de otras alternativas como Demucs v4 o Spleeter en la información disponible.

## Limitaciones y advertencias

- Solo separa la voz: no genera stems de batería, bajo u otros instrumentos.
- La banda de trabajo está limitada a 8,8 kHz; la parte alta del espectro no se reconstruye, lo que puede afectar a la naturalidad de la voz en material con contenido brillante.
- El overlap recomendado es 1,0 (sin solapamiento), lo que puede producir discontinuidades en las junturas entre chunks si no se aplica un fundido adecuado.
- Los resultados de calidad se han medido sobre musdb30, cc30 y splice30; el rendimiento en otros géneros o grabaciones ruidosas no está documentado.
- Riesgo de artefactos y filtración de instrumentos en la pista vocal, inherente a los separadores basados en máscaras espectrales.
- No se documentan sesgos demográficos ni de idioma, pero al ser un modelo de audio, la calidad puede variar según el tipo de voz y la mezcla.
- Licencia MIT: permite uso comercial y modificación, pero el modelo base UVR-MDX-NET-Voc_FT puede tener sus propias condiciones que conviene verificar antes de redistribuir.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- No hay información sobre el dataset de entrenamiento ni sobre la composición de la autodestilación más allá de los 50.000 pasos indicados.

## Enlaces

- Hugging Face: https://huggingface.co/KTibow/Voc_FT_5x
- Repositorio del proyecto Dichroic: https://github.com/KTibow/dichroic
