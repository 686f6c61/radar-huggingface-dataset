# JeevanDai/nepali-asr-checkpoints

## Resumen

El repositorio `JeevanDai/nepali-asr-checkpoints` es un archivo de pesos de un proyecto de reconocimiento automático del habla (ASR) en nepalí, no un modelo único listo para usar. Contiene los checkpoints de entrenamiento del proyecto Shruti, construido principalmente a partir de Nemotron 3.5 ASR Streaming 0.6B afinado sobre nepalí, junto con líneas base de Whisper-small también afinadas en nepalí. El autor es JeevanDai y el repositorio se publica como material de archivo para reproducir los experimentos de un artículo.

La relevancia es limitada para uso directo: se trata de un volcado del espacio de trabajo de entrenamiento, con rutas que replican la estructura original y múltiples variantes de experimentos (1-pass, 3-pass, 5-pass, 7-pass, con y sin aumento de datos, QLoRA, promediado de pesos, etc.). El modelo base declarado es un sistema de ASR en streaming de 0,6B de parámetros, lo que lo sitúa en la gama ligera para inferencia de voz en tiempo real.

El repositorio ocupa unos 41 GB (la model card menciona unos 53 GB al descargar todo), con ficheros individuales que van desde 0,57 GB hasta 2,59 GB. La licencia es "other" y la model card advierte que los datos de entrenamiento incluyen dos fuentes comunitarias sin licencia declarada, por lo que su reutilización requiere verificación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNNT (transducer) de streaming sobre base Nemotron 3.5 ASR Streaming; incluye tambien checkpoints Whisper-small |
| Parametros totales | 0,6B (modelo base Nemotron 3.5 ASR Streaming); Whisper-small ~244M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA en entrenamiento (variantes qlora_pool_all); cuantizaciones de inferencia no disponibles |
| Idiomas soportados | nepalí (declarado en tags); lista formal no disponible |
| Licencia | other (con advertencia sobre datos de entrenamiento sin licencia) |
| Formato de pesos | safetensors y .pt (PyTorch state dict) |

## Arquitectura y entrenamiento

Los checkpoints principales corresponden a Nemotron 3.5 ASR Streaming 0.6B, un sistema de reconocimiento de voz en streaming basado en arquitectura RNNT (Recurrent Neural Network Transducer), afinado sobre nepalí. El repositorio incluye variantes con distinto número de pasadas (1-pass, 3-pass, 5-pass, 7-pass), experimentos con aumento de datos por corrupción (`realaug`), congelación del encoder (`pool_frozen_enc`), inicialización alta (`pool_hi_init`), promediado de pesos (weight averaging, `soups`) y ajuste con QLoRA. También se incluye un checkpoint con vocabulario extendido (`nepali_tokenizer_extension/resized_checkpoint`), lo que sugiere una adaptación del tokenizador al nepalí.

El entrenamiento se organiza en fases (por ejemplo, `phase1_nepali_936k_qlora128`, que sugiere unas 936k muestras y QLoRA con rango 128) y versiones posteriores (`release_v6b`, `v7_dedup`). La model card no detalla el número total de tokens, la composición exacta del dataset ni si hubo RLHF/DPO; solo advierte que los datos incluyen dos fuentes comunitarias sin licencia declarada. Las líneas base de Whisper-small afinadas en nepalí se conservan como referencia comparativa.

## Capacidades

- Reconocimiento automático del habla en nepalí (ASR).
- Modo streaming: el modelo base Nemotron 3.5 ASR Streaming está diseñado para transcripción incremental de audio.
- Arquitectura RNNT (transducer), adecuada para decodificación en línea con baja latencia.
- Checkpoints con vocabulario extendido para adaptación al nepalí.
- Líneas base Whisper-small para comparación (transcripción no streaming).
- No se documentan capacidades de traducción, diarización, tool calling ni agentes.

## Casos de uso

- Transcripción de audio en nepalí en tiempo real: usar los checkpoints RNNT de streaming para subtitulado o dictado con latencia baja en aplicaciones de voz.
- Archivado y reproducción de experimentos: los checkpoints permiten reproducir los resultados del artículo (variantes 1/3/5/7-pass) y comparar configuraciones de aumento de datos.
- Investigación en ASR de bajos recursos: el nepalí es un idioma con pocos recursos; estos pesos sirven como punto de partida para fine-tuning adicional.
- Evaluación de técnicas de adaptación: las variantes QLoRA, congelación de encoder y promediado de pesos permiten estudiar su impacto en un idioma concreto.
- Comparación RNNT vs Whisper en nepalí: el repositorio incluye ambos para analizar latencia, precisión y requisitos de cómputo.
- Base para despliegue en dispositivos con recursos limitados: el tamaño de 0,6B del modelo base facilita la inferencia en GPUs de gama media, previa exportación a un runtime de streaming.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los checkpoints completos de 1,28 GB (aproximadamente 0,6B parámetros) requieren del orden de 2-4 GB de VRAM en fp16 para inferencia; las variantes QLoRA (0,76 GB) reducen el peso del checkpoint, pero la VRAM de inferencia depende del runtime.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para el modelo de 0,6B; A100/H100 no son necesarias para inferencia, pero pueden acelerar el procesamiento por lotes.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores; no confirmado por el autor.
- Opciones de despliegue: no se documentan en la model card; al ser checkpoints `.pt`/safetensors de RNNT y Whisper, requerirían exportación a un runtime compatible (NeMo, sherpa-onnx u otro) no especificado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Streaming | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (Nemotron 3.5 ASR Streaming 0.6B, nepalí) | 0,6B | no disponible | sí (RNNT) | other | checkpoints en HF |
| Whisper-small (nepalí fine-tune, incluido) | ~244M | 30 s de audio aprox. | no | other (en este repo) | incluido en el repo |
| Nemotron 3.5 ASR Streaming 0.6B (base original) | 0,6B | no disponible | sí | según NVIDIA | fuera de este repo |

## Limitaciones y advertencias

- Es un archivo de checkpoints, no un modelo empaquetado con configuración lista para `pipeline`; requiere reconstruir el entorno de entrenamiento.
- Algunos ficheros están truncados o corruptos (por ejemplo, `cont_vaani_up3/final.pt`, marcado como no cargable).
- Licencia "other" con datos de entrenamiento de fuentes comunitarias sin licencia declarada: riesgo legal para uso comercial.
- Solo se declara nepalí; no hay información sobre otros idiomas ni sobre calidad en dominios acústicos diversos.
- No hay benchmarks publicados en la información disponible, por lo que no se puede evaluar su precisión frente a alternativas.
- Riesgo de alucinación y errores de transcripción inherente a ASR, sin métricas WER disponibles.
- El repositorio mezcla experimentos de distintas fases sin una guía clara de cuál es el modelo recomendado para producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JeevanDai/nepali-asr-checkpoints
- No se han encontrado otros enlaces (paper, blog, demo) en la información proporcionada.
