# kai990423/MOSS-Audio-Tokenizer-Nano-ONNX

## Resumen

MOSS-Audio-Tokenizer-Nano-ONNX es la exportación a ONNX del tokenizador de audio neuronal MOSS-Audio-Tokenizer-Nano, desarrollado por OpenMOSS Team y redistribuido en este repositorio por el usuario kai990423. Se trata de un códec neuronal de audio de aproximadamente 20 millones de parámetros que convierte formas de onda en códigos discretos y viceversa, pensado como columna vertebral ligera del sistema de síntesis de voz MOSS-TTS-Nano.

El modelo trabaja con audio a 48 kHz en estéreo, una tasa de tokens de 12,5 Hz y 16 codebooks RVQ, lo que permite reconstrucción de alta fidelidad con un coste de inferencia reducido. La variante ONNX está orientada a despliegue sin PyTorch, tanto en CPU local mediante `onnxruntime` como en navegador mediante `onnxruntime-web`, lo que la hace relevante para pipelines de audio en el borde y aplicaciones web.

El repositorio ocupa aproximadamente 0,1 GB e incluye grafos separados para codificación, decodificación completa y decodificación incremental en streaming. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Códec neuronal de audio con cuantización residual vectorial (RVQ); grafos ONNX de codificador y decodificador |
| Parametros totales | Aproximadamente 20M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de audio; tasa de tokens de 12,5 Hz, 16 codebooks RVQ) |
| Tipos de cuantizacion | No disponible (exportación ONNX; no se detallan precisiones de pesos) |
| Idiomas soportados | No disponibles (modelo de audio independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`.onnx` + `.data`) |

## Arquitectura y entrenamiento

MOSS-Audio-Tokenizer-Nano es un códec neuronal de audio que sigue el interfaz unificado de tokens de audio de la familia MOSS-TTS. Codifica audio a 48 kHz y estéreo en una representación discreta con tasa de 12,5 Hz y 16 codebooks RVQ, y la reconstruye con alta fidelidad perceptiva en varios regímenes de bitrate. La variante Nano reduce el tamaño a unos 20M de parámetros para abaratar la inferencia en CPU y navegador.

La exportación ONNX separa el modelo en cuatro grafos: `moss_audio_tokenizer_encode.onnx` (forma de onda a códigos discretos), `moss_audio_tokenizer_decode_full.onnx` (decodificación completa), `moss_audio_tokenizer_decode_step.onnx` (paso de decodificación incremental para streaming) y los ficheros de pesos externos compartidos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Codificación de audio a 48 kHz en estéreo a códigos discretos con 16 codebooks RVQ y tasa de 12,5 Hz.
- Decodificación de códigos discretos a forma de onda con reconstrucción de alta fidelidad perceptiva.
- Decodificación incremental en streaming mediante el grafo `decode_step`.
- Inferencia sin PyTorch en CPU con `onnxruntime` y en navegador con `onnxruntime-web`.
- Integración como codificador y decodificador de audio complementario para MOSS-TTS-Nano-100M-ONNX.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión: es un componente de audio, no un modelo de lenguaje.
- No se documenta soporte de tool calling ni de agentes.

## Casos de uso

- Síntesis de voz en navegador: el tokenizador se usa junto con MOSS-TTS-Nano-100M-ONNX para convertir códigos de audio generados por el modelo TTS en forma de onda directamente en el cliente, sin servidor y sin PyTorch.
- Asistentes de voz en el borde: despliegue en CPU local con `onnxruntime` para codificar y decodificar audio en dispositivos con recursos limitados, aprovechando el tamaño de ~20M de parámetros y el repositorio de 0,1 GB.
- Streaming de audio de baja latencia: el grafo `decode_step` permite decodificación incremental, adecuada para reproducir audio a medida que se generan los tokens en una pipeline de TTS.
- Compresión de audio para transmisión: la tasa de 12,5 Hz con 16 codebooks RVQ reduce el ancho de banda necesario para transportar voz entre cliente y servidor.
- Pipelines de investigación en modelos de audio fundacionales: el tokenizador sirve como representación discreta de audio para entrenar o evaluar modelos de audio, dado que la familia MOSS-Audio-Tokenizer está diseñada para escalar hacia modelos fundacionales de audio.
- Integración en aplicaciones web sin dependencias nativas: al usar `onnxruntime-web`, se puede incorporar codificación y decodificación de audio en una aplicación web sin instalar librerías de audio nativas.
- Prototipado de códecs neuronales: los grafos separados de encode, decode full y decode step facilitan experimentar con distintas estrategias de decodificación y bitrate.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del modelo (~20M de parámetros) y el repositorio de 0,1 GB sugieren que cabe holgadamente en memoria de CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el despliegue objetivo es CPU con `onnxruntime` y navegador con `onnxruntime-web`, por lo que no requiere GPU.
- Cabe en GPU consumer: sí, por tamaño; no se documentan requisitos específicos.
- Opciones de despliegue: `onnxruntime` (CPU local) y `onnxruntime-web` (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un códec de audio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia dentro de la propia familia, el repositorio se complementa con MOSS-TTS-Nano-100M-ONNX (modelo TTS de 100M de parámetros en ONNX) y con las versiones PyTorch MOSS-Audio-Tokenizer-Nano y MOSS-TTS-Nano.

| Modelo | Parametros | Formato | Licencia | Uso |
|---|---|---|---|---|
| MOSS-Audio-Tokenizer-Nano-ONNX | ~20M | ONNX | Apache 2.0 | Códec de audio sin PyTorch |
| MOSS-Audio-Tokenizer-Nano | ~20M | PyTorch | No disponible | Códec de audio con PyTorch |
| MOSS-TTS-Nano-100M-ONNX | ~100M | ONNX | No disponible | Modelo TTS complementario |

## Limitaciones y advertencias

- Es un componente de audio (códec/tokenizador), no un modelo de lenguaje: no genera texto, razonamiento ni código.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un códec, el riesgo principal es la pérdida de fidelidad en la reconstrucción, no la alucinación semántica.
- No se especifican idiomas soportados; el modelo opera sobre audio y no depende del idioma, pero no hay datos que lo confirmen.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos de los modelos complementarios de la familia MOSS-TTS antes de un despliegue en producción.
- No se detallan precisiones de cuantización ni requisitos de memoria exactos; el rendimiento real en CPU y navegador no está documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y está redistribuido por un usuario distinto de OpenMOSS Team; para producción se recomienda usar los repositorios oficiales de OpenMOSS.
- El comando de descarga de la model card apunta a `OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX`, no al repositorio `kai990423` consultado; verificar la fuente antes de integrar.

## Enlaces

- Repositorio consultado: https://huggingface.co/kai990423/MOSS-Audio-Tokenizer-Nano-ONNX
- Repositorio oficial ONNX (referenciado en la model card): https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX
- Pesos PyTorch del tokenizador: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano
- Modelo TTS complementario en ONNX: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano-100M-ONNX
- Pesos PyTorch de MOSS-TTS-Nano: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano
- Código de MOSS-TTS-Nano: https://github.com/OpenMOSS/MOSS-TTS-Nano
- Código de MOSS-Audio-Tokenizer: https://github.com/OpenMOSS/MOSS-Audio-Tokenizer
- Technical report MOSS-TTS (arXiv 2603.18090): https://arxiv.org/abs/2603.18090
- Paper MOSS-Audio-Tokenizer (arXiv 2602.10934): https://arxiv.org/abs/2602.10934
