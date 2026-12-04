# ilsvls/gigaam-v4-adaptive-coreml

## Resumen

GigaAM-v4 Adaptive Core ML (FP16) es una conversión independiente a Core ML del modelo de reconocimiento automático de voz GigaAM-v4 RNN-T, desarrollado originalmente por el equipo ai-sage (Sber). La conversión la firma el usuario ilsvls y está pensada para ejecutarse de forma nativa en Apple Silicon aprovechando la Neural Engine a través del runtime nativo GigaAM del proyecto Dictate it. El modelo resuelve la transcripción de voz a texto en ruso e inglés manteniendo los pesos acústicos y el decodificador originales, sin reentrenamiento ni cuantización adicional de pesos.

La innovación principal de este paquete es la exposición de cuatro funciones estáticas de encoder Core ML con ventanas de contexto distintas (512, 1024, 2048 y 3072 frames mel), que el runtime selecciona de forma adaptativa según la segmentación consciente de pausas. Esto permite usar ventanas cortas para clips breves y ventanas largas para segmentos de hasta 30,72 segundos, compartiendo un único blob de pesos de encoder en FP16. El paquete portátil ocupa unos 499 MB y requiere macOS 15 o superior para la carga multifunción de Core ML.

Es relevante ahora porque demuestra un patrón de despliegue de ASR en dispositivos Apple con aceleración por Neural Engine (1511 operaciones preferidas en ANE y cero en CPU en los grafos probados), y porque mejora marginalmente el WER respecto al paquete Core ML de ventana fija anterior en varias de las muestras evaluadas. No obstante, es una conversión experimental con validación limitada a un único equipo (Apple M3 Pro, 18 GiB) y sin cualificación en otras plataformas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer) con encoder Zapformer, exportado a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512, 1024, 2048 y 3072 frames mel (5,12 s, 10,24 s, 20,48 s y 30,72 s); segmento máximo de habla 29,9 s |
| Tipos de cuantizacion | FP16 (sin cuantizacion adicional de pesos) |
| Idiomas soportados | ruso (ru) e inglés (en) |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | Core ML (paquete multifunción con blob de pesos compartido), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es GigaAM-v4, un sistema de reconocimiento de voz end-to-end con arquitectura RNN-T (transducer) cuyo encoder sigue el diseño Zapformer. Esta conversión no reentrena ni modifica los pesos: reutiliza el checkpoint original fijado en una revisión concreta y exporta grafos estáticos con PyTorch 2.15.0 y Core ML Tools 9.0, empaquetando después varias funciones de encoder que comparten un único blob de pesos FP16. El decodificador y los pesos acústicos son los del modelo original.

La aportación técnica de la conversión es el empaquetado multifunción de Core ML: cuatro grafos estáticos de encoder con distinto número máximo de frames mel, seleccionados por el runtime según la segmentación consciente de pausas. El runtime elige la ventana más corta adecuada y compila y precalienta los perfiles compartidos durante la preparación del modelo (unos 41 s en la máquina de prueba, no latencia de inferencia en caliente). No se documentan en la información disponible los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), por lo que no se pueden detallar aquí.

## Capacidades

- Reconocimiento automático de voz (ASR) en ruso e inglés, con selección de idioma por petición o automática según la política del runtime.
- Salida de transcripción en texto, transcripción cruda y marcas de tiempo por palabra (word timing) acotadas y monótonas.
- Segmentación consciente de pausas con ventana adaptativa, lo que permite procesar clips cortos y segmentos de hasta 29,9 s con el perfil adecuado.
- Ejecución acelerada en Neural Engine de Apple Silicon mediante Core ML, con fallback nativo a CPU verificado en una prueba de humo de cuatro peticiones.
- No soporta tool calling, function calling, razonamiento multi-paso, visión ni audio más allá del propio ASR; es un modelo especializado en transcripción.

## Casos de uso

- Dictado por voz en aplicaciones macOS nativas: el paquete está diseñado para el runtime nativo GigaAM de Dictate it y permite transcribir habla en tiempo casi real en Apple Silicon aprovechando la Neural Engine, con selección automática de ventana según la duración del segmento.
- Transcripción de reuniones en ruso: la validación incluye cinco reuniones naturales en ruso con un WER del 15,66 % en el paquete adaptativo, por lo que es adecuado para actas y resúmenes posteriores en entornos de oficina con hardware Apple.
- Subtitulado y alineación temporal: la salida incluye marcas de tiempo por palabra acotadas y monótonas, útiles para generar subtítulos sincronizados o para indexar audio por palabra.
- Procesamiento por lotes de clips cortos: los 163 clips cortos en ruso dieron un WER del 13,33 % idéntico al paquete de ventana fija, con salidas de texto, transcripción cruda y tiempos de palabra exactamente coincidentes, lo que lo hace fiable para pipelines de clips breves.
- Transcripción bilingüe ruso-inglés: al soportar ambos idiomas con selección por petición, sirve para contenidos mixtos o para usuarios que alternan idiomas, aunque la validación en inglés se limita a 24 muestras FLEURS.
- Prototipado de ASR en dispositivo sin nube: al ser un paquete Core ML de ~499 MB con licencia MIT, permite experimentar con reconocimiento de voz local en Mac sin depender de servicios externos, siempre que se acepte que solo está cualificado en macOS 15+ y Apple Silicon.

## Benchmarks y rendimiento

Resultados de WER publicados por el autor sobre 300 grabaciones idénticas RU/EN frente al paquete Core ML FP16 de ventana fija de 1024 frames. El WER ignora puntuación y mayúsculas y normaliza la ё rusa; son muestras pequeñas, no rankings universales.

| Corpus | WER v4 fija | WER v4 adaptativa |
|---|---:|---:|
| 163 clips cortos en ruso | 13,33 % | 13,33 % |
| 84 clips medios en ruso | 4,39 % | 3,90 % |
| 24 FLEURS en ruso | 5,11 % | 4,44 % |
| 24 FLEURS en inglés | 5,88 % | 5,31 % |
| Cinco reuniones naturales en ruso | 16,15 % | 15,66 % |
| Los 300 clips comunes | 12,21 % | 11,76 % |

Rendimiento de encoder en una prueba sintética emparejada (20 predicciones alternas, 464 frames mel válidos): el grafo fijo de 1024 frames dio una mediana de 13,15 ms frente a 9,20 ms del grafo adaptativo de 512 frames, con tensor de salida válido idéntico. En ejecuciones secuenciales con carga de fondo variable, la mediana de WAV a JSON nativo pasó de 18,2 ms a 13,4 ms. El autor advierte que estas cifras no son latencia de inserción de micrófono en vivo ni una medición de energía o RAM a nivel de dispositivo.

## Requisitos de hardware

- VRAM/RAM estimada: el paquete portátil ocupa 499.383.624 bytes (~499 MB); los modelos compilados y las cachés del dispositivo ocupan almacenamiento adicional no cuantificado en la información disponible.
- GPU/SoC recomendados: Apple Silicon con Neural Engine. Probado en Apple M3 Pro con 18 GiB; MLComputePlan reporta 1511 operaciones preferidas en ANE y cero preferidas en CPU en los grafos corto y largo probados.
- ¿Cabe en GPU de consumo? Está orientado exclusivamente a Apple Silicon; no se ha cualificado en GPUs NVIDIA ni AMD, ni en iOS, Windows, Linux o Android.
- Opciones de despliegue: runtime nativo GigaAM Core ML (comando `gigaam-runtime` con `--prepare` y entrada JSON). No es un checkpoint de Transformers autónomo, por lo que no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de encoder de 9,20 ms (grafo de 512 frames) y 13,15 ms (grafo de 1024 frames) en la prueba sintética; WAV a JSON nativo de 13,4 ms de mediana en ejecuciones secuenciales. La preparación inicial de Core ML tarda unos 41 s en la máquina de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM-v4 Adaptive Core ML (este) | no disponible | 512–3072 frames mel (5,12–30,72 s) | ru, en | MIT | Core ML, Apple Silicon |
| GigaAM-v4 Core ML de ventana fija (ilsvls) | no disponible | 1024 frames mel (10,24 s) | ru, en | MIT | Core ML, Apple Silicon |
| GigaAM-v4 original (ai-sage) | no disponible | no disponible | ru, en | MIT | PyTorch / Transformers |

La comparativa se limita a las variantes del mismo modelo base porque la información disponible no incluye datos de otros sistemas ASR comparables (Whisper, etc.). Frente al paquete Core ML de ventana fija, este adaptativo mejora el WER agregado del 12,21 % al 11,76 % y reduce la mediana de encoder de 13,15 ms a 9,20 ms en clips cortos, a costa de un paquete ~1,6 MB mayor y de requerir macOS 15+.

## Limitaciones y advertencias

- Validación muy limitada: solo se probó en un Apple M3 Pro con 18 GiB; otras Macs, iOS, Windows, Linux y Android no han sido cualificados.
- Muestras de evaluación pequeñas (163 clips cortos, 84 medios, 24 FLEURS por idioma, cinco reuniones), por lo que los WER no deben interpretarse como rankings universales.
- No es un checkpoint de Transformers autónomo: requiere el runtime nativo GigaAM Core ML y mantener todo el directorio junto; no funciona con pipelines estándar de Hugging Face.
- La salida de contexto largo puede diferir de la del paquete fijo debido a la segmentación; los tiempos finales léxicos dependen del runtime anfitrión.
- Una corrección experimental de puntuación y tiempos fue probada pero no se incluye en el paquete de pesos.
- Riesgo de alucinación y sesgos del modelo base no documentados en la información disponible; al ser una conversión, hereda cualquier sesgo del GigaAM-v4 original.
- Licencia MIT heredada del modelo base, con LICENSE original preservada; es una conversión independiente, no una release oficial de ai-sage.
- Solo dos idiomas (ruso e inglés); no hay soporte de otras lenguas ni de traducción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilsvls/gigaam-v4-adaptive-coreml
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Revisión fijada del modelo base: https://huggingface.co/ai-sage/GigaAM-v4/tree/9fe3ebf50c9e0cce5eed60d546938632238b6a96
- Paquete Core ML de ventana fija previo: https://huggingface.co/ilsvls/gigaam-v4-coreml
- Revisión fijada del paquete previo: https://huggingface.co/ilsvls/gigaam-v4-coreml/tree/d511f5da398d991b3464fa60fd15f70636bacf83
