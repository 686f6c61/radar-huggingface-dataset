# KTibow/Voc_FT_litert

## Resumen

Voc_FT_litert es una exportación del modelo UVR-MDX-NET-Voc_FT, una red TFC-TDF U-Net para separación de voces (vocal separation) dentro de mezclas musicales estéreo. Lo desarrolla KTibow como parte del proyecto Dichroic, una iniciativa de ingeniería orientada a llevar modelos de separación de fuentes de audio a entornos de inferencia ligeros. El modelo original proviene de la familia UVR-MDX-NET, ampliamente utilizada en herramientas de karaoke y remasterización.

El problema que resuelve es concreto: extraer la pista vocal de una canción a 44,1 kHz estéreo con calidad comparable o superior a HTDemucs (13,543 dB de uSDR medio frente a 11,41 dB) pero con un coste computacional mucho menor. La innovación no está en la arquitectura neuronal, sino en el empaquetado: exportación a LiteRT (TFLite) con layout TDF orientado a WebGPU y NPU, más un ONNX fp16 compacto para otros runtimes.

Es relevante ahora porque demuestra que es viable ejecutar separación vocal de calidad en navegador o en hardware de gama baja (se cita una iGPU Vega 8) con ~990 MB de memoria de proceso WebGPU, frente a los ~1614 MB de HTDemucs, y a 1,32× la velocidad de este último. El repo pesa 0,1 GB y la licencia es MIT, lo que facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TFC-TDF U-Net (base: UVR-MDX-NET-Voc_FT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (audio); chunk de 11,865 s por inferencia |
| Tipos de cuantizacion | fp16 (LiteRT y ONNX); I/O fp32 en ONNX |
| Idiomas soportados | no disponible (tarea de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | TFLite (`model.tflite`), ONNX (`model_fp16.onnx`), config.json |
| Frecuencia de muestreo | 44.100 Hz estéreo |
| STFT | n_fft = 7680, hop = 1024, ventana Hann periódica, center = True |
| Tensor de entrada/salida | [1, 4, 3072, 512] (estéreo × real/imag, corte a 17,6 kHz) |
| Overlap recomendado | 1.0 (desactivar solapamiento) |
| Compensación de salida | 1,021 |
| Layout | L0 48/48/48/48, L1 96/96, L2–L5 144/192/240/288, L0 TDF h0=384 |

## Arquitectura y entrenamiento

La red es una U-Net con bloques TFC-TDF (time-frequency convolutional con transformada de densidad de frecuencia), la arquitectura estándar de la familia MDX-NET. Opera sobre representaciones STFT de la mezcla estéreo: la entrada es un tensor [1, 4, 3072, 512] que codifica los canales real e imaginario de ambos canales estéreo, con un corte de frecuencia a 17,6 kHz. El layout de canales está diseñado con capas de anchura 40 cero para ser amigable con WebGPU en Adreno y con aceleradores NPU.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o pasos, ni sobre si hubo ajuste fino con preferencias. El sufijo "FT" en Voc_FT sugiere un fine-tuning del modelo base UVR-MDX-NET, pero la model card no detalla el procedimiento. La innovación técnica documentada es la exportación: conversión a LiteRT con layout `ntc` para WebGPU/NPU y a ONNX fp16 con I/O fp32, con una SNR de 43,55 dB respecto al modelo fp16 de referencia.

## Capacidades

- Separación de fuente vocal a partir de mezclas musicales estéreo a 44,1 kHz.
- Salida de la pista vocal aislada (y, por sustracción, del acompañamiento instrumental).
- Inferencia en navegador mediante LiteRT.js con precisión fp16 sobre WebGPU.
- Ejecución en NPU mediante el formato TFLite con layout TDF.
- Ejecución en ONNX Runtime, OpenVINO, DirectML y CoreML mediante el archivo ONNX.
- Procesamiento por chunks de 11,865 s con overlap configurable (recomendado 1.0, es decir, sin solapamiento).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de audio.

## Casos de uso

- Karaoke en navegador: el modelo se ejecuta con LiteRT.js sobre WebGPU y permite eliminar la voz de una canción en el cliente sin subir el audio a un servidor, con ~990 MB de memoria de proceso.
- Remezcla y remasterización musical: separar la voz permite aplicar procesado independiente (reverberación, compresión, afinación) sobre la pista vocal y reinyectarla en la mezcla.
- Creación de instrumentales para DJs y productores: la sustracción de la vocal genera una base instrumental utilizable en sesiones en directo, con chunks de 11,865 s que encajan en buffers de tiempo real.
- Limpieza de archivos de audio para podcast: aislamiento de la voz principal frente a música de fondo o ruido, usando la salida vocal como señal limpia.
- Aplicaciones móviles y de escritorio con ONNX Runtime: el archivo `model_fp16.onnx` se integra en apps nativas con DirectML (Windows) o CoreML (macOS/iOS) sin depender de la nube.
- Investigación en separación de fuentes: servir de referencia Pareto-óptima frente a HTDemucs para comparar calidad uSDR y velocidad en entornos de bajos recursos.
- Preprocesado para pipelines de transcripción musical o alineación letra-audio: una pista vocal aislada mejora la precisión de los sistemas posteriores de ASR o de análisis tonal.

## Benchmarks y rendimiento

| Métrica | Voc_FT_litert | HTDemucs |
|---|---|---|
| uSDR vocal musdb30 (50 clips) | 11,221 dB | no disponible |
| uSDR vocal cc30 (50 clips) | 15,864 dB | no disponible |
| uSDR medio público (100 clips) | 13,543 dB | 11,41 dB |
| Velocidad relativa (WebGPU fp16, Vega 8) | 1,32× HTDemucs (5,28× tiempo real) | 1,00× |
| Latencia por chunk | 2248 ms | no disponible |
| SNR fp16 respecto a referencia | 43,55 dB | no disponible |
| Memoria WebGPU de proceso | ~990 MB | ~1614 MB |

## Requisitos de hardware

- VRAM/memoria estimada: ~990 MB de memoria de proceso WebGPU en el escenario medido; el repo completo ocupa 0,1 GB.
- GPU recomendadas: iGPU AMD Vega 8 (medida), GPU integradas Adreno compatibles con WebGPU y NPU, y cualquier GPU de escritorio con soporte WebGPU para el camino LiteRT.
- Cabe en GPU de consumo: sí, se ha validado en una iGPU Vega 8; también en GPUs dedicadas de gama baja y media.
- Opciones de despliegue: LiteRT.js (WebGPU, fp16), LiteRT nativo con NPU, ONNX Runtime, OpenVINO, DirectML y CoreML mediante `model_fp16.onnx`.
- Latencia y throughput: 2248 ms por chunk de 11,865 s, equivalente a 5,28× tiempo real en Vega 8; 1,32× la velocidad de HTDemucs en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Tipo | uSDR medio | Velocidad relativa | Memoria | Licencia | Formato |
|---|---|---|---|---|---|---|
| Voc_FT_litert | TFC-TDF U-Net | 13,543 dB | 1,32× | ~990 MB | MIT | TFLite, ONNX |
| HTDemucs | Híbrido transformer/CNN | 11,41 dB | 1,00× | ~1614 MB | no disponible | PyTorch |
| UVR-MDX-NET-Voc_FT (base) | TFC-TDF U-Net | no disponible | no disponible | no disponible | no disponible | PyTorch |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en separación vocal; no realiza separación de batería, bajo u otros instrumentos.
- Corte de frecuencia a 17,6 kHz: la salida vocal no conserva contenido por encima de esa banda, lo que puede ser audible en material con agudos ricos.
- Procesamiento por chunks de 11,865 s con overlap recomendado 1.0: pueden aparecer discontinuidades en las fronteras si el material tiene cambios bruscos.
- No se documentan sesgos, pero al ser un modelo entrenado sobre música, su rendimiento puede degradarse en voces no occidentales, habla o grabaciones de baja calidad.
- Riesgo de artefactos y de filtración de instrumentos en la pista vocal en mezclas densas o con reverberación intensa.
- La licencia MIT permite uso comercial, pero el modelo base UVR-MDX-NET puede tener condiciones propias no reflejadas en esta exportación; conviene verificar la cadena de licencias antes de producción.
- No hay información sobre el dataset de entrenamiento, por lo que no es posible evaluar sesgos de dominio ni cobertura lingüística.
- El repo no registra descargas ni likes; es un artefacto reciente y sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/KTibow/Voc_FT_litert
- Repositorio Dichroic: https://github.com/KTibow/dichroic
