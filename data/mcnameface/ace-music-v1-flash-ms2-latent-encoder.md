# mcnameface/ACE-Music-v1-Flash-MS2-Latent-Encoder

## Resumen
MS2 Latent Encoder es un codificador de audio para musica desarrollado por el usuario mcnameface sobre la base de ACE Music V1 Flash. Su funcion es convertir audio estereo a 48 kHz en el espacio latente del decodificador de ACE Music v1 Flash, con 128 canales a 25 Hz. El modelo tiene 41 millones de parametros, funciona en un unico pase hacia adelante (sin optimizacion por cancion) y codifica 40 segundos de audio en menos de un segundo en una RTX 3090.

La utilidad practica del modelo es doble: sus latentes pueden decodificarse de vuelta a audio con el decodificador Flash, o alimentar el DiT de ACE Music para generar covers, remixes y continuaciones. El modelo incorpora un modulo denominado bass patch que compara el grave de la entrada con la reconstruccion del decodificador del latente generado por el tronco y corrige el latente en las direcciones que determinan la afinacion del bajo.

Es relevante porque reduce a una pasada de inferencia la obtencion de latentes a partir de audio real, algo que normalmente requiere optimizacion por cancion. Aun asi, el modelo es un componente de un ecosistema cerrado (ACE Music v1 Flash) cuya licencia restringe el uso a investigacion, aprendizaje y uso personal.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tronco con STFT como entrada y modulo bass patch; no se detalla la arquitectura interna) |
| Parametros totales | 41M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (trabaja con audio de longitud variable; el ejemplo de la model card procesa una pista completa de 89 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio; no aplica texto) |
| Licencia | ACE Music v1 Flash Community License (codigo bajo Apache 2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El codificador procesa una STFT del audio de entrada y la pasa por un tronco que genera el latente principal, de 128 canales a 25 Hz (una trama cada 1920 muestras). Despues, un modulo bass patch compara el bajo del audio original con el que produce el decodificador Flash a partir del latente del tronco y corrige el latente en las direcciones que controlan la afinacion del bajo. Por ello, la codificacion requiere cargar tambien el decodificador Flash, aunque solo se ejecutan sus bins de frecuencia mas bajos. El modelo funciona en un unico forward pass, sin optimizacion por cancion.

La model card remite a RECIPE.md para obtener la arquitectura completa, los datos de entrenamiento y las etapas de entrenamiento. No se indica en la informacion disponible el numero de tokens ni de horas de audio utilizadas, ni si se empleo RLHF o DPO (en un codificador de latentes no es un enfoque esperado). Se conoce que el modelo se evaluo sobre la pista fc04940 del corpus "ACE Music v1 Flash minted corpus", excluida del entrenamiento.

## Capacidades
- Codificacion de audio estereo a 48 kHz en latentes de 128 canales a 25 Hz.
- Inferencia en un unico forward pass, sin optimizacion por cancion.
- Reconstruccion de audio: el latente puede decodificarse con el decodificador Flash para recuperar la cancion.
- Generacion derivada: los latentes pueden alimentar el DiT de ACE Music para covers, remixes y continuaciones.
- Correccion del grave mediante el modulo bass patch durante la codificacion.
- Interfaz de linea de comandos: `python -m ms2_latent_encoder song.flac song.npy --weights ms2_latent_encoder.safetensors --decoder models/decoder`.
- Compatibilidad con el filtro Hissyfilter para reducir ruido o siseo tras la reconstruccion.

## Casos de uso
- Reconstruccion de canciones: codificar una pista con MS2 y decodificarla con el decodificador Flash obtiene una version reconstruida del audio; en la evaluacion sobre fc04940 se midio una SNR de forma de onda de 13.7 dB frente al audio del corpus.
- Covers y remixes: los latentes codificados se pueden enviar al DiT de ACE Music para reestilizar o transformar canciones existentes sin optimizacion por cancion.
- Continuaciones de pistas: codificar una cancion y alimentar el modelo generativo para prolongar la composicion a partir de su latente real.
- Experimentacion con la generacion musical: permite disponer de latentes de referencia para analizar el espacio latente del decodificador Flash y comparar con latentes generados.
- Integracion en tuberias de procesado de audio por lotes: con 40 s codificados en menos de un segundo en una RTX 3090, se pueden procesar catalogos completos de canciones para obtener representaciones latentes.
- Investigacion sobre codificacion y reconstruccion musical: el modelo sirve como sujeto de estudio para medir el error de cuantizacion del espacio latente y el efecto de modulos correctores como bass patch.

## Benchmarks y rendimiento
| Prueba | Resultado |
|---|---|
| Error cuadratico relativo del latente (fc04940, respecto al latente real) | 0.011 |
| Similitud coseno media por trama (fc04940) | 0.9946 |
| SNR de forma de onda tras decodificar el latente MS2 (fc04940) | 13.7 dB |
| SNR de forma de onda al decodificar el latente real con el mismo decodificador | 41.4 dB |
| Tiempo de codificacion | 40 s de audio en menos de 1 s en RTX 3090 |

Las medidas provienen de la pista fc04940 del corpus minted, excluida del entrenamiento y generada por ACE Music v1 Flash (por lo que su latente real es conocido). La diferencia entre 13.7 dB y 41.4 dB cuantifica la perdida introducida por el codificador MS2.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.3 GB, pero la codificacion carga ademas el decodificador Flash, cuyos requisitos no se detallan.
- GPU recomendadas: RTX 3090 es la GPU de referencia mencionada por el autor; se espera compatibilidad con otras GPU con capacidad suficiente, pero no se especifican modelos concretos.
- Cabida en GPU de consumo: si, con una RTX 3090 como referencia; no se indican otros modelos de consumo.
- Opciones de despliegue: paquete Python propio con modulo `ms2_latent_encoder`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un codificador de audio).
- Latencia y throughput: 40 s de audio en menos de 1 s en una RTX 3090, con el decodificador cargado para el bass patch.

## Comparativa con modelos similares
No se han encontrado modelos comparables en la informacion disponible. El MS2 Latent Encoder es especifico del espacio latente de ACE Music v1 Flash, por lo que otros codificadores de audio como EnCodec o DAC dejan de ser intercambiables y no se dispone de datos de comparacion.

## Limitaciones y advertencias
- Licencia: la licencia ACE Music v1 Flash Community restringe el uso a investigacion, aprendizaje y uso personal. El codigo (excepto los pesos) es Apache 2.0. No apto para uso comercial sin autorizacion expresa.
- Dependencia del ecosistema: para usarlo es necesario cargar el decodificador Flash y disponer del modelo ACE Music V1 Flash; el latente no es compatible con otros decodificadores.
- Calidad de reconstruccion: la SNR de 13.7 dB frente a los 41.4 dB del latente real refleja una perdida notable respecto a la reconstruccion ideal, aunque la similitud coseno por trama es alta (0.9946).
- Riesgo de artefactos de siseo: la propia model card propone el filtro Hissyfilter como paso opcional, lo que indica que la reconstruccion puede introducir ruido.
- Sin informacion sobre cuantizacion ni sobre despliegue fuera de PyTorch.
- Ausencia de datos de entrenamiento: no se publican el volumen de audio, la composicion del dataset ni las etapas de entrenamiento en la informacion disponible; el detalle remite a RECIPE.md.
- El modelo codifica audio estereo a 48 kHz; no se documenta el comportamiento con otras frecuencias de muestreo o canales.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mcnameface/ACE-Music-v1-Flash-MS2-Latent-Encoder
- Modelo base ACE Music V1 Flash: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Filtro Hissyfilter: https://huggingface.co/mcnameface/ACE-Music-v1-Flash-hissyfilter
- Corpus minted: https://huggingface.co/datasets/scragnog/ace-music-flash-minted-corpus
- Sitio ACE Music: https://acemusic.ai
- Licencia de pesos: https://huggingface.co/mcnameface/ACE-Music-v1-Flash-MS2-Latent-Encoder/blob/main/LICENSE-ACE-Music-v1-Flash
- Receta tecnica: RECIPE.md en el repositorio del modelo
- Ejemplos y fuentes: examples/README.md en el repositorio del modelo
