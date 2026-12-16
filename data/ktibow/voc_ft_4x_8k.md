# KTibow/Voc_FT_4x_8k

## Resumen

Voc_FT_4x_8k es un modelo de separación de voz (vocal separation) desarrollado por KTibow, parte de la serie Dichroic, construido a partir de UVR-MDX-NET Voc_FT. Su tarea es mapear el espectrograma de una mezcla musical al espectrograma de la pista vocal, de modo que la instrumental se obtiene restando las voces a la mezcla original. Está pensado específicamente para pipelines de reconocimiento de voz y alineación de letras, que descartan todo lo que quede por encima de 8 kHz.

El modelo es una U-Net de seis niveles que opera sobre espectrogramas, podada y recortada en banda para reducir coste computacional: limita el techo de frecuencia a 8,8 kHz, reduce canales en los niveles más profundos y comprime los bloques TDF superiores. Según la model card, ejecuta un 32 % de la aritmética de Voc_FT y es 3,63 veces más rápido que HTDemucs, con un SDR vocal de 11,96 dB frente a los 11,41 dB de HTDemucs.

Se distribuye en formatos LiteRT (TFLite) y ONNX en fp16, con un tamaño de repositorio muy reducido (19 MB el TFLite, 10 MB el ONNX), lo que facilita su despliegue en navegador vía WebGPU y en NPUs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de 6 niveles sobre espectrogramas con bloques TDF (basada en UVR-MDX-NET Voc_FT, podada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de audio en fragmentos de 523.264 muestras (11,9 s a 44,1 kHz) |
| Tipos de cuantizacion | fp16 (TFLite para LiteRT.js con `precision: "fp16"` y ONNX con pesos fp16 e E/S fp32) |
| Idiomas soportados | No disponible (tarea de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | TFLite (`model.tflite`, 19 MB) y ONNX (`model_fp16.onnx`, 10 MB) |

## Arquitectura y entrenamiento

Voc_FT_4x_8k es una U-Net que recibe el espectrograma de una mezcla y produce el espectrograma de la voz. La red pasa la imagen tiempo-frecuencia por seis niveles, cada uno con la mitad de detalle que el anterior, y luego la reconstruye hacia arriba. Cada nivel combina una pila de filtros convolucionales pequeños con un bloque TDF (time-distributed frequency) que opera sobre todas las frecuencias a la vez. Los dos niveles superiores concentran aproximadamente tres cuartas partes del cómputo, por lo que el podado se aplicó ahí.

Los recortes concretos respecto a Voc_FT son: techo de frecuencia reducido de 17,6 kHz a 8,8 kHz (la mitad de bins por nivel); reducción de canales en los cuatro niveles más profundos de 144–288 a 96–144, el segundo nivel se mantiene en 96 y el superior baja de 48 a 32 en la bajada; bloques TDF superiores comprimidos a 1/4 (96 valores internos en lugar de 384); y eliminación de capas de exactamente 40 canales porque rompían WebGPU en la GPU Adreno de portátiles Snapdragon X1 Elite.

Tras el podado, el modelo se entrenó durante 50.000 pasos (unas 3 horas en una AMD MI355X) para imitar a Voc_FT completo ejecutado en paralelo sobre los mismos clips. El resultado recupera la mayor parte de la calidad perdida: queda 1,6 dB por debajo de Voc_FT y 0,6 dB por encima de HTDemucs. No se detalla la composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO (no aplicables a una tarea de separación de fuentes).

## Capacidades

- Separación de voz a partir de mezclas musicales estéreo a 44,1 kHz, mediante mapeo de espectrograma a espectrograma.
- Obtención de la instrumental por resta (mezcla menos voces).
- Procesamiento en fragmentos de 523.264 muestras (11,9 s) sin solapamiento.
- STFT con `n_fft = 7680`, `hop = 1024`, ventana Hann periódica y `center = True`, conservando los 1536 bins inferiores (8,8 kHz).
- Ejecución en navegador vía LiteRT.js sobre WebGPU en fp16, y en NPUs mediante TFLite.
- Ejecución con ONNX Runtime, OpenVINO, DirectML o CoreML mediante el archivo ONNX fp16.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente audio-a-audio.

## Casos de uso

- Reconocimiento de voz sobre música: el modelo aísla la voz antes de pasarla a un ASR; como los sistemas ASR descartan contenido por encima de 8 kHz, el recorte de banda a 8,8 kHz no degrada el resultado y reduce el coste.
- Alineación de letras (lyric alignment): separar la voz de la instrumental permite alinear la transcripción con la pista vocal limpia, mejorando la precisión en pasajes con acompañamiento denso.
- Karaoke y eliminación de voz en navegador: el TFLite de 19 MB se ejecuta en WebGPU en el cliente, sin servidor, con 14,8× tiempo real en una iGPU Radeon Vega 8.
- Preamplificación de pistas vocales para transcripción de podcasts o entrevistas con música de fondo: la resta de la instrumental deja una pista vocal utilizable para ASR.
- Procesado por lotes en servidor con ONNX Runtime u OpenVINO: el ONNX de 10 MB y 655 MB de memoria pico permiten ejecutar muchos fragmentos en paralelo en hardware modesto.
- Creación de datasets de voz para entrenamiento: extraer voces limpias de grabaciones musicales para construir corpus de ASR o de síntesis.
- Aplicaciones en dispositivos con NPU (portátiles Snapdragon X1 Elite): el formato TFLite está pensado para aceleración en NPU, con el caveat de que se evitaron capas de 40 canales por un fallo de WebGPU en Adreno.

## Benchmarks y rendimiento

| Metrica | Voc_FT_4x_8k | HTDemucs |
|---|---:|---:|
| Velocidad | 14,8× tiempo real (3,63× HTDemucs) | 4,0× tiempo real |
| Vocal SDR | 11,96 dB | 11,41 dB |
| Memoria pico | 655 MB | 1614 MB |

La velocidad se midió con LiteRT.js sobre WebGPU en fp16, en la iGPU Radeon Vega 8 de un Ryzen 5 3501U, sin solapamiento. El Vocal SDR es la media sobre 50 extractos de MUSDB18-HQ y 50 a cappellas de ccMixter mezcladas sobre acompañamientos de MUSDB18-HQ. La model card indica además que el modelo ejecuta un 32 % de la aritmética de Voc_FT y es 2,8× más rápido en la GPU de prueba, y que queda 1,6 dB por debajo de Voc_FT completo.

## Requisitos de hardware

- Memoria pico de inferencia: 655 MB (medido en la configuración de prueba descrita).
- Tamaño de artefactos: 19 MB (TFLite) y 10 MB (ONNX fp16).
- GPU recomendadas: no se especifican modelos concretos; la medición se hizo en una iGPU Radeon Vega 8 (Ryzen 5 3501U). El modelo está pensado para ejecutarse en iGPU, NPU y hardware consumer.
- Cabe en GPU consumer: sí, con 655 MB de memoria pico es apto para iGPU y GPUs de gama baja; no requiere VRAM de datacenter.
- Opciones de despliegue: LiteRT.js sobre WebGPU (navegador), TFLite en NPUs, ONNX Runtime, OpenVINO, DirectML y CoreML.
- Latencia y throughput: 14,8× tiempo real en la configuración de prueba; el procesamiento se hace en fragmentos de 11,9 s sin solapamiento, por lo que la latencia por fragmento es aproximadamente 11,9/14,8 ≈ 0,8 s en ese hardware.

## Comparativa con modelos similares

| Modelo | Arquitectura | Velocidad | Vocal SDR | Memoria pico | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Voc_FT_4x_8k | U-Net podada, banda 8,8 kHz | 14,8× RT | 11,96 dB | 655 MB | MIT | Hugging Face (TFLite, ONNX) |
| Voc_FT_4x | U-Net podada (serie Dichroic) | No disponible | Más limpio que 4x_8k (según model card) | No disponible | No disponible | Hugging Face |
| Voc_FT_5x | U-Net podada (serie Dichroic) | Más rápido que 4x_8k (según model card) | No disponible | No disponible | No disponible | Hugging Face |
| HTDemucs | Modelo de separación de fuentes | 4,0× RT | 11,41 dB | 1614 MB | No disponible | No disponible |

La comparación con Voc_FT_4x y Voc_FT_5x solo se describe cualitativamente en la model card: 4x es más limpio y 5x más rápido que 4x_8k, todos dentro de la serie Dichroic. No se publican cifras concretas de esos dos modelos en la información disponible.

## Limitaciones y advertencias

- Recorte de banda: todo lo que quede por encima de 8,8 kHz se asigna a la instrumental, por lo que las voces pierden la parte más aireada de respiraciones y sonidos "s". No es adecuado para usos que requieran fidelidad vocal completa (por ejemplo, remasterización o producción musical).
- Calidad inferior a Voc_FT completo: queda 1,6 dB por debajo en SDR vocal, aunque supera a HTDemucs en 0,6 dB.
- Procesamiento por fragmentos sin solapamiento: los cortes cada 11,9 s pueden producir discontinuidades en los bordes de fragmento si no se gestionan aguas abajo.
- Sin datos de sesgos ni de composición del dataset de entrenamiento; no se documenta el rendimiento por idioma ni por género musical.
- Licencia MIT: permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento (MUSDB18-HQ y ccMixter se citan para evaluación, no necesariamente para entrenamiento).
- Dependencia de la cadena de procesado: el modelo solo mapea espectrogramas; el STFT, el zero-padding a 3841 bins, la inversa y el factor de escala 1,021 deben implementarse correctamente (la referencia está en `src/vocft_core.py`).
- Caveat de WebGPU: se evitaron capas de 40 canales por un fallo en la GPU Adreno de Snapdragon X1 Elite; en otros backends puede haber restricciones no documentadas.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí puede introducir artefactos espectrales en pasajes con instrumentación que solape el rango vocal.

## Enlaces

- Hugging Face: https://huggingface.co/KTibow/Voc_FT_4x_8k
- Repositorio Dichroic: https://github.com/KTibow/dichroic
- Código de referencia PyTorch: https://github.com/KTibow/dichroic/blob/main/src/vocft_core.py
- Voc_FT_4x: https://huggingface.co/KTibow/Voc_FT_4x
- Voc_FT_5x: https://huggingface.co/KTibow/Voc_FT_5x
- Imagen de frontera Dichroic: https://huggingface.co/KTibow/Voc_FT_4x_8k/resolve/main/frontier.png
- Imagen de anatomía del podado: https://huggingface.co/KTibow/Voc_FT_4x_8k/resolve/main/anatomy.png
