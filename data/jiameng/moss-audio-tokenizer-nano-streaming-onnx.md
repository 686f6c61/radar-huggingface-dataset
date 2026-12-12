# jiameng/moss-audio-tokenizer-nano-streaming-onnx

## Resumen

MOSS-Audio-Tokenizer-Nano es un tokenizador neuronal de audio (neural codec) desarrollado por el equipo OpenMOSS, presentado en el articulo arXiv 2602.10934 "MOSS-Audio-Tokenizer: Scaling Audio Tokenizers for Future Audio Foundation Models". Convierte audio en secuencias discretas de tokens y las reconstruye, sirviendo como componente de codificacion para modelos fundacionales de audio. Esta ficha concreta, publicada por el usuario jiameng, es una conversion derivada del modelo original a grafos ONNX orientados a streaming.

La relevancia de esta version reside en su formato: dos grafos ONNX (`encoder_step.onnx` y `decoder_step.onnx`) que procesan el audio por pasos incrementales manteniendo caches de atencion como estado, lo que permite inferencia en tiempo real y en el navegador mediante onnxruntime. Ademas, el decodificador acepta el parametro `codebooks` para elegir cuantos de los 16 codebooks residuales se usan, ajustando el bitrate de reconstruccion.

El repositorio pesa aproximadamente 0,1 GB, con pesos almacenados en precision de 16 bits que se reconvierten a 32 bits al cargar los grafos, de modo que la aritmetica sigue siendo de 32 bits. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador neuronal de audio (encoder/decoder con atencion y caches de estado), exportado a grafos ONNX de streaming |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por pasos de pocos frames con caches de atencion) |
| Tipos de cuantizacion | Pesos en 16 bits (float16) almacenados; conversion a float32 al cargar; decodificacion con subconjunto de codebooks (16 codebooks ~2 kbps, 4 codebooks ~0,5 kbps) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder_step.onnx`, `decoder_step.onnx`) con metadatos en `meta.json` |

## Arquitectura y entrenamiento

El modelo base es un tokenizador de audio con arquitectura de encoder y decoder, probablemente basada en atencion, que transforma la senal de audio en un conjunto de 16 codebooks residuales. La naturaleza residual de los codebooks implica que los primeros capturan la informacion mas gruesa y los posteriores refinan el detalle, lo que permite truncar la decodificacion para obtener versiones de menor bitrate.

La version ONNX reorganiza el modelo en dos grafos incrementales: cada llamada avanza el encoder o el decoder unos pocos frames para cualquier numero de streams, recibiendo y devolviendo las caches de atencion de cada stream. Esto habilita procesamiento por lotes de multiples flujos con estado independiente y permite que distintos streams del mismo lote usen numeros de codebooks diferentes. No se dispone en la informacion proporcionada de detalles sobre volumen de datos de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Tokenizacion de audio a secuencias discretas de tokens (encoder) y reconstruccion de audio a partir de tokens (decoder).
- Procesamiento en streaming: avance incremental por frames manteniendo caches de atencion como estado.
- Soporte de multiples streams en un mismo lote, cada uno con su propio estado de cache.
- Decodificacion con bitrate ajustable mediante el numero de codebooks empleados (hasta 16 codebooks, aproximadamente 2 kbps; con 4 codebooks, aproximadamente 0,5 kbps).
- Ejecucion en navegador mediante onnxruntime, gracias al formato ONNX y al reducido tamano del repositorio.
- Extraccion de caracteristicas de audio (pipeline `feature-extraction`).
- No se documentan capacidades de generacion de texto, vision, tool calling ni razonamiento multi-paso, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Codec de audio en el navegador: los grafos ONNX pueden cargarse con onnxruntime web para codificar y decodificar audio en tiempo real sin backend, util en aplicaciones de voz sobre WebRTC o editores de audio web.
- Preprocesamiento para modelos fundacionales de audio: convertir audio en tokens discretos que alimenten un modelo generativo de audio o de habla, usando el encoder en streaming.
- Transmision de voz de bajo bitrate: seleccionar 4 codebooks para transmitir a aproximadamente 0,5 kbps en escenarios de ancho de banda limitado, con la opcion de subir a 16 codebooks cuando la red lo permita.
- Procesamiento por lotes de multiples llamadas: al aceptar varios streams con caches independientes, un servidor puede tokenizar varias conversaciones simultaneas en una sola pasada.
- Compresion y almacenamiento de audio: guardar la representacion tokenizada en lugar de la forma de onda, reconstruyendo con el decoder cuando sea necesario.
- Sistemas de agentes de voz en el borde: integrar el tokenizador en dispositivos con recursos limitados o en el cliente, reduciendo la carga del servidor y la latencia de ida y vuelta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio ocupa aproximadamente 0,1 GB, por lo que la huella de memoria es muy reducida en comparacion con modelos de lenguaje.
- GPU recomendadas: no disponibles; al ser ONNX, puede ejecutarse en CPU y en GPU compatibles con onnxruntime (CUDA, DirectML, WebGPU en navegador).
- Cabe en GPU de consumo: si, con margen amplio dado el reducido tamano del repositorio, aunque no se especifican requisitos minimos.
- Opciones de despliegue: onnxruntime (Python, C++, web), con soporte de ejecucion en navegador; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el diseno por pasos con caches esta orientado a baja latencia en streaming, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros tokenizadores de audio comparables (parametros, contexto, rendimiento) para establecer una comparativa fiable. Los unicos elementos de referencia son el modelo base `OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano` (formato PyTorch original) y esta version ONNX derivada, que se diferencian por el formato de pesos y el soporte de streaming, no por su calidad de codificacion.

## Limitaciones y advertencias

- Es un tokenizador de audio, no un modelo generativo: no produce texto ni responde a instrucciones.
- La decodificacion con menos codebooks reduce el bitrate pero degrada la calidad de la reconstruccion; el equilibrio calidad/bitrate debe validarse por caso de uso.
- Los pesos se almacenan en 16 bits; aunque la aritmetica se realiza en 32 bits al cargar, puede existir una diferencia numerica minima respecto al modelo original en PyTorch.
- No se documentan sesgos, pero al ser un codec de audio puede heredar sesgos del dataset de entrenamiento del modelo base, no detallado aqui.
- No se especifican idiomas soportados ni cobertura linguistica.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribucion al equipo OpenMOSS y a los cambios realizados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validacion por la comunidad es inexistente.
- No se aportan garantias de estabilidad de la API de los grafos ni de compatibilidad con versiones concretas de onnxruntime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jiameng/moss-audio-tokenizer-nano-streaming-onnx
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano
- Articulo: https://arxiv.org/abs/2602.10934
