# KTrox/VoxNexus-ASR-zh-28M-v1-mnn

## Resumen

VoxNexus-ASR-zh-28M-v1-mnn es un espejo empaquetado de los pesos oficiales MNN de 8 bits del modelo de reconocimiento automatico del habla (ASR) VoxNexus-ASR-zh-28M-v1, desarrollado por el equipo VoxNexus y redistribuido por el usuario KTrox. Se trata de un modelo de transcripcion en streaming para mandarin, con arquitectura Zipformer2 (transducer de tipo streaming), disenado para ejecutarse exclusivamente en CPU con un consumo de memoria minimo. El repositorio no modifica los pesos: solo descomprime el archivo original en seis ficheros planos para facilitar la descarga por partes.

Su relevancia radica en el perfil de eficiencia extrema: 32,5 MiB de pesos mas 4,65 MiB de runtime MNN, con un pico de RAM de 84,4 MB en la evaluacion completa de FLEURS chino y de 110,8 MB en dictado real. Esto lo situa como una opcion viable para equipos con 8 GB de RAM o para ejecutar reconocimiento de voz en paralelo con cargas que consumen GPU, ya que no utiliza Metal ni CUDA. Con 28 millones de parametros, es un modelo de la categoria ultra-ligera, no un sustituto de modelos de 1,7B para precision maxima.

El modelo solo soporta chino mandarin. Su licencia es `voxnexus-asr-community-1.0`, que exige registro gratuito y mantiene la atribucion "Powered by VoxNexus" en despliegues comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 (transducer streaming, encoder-decoder-joiner) |
| Parametros totales | 28M (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (streaming por chunks de 60 ms) |
| Tipos de cuantizacion | 8 bits (MNN), pesos oficiales sin modificar |
| Idiomas soportados | chino mandarin unicamente (zh) |
| Licencia | voxnexus-asr-community-1.0 (other) |
| Formato de pesos | MNN (`encoder.mnn`, `decoder.mnn`, `joiner.mnn`) + `tokens.txt` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Zipformer2 en configuracion de transducer streaming, con tres componentes separados exportados a MNN: encoder, decoder y joiner. La inferencia se realiza con `sherpa-mnn` v0.1.1 usando `sample_rate=16000`, `feature_dim=80`, `decoding_method=modified_beam_search`, `max_active_paths=4`, `blank_penalty=0.6` y `num_threads=2`. El procesamiento es por chunks de streaming de 60 ms, lo que permite transcripcion incremental con baja latencia.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado mas alla de lo indicado en la model card. El modelo base es `voxnexusai/VoxNexus-ASR-zh-28M-v1`; este repositorio es un espejo sin cambios de pesos, por lo que toda la arquitectura y el entrenamiento corresponden al equipo VoxNexus.

## Capacidades

- Reconocimiento automatico del habla en streaming para chino mandarin, con salida incremental por chunks de 60 ms.
- Transcripcion de dictado de frases cortas y conversacion cotidiana en chino.
- Ejecucion exclusiva en CPU: no requiere GPU ni aceleracion Metal/CUDA.
- Baja latencia de finalizacion: 17,4 ms de mediana entre el fin del habla y el volcado final.
- Carga en frio de 32 ms y arranque practicamente instantaneo.
- Tasa de 0,0% de falsos disparos en silencio (sin alucinacion en tramos sin voz).
- No soporta inyeccion de hotwords ni sesgo personalizado de vocabulario.
- No soporta otros idiomas distintos del mandarin.
- No dispone de capacidades de vision, audio mas alla de ASR, tool calling ni razonamiento multi-paso.

## Casos de uso

- Entrada de voz siempre disponible en Macs de 8 GB: el modelo ocupa unos 100 MB en disco y menos de 111 MB de RAM en dictado real, por lo que puede permanecer cargado de forma permanente sin competir por memoria con el resto del sistema.
- Dictado de chat y frases cortas en chino: con 17,4 ms de latencia mediana de volcado final y chunks de 60 ms, la respuesta percibida es inmediata en pulsar-y-hablar, adecuada para mensajeria y asistentes de escritorio.
- Transcripcion concurrente con cargas de GPU: al usar solo CPU con 2 hilos, deja libre la GPU Metal para LLM locales, renders de video o compilaciones de Xcode, evitando contencion de memoria de video.
- Subtitulado en directo de contenido en mandarin en entornos sin GPU: el modo streaming permite generar texto incremental mientras se reproduce el audio, con bajo consumo de recursos en servidores modestos o dispositivos de borde.
- Procesamiento por lotes de audio chino en servidores de bajo coste: el reducido footprint permite ejecutar varias instancias en paralelo en una sola maquina sin acelerador, con un pico de 84,4 MB por instancia en FLEURS completo.
- Prototipado y evaluacion de pipelines ASR: al ser un espejo con pesos identicos y ficheros planos, facilita la verificacion byte a byte y la descarga reanudable en entornos de CI o clientes ligeros.
- Filtro de activacion por voz en silencio: la tasa de 0,0% de falsos positivos en silencio lo hace util para detectar si hay habla antes de invocar modelos mayores.

## Benchmarks y rendimiento

Datos publicados en la model card (Apple Silicon, MNN con 2 nucleos de CPU, 1.901 clips de audio):

| Metrica | VoxNexus-ASR-zh-28M-v1 (MNN CPU) | Nemotron-3.5-0.6B-8bit (MLX GPU) | Qwen3-0.6B-a8t4 (MLX GPU) | Qwen3-1.7B-TermFT-a8t8 (MLX GPU) |
|---|---:|---:|---:|---:|
| Huella en disco | 32,5 MiB (+4,65 MiB runtime) | 760 MB | 538 MB | 2,17 GB |
| Pico de RAM en FLEURS ZH | 84,4 MB | 1.440 MB | 2.831 MB (ref. 0.6B-4bit) | 3.251 MB |
| CER FLEURS ZH (945 clips) | 9,31% | 17,14% | 6,86% | 5,52% |
| WER FLEURS EN (647 clips) | 42,86% (no usable) | 7,97% | 4,71% | 3,00% |
| Precision en dictado real (171 clips) | 76,6% | 65,1% | 79,4% | 83,3% |
| Alucinacion en silencio | 0,0% | no disponible | 100% (sin filtro) | 0,0% |

Datos adicionales de la model card: 3,0% CER en benchmarks de mandarin limpio, 32 ms de carga en frio, 17,4 ms de latencia mediana de volcado final, 60,9 MB de RAM estatica y 110,8 MB de pico en dictado real. La tasa de acierto de terminologia tecnica en dictado real es del 45,3%.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo es exclusivamente CPU.
- RAM: 60,9 MB estaticos, 84,4 MB de pico en FLEURS ZH completo y 110,8 MB de pico en dictado real.
- Disco: 32,5 MiB de pesos mas 4,65 MiB de runtime MNN (unos 100 MB de huella total segun la model card).
- GPU recomendadas: ninguna; no usa GPU. Funciona en Apple Silicon y en CPU x86 sin acelerador.
- Cabe en cualquier equipo consumer, incluidos Macs de 8 GB y dispositivos de borde con poca memoria.
- Despliegue: runtime `sherpa-mnn` v0.1.1 con configuracion Zipformer2 streaming; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia: 32 ms de carga en frio y 17,4 ms de mediana de volcado final con chunks de 60 ms; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER FLEURS ZH | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VoxNexus-ASR-zh-28M-v1-mnn | 28M | no disponible (streaming) | 9,31% | zh | voxnexus-asr-community-1.0 | MNN / sherpa-mnn |
| Nemotron-3.5-0.6B-8bit | 0,6B | no disponible | 17,14% | multilingue | no disponible | MLX |
| Qwen3-0.6B-a8t4 | 0,6B | no disponible | 6,86% | multilingue | no disponible | MLX |
| Qwen3-1.7B-TermFT-a8t8 | 1,7B | no disponible | 5,52% | multilingue | no disponible | MLX |

El modelo de 28M ofrece mejor CER en chino que el Nemotron de 0,6B con una huella 17 veces menor, pero queda por detras de los Qwen3 de 0,6B y 1,7B en precision absoluta. Su ventaja es el coste computacional y la ausencia de contencion de GPU, no la precision maxima.

## Limitaciones y advertencias

- Solo reconoce chino mandarin: el WER en ingles FLEURS es del 42,86% con fallos de salida vacia, por lo que no es apto para ingles ni otros idiomas.
- Terminologia tecnica poco frecuente (siglas inglesas como MLX o nombres de modelos) tiende a transcribirse de forma fonetica erronea; la tasa de acierto de terminologia en dictado real es del 45,3%.
- No soporta inyeccion de hotwords ni sesgo de vocabulario personalizado.
- La autocorreccion hablada es debil: 16,0% frente al 32,0% de modelos de 0,6B.
- La puntuacion en chino mezcla ocasionalmente comas de ancho medio.
- Es un modelo de precision limitada: la model card lo describe como tier ultra-ligero complementario, no como sustituto de modelos de 1,7B.
- Riesgo de alucinacion bajo en silencio (0,0% de falsos disparos), pero no se documentan sesgos adicionales.
- Licencia `voxnexus-asr-community-1.0`: el uso comercial exige revisar los terminos, completar el registro gratuito en voxnexus.ai/community-license/register y mantener la atribucion "Powered by VoxNexus".
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado es 0,0 GB, lo que puede indicar que los ficheros no estan completamente subidos o indexados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KTrox/VoxNexus-ASR-zh-28M-v1-mnn
- Modelo base oficial: https://huggingface.co/voxnexusai/VoxNexus-ASR-zh-28M-v1
- Runtime de inferencia sherpa-mnn: https://github.com/voxnexusai/sherpa-mnn
- Registro de licencia comunitaria: https://voxnexus.ai/community-license/register
- Alternativa multilingue recomendada por el autor: https://huggingface.co/KTrox/Rumble-2-Flash-a8t8-mlx
- Alternativa de mayor precision recomendada por el autor: https://huggingface.co/KTrox/Qwen3-ASR-1.7B-TermFT-a8t8-mlx
