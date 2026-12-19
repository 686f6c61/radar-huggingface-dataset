# KTibow/Voc_FT_5x

## Resumen

Voc_FT_5x es un modelo de separación de voz (vocal separation) desarrollado por KTibow dentro del proyecto Dichroic. Se trata de una variante destilada y optimizada de Voc_FT, diseñada para ser la más rápida de la familia: según la model card, alcanza 4,9× la velocidad de HTDemucs en WebGPU (21× en tiempo real) manteniendo un SDR vocal de 9,73 dB, 0,5 dB por encima de HTDemucs.

El modelo es una U-Net que opera sobre espectrogramas estéreo de audio a 44,1 kHz, trabajando con una frecuencia de muestreo efectiva de 8,8 kHz (las 1536 primeras bins de un STFT con `n_fft = 7680`). Se distribuye en formatos LiteRT (`model.tflite`, 17 MB) y ONNX en fp16 (9 MB), lo que permite su ejecución en navegador mediante WebGPU, en NPUs y en runtimes como ONNX Runtime, OpenVINO, DirectML o CoreML.

Su relevancia actual reside en la combinación de tamaño reducido (pesos de 9-17 MB), licencia MIT y velocidad de inferencia en hardware de consumo (probado en una iGPU Vega 8), lo que lo hace adecuado para aplicaciones de separación de voz en tiempo real en dispositivos locales y en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net sobre espectrogramas (MDX-Net, seis niveles con bloques TDF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (audio en fragmentos de 523.264 muestras, 11,9 s) |
| Tipos de cuantizacion | fp16 (ONNX); LiteRT con `precision: "fp16"` |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | TFLite (LiteRT), ONNX (fp16) |

Especificaciones adicionales del pipeline de audio:

| Parametro | Valor |
|---|---|
| Frecuencia de muestreo de entrada | 44,1 kHz estéreo |
| Frecuencia de trabajo | 8,8 kHz (1536 bins) |
| STFT | `n_fft = 7680`, `hop = 1024`, ventana Hann periódica, `center = True` |
| Entrada/salida TFLite | `[1, 1536, 512, 4]` |
| Entrada/salida ONNX | `[1, 4, 1536, 512]` |
| Tamano de los ficheros | 17 MB (TFLite), 9 MB (ONNX) |

## Arquitectura y entrenamiento

Voc_FT_5x es una U-Net que recibe un espectrograma de la mezcla y devuelve el espectrograma de la voz. La red pasa la imagen tiempo-frecuencia por seis niveles, cada uno con la mitad de detalle que el anterior, y luego la reconstruye hasta el detalle completo. Cada nivel combina filtros convolucionales pequeños con un bloque TDF que opera sobre todas las frecuencias simultáneamente.

La variante 5x introduce cuatro recortes respecto a Voc_FT: limita el techo frecuencial a 8,8 kHz (frente a 17,6 kHz), reduce los canales de los cuatro niveles más profundos de 144-288 a 96-144, elimina los dos bloques TDF del nivel superior (los más costosos) y evita capas de exactamente 40 canales por incompatibilidades de WebGPU en la GPU Adreno del Snapdragon X1 Elite. En conjunto, realiza el 26 % de la aritmética de Voc_FT y corre 4,0× más rápido en la GPU de prueba.

El entrenamiento consistió en destilación: tras el recorte inicial, el modelo se entrenó durante 50.000 pasos (aproximadamente 3 horas en una AMD MI355X) para imitar a Voc_FT completo ejecutado en paralelo sobre los mismos clips. El resultado final queda 1,5 dB por debajo de Voc_FT y 0,5 dB por encima de HTDemucs en SDR vocal. No se dispone de información sobre el dataset de entrenamiento ni sobre el uso de RLHF o DPO (no aplica a este tipo de modelo).

## Capacidades

- Separación de voz a partir de una mezcla musical estéreo (audio-to-audio).
- Obtención del instrumental por resta de la voz separada respecto a la mezcla original.
- Ejecución en navegador mediante LiteRT.js sobre WebGPU.
- Ejecución en NPUs mediante LiteRT.
- Ejecución en ONNX Runtime, OpenVINO, DirectML y CoreML mediante el fichero ONNX fp16.
- Procesamiento por fragmentos de 11,9 s sin solapamiento, con reconstrucción mediante inversa STFT y factor de escala 1,021.
- No soporta tool calling, agentes, visión ni capacidades multilingües (es un modelo de audio).

## Casos de uso

- Karaoke y eliminación de voz en el navegador: el modelo puede ejecutarse con LiteRT.js sobre WebGPU y procesar una canción de 3,5 minutos en unos 12 segundos en una iGPU Vega 8, lo que permite ofrecer separación de voz local sin subir el audio a un servidor.
- Reconocimiento automático del habla (ASR) y alineación de letras: la separación previa de la voz mejora la señal de entrada para pipelines de transcripción, y el techo de 8,8 kHz es suficiente porque los sistemas ASR descartan todo lo que está por encima de 8 kHz.
- Edición de audio en aplicaciones de escritorio: el fichero ONNX fp16 (9 MB) puede integrarse en herramientas con ONNX Runtime, DirectML o CoreML para aislar voces antes de aplicar efectos o remezclas.
- Procesamiento en dispositivos móviles y portátiles con NPU: la versión LiteRT está pensada para aceleradores de Snapdragon X1 Elite y similares, permitiendo separación de voz en tiempo real sin GPU dedicada.
- Remezclas y producción musical: extraer la pista vocal y el instrumental por resta permite generar versiones a cappella o bases instrumentales para práctica y edición.
- Filtrado de audio en aplicaciones de reuniones o podcasting: separar la voz del fondo musical o de ruido estructurado antes de la transcripción o la grabación.
- Benchmarking y experimentación en investigación: al ser MIT y distribuirse en formatos ligeros, sirve como línea base reproducible para comparar técnicas de separación en hardware de consumo.

## Benchmarks y rendimiento

| Metrica | Voc_FT_5x | HTDemucs |
|---|---:|---:|
| Velocidad relativa (WebGPU, Vega 8) | 4,9× | 1× |
| SDR vocal | 9,73 dB | 9,22 dB |
| Tiempo para una canción de 3,5 min | 12 s | 107 s |

Datos adicionales de la model card: el modelo realiza el 26 % de la aritmética de Voc_FT y corre 4,0× más rápido en la GPU de prueba; tras la destilación queda 1,5 dB por debajo de Voc_FT en SDR vocal.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los pesos ocupan 9 MB (ONNX fp16) y 17 MB (TFLite), por lo que el consumo de memoria es muy reducido y cabe en prácticamente cualquier GPU o iGPU.
- GPU recomendadas: el modelo se ha probado en una iGPU Vega 8 con WebGPU; también está orientado a la GPU Adreno del Snapdragon X1 Elite (con la restricción de evitar capas de 40 canales).
- Cabe en GPU de consumo: sí, en cualquier GPU con soporte WebGPU, ONNX Runtime, DirectML o CoreML, incluidas iGPU integradas.
- Opciones de despliegue: LiteRT.js (WebGPU), LiteRT (NPU), ONNX Runtime, OpenVINO, DirectML, CoreML.
- Latencia y throughput: 12 segundos para una canción de 3,5 minutos en Vega 8 con WebGPU (aproximadamente 21× tiempo real); 107 segundos con HTDemucs en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Velocidad relativa | SDR vocal | Tamano de pesos | Licencia | Notas |
|---|---:|---:|---|---|---|
| Voc_FT_5x | 4,9× | 9,73 dB | 9 MB (ONNX) / 17 MB (TFLite) | MIT | Destilado de Voc_FT, techo de 8,8 kHz |
| HTDemucs | 1× | 9,22 dB | no disponible | no disponible | Referencia de comparación en la model card |
| Voc_FT_4x_8k | no disponible | no disponible | no disponible | no disponible | Según la model card, más limpio que Voc_FT_5x |
| HTD_16k | no disponible | no disponible | no disponible | no disponible | Según la model card, más rápido que Voc_FT_5x |
| Voc_FT (completo) | no disponible (4,0× más lento que 5x) | 1,5 dB por encima de 5x | no disponible | no disponible | Modelo original del que se destila |

## Limitaciones y advertencias

- Techo frecuencial de 8,8 kHz: todo lo que está por encima se asigna al instrumental, por lo que la voz separada pierde la parte más aireada de respiraciones y sonidos "s".
- Procesamiento por fragmentos de 11,9 s sin solapamiento: pueden aparecer discontinuidades en las uniones entre fragmentos.
- El modelo está optimizado para separación de voz; no está pensado para separar otros instrumentos.
- SDR vocal 1,5 dB por debajo de Voc_FT completo: si la calidad prima sobre la velocidad, la model card recomienda Voc_FT_4x_8k.
- No se dispone de información sobre sesgos, idiomas ni composición del dataset de entrenamiento.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y revisar las dependencias del proyecto Dichroic.
- La ejecución en WebGPU puede fallar en GPUs Adreno con capas de 40 canales; la variante 5x ya evita ese ancho, pero otras integraciones deberían verificarlo.
- No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) porque no aplican a un modelo de audio.

## Enlaces

- Hugging Face: https://huggingface.co/KTibow/Voc_FT_5x
- Repositorio Dichroic: https://github.com/KTibow/dichroic
- Codigo de referencia en PyTorch: https://github.com/KTibow/dichroic/blob/main/src/vocft_core.py
- Metodologia de benchmark: https://github.com/KTibow/dichroic/tree/main/bench
- Modelo relacionado Voc_FT_4x_8k: https://huggingface.co/KTibow/Voc_FT_4x_8k
- Modelo relacionado HTD_16k: https://huggingface.co/KTibow/HTD_16k
