# Audio8/Audio8-TTS-Preview-0.6b

## Resumen

Audio8 TTS Preview 0.6B es un modelo de síntesis de voz (text-to-speech) multilingüe de 601.159.424 parámetros desarrollado por Audio8 (Edge0). Su característica principal es el clonado de voz zero-shot: basta con un audio de referencia y su transcripción exacta para generar nuevas locuciones con esa identidad vocal, sin necesidad de reentrenamiento. El modelo se publica como preview, con cobertura de idiomas intencionalmente limitada a 11 lenguas (cantonés, chino, neerlandés, inglés, francés, alemán, italiano, japonés, coreano, polaco y español).

Técnicamente emplea una arquitectura DualAR inspirada en Fish Audio S2 Pro, con un transformer autorregresivo lento que predice un token semántico por frame de audio y un transformer autorregresivo rápido que predice los codebooks del códec condicionado en el estado oculto del lento. Incluye un códec neuronal de audio a 44,1 kHz (2.048 muestras por frame, ~21,5 frames/s) empaquetado en el mismo repositorio, de modo que no hace falta descargar un checkpoint de códec aparte.

Su relevancia actual radica en la combinación de tamaño compacto (0,6B, repo de 2,6 GB), licencia Apache 2.0 y una variante ONNX INT4 que ronda 1 GiB de memoria tras la carga en CPU, lo que lo hace desplegable en portátiles y entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DualAR (transformer autorregresivo lento + autorregresivo rápido) con códec neuronal de audio |
| Parametros totales | 601.159.424 (excluyendo el códec) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 2.048 posiciones empaquetadas de texto/audio |
| Tipos de cuantizacion | Variante ONNX INT4 (pesos slow/fast AR en weight-only INT4; activaciones, KV cache y códec en FP16); bfloat16/float32 en PyTorch |
| Idiomas soportados | 11: cantonés (yue), chino (zh), neerlandés (nl), inglés (en), francés (fr), alemán (de), italiano (it), japonés (ja), coreano (ko), polaco (pl), español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers con código remoto); ONNX INT4 en repositorio separado |
| Capas slow AR | 24 capas, ancho 896, 14 cabezas de atención, 2 cabezas KV |
| Capas fast AR | 4 capas, ancho 896, 14 cabezas de atención, 2 cabezas KV |
| Tokens acústicos | 10 codebooks, 4.096 entradas por codebook |
| Códec | 44,1 kHz, 2.048 muestras por frame (~21,5 frames/s) |
| Tamaño del repositorio | 2,6 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema DualAR en dos etapas de predicción autorregresiva. El transformer lento (24 capas, ancho 896, 14 cabezas de atención y 2 cabezas KV) genera un token semántico por cada frame de audio. El transformer rápido (4 capas, misma anchura y configuración de atención) predice los 10 codebooks del códec para ese frame, condicionado en el estado oculto producido por el lento y en los codebooks ya generados. Esta separación reduce el coste computacional frente a predecir todos los codebooks con un único modelo grande.

El códec neuronal a 44,1 kHz está integrado en el checkpoint y cubre tanto la codificación del audio de referencia (para el clonado de voz) como la decodificación a forma de onda, con 2.048 muestras por frame de modelo. La ventana de contexto admite hasta 2.048 posiciones empaquetadas de texto y audio, lo que condiciona la duración máxima de las locuciones y del audio de referencia.

No se han publicado en la información disponible detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generación de voz multilingüe en 11 idiomas: cantonés, chino, neerlandés, inglés, francés, alemán, italiano, japonés, coreano, polaco y español.
- Clonado de voz zero-shot: a partir de un audio de referencia más su transcripción exacta, sintetiza nuevas frases con la identidad vocal del hablante.
- Generación sin referencia: si se omiten `reference_audio` y `reference_text`, produce voz sin clonado.
- Salida a 44,1 kHz mediante el códec neuronal integrado.
- Control de muestreo en la generación (`temperature`, `top_p`, `top_k`, `do_sample`), con valores de ejemplo 0,8 / 0,95 / 50 en la model card.
- Soporte de procesador y batching vía `AutoProcessor` y `AutoModel` de Transformers con `trust_remote_code=True`.
- Inferencia en CPU mediante la variante ONNX INT4, con flujo de trabajo completo: CLI, servicio web y HTTP, PCM en streaming y registro de voces.
- No se mencionan capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada como transcripción (ASR) ni modo de etiquetas think.

## Casos de uso

- Atención al cliente automatizada: generación de respuestas habladas en español o inglés con una voz corporativa fija, registrando una única muestra de referencia y reutilizándola en todas las llamadas; el códec a 44,1 kHz da calidad suficiente para telefonía y VoIP.
- Audiolibros y narración de contenidos: clonado de la voz de un narrador concreto a partir de un fragmento de referencia, para producir capítulos largos troceados en segmentos que respeten la ventana de 2.048 posiciones.
- Doblaje y localización de vídeo: síntesis en los 11 idiomas soportados manteniendo una voz consistente entre idiomas cuando se dispone de referencias adecuadas; útil para prototipado rápido antes de doblaje profesional.
- Asistentes de voz embebidos en dispositivos sin GPU: la variante ONNX INT4 (~1 GiB tras la carga en CPU, sin dependencias de PyTorch ni Transformers) permite integrar TTS en portátiles, mini-PC o dispositivos de borde.
- Accesibilidad: lectura en voz alta de contenido textual con una voz personalizada para usuarios con dificultades de visión, desplegando el modelo en local para evitar enviar texto a servicios externos.
- Generación de material educativo y e-learning: producción de pistas de audio multilingües para cursos, con voces diferenciadas por personaje mediante varios audios de referencia.
- Servicios HTTP de TTS con streaming: la variante ONNX INT4 incluye servidor HTTP y PCM en streaming, adecuada para integrarse en aplicaciones web que necesitan baja latencia de primer byte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en PyTorch: no disponible de forma explícita en la información proporcionada. Como referencia de orden de magnitud, el checkpoint tiene 601 millones de parámetros y el repositorio ocupa 2,6 GB; en bfloat16 los pesos rondan 1,2 GB, a lo que hay que sumar el códec y las cachés KV.
- GPU recomendadas: no se especifican modelos concretos. La model card indica que se recomienda una GPU con soporte CUDA y Python 3.10 o superior.
- Cabe en GPU de consumo: no se confirma en la información disponible; el tamaño de pesos en bfloat16 es compatible con GPUs de consumo de gama media-alta, pero no hay datos oficiales de VRAM pico.
- Despliegue en CPU: variante ONNX INT4 con ONNX Runtime `CPUExecutionProvider`, sin CUDA. En la configuración probada con Apple M2 consume aproximadamente 1 GiB tras la carga. Incluye CLI, servicio web y HTTP, streaming PCM y registro de voces.
- Despliegue en GPU: Transformers con `trust_remote_code=True` (torch >= 2.5.0, torchaudio >= 2.5.0, transformers >= 4.57.0 y < 5, soundfile >= 0.12, safetensors >= 0.4). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos competidores que permitan una comparativa cuantitativa fiable. La única referencia explícita de la model card es que la arquitectura DualAR está inspirada en Fish Audio S2 Pro, sin ofrecer cifras comparativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Audio8 TTS Preview 0.6B | 601.159.424 | 2.048 posiciones | Apache 2.0 | Hugging Face (safetensors y ONNX INT4) |
| Fish Audio S2 Pro | No disponible | No disponible | No disponible | No disponible |
| Alternativas adicionales | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Estado preview: la cobertura de idiomas está limitada intencionalmente a 11 lenguas; la model card indica que la cobertura multilingüe más amplia y los dialectos chinos están planificados para versiones futuras.
- El clonado de voz exige que la transcripción de referencia coincida exactamente con el contenido hablado en el audio de referencia; una transcripción incorrecta degrada el resultado.
- Ventana de contexto de hasta 2.048 posiciones empaquetadas de texto/audio, lo que limita la duración de las locuciones y del audio de referencia en una sola pasada.
- Requiere `trust_remote_code=True`: el modelo usa código personalizado de Transformers, por lo que conviene revisar los archivos del repositorio antes de cargarlo.
- Riesgo de uso indebido del clonado de voz: la licencia Apache 2.0 no impone restricciones de uso, por lo que la responsabilidad sobre consentimiento y suplantación recae en el desplegador.
- No se han publicado datos sobre sesgos del modelo, tasas de alucinación o calidad por idioma.
- No se han publicado detalles de entrenamiento (datos, composición, alineación), lo que dificulta evaluar riesgos de generalización.
- En la variante ONNX INT4 los pesos slow/fast AR están cuantizados a INT4, lo que puede introducir degradación de calidad respecto a la versión en bfloat16; no se han publicado métricas comparativas.
- No se documentan integraciones con servidores de inferencia de alto rendimiento (vLLM, TGI) ni con formatos GGUF/Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Audio8/Audio8-TTS-Preview-0.6b
- Variante ONNX INT4: https://huggingface.co/Audio8/Audio8-TTS-Preview-0.6B-ONNX-INT4
- Repositorio GitHub: https://github.com/Audio8-AI/Audio8_TTS
- Demo en vivo: https://edge0-ai.github.io/Audio8_TTS/preview-0.6b/
- Web de Edge0: https://edge0.ai/
- Licencia en el repositorio: https://github.com/Edge0-AI/Audio8_TTS/blob/master/LICENSE
- Proyecto de referencia Fish Audio S2 Pro: https://github.com/fishaudio/fish-speech
