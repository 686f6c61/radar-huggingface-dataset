# KTibow/Voc_FT_2x

## Resumen

Voc_FT_2x es un modelo de separacion de fuentes de audio (concretamente separacion de voz frente a instrumental) desarrollado por KTibow como parte del proyecto Dichroic. Se trata de una variante optimizada de Voc_FT, una red U-Net que opera sobre espectrogramas STFT para extraer la pista vocal de una mezcla musical estereo. La optimizacion consiste en recortar la banda de frecuencia analizada de 17,6 kHz a 11,8 kHz y destilar el modelo resultante de vuelta hacia el comportamiento de Voc_FT original.

El modelo se distribuye en formatos LiteRT (TFLite) y ONNX, lo que permite ejecutarlo en navegador via WebGPU, en NPUs o mediante runtimes como ONNX Runtime, OpenVINO, DirectML o CoreML. Segun el autor, es 1,9 veces mas rapido que HTDemucs en WebGPU sobre una iGPU Vega 8 y obtiene una mejora de 1,9 dB en SDR vocal (11,08 dB frente a 9,22 dB). Su relevancia radica en ofrecer separacion vocal de calidad cercana a modelos mucho mas pesados en un paquete de 30-58 MB apto para inferencia en cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net sobre espectrograma STFT con bloques TDF (MDX-Net) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (audio en chunks de 523.264 muestras, ~11,9 s a 44,1 kHz) |
| Tipos de cuantizacion | fp16 (ONNX); LiteRT con `precision: "fp16"` en WebGPU |
| Idiomas soportados | no disponible (procesamiento de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | TFLite (`model.tflite`, 58 MB) y ONNX (`model_fp16.onnx`, 30 MB) |

## Arquitectura y entrenamiento

Voc_FT es una U-Net que procesa la mezcla como un espectrograma (tiempo en horizontal, frecuencia en vertical). La red desciende por seis niveles, cada uno con la mitad de resolucion que el anterior, y vuelve a ascender para reconstruir la pista vocal a resolucion completa. Cada nivel combina filtros convolucionales pequenos con un bloque TDF que opera sobre todas las frecuencias simultaneamente. Los dos niveles superiores concentran aproximadamente tres cuartas partes del coste computacional.

Voc_FT_2x introduce un unico cambio estructural: reduce el techo de frecuencia de 17,6 kHz a 11,8 kHz, de modo que cada nivel procesa un tercio menos de espectrograma. Todo lo que queda por encima de 11,8 kHz se asigna al instrumental. El modelo resultante realiza el 67 % de la aritmetica de Voc_FT y corre 1,6 veces mas rapido en la GPU de pruebas del autor. Tras el recorte, se destilo durante 44.000 pasos (aproximadamente 3 horas en una AMD MI355X) para imitar la salida de Voc_FT completo ejecutado en paralelo sobre los mismos clips, recuperando casi toda la calidad perdida: termina 0,1 dB por debajo de Voc_FT y 1,9 dB por encima de HTDemucs.

El pipeline de inferencia requiere: audio estereo a 44,1 kHz en chunks de 523.264 muestras sin solapamiento; STFT por canal con `n_fft = 7680`, `hop = 1024`, ventana Hann periodica y `center = True`, conservando los 2048 bins inferiores (11,8 kHz); apilado como `[left real, left imag, right real, right imag]`; inferencia; desapilado, zero-padding de vuelta a 3841 bins, ISTFT y multiplicacion por 1,021. El instrumental se obtiene restando la voz de la mezcla.

## Capacidades

- Separacion de voz e instrumental a partir de mezclas musicales estereo.
- Procesamiento de audio a audio (pipeline `audio-to-audio`) sobre espectrogramas STFT.
- Ejecucion en navegador mediante LiteRT.js con WebGPU (`precision: "fp16"`).
- Ejecucion en NPUs via LiteRT.
- Compatibilidad con ONNX Runtime, OpenVINO, DirectML y CoreML mediante el archivo ONNX fp16.
- Entrada y salida con formas fijas: `[1, 2048, 512, 4]` en TFLite y `[1, 4, 2048, 512]` en ONNX.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo puramente de separacion de fuentes.

## Casos de uso

- Karaoke en navegador: el modelo puede ejecutarse via LiteRT.js sobre WebGPU en el cliente, separando la voz de una cancion en chunks de 11,9 s sin necesidad de servidor, gracias a su tamano reducido (58 MB en TFLite) y a su velocidad (29 s para una cancion de 3,5 minutos en una Vega 8).
- Edicion de audio en aplicaciones de escritorio: integrado mediante ONNX Runtime, OpenVINO o CoreML, permite generar pistas vocales e instrumentales separadas para remezclas o remasterizaciones sin depender de la nube.
- Preprocesado para reconocimiento de voz o transcripcion musical: al aislar la voz antes de pasar el audio a un ASR, se reduce la interferencia del acompanamiento en grabaciones musicales.
- Creacion de contenido y covers: extraer la voz limpia de una mezcla permite reutilizarla en nuevas producciones o generar versiones instrumentales para uso en videos.
- Procesado por lotes en servidores con NPU: el formato LiteRT permite desplegar la separacion en dispositivos con acelerador neuronal para catalogar o procesar bibliotecas musicales completas.
- Aplicaciones moviles de practica musical: al caber en 30 MB en ONNX fp16 y ejecutarse en CoreML o DirectML, es viable integrarlo en apps de ensayo que silencian la voz original para cantar encima.

## Benchmarks y rendimiento

| Metrica | Voc_FT_2x | HTDemucs |
|---|---|---|
| Velocidad relativa (WebGPU, Vega 8) | 1,9x | 1x |
| SDR vocal | 11,08 dB | 9,22 dB |
| Cancion de 3,5 minutos (Vega 8 iGPU) | 29 s | 107 s |

Datos adicionales del autor: Voc_FT_2x realiza el 67 % de la aritmetica de Voc_FT y corre 1,6 veces mas rapido en la GPU de pruebas; tras la destilacion queda 0,1 dB por debajo de Voc_FT en SDR vocal. No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, no aplicables a este tipo de modelo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo ONNX fp16 pesa 30 MB y el TFLite 58 MB, por lo que el uso de memoria es muy reducido (del orden de decenas o pocos cientos de MB incluyendo buffers de espectrograma).
- GPU recomendadas: el autor reporta mediciones en una iGPU AMD Vega 8 con WebGPU; cualquier GPU con soporte WebGPU, DirectML o CoreML es apta.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer e incluso en iGPU.
- Opciones de despliegue: LiteRT.js (WebGPU), LiteRT (NPU), ONNX Runtime, OpenVINO, DirectML, CoreML.
- Latencia y throughput: 29 s para una cancion de 3,5 minutos en Vega 8 con WebGPU (frente a 107 s de HTDemucs); no se dispone de mas cifras.

## Comparativa con modelos similares

| Modelo | Tipo | SDR vocal | Velocidad relativa | Licencia | Formato |
|---|---|---|---|---|---|
| Voc_FT_2x | U-Net MDX sobre STFT | 11,08 dB | 1,9x | MIT | TFLite, ONNX |
| HTDemucs | Modelo de separacion de fuentes | 9,22 dB | 1x | no disponible en la informacion | no disponible en la informacion |
| Voc_FT | U-Net MDX sobre STFT | 11,18 dB (0,1 dB por encima de Voc_FT_2x) | ~0,6x respecto a Voc_FT_2x | MIT (proyecto Dichroic) | no disponible en la informacion |
| Voc_FT_3x | Variante mas rapida del proyecto Dichroic | no disponible | mas rapida que Voc_FT_2x | MIT (proyecto Dichroic) | no disponible en la informacion |

El autor menciona tambien Voc_FT_litert como variante mas limpia y Voc_FT_3x como variante mas rapida, ambos dentro del proyecto Dichroic.

## Limitaciones y advertencias

- El recorte de banda a 11,8 kHz descarta todo lo que queda por encima, de modo que la voz separada pierde la parte mas aireada de respiraciones y sonidos "s".
- El procesamiento se realiza en chunks fijos de 523.264 muestras sin solapamiento, lo que puede introducir discontinuidades en las fronteras entre chunks.
- La salida es un espectrograma que requiere el postprocesado exacto descrito (zero-padding a 3841 bins, ISTFT y factor 1,021) para obtener audio correcto.
- El modelo esta especializado exclusivamente en separacion vocal; no es un modelo de lenguaje ni soporta otras tareas de audio.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni evaluacion en generos musicales distintos a los de prueba.
- La licencia MIT permite uso comercial, pero el autor no documenta garantias ni condiciones adicionales sobre los datos de entrenamiento.
- Las cifras de rendimiento provienen de una unica GPU de pruebas (Vega 8 iGPU con WebGPU) y pueden variar en otro hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KTibow/Voc_FT_2x
- Proyecto Dichroic (repositorio): https://github.com/KTibow/dichroic
- Codigo de referencia en PyTorch: https://github.com/KTibow/dichroic/blob/main/src/vocft_core.py
- Metodologia de medicion de velocidad: https://github.com/KTibow/dichroic/tree/main/bench
- Variante mas limpia: https://huggingface.co/KTibow/Voc_FT_litert
- Variante mas rapida: https://huggingface.co/KTibow/Voc_FT_3x
