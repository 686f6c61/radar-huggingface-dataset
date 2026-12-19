# KTibow/HTD_8k

## Resumen

HTD_8k es un modelo de separacion de fuentes de audio (concretamente separacion de voces) desarrollado por KTibow como parte del proyecto Dichroic. Se trata de una version destilada y optimizada de HTDemucs, disenada para ser aproximadamente 12 veces mas rapida que el modelo original, a costa de una ligera perdida de calidad (8,43 dB de SDR vocal frente a 9,22 dB de HTDemucs). El modelo opera sobre espectrogramas de la mezcla y devuelve el espectrograma de la voz, lo que permite obtener el instrumental por resta.

La motivacion principal es el procesamiento masivo de musica para transcripcion: los reconocedores de voz ignoran todo lo que esta por encima de 8 kHz, por lo que HTD_8k recorta el rango de frecuencias a 8,3 kHz y elimina por completo la rama de forma de onda de HTDemucs, reduciendo el coste computacional al 11% del original. El modelo se distribuye en formatos LiteRT (TFLite) y ONNX en fp16, con soporte para WebGPU, ONNX Runtime, OpenVINO, DirectML y CoreML, y esta pensado para ejecutarse incluso en GPUs integradas.

Con licencia MIT y un tamano de repositorio de 0,1 GB, HTD_8k es una pieza practica para pipelines de separacion vocal en entornos con recursos limitados, especialmente en el navegador mediante LiteRT.js sobre WebGPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de separacion de fuentes basada en HTDemucs (solo rama de espectrograma, sin rama de forma de onda), con transformador reducido y DConvs |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; procesa fragmentos de 343.040 muestras, 7,8 s a 44,1 kHz) |
| Tipos de cuantizacion | fp16 (ONNX); LiteRT con `precision: "fp16"` en WebGPU |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | TFLite (`model.tflite`, 53 MB) y ONNX (`model_fp16.onnx`, 26 MB) |

## Arquitectura y entrenamiento

HTD_8k deriva de HTDemucs, que originalmente consta de dos redes: una que analiza el espectrograma de la cancion y otra que procesa la forma de onda cruda, conectadas por un transformador que intercambia informacion entre ambas. HTD_8k elimina por completo la rama de forma de onda y las dos capas de transformador que comparaban ambas mitades. Ademas, recorta el rango de frecuencias a 8,3 kHz (768 bins de un STFT con `n_fft = 4096` y `hop = 1024`), reduce el transformador restante (pasos temporales 4 veces mas gruesos y capas la mitad de anchas) y pliega la normalizacion de los DConvs en los dos niveles superiores, lo que en WebGPU supone aproximadamente un 40% de aceleracion a cambio de unos 0,1 dB de SDR. Conserva todos los DConvs de HTDemucs, incluidos los del decodificador, cuya eliminacion en versiones anteriores de HTD costaba 0,4 dB.

El modelo se entreno para imitar a UVR-MDX-NET Voc_FT, un modelo mas limpio que HTDemucs, durante 15.000 pasos en su forma original y 15.000 pasos adicionales con la normalizacion plegada, sobre RTX 3090 alquiladas. El resultado realiza el 11% de las operaciones matematicas de HTDemucs. El flujo de inferencia completo implica trocear el audio estéreo a 44,1 kHz en fragmentos de 343.040 muestras sin solapamiento, aplicar STFT por canal con ventana Hann periodica y `center = True`, quedarse con los 768 bins mas bajos, apilar las componentes real e imaginaria de ambos canales como `[left real, left imag, right real, right imag]`, ejecutar el modelo, desapilar la salida, rellenar con ceros hasta 2.049 bins y aplicar la iSTFT sin ganancia. El instrumental se obtiene restando la voz de la mezcla.

## Capacidades

- Separacion de voz e instrumental a partir de una mezcla musical estéreo.
- Procesamiento de audio a 44,1 kHz en fragmentos de 7,8 segundos sin solapamiento.
- Salida en espectrograma (forma `[1, 4, 768, 336]` en ONNX; entrada `[1, 768, 336, 4]` en TFLite).
- Ejecucion en navegador mediante LiteRT.js sobre WebGPU (con `precision: "fp16"`).
- Ejecucion en ONNX Runtime, OpenVINO, DirectML y CoreML gracias al archivo ONNX en fp16.
- Compatibilidad con NPUs a traves del formato LiteRT.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo puramente de audio-a-audio.
- No dispone de capacidades multilingues ni de vision.

## Casos de uso

- Transcripcion masiva de musica: HTD_8k separa la voz del instrumental antes de pasar el audio a un reconocedor de voz, y al ignorar los reconocedores todo lo que esta por encima de 8 kHz, el recorte de frecuencias no penaliza la transcripcion. Con 5 segundos por cancion de 3,5 minutos en una iGPU Vega 8, permite procesar bibliotecas grandes en tiempos razonables.
- Karaoke y eliminacion de voz en el navegador: al ejecutarse con LiteRT.js sobre WebGPU, se puede integrar en una aplicacion web que reciba un archivo de audio del usuario y devuelva la pista instrumental por resta de la voz, sin enviar datos a un servidor.
- Preprocesado en pipelines de ASR en produccion: el modelo actua como etapa previa de separacion vocal para sistemas de reconocimiento de voz que procesan musica o audio con fondo musical, reduciendo la interferencia del acompanamiento.
- Edicion y remezcla de audio en aplicaciones de escritorio: mediante el archivo ONNX en fp16 se integra en herramientas basadas en ONNX Runtime, DirectML o CoreML para aislar voces en flujos de produccion musical.
- Procesamiento en dispositivos con NPU: el formato LiteRT permite desplegar la separacion vocal en hardware con acelerador neuronal, util en aplicaciones moviles o embebidas de analisis de audio.
- Creacion de datasets de voz para entrenamiento: al separar voces de grabaciones musicales se pueden generar corpus vocales limpios para entrenar o evaluar modelos de reconocimiento de voz.
- Analisis de contenido musical a gran escala: la velocidad de 12,1x frente a HTDemucs facilita estudios o indexaciones que requieran aislar la voz en miles de pistas.

## Benchmarks y rendimiento

| Metrica | HTD_8k | HTDemucs |
|---|---:|---:|
| Velocidad (relativa) | 12,1x | 1x |
| SDR vocal | 8,43 dB | 9,22 dB |
| Cancion de 3,5 minutos | 5 segundos | 107 segundos |

Las mediciones se realizaron en una iGPU Vega 8 con WebGPU, segun la metodologia publicada en el repositorio del proyecto. No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo ONNX en fp16 ocupa 26 MB y el TFLite 53 MB, por lo que el modelo cabe holgadamente en cualquier GPU con unos pocos cientos de MB libres.
- GPU recomendadas: el autor reporta ejecucion en una iGPU Vega 8 con WebGPU; tambien es compatible con GPUs de escritorio mediante ONNX Runtime, DirectML o CoreML.
- Cabe en GPU de consumo: si, incluida una GPU integrada AMD Vega 8; el modelo esta disenado precisamente para hardware modesto.
- Opciones de despliegue: LiteRT.js sobre WebGPU, ONNX Runtime, OpenVINO, DirectML, CoreML y LiteRT para NPUs.
- Latencia y throughput estimados: 5 segundos por cancion de 3,5 minutos en una Vega 8 con WebGPU (12,1x frente a HTDemucs, que tarda 107 segundos en el mismo hardware).

## Comparativa con modelos similares

| Modelo | Velocidad relativa | SDR vocal | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| HTD_8k | 12,1x | 8,43 dB | TFLite, ONNX fp16 | MIT | Recorte a 8,3 kHz, sin rama de forma de onda |
| HTDemucs | 1x | 9,22 dB | PyTorch | MIT (segun el proyecto original) | Modelo de referencia completo |
| HTD_11k_Fast | no disponible | no disponible | no disponible | MIT (proyecto Dichroic) | Version mas limpia segun el autor |
| HTD_8k_d1 | no disponible | no disponible | no disponible | MIT (proyecto Dichroic) | Version mas rapida segun el autor |
| UVR-MDX-NET Voc_FT | no disponible | no disponible | no disponible | no disponible | Modelo profesor usado para la destilacion |

## Limitaciones y advertencias

- Perdida de calidad frente a HTDemucs: 8,43 dB de SDR vocal frente a 9,22 dB, es decir, unos 0,79 dB menos.
- Recorte de frecuencias: todo lo que esta por encima de 8,3 kHz permanece en el instrumental, por lo que el modelo no es adecuado para separacion de alta fidelidad ni para tareas que requieran contenido en agudos.
- Eliminacion de la rama de forma de onda: el modelo solo usa informacion espectral, lo que puede afectar a la separacion en pasajes con caracteristicas temporales finas.
- Procesamiento por fragmentos sin solapamiento: los cortes cada 7,8 segundos pueden introducir artefactos en las fronteras entre fragmentos.
- El instrumental se obtiene por resta, por lo que hereda los errores de la estimacion vocal.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling ni razonamiento; las etiquetas de licencia MIT permiten uso comercial sin restricciones conocidas, pero conviene verificar la licencia de los datos de entrenamiento originales de HTDemucs.
- El modelo esta orientado a transcripcion y velocidad, no a calidad de masterizacion; no se recomienda para produccion musical de alta fidelidad.
- No se dispone de informacion sobre sesgos, idiomas ni evaluaciones en dominios distintos de la musica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KTibow/HTD_8k
- Repositorio del proyecto Dichroic: https://github.com/KTibow/dichroic
- Codigo de entrenamiento: https://github.com/KTibow/dichroic/tree/main/htd
- Metodologia de benchmarks: https://github.com/KTibow/dichroic/tree/main/bench
- Implementacion en PyTorch con STFT/iSTFT: https://github.com/KTibow/dichroic/blob/main/src/htd_student.py
- Version HTD_11k_Fast: https://huggingface.co/KTibow/HTD_11k_Fast
- Version HTD_8k_d1: https://huggingface.co/KTibow/HTD_8k_d1
