# KTibow/HTD_16k

## Resumen

HTD_16k es un modelo de separacion de fuentes de audio (concretamente, separacion de voz y acompanamiento instrumental) desarrollado por KTibow como parte del proyecto Dichroic. Se trata de una destilacion del conocido HTDemucs, orientada a reducir drasticamente el coste computacional manteniendo una calidad cercana: segun el autor, queda a 0,2 dB de SDR vocal respecto a HTDemucs pero funciona 6,5 veces mas rapido, procesando una cancion de 3,5 minutos en 9 segundos frente a los 107 segundos del original.

El modelo opera sobre espectrogramas STFT de 16,5 kHz de ancho de banda (de ahi el sufijo "16k") y se distribuye en formatos LiteRT (TFLite) y ONNX en fp16, pensados para ejecucion en navegador con WebGPU, en NPUs o mediante runtimes como ONNX Runtime, OpenVINO, DirectML o CoreML. Su relevancia radica en que permite separacion vocal de calidad casi profesional en hardware modesto, incluidos iGPUs y dispositivos de consumo, con una licencia MIT permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para separacion de audio derivada de HTDemucs (sin rama de forma de onda, transformer reducido) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (procesa fragmentos de 343.040 muestras, 7,8 s a 44,1 kHz) |
| Tipos de cuantizacion | fp16 (model_fp16.onnx); LiteRT con `precision: "fp16"` |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | TFLite (LiteRT, 55 MB) y ONNX fp16 (26 MB) |

## Arquitectura y entrenamiento

HTD_16k es una version destilada de HTDemucs. El autor elimina por completo la rama que procesa la forma de onda cruda, junto con las dos capas de transformer que comparaban ambas ramas. Ademas, reduce el ancho de banda a 16,5 kHz (1536 bins de un STFT con `n_fft = 4096` y `hop = 1024`), hace que los pasos temporales del transformer sean 4 veces mas gruesos y reduce a la mitad el ancho interno de sus capas. En los dos niveles superiores, las DConv (pequenos filtros a lo largo del tiempo) usan normalizacion con estadisticas fijas que se pliega en la convolucion previa, lo que segun el autor acelera un 40% en WebGPU a cambio de unos 0,1 dB. Se conservan todas las DConv de HTDemucs, incluidas las del decodificador, cuya eliminacion en versiones anteriores costaba 0,4 dB.

El resultado realiza aproximadamente el 23% de las operaciones de HTDemucs. El entrenamiento consistio en destilar UVR-MDX-NET Voc_FT (un modelo mas limpio que HTDemucs): 15.000 pasos tal cual, 15.000 adicionales con la normalizacion plegada y 4.500 pasos finales a learning rate bajo sobre canciones no vistas, ejecutado en RTX 3090 alquiladas. El pipeline de inferencia es: trocear el audio estéreo a 44,1 kHz en bloques de 343.040 muestras sin solapamiento, aplicar STFT por canal (`n_fft = 4096`, `hop = 1024`, ventana Hann periodica, `center = True`), apilar como `[left real, left imag, right real, right imag]`, ejecutar el modelo, desapilar, rellenar con ceros hasta 2049 bins y aplicar iSTFT sin ganancia. El instrumental se obtiene restando la voz de la mezcla.

## Capacidades

- Separacion de voz (vocals) a partir de una mezcla musical estéreo; el instrumental se deriva por resta.
- Procesamiento de audio a 44,1 kHz en bloques de 7,8 segundos sin solapamiento.
- Entrada y salida en dominio de espectrograma STFT (tensor `[1, 4, 1536, 336]` en ONNX; `[1, 1536, 336, 4]` en LiteRT).
- Ejecucion en navegador mediante LiteRT.js con WebGPU (`precision: "fp16"`).
- Ejecucion en NPUs (formato LiteRT) y en ONNX Runtime, OpenVINO, DirectML o CoreML (formato ONNX fp16).
- No soporta generacion de texto, razonamiento, codigo, vision ni tool calling: es exclusivamente un modelo de audio-to-audio.
- No se documenta soporte multilingue ni capacidades de agente.

## Casos de uso

- Karaoke y eliminacion de voz en aplicaciones web: el modelo procesa una cancion de 3,5 minutos en 9 segundos en una iGPU Vega 8 con WebGPU, lo que permite ofrecer separacion vocal interactiva directamente en el navegador sin servidor.
- Herramientas de remix y produccion musical en el escritorio: integrado via ONNX Runtime o DirectML, permite extraer la pista vocal y el instrumental de forma rapida en equipos sin GPU dedicada, agilizando flujos de trabajo de DJ y productores.
- Preprocesado para transcripcion y analisis de audio: separar la voz del acompanamiento mejora la relacion senal-ruido antes de pasar el audio a sistemas de reconocimiento de voz o analisis de letras.
- Extraccion de muestras y loops: al aislar la voz o el instrumental, los usuarios pueden obtener acapellas y bases limpias para sampleo, con un coste computacional muy inferior al de HTDemucs.
- Procesamiento por lotes en servidores modestos: al requerir solo el 23% de las operaciones de HTDemucs, permite procesar catalogos grandes de canciones en CPU o GPUs de gama baja con un throughput notablemente mayor.
- Aplicaciones moviles y embebidas: la variante LiteRT de 55 MB puede desplegarse en NPUs de dispositivos moviles para separacion vocal offline, sin conexion a internet.

## Benchmarks y rendimiento

| Metrica | HTD_16k | HTDemucs |
|---|---:|---:|
| Velocidad relativa | 6,5x | 1x |
| SDR vocal | 9,00 dB | 9,22 dB |
| Cancion de 3,5 minutos | 9 s | 107 s |

Las mediciones se realizaron en una iGPU Vega 8 con WebGPU, segun la metodologia publicada en el repositorio del proyecto. No se han publicado resultados de benchmarks adicionales (por ejemplo, SDR de instrumental u otras metricas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo ONNX fp16 pesa 26 MB y el TFLite 55 MB, por lo que la huella en memoria es reducida.
- GPU recomendadas: el autor reporta funcionamiento en una iGPU AMD Vega 8 mediante WebGPU; al ser un modelo pequeno, es adecuado para GPUs de consumo en general (RTX 4090, GPUs integradas, etc.), aunque no se publican cifras especificas por GPU.
- Cabe en GPU de consumo: si, incluida iGPU Vega 8 segun la medicion del autor.
- Opciones de despliegue: LiteRT.js con WebGPU, LiteRT para NPUs, ONNX Runtime, OpenVINO, DirectML y CoreML.
- Latencia y throughput estimados: 9 segundos por cancion de 3,5 minutos en Vega 8 con WebGPU (aproximadamente 23 segundos de audio procesados por segundo); no hay datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Tipo | Velocidad relativa | SDR vocal | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| HTD_16k | Destilado de HTDemucs, sin rama de forma de onda | 6,5x | 9,00 dB | MIT | Hugging Face (LiteRT, ONNX) |
| HTDemucs | Modelo original de Demucs (hibrido espectrograma + forma de onda) | 1x | 9,22 dB | MIT (segun el proyecto Demucs) | Disponible en el repositorio de Demucs |
| HTD_11k | Variante de la familia Dichroic, mas rapida | no disponible | no disponible | MIT | Hugging Face (KTibow/HTD_11k) |
| Voc_FT_5x | Variante de la familia Dichroic, mas limpia | no disponible | no disponible | MIT | Hugging Face (KTibow/Voc_FT_5x) |

El autor indica que Voc_FT_5x es mas limpio y HTD_11k mas rapido, pero no se proporcionan cifras concretas de esos dos modelos en la informacion disponible.

## Limitaciones y advertencias

- El ancho de banda se limita a 16,5 kHz: todo el contenido por encima permanece en el instrumental, lo que puede ser audible en material con agudos importantes.
- El instrumental se obtiene por resta de la voz estimada, por lo que los artefactos de la separacion vocal se trasladan al instrumental.
- El procesamiento es por bloques de 7,8 segundos sin solapamiento, lo que puede introducir discontinuidades en las fronteras entre bloques.
- La calidad es 0,2 dB inferior a HTDemucs en SDR vocal; no es apta para usos donde se requiera la maxima fidelidad posible.
- No se documentan sesgos ni comportamiento multilingue porque el modelo no procesa texto.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar las condiciones de los modelos y datos usados en la destilacion (HTDemucs y UVR-MDX-NET Voc_FT) antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion indicada es 2026-12-19, lo que sugiere que la informacion puede ser preliminar o que el modelo es muy reciente; no hay validacion independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/KTibow/HTD_16k
- Repositorio del proyecto Dichroic: https://github.com/KTibow/dichroic
- Codigo de entrenamiento: https://github.com/KTibow/dichroic/tree/main/htd
- Metodologia de benchmarks: https://github.com/KTibow/dichroic/tree/main/bench
- Implementacion PyTorch de referencia: https://github.com/KTibow/dichroic/blob/main/src/htd_student.py
- Modelo relacionado Voc_FT_5x: https://huggingface.co/KTibow/Voc_FT_5x
- Modelo relacionado HTD_11k: https://huggingface.co/KTibow/HTD_11k
