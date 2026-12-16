# KTibow/Voc_FT_4x

## Resumen

Voc_FT_4x es un modelo de separación de voz (vocal separation) desarrollado por KTibow como parte de la serie Dichroic, un conjunto de separadores vocales derivados de UVR-MDX-NET Voc_FT. El modelo toma el espectrograma de una mezcla musical y produce el espectrograma correspondiente a la pista vocal, lo que permite obtener también el instrumental por resta. Su relevancia radica en que ofrece una alternativa más rápida y con menor huella de memoria que HTDemucs, un referente habitual en separación de fuentes.

Arquitectura U-Net tipo MDX-Net podada respecto al modelo base Voc_FT: reduce el techo de frecuencia a 11,8 kHz, recorta canales en los niveles más profundos y elimina los bloques TDF del nivel superior. El resultado es un modelo que ejecuta el 38 % de la carga aritmética del original, con 3,4× la velocidad de HTDemucs y un SDR vocal de 12,35 dB (0,9 dB por encima de HTDemucs). Se distribuye en formatos LiteRT (TFLite) y ONNX, con soporte para WebGPU, ONNX Runtime, OpenVINO, DirectML, CoreML y NPUs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net tipo MDX-Net (Voc_FT podado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; procesa fragmentos de 523.264 muestras, 11,9 s a 44,1 kHz) |
| Tipos de cuantizacion | fp16 (pesos en fp16 con entradas/salidas fp32 en ONNX); LiteRT con `precision: "fp16"` en WebGPU |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | TFLite (`model.tflite`, 18 MB), ONNX (`model_fp16.onnx`, 9 MB), `config.json` |

## Arquitectura y entrenamiento

Voc_FT_4x es una U-Net que opera sobre espectrogramas: recibe la representación tiempo-frecuencia de una mezcla y devuelve la del canal vocal. El modelo base Voc_FT tiene seis niveles de profundidad, cada uno con filtros convolucionales y un bloque TDF que atiende a todas las frecuencias simultáneamente. La poda aplicada en Voc_FT_4x consiste en: bajar el techo de frecuencia de 17,6 kHz a 11,8 kHz (un tercio menos de espectrograma por nivel), reducir canales en los cuatro niveles más profundos (de 144–288 a 96–144), mantener 96 en el segundo nivel, reducir el nivel superior de 48 a 32, eliminar los dos bloques TDF del nivel superior y evitar capas de exactamente 40 canales por incompatibilidad con WebGPU en GPU Adreno de Snapdragon X1 Elite. En total, el modelo ejecuta el 38 % de la aritmética de Voc_FT.

El entrenamiento consistió en 50.000 pasos (aproximadamente 3 horas en una AMD MI355X) de destilación para imitar al Voc_FT completo ejecutado en paralelo sobre los mismos clips. El resultado final queda 1,2 dB por debajo de Voc_FT en SDR vocal y 0,9 dB por encima de HTDemucs. No se especifican en la información disponible el número de tokens de audio, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Separación de voz a partir de mezclas musicales estéreo a 44,1 kHz.
- Obtención del instrumental por resta de la voz separada a la mezcla original.
- Procesamiento por fragmentos de 523.264 muestras (11,9 s) sin solapamiento.
- STFT con `n_fft = 7680`, `hop = 1024`, ventana Hann periódica, `center = True`, conservando los 2048 bins inferiores (hasta 11,8 kHz).
- Entrada y salida en formato `[1, 2048, 512, 4]` (TFLite) o `[1, 4, 2048, 512]` (ONNX), con canales apilados como `[left real, left imag, right real, right imag]`.
- Ejecución en WebGPU mediante LiteRT.js con precisión fp16, y en ONNX Runtime, OpenVINO, DirectML o CoreML.
- Soporte para NPUs a través del formato TFLite.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de audio-to-audio).

## Casos de uso

- **Karaoke y eliminación de voz en navegador**: el modelo puede ejecutarse en WebGPU con LiteRT.js en fp16, procesando fragmentos de 11,9 s sin solapamiento, lo que permite separar voces directamente en el cliente sin servidor.
- **Producción musical y remezclas**: obtener la pista vocal y el instrumental por separado a partir de una mezcla estéreo, con un SDR vocal de 12,35 dB y un consumo de memoria de 648 MB.
- **Pipeline de separación en servidor con ONNX Runtime**: el archivo `model_fp16.onnx` (9 MB) se integra en servicios de audio-to-audio con ONNX Runtime, OpenVINO, DirectML o CoreML, con entrada/salida fp32 y pesos fp16.
- **Aplicaciones en dispositivos con NPU**: el formato TFLite (18 MB) permite desplegar la separación vocal en portátiles con Snapdragon X1 Elite u otros SoC con NPU, evitando capas de 40 canales que rompen WebGPU en Adreno.
- **Procesamiento por lotes de catálogos musicales**: con 13,7× tiempo real en la GPU de prueba (Radeon Vega 8 de un Ryzen 5 3501U), el modelo permite procesar grandes volúmenes de pistas en paralelo.
- **Herramientas de edición de audio en tiempo casi real**: la velocidad de 3,44× respecto a HTDemucs y el menor uso de memoria (648 MB frente a 1614 MB) lo hacen adecuado para aplicaciones de escritorio con requisitos de latencia moderados.
- **Investigación en separación de fuentes**: como punto de partida podado y destilado de Voc_FT, sirve para experimentar con variantes de la serie Dichroic (Voc_FT_3x más limpio, Voc_FT_4x_8k más rápido).

## Benchmarks y rendimiento

| Metrica | Voc_FT_4x | HTDemucs |
|---|---:|---:|
| Velocidad | 13,7× tiempo real (3,44× HTDemucs) | 4,0× tiempo real |
| SDR vocal | 12,35 dB | 11,41 dB |
| Memoria pico | 648 MB | 1614 MB |

Las mediciones de velocidad se realizaron con LiteRT.js sobre WebGPU en fp16, en la GPU integrada Radeon Vega 8 de un Ryzen 5 3501U, sin solapamiento. El SDR vocal es la media sobre 50 extractos de MUSDB18-HQ y 50 a cappellas de ccMixter mezcladas sobre acompañamientos de MUSDB18-HQ. Respecto al modelo base Voc_FT, Voc_FT_4x queda 1,2 dB por debajo en SDR vocal.

## Requisitos de hardware

- **VRAM estimada**: 648 MB de memoria pico durante la inferencia (medido en la GPU de prueba).
- **GPU recomendadas**: funciona en GPU integradas como la Radeon Vega 8 (Ryzen 5 3501U); también es compatible con NPUs y con GPUs Adreno de Snapdragon X1 Elite (con la restricción de evitar capas de 40 canales, ya resuelta en el modelo).
- **Cabe en GPU de consumo**: sí; el modelo es de 18 MB (TFLite) o 9 MB (ONNX) y requiere menos de 1 GB de memoria pico.
- **Opciones de despliegue**: LiteRT.js sobre WebGPU, LiteRT para NPUs, ONNX Runtime, OpenVINO, DirectML, CoreML. El código de referencia en PyTorch está en `src/vocft_core.py` del repositorio Dichroic.
- **Latencia y throughput**: 13,7× tiempo real en la GPU de prueba (Radeon Vega 8, Ryzen 5 3501U, LiteRT.js/WebGPU fp16, sin solapamiento), equivalente a 3,44× HTDemucs.

## Comparativa con modelos similares

| Modelo | Tipo | Velocidad | SDR vocal | Memoria pico | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Voc_FT_4x | U-Net MDX-Net podado | 13,7× RT | 12,35 dB | 648 MB | MIT | Hugging Face (KTibow) |
| Voc_FT_3x | U-Net MDX-Net (serie Dichroic) | no disponible | más limpio que Voc_FT_4x | no disponible | MIT | Hugging Face (KTibow) |
| Voc_FT_4x_8k | U-Net MDX-Net (serie Dichroic) | más rápido que Voc_FT_4x | no disponible | no disponible | MIT | Hugging Face (KTibow) |
| HTDemucs | Modelo de separación de fuentes | 4,0× RT | 11,41 dB | 1614 MB | no disponible | Referencia externa |

## Limitaciones y advertencias

- El techo de frecuencia de 11,8 kHz implica que todo lo que esté por encima se asigna al instrumental, por lo que la voz pierde la parte más aireada de respiraciones y sonidos "s".
- El SDR vocal es 1,2 dB inferior al del modelo base Voc_FT del que deriva.
- El procesamiento se hace por fragmentos de 11,9 s sin solapamiento, lo que puede introducir discontinuidades en las fronteras entre fragmentos.
- Es un modelo de audio-to-audio sin capacidades de texto, razonamiento, tool calling ni multilingües; no debe evaluarse con criterios de LLM.
- La licencia MIT permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de entrenamiento (MUSDB18-HQ, ccMixter) que puedan afectar a la redistribución de resultados.
- El modelo está podado y destilado; su calidad puede degradarse en mezclas con características fuera de la distribución de entrenamiento (por ejemplo, música con contenido vocal por encima de 11,8 kHz o mezclas no estéreo a 44,1 kHz).
- No se han publicado datos sobre sesgos, alucinaciones (no aplica en sentido estricto) ni comportamiento en idiomas concretos.

## Enlaces

- Hugging Face: https://huggingface.co/KTibow/Voc_FT_4x
- Repositorio Dichroic: https://github.com/KTibow/dichroic
- Código de referencia PyTorch: https://github.com/KTibow/dichroic/blob/main/src/vocft_core.py
- Modelo relacionado Voc_FT_3x: https://huggingface.co/KTibow/Voc_FT_3x
- Modelo relacionado Voc_FT_4x_8k: https://huggingface.co/KTibow/Voc_FT_4x_8k
- Imagen de frontera Dichroic: https://huggingface.co/KTibow/Voc_FT_4x/resolve/main/frontier.png
- Imagen de anatomía de la poda: https://huggingface.co/KTibow/Voc_FT_4x/resolve/main/anatomy.png
