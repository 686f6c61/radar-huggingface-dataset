# KTibow/Voc_FT_3x

## Resumen

Voc_FT_3x es un modelo de separación de fuentes de audio orientado específicamente a la extracción de voces (vocal separation) a partir de mezclas musicales estéreo. Lo desarrolla KTibow como parte del proyecto Dichroic, y se distribuye con licencia MIT en formato LiteRT (TFLite) y ONNX. Se trata de una versión podada y destilada del modelo Voc_FT completo, reducida a un techo de frecuencia de 11,8 kHz y con un presupuesto computacional del 42 % respecto al original.

La relevancia del modelo radica en su eficiencia: con un peso de descarga de 10 MB en fp16, consigue una velocidad 2,9 veces superior a HTDemucs en WebGPU (19 segundos frente a 107 segundos para una canción de 3,5 minutos en una iGPU Vega 8) y una calidad vocal SDR de 10,56 dB, 1,3 dB por encima de HTDemucs. Está pensado para ejecutarse en navegador mediante LiteRT.js con WebGPU, en NPUs o mediante ONNX Runtime, OpenVINO, DirectML o CoreML.

No es un modelo de lenguaje: es un U-Net de separación de audio que opera sobre espectrogramas STFT. No dispone de parámetros de lenguaje, contexto textual ni capacidades multilingües.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net con bloques TDF (MDX-Net), 6 niveles de profundidad |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (audio en chunks de 523.264 muestras, 11,9 s) |
| Tipos de cuantización | fp16 (ONNX), LiteRT fp16 en WebGPU |
| Idiomas soportados | no aplica (modelo de audio) |
| Licencia | MIT |
| Formato de pesos | TFLite (`model.tflite`, 20 MB), ONNX (`model_fp16.onnx`, 10 MB) |

## Arquitectura y entrenamiento

Voc_FT_3x es un U-Net que procesa la mezcla como espectrograma (tiempo en el eje horizontal, frecuencia en el vertical). La señal se descompone mediante STFT con `n_fft = 7680`, `hop = 1024`, ventana Hann periódica y `center = True`, conservando los 2048 bins más bajos (hasta 11,8 kHz). Cada nivel del U-Net combina filtros convolucionales pequeños con un bloque TDF que opera sobre todas las frecuencias simultáneamente. La entrada y salida se apilan como `[left real, left imag, right real, right imag]`.

El podado respecto a Voc_FT completo incluye: reducción del techo de frecuencia de 17,6 kHz a 11,8 kHz, reducción de canales en los cuatro niveles más profundos (de 144–288 a 96–144), reducción del nivel superior de 48 a 32 canales en la bajada, y compresión de los dos bloques TDF superiores a 1/8 de su tamaño (48 valores internos en lugar de 384). Además se evitaron capas de exactamente 40 canales porque rompían WebGPU en la GPU Adreno del Snapdragon X1 Elite. El resultado ejecuta el 42 % de la aritmética del modelo original y corre 2,3 veces más rápido en la GPU de prueba.

El entrenamiento consistió en 47.000 pasos (aproximadamente 3 horas en una AMD MI355X) de destilación para imitar a Voc_FT completo ejecutado en paralelo sobre los mismos clips. El modelo final queda 0,7 dB por debajo de Voc_FT y 1,3 dB por encima de HTDemucs en SDR vocal.

## Capacidades

- Separación de voz e instrumental a partir de mezclas musicales estéreo a 44,1 kHz.
- Procesamiento por chunks de 11,9 segundos (523.264 muestras) sin solapamiento.
- Salida de espectrograma vocal; el instrumental se obtiene restando la voz de la mezcla.
- Ejecución en navegador mediante LiteRT.js sobre WebGPU (precisión fp16).
- Ejecución en NPUs mediante LiteRT.
- Compatibilidad con ONNX Runtime, OpenVINO, DirectML y CoreML a través del archivo ONNX fp16.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Karaoke en navegador: el modelo procesa la canción por chunks de 11,9 s y devuelve el espectrograma vocal; restando de la mezcla se obtiene el instrumental. Su tamaño de 10 MB y su soporte WebGPU permiten ejecutarlo íntegramente en el cliente sin servidor.
- Aplicaciones web de edición de audio: integración en DAWs o editores online para aislar voces antes de aplicar efectos, corrección de tono o mezcla, aprovechando la latencia baja (19 s para una canción de 3,5 min en una iGPU Vega 8).
- Extracción de muestras vocales para producción musical: separar acapellas de temas con licencia para remezclas o sampleo, ejecutando el modelo localmente con ONNX Runtime o CoreML sin subir audio a la nube.
- Transcripción y análisis de letras: preprocesado que aísla la voz antes de pasar la señal a un sistema ASR, mejorando la relación señal-ruido en entornos con música de fondo.
- Detección de contenido y moderación: aislar voces para analizar letras o identificar habla en grabaciones musicales en pipelines automatizados.
- Procesamiento en dispositivos de borde: despliegue en NPUs de portátiles Snapdragon X1 Elite o en equipos sin GPU dedicada, donde el modelo cabe en 10 MB y se ejecuta con presupuesto reducido.
- Herramientas de accesibilidad: generación de pistas instrumentales para personas que quieren practicar canto o tocar sobre una base, en aplicaciones web ligeras.

## Benchmarks y rendimiento

| Métrica | Voc_FT_3x | HTDemucs |
|---|---:|---:|
| Velocidad relativa (WebGPU) | 2,9× | 1× |
| Vocal SDR | 10,56 dB | 9,22 dB |
| Canción de 3,5 min (Vega 8 iGPU) | 19 s | 107 s |

Medido en una iGPU Vega 8 con WebGPU. Respecto a Voc_FT completo, Voc_FT_3x queda 0,7 dB por debajo en SDR vocal. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo ONNX fp16 ocupa 10 MB y el TFLite 20 MB, por lo que cabe en cualquier GPU con unos pocos cientos de MB libres para buffers de activación.
- GPU recomendadas: cualquier GPU con soporte WebGPU (probado en iGPU Vega 8); NPUs compatibles con LiteRT; GPUs con ONNX Runtime, DirectML o CoreML.
- Cabe en GPU de consumo: sí, en iGPUs integradas como Vega 8 y en cualquier GPU dedicada moderna.
- Opciones de despliegue: LiteRT.js sobre WebGPU, LiteRT en NPU, ONNX Runtime, OpenVINO, DirectML, CoreML. La lógica completa de preprocesado y postprocesado está en `src/vocft_core.py` (PyTorch).
- Latencia y throughput: 19 segundos para una canción de 3,5 minutos en Vega 8 con WebGPU; 2,3× más rápido que Voc_FT completo en la GPU de prueba.

## Comparativa con modelos similares

| Modelo | Tipo | Velocidad relativa | Vocal SDR | Tamaño | Licencia |
|---|---|---:|---:|---|---|
| Voc_FT_3x | U-Net podado, 11,8 kHz | 2,9× | 10,56 dB | 10 MB (ONNX fp16) | MIT |
| Voc_FT | U-Net completo, 17,6 kHz | ~1,26× (2,3× más lento que 3x) | ~11,26 dB (0,7 dB por encima de 3x) | no disponible | MIT (proyecto Dichroic) |
| HTDemucs | Modelo de separación de fuentes | 1× | 9,22 dB | no disponible | no disponible en la información |
| Voc_FT_2x | Variante dichroic | no disponible | más limpio que 3x | no disponible | MIT (proyecto Dichroic) |
| Voc_FT_4x | Variante dichroic | más rápido que 3x | no disponible | no disponible | MIT (proyecto Dichroic) |

## Limitaciones y advertencias

- Techo de frecuencia de 11,8 kHz: todo lo que queda por encima se asigna al instrumental, por lo que las voces pierden la parte más aireada de respiraciones y sonidos "s".
- Calidad inferior a Voc_FT completo en 0,7 dB de SDR vocal; para aplicaciones donde la fidelidad vocal sea crítica, conviene evaluar Voc_FT_2x o el modelo completo.
- Procesamiento por chunks de 11,9 s sin solapamiento: pueden aparecer discontinuidades en las fronteras entre chunks si no se aplica postprocesado adicional.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, código ni multilingües.
- Licencia MIT: permite uso comercial y modificación, pero sin garantía; el autor no ofrece soporte ni responsabilidad.
- El modelo está entrenado para separación vocal estéreo a 44,1 kHz; otros formatos requieren remuestreo previo.
- El requisito de evitar capas de 40 canales es una restricción específica de compatibilidad con WebGPU en Adreno; otras plataformas no la necesitan pero el modelo ya está podado con esa restricción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KTibow/Voc_FT_3x
- Proyecto Dichroic (repositorio): https://github.com/KTibow/dichroic
- Código de preprocesado y postprocesado en PyTorch: https://github.com/KTibow/dichroic/blob/main/src/vocft_core.py
- Metodología de benchmarks: https://github.com/KTibow/dichroic/tree/main/bench
- Variante Voc_FT_2x: https://huggingface.co/KTibow/Voc_FT_2x
- Variante Voc_FT_4x: https://huggingface.co/KTibow/Voc_FT_4x
