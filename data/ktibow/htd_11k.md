# KTibow/HTD_11k

## Resumen

HTD_11k es un modelo de separacion de fuentes de audio (concretamente, separacion de voz e instrumental) desarrollado por KTibow como parte del proyecto Dichroic. Se trata de una version destilada y optimizada de HTDemucs, orientada a la inferencia en navegador mediante WebGPU y LiteRT.js, asi como en NPUs. El modelo recibe un espectrograma de la mezcla y devuelve el espectrograma de la voz, con una arquitectura derivada de HTDemucs pero sin la rama de forma de onda y con un transformer mas ligero.

La relevancia de HTD_11k radica en su relacion velocidad-calidad: segun el autor, es 8,3 veces mas rapido que HTDemucs en una iGPU Vega 8 con WebGPU, procesando una cancion de 3,5 minutos en 7 segundos frente a los 107 segundos de HTDemucs, con una perdida de calidad de 0,33 dB en SDR vocal (8,89 dB frente a 9,22 dB). El modelo se distribuye en formatos TFLite (67 MB) y ONNX fp16 (33 MB), con licencia MIT, y forma parte de una familia de variantes (HTD_16k, HTD_11k_Fast) que cubren distintos compromisos de calidad y velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de HTDemucs (red convolucional con transformer), sin rama de forma de onda |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio; ventana de entrada de 1024 x 336 x 4) |
| Tipos de cuantizacion | fp16 (ONNX); LiteRT con `precision: "fp16"` |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | TFLite (67 MB), ONNX fp16 (33 MB), config.json |

## Arquitectura y entrenamiento

HTD_11k parte de HTDemucs, que originalmente consta de dos redes: una que opera sobre el espectrograma de la cancion y otra que procesa la forma de onda cruda, conectadas por un transformer que compara representaciones de ambas ramas. HTD_11k elimina por completo la rama de forma de onda y las dos capas del transformer que comparaban ambas mitades. Ademas, reduce el rango de frecuencias procesadas a 11 kHz (frente a 22 kHz de HTDemucs), de modo que todo lo que supera esa frecuencia permanece en el instrumental. El transformer restante tiene pasos temporales 2 veces mas gruesos, y en los dos niveles superiores se pliega la normalizacion de las DConvs (filtros pequenos que operan a lo largo del tiempo) en la convolucion previa, lo que segun el autor aporta aproximadamente un 40% de velocidad en WebGPU a cambio de unos 0,1 dB. Se conservan todas las DConvs de HTDemucs, incluidas las del decodificador, que en versiones anteriores de la familia HTD se habian eliminado con un coste de 0,4 dB.

El modelo resultante realiza aproximadamente el 18% del computo de HTDemucs. El entrenamiento se hizo destilando UVR-MDX-NET Voc_FT (un modelo mas limpio que HTDemucs): 15.000 pasos tal cual, 15.000 pasos adicionales con la normalizacion plegada y 4.500 pasos finales con una tasa de aprendizaje baja sobre canciones no vistas, en GPUs RTX 3090 alquiladas. El pipeline de inferencia requiere STFT con `n_fft = 4096`, `hop = 1024`, ventana Hann periodica y `center = True`, conservando los 1024 bins mas bajos (11,0 kHz), con entrada `[1, 1024, 336, 4]` y salida `[1, 4, 1024, 336]`.

## Capacidades

- Separacion de voz e instrumental a partir de audio estereo a 44,1 kHz.
- Entrada y salida en dominio de espectrograma (STFT/iSTFT), con procesamiento en chunks de 343.040 muestras (7,8 s) sin solapamiento.
- Inferencia en navegador mediante LiteRT.js sobre WebGPU y soporte para NPUs con el formato TFLite.
- Compatibilidad con ONNX Runtime, OpenVINO, DirectML y CoreML mediante el archivo ONNX fp16.
- No es un modelo de lenguaje: no genera texto, codigo ni razonamiento, ni soporta tool calling, agentes o capacidades multilingues.
- El instrumental se obtiene restando la voz de la mezcla, no como salida directa del modelo.

## Casos de uso

- Karaoke y eliminacion de voz en navegador: el modelo procesa chunks de 7,8 s con STFT de 4096 puntos y devuelve el espectrograma vocal; al restarlo de la mezcla se obtiene el instrumental, todo ejecutable en cliente con WebGPU sin servidor.
- Edicion de audio en aplicaciones web: integracion via LiteRT.js en un editor que permita silenciar o atenuar la voz de una pista para crear versiones instrumentales o acapellas, aprovechando los 67 MB del TFLite y la velocidad de 8,3x frente a HTDemucs.
- Procesamiento por lotes en servidor con ONNX Runtime: el archivo `model_fp16.onnx` de 33 MB permite separar voces en pipelines de podcasts o archivos musicales usando ONNX Runtime, OpenVINO o CoreML, con un coste computacional del 18% respecto a HTDemucs.
- Preprocesado para reconocimiento de voz: aislar la voz antes de pasar el audio a un ASR en entornos con musica de fondo, reduciendo la interferencia del instrumental en la transcripcion.
- Creacion de datasets de canto o voz: extraer pistas vocales limpias de grabaciones mixtas para entrenar modelos de sintesis vocal o evaluar sistemas de transcripcion de letras.
- Aplicaciones moviles y de borde: el formato TFLite con soporte para NPUs permite ejecutar la separacion en dispositivos con recursos limitados, donde HTDemucs completo no cabria en presupuesto de computo o latencia.
- Monitorizacion de emisiones de radio o streaming: separar la voz del locutor de la musica de fondo en tiempo casi real en un navegador, gracias a los 7 segundos por cancion de 3,5 minutos en una iGPU integrada.

## Benchmarks y rendimiento

| Metrica | HTD_11k | HTDemucs |
|---|---:|---:|
| Velocidad (relativa) | 8,3x | 1x |
| SDR vocal | 8,89 dB | 9,22 dB |
| Cancion de 3,5 minutos | 7 s | 107 s |

Las mediciones se realizaron en una iGPU Vega 8 con WebGPU, segun la metodologia publicada en el repositorio del proyecto. El autor indica ademas que HTD_11k queda 0,1 dB por detras de HTD_16k. No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo TFLite ocupa 67 MB y el ONNX fp16 33 MB, por lo que el peso en memoria es reducido y el consumo dominante es el de las activaciones del espectrograma.
- GPU recomendadas: el autor valida el rendimiento en una iGPU Vega 8 con WebGPU; al ser un modelo pequeno, es adecuado para GPUs integradas, GPUs de consumo (RTX 4090, etc.) y NPUs.
- Cabe en GPU de consumo: si, incluida una iGPU integrada AMD Vega 8; no se dispone de datos especificos para otras GPU.
- Opciones de despliegue: LiteRT.js sobre WebGPU (TFLite), LiteRT para NPUs, ONNX Runtime, OpenVINO, DirectML y CoreML (ONNX fp16). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 7 segundos para una cancion de 3,5 minutos en Vega 8 con WebGPU (aproximadamente 30x tiempo real); no hay datos de throughput para otras plataformas.

## Comparativa con modelos similares

| Modelo | Tipo | Velocidad relativa | SDR vocal | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| HTD_11k | Separacion vocal, sin rama de onda | 8,3x | 8,89 dB | MIT | Hugging Face (TFLite, ONNX) |
| HTDemucs | Separacion vocal, doble rama (espectrograma + onda) | 1x | 9,22 dB | no disponible en la informacion | Referencia del proyecto |
| HTD_16k | Variante de mayor calidad de la familia Dichroic | no disponible | no disponible (0,1 dB mejor que HTD_11k segun el autor) | MIT (misma familia) | Hugging Face |
| HTD_11k_Fast | Variante mas rapida de la familia Dichroic | no disponible | no disponible | MIT (misma familia) | Hugging Face |

## Limitaciones y advertencias

- Solo procesa frecuencias hasta 11 kHz; todo el contenido por encima de esa banda permanece en el instrumental, lo que puede afectar a la calidad percibida de la voz separada.
- El SDR vocal es 0,33 dB inferior al de HTDemucs, por lo que en aplicaciones que prioricen maxima fidelidad conviene considerar HTD_16k.
- El procesamiento se realiza en chunks de 7,8 s sin solapamiento, lo que puede introducir artefactos en las fronteras entre chunks.
- El instrumental se obtiene por resta de la voz respecto a la mezcla, no como prediccion directa, lo que puede acumular errores en la banda vocal.
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, razonamiento ni multilingues; las etiquetas de idioma no aplican.
- Licencia MIT: permite uso comercial con atribucion y sin garantia; conviene revisar las condiciones de los modelos fuente (HTDemucs y UVR-MDX-NET Voc_FT) si se redistribuye el modelo derivado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validacion independiente.
- No se han publicado datos de sesgos, alucinacion (no aplica) ni evaluacion en idiomas o generos musicales concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KTibow/HTD_11k
- Repositorio del proyecto Dichroic: https://github.com/KTibow/dichroic
- Codigo de entrenamiento: https://github.com/KTibow/dichroic/tree/main/htd
- Metodologia de benchmarks: https://github.com/KTibow/dichroic/tree/main/bench
- Implementacion PyTorch y carga del ONNX: https://github.com/KTibow/dichroic/blob/main/src/htd_student.py
- Variante de mayor calidad: https://huggingface.co/KTibow/HTD_16k
- Variante mas rapida: https://huggingface.co/KTibow/HTD_11k_Fast
