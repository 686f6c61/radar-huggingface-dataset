# eustlb/LFM3-Audio-2B-codec

## Resumen

LiquidCodec (publicado en Hugging Face como `eustlb/LFM3-Audio-2B-codec`) es un códec de audio compacto y orientado a streaming desarrollado por Liquid AI. Comprime voz en tokens discretos y los reconstruye de vuelta a audio, actuando como tokenizador de audio de los modelos LFM3-Audio-2B y LFM3-Omni-2B. No es un modelo generativo de texto, sino un componente de infraestructura para pipelines de voz.

Su innovación principal es la cuantización escalar finita agrupada (GFSQ), que produce codebooks sin dependencias secuenciales, permitiendo que los modelos de voz predigan todos los codebooks de una trama en paralelo. Es extremadamente rápido: en FP32 y un solo hilo de CPU de un Apple M4 Max codifica a unas 361 veces tiempo real y decodifica a unas 87 veces tiempo real.

Con unos 74 millones de parámetros y un repositorio de 0,3 GB, está pensado para despliegue en el borde (edge). Su decodificador admite cuantización Q4_0 con un footprint 3,5 veces menor y pérdida de calidad mínima, lo que lo hace relevante para aplicaciones de voz en tiempo real en hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder y decoder LFM3 simetricos y totalmente causales con cuantizacion escalar finita agrupada (GFSQ) |
| Parametros totales | ~74M (73.559.090 segun safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 para el decoder (quantization-aware training); FP32 |
| Idiomas soportados | en, zh, de, fr, ja, ko |
| Licencia | LFM1.0 (lfm1.0, license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

LiquidCodec emplea un encoder y un decoder LFM3 simétricos y totalmente causales, lo que habilita el procesamiento en streaming. La cuantización se realiza mediante GFSQ (grouped finite scalar quantization), que genera codebooks sin dependencias secuenciales entre sí. Esto contrasta con los esquemas de cuantización residual típicos, donde cada codebook depende del anterior, y permite que los modelos de voz predigan todos los codebooks de una trama de forma paralela.

El decoder incorpora entrenamiento consciente de cuantización (quantization-aware training) específicamente para el decoder, de modo que puede ejecutarse en Q4_0 con un footprint 3,5 veces menor y una pérdida de calidad mínima. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset. El modelo alcanza el mejor ViSQOL y la menor distancia mel entre los códecs comparados en ocho conjuntos de prueba de reconstrucción.

## Capacidades

- Compresión de voz a tokens discretos y reconstrucción de audio a partir de ellos.
- Codificación y decodificación en streaming gracias a su arquitectura totalmente causal.
- Predicción paralela de todos los codebooks de una trama (sin dependencias secuenciales).
- Alta fidelidad de reconstrucción: mejor ViSQOL y menor distancia mel en ocho conjuntos de prueba.
- Generación de voz mejorada: en experimentos TTS emparejados, los modelos entrenados con tokens de LiquidCodec alcanzan el mayor UTMOSv2 en los ocho conjuntos de prueba.
- Soporte multilingüe (en, zh, de, fr, ja, ko).
- Despliegue en el borde gracias a la cuantización Q4_0 del decoder.
- No soporta tool calling, agentes ni generación de texto: es un tokenizador de audio, no un LLM.

## Casos de uso

- Tokenización de voz para modelos de audio: se usa como componente previo a LFM3-Audio-2B o LFM3-Omni-2B para convertir audio en tokens discretos que el modelo de voz puede procesar.
- Asistentes de voz en tiempo real: su naturaleza causal y su velocidad (361× tiempo real en codificación) permiten procesar flujos de audio continuos con baja latencia.
- Síntesis de voz (TTS): los tokens de LiquidCodec producen la mayor naturalidad (UTMOSv2) en los experimentos emparejados, por lo que es adecuado como representación intermedia en pipelines TTS.
- Despliegue en dispositivos de borde: la cuantización Q4_0 del decoder reduce el footprint 3,5 veces, permitiendo ejecutar la decodificación en hardware con recursos limitados.
- Transmisión y almacenamiento eficiente de voz: la compresión a tokens discretos reduce el ancho de banda necesario para transmitir o archivar audio.
- Investigación en modelos de voz: sirve como tokenizador reproducible para experimentos de modelado de habla con predicción paralela de codebooks.
- Evaluación de calidad de códecs: sus métricas ViSQOL y distancia mel lo convierten en referencia para comparar esquemas de cuantización de audio.

## Benchmarks y rendimiento

La model card no presenta una tabla numérica de benchmarks con valores concretos de ViSQOL, distancia mel o UTMOSv2. Indica de forma cualitativa que LiquidCodec obtiene el mejor ViSQOL y la menor distancia mel de todos los códecs comparados en ocho conjuntos de prueba de reconstrucción, y el mayor UTMOSv2 en experimentos TTS emparejados en esos mismos ocho conjuntos. Los únicos datos numéricos disponibles son de velocidad:

| Metrica | Valor |
|---|---|
| Velocidad de codificacion (FP32, 1 hilo CPU Apple M4 Max) | ~361x tiempo real |
| Velocidad de decodificacion (FP32, 1 hilo CPU Apple M4 Max) | ~87x tiempo real |
| Reduccion de footprint del decoder en Q4_0 | 3,5x menor |

No se han publicado resultados de benchmarks numericos detallados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~74M parámetros, los pesos en FP32 ocupan del orden de 0,3 GB y en Q4_0 el decoder se reduce 3,5 veces.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090) es sobradamente suficiente.
- Cabe en cualquier GPU consumer e incluso en CPU de un solo hilo.
- Opciones de despliegue: transformers (librería indicada), con código personalizado (`custom_code`); el decoder admite Q4_0.
- Latencia y throughput: codificación a ~361× tiempo real y decodificación a ~87× tiempo real en FP32 con un hilo de CPU de Apple M4 Max.

## Comparativa con modelos similares

No se dispone de datos numéricos de modelos comparables en la información proporcionada. La model card menciona comparaciones con otros códecs en ocho conjuntos de prueba, pero no identifica sus nombres ni ofrece sus cifras. Por tanto, la comparativa cuantitativa se marca como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiquidCodec (LFM3-Audio-2B-codec) | ~74M | no disponible | mejor ViSQOL y menor distancia mel segun model card | LFM1.0 | Hugging Face |
| Alternativas de codec de audio | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un códec de audio, no un modelo de lenguaje: no genera texto, no razona ni soporta tool calling.
- La model card no detalla sesgos conocidos; al operar sobre voz, puede heredar sesgos acústicos y lingüísticos de los datos de entrenamiento.
- Riesgo de artefactos de reconstrucción en audio fuera de dominio o con ruido, aunque la model card reporta alta fidelidad en sus conjuntos de prueba.
- Idiomas soportados limitados a en, zh, de, fr, ja y ko; el rendimiento en otras lenguas no está documentado.
- Licencia LFM1.0 (license: other): es necesario revisar los términos del archivo LICENSE antes de uso comercial.
- La cuantización Q4_0 del decoder introduce una pérdida de calidad mínima pero no nula.
- No se documentan la longitud de contexto ni el número de tokens de entrenamiento, lo que dificulta evaluar su comportamiento en secuencias muy largas.
- El repositorio tiene pocas descargas (161) y ningún like, lo que sugiere adopción temprana y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/eustlb/LFM3-Audio-2B-codec
- Blog de LiquidCodec: https://www.liquid.ai/blog/liquidcodec
- Modelo LFM3-Audio-2B: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Modelo LFM3-Omni-2B: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Documentación de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Consola/API: https://console.liquid.ai/dashboard
- Playground: https://playground.liquid.ai/talk
