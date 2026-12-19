# KTibow/HTD_11k_Fast

## Resumen

HTD_11k_Fast es un modelo de separacion de fuentes de audio (concretamente separacion de voz e instrumental) desarrollado por KTibow como parte del proyecto Dichroic. Se trata de una variante optimizada de HTDemucs, la arquitectura de referencia de Meta para separacion musical, en la que se han eliminado componentes costosos computacionalmente para lograr una velocidad casi diez veces superior con una perdida de calidad muy contenida (8.74 dB de SDR vocal frente a 9.22 dB de HTDemucs).

El modelo esta disenado para ejecutarse en entornos de inferencia ligeros: se distribuye en formato LiteRT (TFLite) para WebGPU y NPUs, y en ONNX en fp16 para ONNX Runtime, OpenVINO, DirectML o CoreML. El repositorio ocupa apenas 0.1 GB, con un modelo TFLite de 54 MB y un ONNX de 26 MB, lo que lo hace adecuado para aplicaciones web y dispositivos con recursos limitados.

Su relevancia actual radica en que demuestra que es posible llevar separacion de audio de calidad cercana al estado del arte a navegadores y hardware de consumo, reduciendo el coste computacional al 15% del de HTDemucs y procesando una cancion de 3.5 minutos en unos 7 segundos en una iGPU Vega 8 con WebGPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de HTDemucs (transformer sobre espectrograma, sin rama de forma de onda) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, entrada fija de 1024x336x4) |
| Tipos de cuantizacion | fp16 (ONNX); LiteRT con `precision: "fp16"` |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | TFLite (LiteRT), ONNX (fp16) |

## Arquitectura y entrenamiento

HTD_11k_Fast parte de HTDemucs, que originalmente combina dos redes (una que analiza el espectrograma y otra que procesa la forma de onda) conectadas por un transformer. La variante Fast elimina por completo la rama de forma de onda y las dos capas de transformer que comparaban ambas mitades. Ademas, recorta el rango de frecuencias a 11 kHz (frente a 22 kHz), reduce la resolucion temporal del transformer a pasos 4x mas gruesos y estrecha sus capas a la mitad. En los dos niveles superiores, las DConvs normalizan con estadisticas fijas que se pliegan en la convolucion previa, lo que aporta aproximadamente un 40% de velocidad extra en WebGPU a cambio de unos 0.1 dB de SDR. Se conservan todas las DConvs de HTDemucs, incluidas las del decodificador (que las primeras variantes HTD habian eliminado con una perdida de 0.4 dB).

El modelo resultante realiza el 15% del computo de HTDemucs. Se entreno para imitar a UVR-MDX-NET Voc_FT (un modelo mas limpio que HTDemucs) durante 15.000 pasos en su forma original y 15.000 pasos adicionales con la normalizacion plegada, sobre RTX 3090 alquiladas. El pipeline de inferencia consiste en trocear audio estereo a 44.1 kHz en bloques de 343.040 muestras (7.8 s) sin solapamiento, aplicar STFT con `n_fft = 4096`, `hop = 1024`, ventana Hann periodica y `center = True`, conservar los 1024 bins mas bajos, apilar como `[left real, left imag, right real, right imag]`, ejecutar el modelo y reconstruir con iSTFT sin ganancia. El instrumental se obtiene restando la voz de la mezcla.

## Capacidades

- Separacion de voz e instrumental a partir de una mezcla musical estereo.
- Entrada y salida en espectrograma: el modelo recibe `[1, 1024, 336, 4]` (TFLite) o `[1, 4, 1024, 336]` (ONNX) y devuelve el espectrograma de la voz.
- Ejecucion en navegador mediante LiteRT.js sobre WebGPU.
- Ejecucion en NPUs y en ONNX Runtime, OpenVINO, DirectML o CoreML.
- Inferencia rapida: 9.6x la velocidad de HTDemucs segun la medicion del autor.
- No soporta tool calling, agentes, vision, audio generativo ni capacidades multilingues: es un modelo especializado de audio-to-audio.

## Casos de uso

- Karaoke en navegador: el modelo permite separar la voz de una cancion directamente en el cliente con WebGPU, sin enviar el audio a un servidor, gracias a su formato LiteRT y su tamano reducido (54 MB).
- Edicion de audio en aplicaciones web: un editor puede ofrecer extraccion de voz o instrumental en tiempo casi real (7 segundos para una cancion de 3.5 minutos en una Vega 8) para remezclas o ajustes.
- Preprocesado para transcripcion: eliminar el acompanamiento antes de pasar el audio a un sistema de reconocimiento de voz mejora la relacion senal-ruido en grabaciones musicales.
- Produccion musical y remixes: obtener pistas vocales e instrumentales separadas para sampleo o remezcla en flujos de trabajo de escritorio con ONNX Runtime.
- Aplicaciones moviles y de borde: el formato LiteRT con soporte para NPUs permite integrar separacion de voz en apps de movil o dispositivos empotrados sin conexion.
- Procesamiento por lotes en servidores modestos: al requerir solo el 15% del computo de HTDemucs y 26 MB en ONNX fp16, es viable procesar grandes catalogos musicales en hardware de gama media.
- Filtrado de contenido en plataformas de audio: detectar y aislar voz para moderacion o indexacion automatica de pistas.

## Benchmarks y rendimiento

| Metrica | HTD_11k_Fast | HTDemucs |
|---|---:|---:|
| Velocidad (relativa) | 9.6x | 1x |
| SDR vocal | 8.74 dB | 9.22 dB |
| Cancion de 3.5 minutos | 7 segundos | 107 segundos |

Las mediciones se realizaron en una iGPU Vega 8 con WebGPU, segun la metodologia publicada en el repositorio del proyecto. No se han publicado resultados adicionales de benchmarks (como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los pesos ocupan 54 MB (TFLite) o 26 MB (ONNX fp16), por lo que el modelo cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: el autor reporta ejecucion en una iGPU Vega 8 con WebGPU; cualquier GPU con soporte WebGPU, ONNX Runtime o LiteRT es suficiente.
- Cabe en GPU de consumo: si, incluida una iGPU integrada AMD Vega 8.
- Opciones de despliegue: LiteRT.js (WebGPU), LiteRT para NPUs, ONNX Runtime, OpenVINO, DirectML y CoreML.
- Latencia y throughput: 7 segundos para una cancion de 3.5 minutos en Vega 8 con WebGPU (9.6x frente a HTDemucs); no se dispone de datos de throughput en otras plataformas.

## Comparativa con modelos similares

| Modelo | Velocidad relativa | SDR vocal | Tamano | Licencia | Formato |
|---|---:|---:|---|---|---|
| HTD_11k_Fast | 9.6x | 8.74 dB | 54 MB (TFLite) / 26 MB (ONNX) | MIT | TFLite, ONNX |
| HTDemucs | 1x | 9.22 dB | no disponible | no disponible | no disponible |
| HTD_11k | no disponible | mas limpio que Fast (segun autor) | no disponible | no disponible | no disponible |
| HTD_8k | mas rapido que Fast (segun autor) | no disponible | no disponible | no disponible | no disponible |
| UVR-MDX-NET Voc_FT | no disponible | referencia de entrenamiento (mas limpio que HTDemucs) | no disponible | no disponible | no disponible |

Los modelos HTD_11k y HTD_8k son variantes del mismo proyecto Dichroic que priorizan calidad y velocidad respectivamente. No se han publicado en la informacion disponible datos numericos de SDR ni de tamano para esas variantes.

## Limitaciones y advertencias

- Solo separa voz e instrumental; no separa bateria, bajo u otras fuentes individuales como hace HTDemucs completo.
- Recorta las frecuencias por encima de 11 kHz, que permanecen en el instrumental; esto puede afectar a contenido vocal con armonicos agudos.
- La calidad es inferior a HTDemucs (8.74 dB frente a 9.22 dB de SDR vocal), por lo que no es adecuada para usos que exijan maxima fidelidad.
- La entrada debe trocearse en bloques fijos de 343.040 muestras (7.8 s) sin solapamiento; no se describe manejo de bordes ni de audio mas largo con continuidad.
- Es un modelo de audio-to-audio sin capacidades de lenguaje, razonamiento ni generacion de texto; no debe evaluarse con benchmarks de LLM.
- La licencia MIT permite uso comercial, pero se recomienda verificar el origen de los datos de entrenamiento (imitacion de UVR-MDX-NET Voc_FT) por si hubiera restricciones adicionales no documentadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- Riesgo de artefactos en pasajes con coros superpuestos, reverberacion intensa o instrumentos con timbre vocal, dado el menor rango de frecuencias y la arquitectura simplificada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KTibow/HTD_11k_Fast
- Proyecto Dichroic: https://github.com/KTibow/dichroic
- Codigo de entrenamiento: https://github.com/KTibow/dichroic/tree/main/htd
- Metodologia de benchmark: https://github.com/KTibow/dichroic/tree/main/bench
- Modelo en PyTorch con STFT/iSTFT: https://github.com/KTibow/dichroic/blob/main/src/htd_student.py
- Variante HTD_11k: https://huggingface.co/KTibow/HTD_11k
- Variante HTD_8k: https://huggingface.co/KTibow/HTD_8k
