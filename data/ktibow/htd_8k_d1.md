# KTibow/HTD_8k_d1

## Resumen

HTD_8k_d1 es un modelo de separacion de fuentes de audio (concretamente, separacion de voces e instrumental) desarrollado por KTibow como parte del proyecto Dichroic. Es una version destilada y optimizada de HTDemucs orientada a la maxima velocidad: segun el autor, es 14,6 veces mas rapido que HTDemucs y supera las 1.000 veces el tiempo real en una GPU T4, procesando una cancion de 3,5 minutos en unos 5 segundos en una iGPU Vega 8 con WebGPU.

El modelo opera sobre espectrogramas: recibe el espectrograma de la mezcla y devuelve el espectrograma de la voz, de modo que el instrumental se obtiene restando. Se distribuye en formatos LiteRT (TFLite) y ONNX en fp16, con un tamano de repositorio de 0,1 GB, lo que lo hace apto para inferencia en navegador mediante WebGPU y para aceleradores como NPUs.

Su relevancia radica en que demuestra que es posible recortar agresivamente una arquitectura de separacion de audio (eliminando la rama de forma de onda, reduciendo el rango de frecuencias y simplificando el transformer) y aun asi obtener un modelo utilizable en produccion y en el navegador, con una licencia MIT permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de HTDemucs (red sobre espectrograma con transformer ligero; sin rama de forma de onda) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de audio; ventana de 343.040 muestras, 7,8 s a 44,1 kHz) |
| Tipos de cuantizacion | fp16 (ONNX); el TFLite se ejecuta con `precision: "fp16"` en LiteRT.js |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | TFLite (`model.tflite`, 51 MB) y ONNX (`model_fp16.onnx`, 25 MB) |

## Arquitectura y entrenamiento

HTD_8k_d1 parte de HTDemucs, que originalmente consta de dos redes (una que analiza el espectrograma y otra que procesa la forma de onda) conectadas por un transformer. El modelo elimina por completo la rama de forma de onda junto con las dos capas de transformer que comparaban ambas ramas. Ademas, recorta el rango de frecuencias procesadas: trabaja hasta 8,3 kHz (768 bins) en lugar de 22 kHz, de modo que todo lo que queda por encima permanece en el instrumental. El transformer restante usa pasos temporales 4 veces mas gruesos y capas con la mitad de anchura interna, y se eliminan todas las DConvs del decodificador y la mitad de las del codificador. El resultado realiza aproximadamente el 11 % de las operaciones de HTDemucs.

El entrenamiento consistio en dos horas en una RTX 3090 para imitar a UVR-MDX-NET Voc_FT, un modelo mas limpio que HTDemucs, es decir, un esquema de destilacion (student-teacher) desde un modelo de referencia hacia esta arquitectura reducida. El codigo de entrenamiento y los detalles estan disponibles en el repositorio del proyecto Dichroic.

El flujo de inferencia documentado es: audio estereo a 44,1 kHz en bloques de 343.040 muestras (7,8 s, sin solapamiento); STFT por canal con `n_fft = 4096`, `hop = 1024`, ventana Hann periodica y `center = True`; se conservan los 768 bins mas bajos; se apilan como `[left real, left imag, right real, right imag]`; se ejecuta el modelo; se desapila la salida, se rellena con ceros hasta 2.049 bins y se aplica iSTFT sin ganancia. El instrumental se obtiene restando la voz de la mezcla.

## Capacidades

- Separacion de voz e instrumental a partir de audio estereo (audio-to-audio).
- Entrada y salida en dominio de espectrograma: entrada `[1, 768, 336, 4]` en TFLite y `[1, 4, 768, 336]` en ONNX.
- Ejecucion en navegador mediante LiteRT.js sobre WebGPU.
- Ejecucion en NPUs (formato LiteRT/TFLite).
- Compatible con ONNX Runtime, OpenVINO, DirectML y CoreML mediante el modelo ONNX fp16.
- Procesamiento de audio a 44,1 kHz estereo en ventanas de 7,8 s.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.

## Casos de uso

- Karaoke y eliminacion de voz en el navegador: el modelo puede ejecutarse con LiteRT.js sobre WebGPU y procesar una cancion de 3,5 minutos en unos 5 segundos en una iGPU Vega 8, lo que permite ofrecer separacion de voz completamente en cliente sin subir el audio a un servidor.
- Creacion de pistas de acompañamiento para practica musical: a partir de la mezcla estereo se obtiene la voz y, por resta, el instrumental, suficiente para ensayar o montar versiones instrumentales.
- Preprocesado en pipelines de transcripcion o analisis musical: separar la voz reduce el ruido instrumental antes de alimentar un sistema de reconocimiento de voz o de analisis de letras.
- Procesamiento por lotes en servidor con ONNX Runtime u OpenVINO: al realizar aproximadamente el 11 % de las operaciones de HTDemucs, permite separar grandes catalogos de audio con menor coste computacional que el modelo original.
- Aplicaciones moviles o embebidas con NPU: el formato TFLite esta pensado para aceleradores de bajo consumo, lo que habilita separacion de voz en dispositivos sin GPU dedicada.
- Herramientas de edicion de audio en tiempo casi real: la ventana de 7,8 s sin solapamiento y la velocidad superior a 1.000x en T4 permiten integrar la separacion en flujos de edicion donde la latencia es critica.
- Prototipado e investigacion: el modelo PyTorch de referencia (`src/htd_student.py`) con STFT e iSTFT incluidos facilita experimentar con la arquitectura o reentrenar el estudiante.

## Benchmarks y rendimiento

| Metrica | HTD_8k_d1 | HTDemucs |
|---|---:|---:|
| Velocidad (relativa) | 14,6x | 1x |
| SDR de voz | 7,96 dB | 9,22 dB |
| Cancion de 3,5 minutos | 5 segundos | 107 segundos |

Las mediciones de velocidad se realizaron en una iGPU Vega 8 con WebGPU, segun la metodologia publicada en el repositorio `bench` del proyecto. El autor indica que el modelo supera las 1.000 veces el tiempo real en una GPU T4. No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo, SDR de otros stems como bateria, bajo u otros, ni metricas en conjuntos de evaluacion estandar).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los pesos ocupan 51 MB en TFLite y 25 MB en ONNX fp16, por lo que el consumo de memoria es muy reducido.
- GPU recomendadas: el autor reporta ejecucion en una iGPU Vega 8 con WebGPU y en una GPU T4 (mas de 1.000x tiempo real). No se especifican otras GPU.
- Cabe en GPU de consumo: si, dado el tamano de los pesos (decenas de MB) y que se ha ejecutado en una iGPU integrada.
- Opciones de despliegue: LiteRT/LiteRT.js sobre WebGPU, NPUs mediante TFLite, ONNX Runtime, OpenVINO, DirectML y CoreML mediante el archivo ONNX.
- Latencia y throughput: 5 segundos para una cancion de 3,5 minutos en Vega 8 con WebGPU; mas de 1.000x tiempo real en T4.

## Comparativa con modelos similares

| Modelo | Enfoque | Velocidad relativa | SDR de voz | Licencia | Formatos |
|---|---|---:|---:|---|---|
| HTD_8k_d1 | HTDemucs destilado y recortado | 14,6x | 7,96 dB | MIT | TFLite, ONNX |
| HTDemucs | Modelo original de dos ramas | 1x | 9,22 dB | no disponible en la informacion | no disponible en la informacion |
| HTD_8k | Version mas limpia de Dichroic | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion |
| UVR-MDX-NET Voc_FT | Modelo profesor usado en la destilacion | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion |

HTD_8k_d1 sacrifica calidad (7,96 dB frente a 9,22 dB de SDR de voz) a cambio de una velocidad 14,6 veces mayor y de formatos ligeros aptos para navegador y NPU. El autor recomienda HTD_8k cuando se prioriza la limpieza del resultado.

## Limitaciones y advertencias

- Calidad inferior a HTDemucs en separacion de voz: 7,96 dB frente a 9,22 dB de SDR.
- Solo procesa frecuencias hasta 8,3 kHz; todo el contenido por encima permanece en el instrumental, lo que afecta a agudos y sibilancias de la voz.
- Solo separa voz e instrumental; no descompone en bateria, bajo u otros stems.
- Procesa en bloques de 7,8 s sin solapamiento, lo que puede introducir discontinuidades en las fronteras entre bloques.
- No hay informacion sobre sesgos, idiomas (es un modelo de audio) ni evaluacion en conjuntos de datos independientes.
- Licencia MIT: permite uso comercial con atribucion, pero el modelo se distribuye sin garantias.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad en la informacion disponible.
- Riesgo de artefactos o alucinacion espectral en pasajes con mezclas complejas o fuentes no vocales, no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/KTibow/HTD_8k_d1
- Repositorio del proyecto Dichroic: https://github.com/KTibow/dichroic
- Codigo PyTorch del estudiante (STFT e iSTFT incluidos): https://github.com/KTibow/dichroic/blob/main/src/htd_student.py
- Codigo y detalles de entrenamiento: https://github.com/KTibow/dichroic/tree/main/htd
- Metodologia de benchmarks: https://github.com/KTibow/dichroic/tree/main/bench
- Modelo HTD_8k (version mas limpia): https://huggingface.co/KTibow/HTD_8k
