# KTibow/Voc_FT_4x

## Resumen

Voc_FT_4x es un modelo de separación de fuentes de audio (concretamente, separación de voz respecto al acompañamiento instrumental) desarrollado por KTibow como parte del proyecto Dichroic. Se trata de una versión podada y destilada de Voc_FT, una red U-Net que opera sobre espectrogramas STFT y que incorpora bloques TDF (que atienden a lo largo de todo el eje de frecuencias). El modelo reduce el ancho de banda analizado de 17,6 kHz a 11,8 kHz, recorta canales en los niveles más profundos y elimina los bloques TDF del nivel superior, logrando ejecutar el 38 % de la aritmética del modelo original.

La relevancia de Voc_FT_4x radica en su orientación a inferencia en el navegador y en hardware modesto: se distribuye en formatos LiteRT (`model.tflite`, 18 MB) para LiteRT.js sobre WebGPU y NPUs, y ONNX en fp16 (`model_fp16.onnx`, 9 MB) para ONNX Runtime, OpenVINO, DirectML o CoreML. Según la model card, alcanza 3,4× la velocidad de HTDemucs en una iGPU Vega 8 con WebGPU (16 s frente a 107 s para una canción de 3,5 minutos) y obtiene un SDR vocal de 10,22 dB frente a los 9,22 dB de HTDemucs.

El modelo se publica bajo licencia MIT, con 57 descargas y 1 like en el momento de la consulta, y el repositorio ocupa 0,0 GB según los metadatos de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net sobre espectrograma STFT con bloques TDF (MDX-Net) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; ventana de 523.264 muestras, 11,9 s) |
| Tipos de cuantización | fp16 (ONNX); LiteRT con `precision: "fp16"` en WebGPU |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | LiteRT (`model.tflite`, 18 MB), ONNX fp16 (`model_fp16.onnx`, 9 MB), `config.json` |

## Arquitectura y entrenamiento

Voc_FT_4x es una U-Net que procesa la mezcla como espectrograma: recibe la señal en el dominio tiempo-frecuencia y la pasa por seis niveles de codificación (cada uno con la mitad de resolución que el anterior) y luego por la fase de decodificación hasta recuperar el detalle completo. Cada nivel combina una pila de filtros convolucionales con un bloque TDF que atiende de forma global sobre el eje de frecuencias. La entrada y la salida tienen forma `[1, 2048, 512, 4]` en LiteRT (canales `[left real, left imag, right real, right imag]`) y `[1, 4, 2048, 512]` en ONNX.

El podado aplicado respecto a Voc_FT comprende cuatro decisiones: reducir el techo de frecuencia de 17,6 kHz a 11,8 kHz (todo lo que queda por encima se asigna al instrumental); reducir los cuatro niveles más profundos de 144–288 canales a 96–144, mantener 96 en el segundo nivel y bajar el nivel superior de 48 a 32 en ambos sentidos; eliminar los dos bloques TDF del nivel superior (los más costosos, porque operan sobre la imagen a resolución completa), conservando los de los cinco niveles inferiores; y evitar capas de exactamente 40 canales, que rompían WebGPU en la GPU Adreno de los portátiles Snapdragon X1 Elite. En conjunto, el modelo ejecuta el 38 % de la aritmética de Voc_FT y corre 2,8× más rápido en la GPU de pruebas del autor.

Tras el podado, el modelo se destiló durante 50.000 pasos (aproximadamente 3 horas en una AMD MI355X) para imitar a Voc_FT completo ejecutado en paralelo sobre los mismos clips. El resultado final queda 1,0 dB por debajo de Voc_FT y 1,0 dB por encima de HTDemucs en SDR vocal. No se detallan en la información disponible el conjunto de datos de entrenamiento, su composición ni el uso de RLHF o DPO (no aplicables a esta tarea).

## Capacidades

- Separación de voz e instrumental a partir de una mezcla estéreo de 44,1 kHz.
- Salida directa del espectrograma de la voz; el instrumental se obtiene restando la voz de la mezcla.
- Procesamiento por bloques de 523.264 muestras (11,9 s) sin solapamiento.
- STFT con `n_fft = 7680`, `hop = 1024`, ventana Hann periódica y `center = True`, conservando los 2048 bins más bajos (11,8 kHz).
- Ejecución en navegador mediante LiteRT.js sobre WebGPU y en NPUs.
- Ejecución en ONNX Runtime, OpenVINO, DirectML y CoreML mediante el archivo ONNX fp16.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de audio-to-audio especializado.

## Casos de uso

- Karaoke en el navegador: el modelo separa la voz del acompañamiento en clips de 11,9 s y permite generar pistas instrumentales en cliente sin subir el audio a un servidor, gracias a los 18 MB del `.tflite` y a la ejecución WebGPU.
- Edición de audio en aplicaciones web: integrar la separación vocal en un editor tipo DAW online para silenciar o realzar la voz sin salir del navegador, usando el formato LiteRT con `precision: "fp16"`.
- Procesamiento en portátiles con NPU: en equipos con Snapdragon X1 Elite, el modelo evita capas de 40 canales precisamente para funcionar sobre la GPU Adreno vía WebGPU, lo que lo hace adecuado para aplicaciones de escritorio con aceleración integrada.
- Pipeline de remezcla y muestreo: extraer voces limpias de grabaciones para alimentar bancos de samples o herramientas de transcripción, aprovechando el SDR vocal de 10,22 dB y la ventana de 11,9 s por bloque.
- Aplicaciones móviles y de borde: el archivo ONNX fp16 de 9 MB cabe en memoria de dispositivos con CoreML o DirectML, útil para apps de karaoke o limpieza de audio en tiempo casi real.
- Evaluación comparativa de separadores: el modelo sirve como referencia rápida frente a HTDemucs en entornos con recursos limitados, ya que procesa una canción de 3,5 minutos en 16 s en una iGPU Vega 8.

## Benchmarks y rendimiento

Datos publicados en la model card (medidos en una iGPU Vega 8 con WebGPU):

| Métrica | Voc_FT_4x | HTDemucs |
|---|---:|---:|
| Velocidad relativa | 3,4× | 1× |
| SDR vocal | 10,22 dB | 9,22 dB |
| Canción de 3,5 minutos | 16 s | 107 s |

Respecto a Voc_FT completo, la model card indica que Voc_FT_4x queda 1,0 dB por debajo en SDR vocal y ejecuta el 38 % de su aritmética, con una velocidad 2,8× mayor en la GPU de pruebas del autor. No se han publicado resultados de benchmarks adicionales (por ejemplo, SDR de acompañamiento, métricas por instrumento o evaluaciones en conjuntos estándar como MUSDB) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los pesos ocupan 18 MB (LiteRT) o 9 MB (ONNX fp16), por lo que el consumo de memoria es bajo y dominado por los buffers de espectrograma.
- GPU recomendadas: no se especifican modelos concretos; la model card cita una iGPU Vega 8 y la GPU Adreno de los Snapdragon X1 Elite como entornos de prueba.
- Cabe en GPU de consumo: sí, por el tamaño de los pesos (9–18 MB); se ha probado en iGPU integradas.
- Opciones de despliegue: LiteRT.js sobre WebGPU, LiteRT para NPUs, ONNX Runtime, OpenVINO, DirectML y CoreML.
- Latencia y throughput: 16 s para una canción de 3,5 minutos en Vega 8 con WebGPU (frente a 107 s de HTDemucs); 2,8× más rápido que Voc_FT en la GPU de pruebas del autor.

## Comparativa con modelos similares

| Modelo | Tipo | Velocidad relativa | SDR vocal | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Voc_FT_4x | U-Net + TDF podada, 11,8 kHz | 3,4× | 10,22 dB | MIT | LiteRT, ONNX |
| HTDemucs | Separador de fuentes | 1× | 9,22 dB | no disponible en la información | no disponible en la información |
| Voc_FT | U-Net + TDF completa, 17,6 kHz | no disponible (2,8× más lento que Voc_FT_4x en la GPU de pruebas) | 11,22 dB (1,0 dB por encima de Voc_FT_4x) | MIT (según el proyecto Dichroic) | Hugging Face (KTibow) |
| Voc_FT_3x | Variante de Dichroic, más limpia | no disponible | no disponible | MIT (según el proyecto Dichroic) | Hugging Face (KTibow) |
| Voc_FT_4x_8k | Variante de Dichroic, más rápida | no disponible | no disponible | MIT (según el proyecto Dichroic) | Hugging Face (KTibow) |

## Limitaciones y advertencias

- Pérdida de agudos: al limitar el análisis a 11,8 kHz, todo lo que queda por encima se asigna al instrumental, por lo que la voz pierde la parte más aireada de respiraciones y sonidos "s".
- Precisión inferior a Voc_FT: queda 1,0 dB por debajo en SDR vocal, según la model card.
- Procesamiento por bloques sin solapamiento: los clips de 523.264 muestras (11,9 s) no se solapan, lo que puede introducir discontinuidades en las fronteras entre bloques.
- Dependencia del entorno: se documenta un fallo de WebGPU con capas de exactamente 40 canales en la GPU Adreno de los Snapdragon X1 Elite; el podado evita ese ancho, pero no se garantiza compatibilidad con otras GPUs no probadas.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y revisar las licencias de los datos de entrenamiento, que no se detallan en la información disponible.
- Sesgos y alucinación: no aplican en el sentido habitual de modelos de lenguaje; el riesgo principal es la calidad de la separación en mezclas densas o con voces muy procesadas, no cuantificada en la información disponible.
- Idiomas: no disponible; al ser un modelo de audio, no hay dependencia declarada del idioma, pero tampoco se documenta evaluación multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/KTibow/Voc_FT_4x
- Proyecto Dichroic (GitHub): https://github.com/KTibow/dichroic
- Código de referencia en PyTorch (`src/vocft_core.py`): https://github.com/KTibow/dichroic/blob/main/src/vocft_core.py
- Metodología de medición de benchmarks: https://github.com/KTibow/dichroic/tree/main/bench
- Variante Voc_FT_3x: https://huggingface.co/KTibow/Voc_FT_3x
- Variante Voc_FT_4x_8k: https://huggingface.co/KTibow/Voc_FT_4x_8k
- Imagen comparativa (frontier.png): https://huggingface.co/KTibow/Voc_FT_4x/resolve/main/frontier.png
- Diagrama de podado (anatomy.png): https://huggingface.co/KTibow/Voc_FT_4x/resolve/main/anatomy.png
