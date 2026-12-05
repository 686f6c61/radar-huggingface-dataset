# eustlb/Liquid-Codec

## Resumen

LiquidCodec es un codec de audio compacto y orientado a streaming desarrollado por Liquid AI. Comprime voz en tokens discretos y los reconstruye de vuelta a audio, actuando como el tokenizador de audio que da soporte a los modelos LFM3-Audio-2B y LFM3-Omni-2B. Con aproximadamente 74 millones de parametros, no es un modelo generativo de texto sino un componente de infraestructura para pipelines de voz: convierte formas de onda en secuencias de tokens que un modelo de lenguaje puede predecir y viceversa.

Su relevancia actual reside en que resuelve el cuello de botella de la prediccion secuencial en codecs neuronales. Gracias a su cuantizacion escalar finita agrupada (GFSQ), los codebooks no tienen dependencias secuenciales, lo que permite a los modelos de voz predecir todos los codebooks de una trama en paralelo. Ademas, esta disenado para ejecutarse en el borde: su decoder puede cuantizarse en Q4_0 con una huella 3,5 veces menor y una perdida de calidad minima, y en FP32 sobre un solo hilo de CPU de un Apple M4 Max codifica a unas 361 veces tiempo real y decodifica a unas 87 veces tiempo real.

La arquitectura combina un encoder y un decoder LFM3 simetricos y plenamente causales, lo que habilita el procesamiento en streaming con latencia acotada. El modelo se distribuye en formato safetensors a traves de la libreria transformers y esta etiquetado para seis idiomas (ingles, chino, aleman, frances, japones y coreano), aunque la model card no detalla la cobertura efectiva por idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder y decoder LFM3 simetricos y plenamente causales con cuantizacion escalar finita agrupada (GFSQ) |
| Parametros totales | ~74M (73.559.090 segun safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32; Q4_0 para el decoder mediante entrenamiento consciente de cuantizacion |
| Idiomas soportados | Ingles, chino, aleman, frances, japones, coreano (segun etiquetas) |
| Licencia | LFM1.0 (lfm1.0, marcada como "other") |
| Formato de pesos | Safetensors |
| Tamano del repositorio | 0,3 GB |
| Pipeline | feature-extraction |
| Libreria | transformers (requiere codigo custom) |

## Arquitectura y entrenamiento

LiquidCodec emplea una arquitectura simetrica con un encoder y un decoder basados en LFM3, ambos plenamente causales. Esta causalidad total es lo que permite el procesamiento en streaming: cada trama se procesa sin depender de tramas futuras. El corazon del diseno es la cuantizacion escalar finita agrupada (GFSQ), que genera codebooks sin dependencias secuenciales entre si. En la practica, esto significa que un modelo de lenguaje de voz puede predecir de forma paralela todos los codebooks correspondientes a una misma trama, en lugar de tener que predecirlos uno tras otro como ocurre en codecs con cuantizacion residual.

El modelo incorpora ademas entrenamiento consciente de cuantizacion (quantization-aware training) exclusivamente en el decoder, lo que permite ejecutar dicho decoder en Q4_0 con una reduccion de huella de 3,5 veces y una perdida de calidad minima. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, por lo que estos datos deben considerarse no disponibles.

## Capacidades

- Compresion de voz a tokens discretos y reconstruccion de audio a partir de dichos tokens (codec neuronal completo).
- Codificacion y decodificacion en streaming gracias a su arquitectura plenamente causal.
- Prediccion paralela de codebooks por trama, habilitada por GFSQ sin dependencias secuenciales.
- Alta fidelidad de reconstruccion: la model card reporta el mejor ViSQOL y la menor distancia mel entre los codecs comparados en ocho conjuntos de prueba.
- Generacion de voz mejorada: en experimentos de TTS emparejados, los modelos entrenados con tokens de LiquidCodec alcanzan la mayor naturalidad (UTMOSv2) en los ocho conjuntos de prueba.
- Soporte multilingue etiquetado para seis idiomas.
- Despliegue en el borde mediante cuantizacion Q4_0 del decoder.
- No es un modelo de texto: no realiza generacion de lenguaje, razonamiento, codigo, matematicas, vision ni tool calling por si mismo.

## Casos de uso

- Tokenizacion para modelos de voz extremo a extremo: sirve como capa de audio en pipelines donde un LLM predice tokens de voz; su GFSQ permite predecir todos los codebooks en paralelo, reduciendo la latencia de generacion.
- Sintesis de voz (TTS) de alta naturalidad: los modelos entrenados sobre sus tokens alcanzan los mejores valores de UTMOSv2 en los conjuntos evaluados, por lo que es adecuado como base para sistemas TTS neuronales.
- Reconocimiento de voz y comprension de audio: al convertir audio en tokens discretos, alimenta modelos tipo LFM3-Audio-2B y LFM3-Omni-2B para tareas de transcripcion y comprension.
- Procesamiento en streaming de baja latencia: su naturaleza causal permite codificar y decodificar audio a medida que llega, idoneo para asistentes de voz en tiempo real.
- Despliegue en dispositivos de borde: con el decoder en Q4_0 y una huella reducida, puede ejecutarse en hardware limitado; en un solo hilo de CPU de un Apple M4 Max codifica a ~361x tiempo real y decodifica a ~87x tiempo real.
- Compresion y almacenamiento eficiente de audio: la representacion en tokens discretos permite almacenar y transmitir voz con menor coste que las formas de onda crudas.
- Telefonia y VoIP con reconstruccion de alta fidelidad: sus metricas de ViSQOL y distancia mel lo hacen apto para pipelines donde la calidad percibida es critica.

## Benchmarks y rendimiento

La model card reporta resultados cualitativos y de velocidad, pero no presenta cifras numericas de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), que no aplican a un codec de audio.

| Metrica | Resultado reportado |
|---|---|
| ViSQOL | Mejor entre los codecs comparados en ocho conjuntos de reconstruccion |
| Distancia mel | La mas baja entre los codecs comparados en ocho conjuntos |
| Naturalidad TTS (UTMOSv2) | La mas alta en los ocho conjuntos de prueba con modelos entrenados sobre sus tokens |
| Velocidad de codificacion (FP32, 1 hilo CPU Apple M4 Max) | ~361x tiempo real |
| Velocidad de decodificacion (FP32, 1 hilo CPU Apple M4 Max) | ~87x tiempo real |
| Huella del decoder en Q4_0 | 3,5x menor con perdida de calidad minima |

No se han publicado resultados numericos detallados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de ~74M de parametros, la inferencia en FP32 requiere del orden de 0,3 GB, coherente con el tamano del repositorio; en Q4_0 el decoder reduce su huella 3,5 veces.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. El modelo esta pensado para ejecutarse incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual, e incluso en CPU de un solo hilo a velocidades superiores al tiempo real.
- Opciones de despliegue: transformers con codigo custom (requisito indicado en las etiquetas); no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: en FP32 sobre un hilo de CPU de Apple M4 Max, ~361x tiempo real en codificacion y ~87x tiempo real en decodificacion. No se dispone de cifras para GPU.

## Comparativa con modelos similares

No se dispone de datos numericos de modelos comparables en la informacion proporcionada. La model card menciona comparaciones con otros codecs en terminos de ViSQOL, distancia mel y UTMOSv2, pero no identifica cuales son ni aporta sus cifras.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LiquidCodec | ~74M | No disponible | LFM1.0 | Hugging Face |
| Alternativas de codec de audio | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no escribe codigo y no soporta tool calling; su uso esta acotado a la tokenizacion y reconstruccion de audio.
- Datos de entrenamiento no disponibles: se desconoce el volumen de datos, su composicion y si hubo RLHF o DPO, lo que dificulta evaluar sesgos y cobertura.
- Cobertura idiomatica incierta: aunque se etiquetan seis idiomas, la model card no cuantifica el rendimiento por idioma.
- Licencia LFM1.0: es una licencia "other" que debe revisarse antes de cualquier uso comercial; no se detallan aqui sus restricciones.
- Requiere codigo custom en transformers, lo que puede complicar la integracion en pipelines estandar.
- Riesgo de artefactos en la reconstruccion de audio en condiciones acusticas alejadas de las de entrenamiento; no se aportan datos sobre robustez ante ruido.
- La cuantizacion Q4_0 solo se valida para el decoder; no se especifica el comportamiento del encoder en cuantizacion de baja precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eustlb/Liquid-Codec
- Blog de Liquid AI sobre LiquidCodec: https://www.liquid.ai/blog/liquidcodec
- Modelo LFM3-Audio-2B: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Modelo LFM3-Omni-2B: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Documentacion de LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- Consola de Liquid AI: https://console.liquid.ai/dashboard
- Playground de voz: https://playground.liquid.ai/talk
