# Ltfaiyaz/Liquid-Codec

## Resumen

LiquidCodec es un codificador-decodificador de audio (audio codec) compacto y orientado a streaming, desarrollado por Liquid AI. Su funcion es comprimir voz en tokens discretos y reconstruir la forma de onda a partir de esos tokens. Es el tokenizador de audio que da soporte a los modelos LFM3-Audio-2B y LFM3-Omni-2B, por lo que su interes no radica en generar texto, sino en servir de pieza intermedia para pipelines de voz.

Con unos 73,5 millones de parametros, el modelo se situa en un orden de magnitud muy inferior al de los LLM convencionales, lo que lo hace apto para despliegue en el borde. Su arquitectura se describe como un encoder y un decoder LFM3 simetricos y totalmente causales combinados con cuantizacion escalar finita agrupada (GFSQ), un esquema que elimina dependencias secuenciales entre codebooks.

La relevancia actual del modelo esta en su eficiencia: en FP32 y sobre un solo hilo de CPU de un Apple M4 Max, codifica a unas 361 veces el tiempo real y decodifica a unas 87 veces. Ademas, gracias al entrenamiento con cuantizacion consciente solo en el decoder, puede ejecutarse en Q4_0 con una huella 3,5 veces menor y perdida de calidad minima, lo que abre la puerta a codecs de voz de alta fidelidad en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder y decoder LFM3 simetricos y totalmente causales, con cuantizacion escalar finita agrupada (GFSQ) |
| Parametros totales | ~74M (73.559.090 segun safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32; decoder cuantizable en Q4_0 (entrenamiento con cuantizacion consciente) |
| Idiomas soportados | Ingles, chino, aleman, frances, japones y coreano |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | Safetensors |
| Tamano del repositorio | ~0,1 GB |
| Pipeline | feature-extraction |
| Libreria | transformers (requiere custom_code) |

## Arquitectura y entrenamiento

LiquidCodec emplea una arquitectura simetrica en la que tanto el encoder como el decoder son redes LFM3 totalmente causales. La innovacion principal es la cuantizacion GFSQ (grouped finite scalar quantization), que genera codebooks sin dependencias secuenciales entre si. Esto permite que un modelo de voz prediga en paralelo todos los codebooks de una trama, en lugar de tener que hacerlo de forma autoregresiva codebook a codebook, lo que simplifica el modelado y acelera la generacion.

El decoder incorpora un esquema de entrenamiento con cuantizacion consciente (quantization-aware training) que le permite operar en Q4_0 con una reduccion de huella de 3,5 veces y una perdida de calidad calificada como minima por el autor. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o preferencia; esos datos figuran como no disponibles.

## Capacidades

- Compresion de voz a tokens discretos y reconstruccion de audio a partir de dichos tokens (codec bidireccional encoder/decoder).
- Codificacion en streaming gracias a su naturaleza totalmente causal.
- Prediccion paralela de codebooks por trama, habilitada por la GFSQ sin dependencias secuenciales.
- Alta fidelidad de reconstruccion: el autor reporta el mejor ViSQOL y la menor distancia mel entre los codecs comparados en ocho conjuntos de prueba.
- Soporte multilingue de voz para ingles, chino, aleman, frances, japones y coreano.
- Ejecucion eficiente en el borde: decoder en Q4_0 y velocidades superiores al tiempo real en CPU.
- No es un modelo de generacion de texto ni de razonamiento; no dispone de tool calling, agentes ni modo thinking.

## Casos de uso

- Tokenizador para pipelines de texto a voz (TTS): el modelo convierte audio de referencia en tokens que un LLM de voz puede procesar, y reconstruye la salida final; los experimentos de TTS emparejados del autor muestran la mayor naturalidad (UTMOSv2) en los ocho conjuntos de prueba.
- Reconocimiento de voz en streaming: al ser totalmente causal, puede codificar audio por tramas a medida que llega, lo que encaja en transcripcion en tiempo real con latencia controlada.
- Asistentes de voz en dispositivos de borde: su tamano de ~74M y la opcion Q4_0 del decoder permiten integrarlo en moviles, wearables o sistemas empotrados sin GPU dedicada.
- Telefonia y centros de contacto: la codificacion a 361x tiempo real en un solo hilo de CPU hace viable procesar muchas llamadas concurrentes en hardware modesto.
- Compresion y almacenamiento de archivos de voz: la representacion en tokens discretos reduce el espacio frente al audio PCM y permite indexar o buscar sobre la representacion comprimida.
- Investigacion en modelos de audio: sirve como capa de tokenizacion reproducible para entrenar o evaluar LLM de audio (es la base de LFM3-Audio-2B y LFM3-Omni-2B).
- Preprocesado para modelos multimodales: alineacion de la senal de voz con el resto de modalidades en un pipeline Omni.

## Benchmarks y rendimiento

La model card no publica tablas numericas de benchmarks con valores concretos por conjunto de prueba; solo afirma de forma cualitativa el mejor ViSQOL y la menor distancia mel frente a los codecs comparados en ocho conjuntos de reconstruccion, y el mejor UTMOSv2 en TTS emparejado. Los unicos datos cuantitativos disponibles son de velocidad:

| Metrica | Valor |
|---|---|
| Velocidad de codificacion (FP32, 1 hilo CPU Apple M4 Max) | ~361x tiempo real |
| Velocidad de decodificacion (FP32, 1 hilo CPU Apple M4 Max) | ~87x tiempo real |
| Reduccion de huella del decoder en Q4_0 | 3,5x |

No se han publicado resultados numericos detallados de benchmarks (ViSQOL, mel distance, UTMOSv2) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~74M parametros, en FP32 ocupa del orden de 0,3 GB y en Q4_0 del orden de 0,04 GB solo para el decoder; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU moderna (RTX 4090, A100, H100) lo ejecuta con enorme margen, pero no es necesario para su tamano.
- Cabe en GPU consumer: si, en practicamente todas, incluidas integradas.
- Opciones de despliegue: transformers con custom_code (requiere cargar el codigo personalizado del repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~361x tiempo real en codificacion y ~87x en decodificacion sobre un solo hilo de CPU de Apple M4 Max en FP32; el rendimiento en otras plataformas no esta documentado.

## Comparativa con modelos similares

La informacion proporcionada no incluye una comparativa numerica con codecs alternativos (por ejemplo, EnCodec, SoundStream o DAC); la model card solo menciona comparaciones cualitativas frente a "todos los codecs probados" sin nombrarlos ni aportar cifras. Por tanto:

| Aspecto | LiquidCodec | Alternativas |
|---|---|---|
| Parametros | ~74M | No disponible |
| Contexto | No disponible | No disponible |
| Rendimiento | Mejor ViSQOL y menor distancia mel segun el autor (sin cifras) | No disponible |
| Licencia | lfm1.0 | No disponible |
| Disponibilidad | Hugging Face (Ltfaiyaz/Liquid-Codec) | No disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al operar sobre voz, es previsible que herede sesgos acusticos y de idioma de los datos de entrenamiento, pero no se aportan detalles.
- Riesgo de artefactos y perdida de fidelidad en la reconstruccion, especialmente con el decoder en Q4_0, aunque el autor lo califica de minima.
- Cobertura linguistica limitada a seis idiomas (en, zh, de, fr, ja, ko); el rendimiento fuera de ellos no esta documentado.
- La licencia lfm1.0 esta etiquetada como "other": es imprescindible revisar el archivo LICENSE del repositorio antes de un uso comercial.
- Requiere cargar codigo personalizado (custom_code) en transformers, lo que anade un paso de configuracion y un vector de confianza adicional en produccion.
- El repositorio figura con 0 descargas y 0 likes y fue creado y actualizado en la misma fecha, por lo que no hay evidencia de validacion por parte de la comunidad.
- No es un modelo de proposito general: no genera texto, no razona y no soporta tool calling; usarlo fuera de tareas de audio carece de sentido.

## Enlaces

- Hugging Face: https://huggingface.co/Ltfaiyaz/Liquid-Codec
- Blog de Liquid AI sobre LiquidCodec: https://www.liquid.ai/blog/liquidcodec
- Documentacion de LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- Consola/API de Liquid AI: https://console.liquid.ai/dashboard
- Playground (Talk): https://playground.liquid.ai/talk
- LFM3-Audio-2B: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- LFM3-Omni-2B: https://huggingface.co/LiquidAI/LFM3-Omni-2B
