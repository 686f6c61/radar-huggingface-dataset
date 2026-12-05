# loom-ai-org/lfm2.5-audio-1.5b-asr-loom

## Resumen

LFM2.5-Audio-1.5B-ASR-Loom es una exportación al formato GGUF de loom.cpp del modelo LiquidAI/LFM2.5-Audio-1.5B, publicada por el usuario loom-ai-org. El modelo original, desarrollado por Liquid AI, es un sistema multimodal de audio que combina un codificador de audio FastConformer con el modelo de lenguaje híbrido conv/attention LFM2.5-1.2B. Esta exportación concreta conserva únicamente la mitad de reconocimiento de voz (speech to text), descartando las capacidades de síntesis de voz y de conversación audio a audio del modelo base.

La relevancia de esta ficha radica en que empaqueta los pesos originales sin modificarlos en un único fichero GGUF autodescriptivo que incluye sus propias topologías de grafo, tokenizador y script de controlador. Está pensada para ejecutarse con el runtime loom-py (paquete loom-py-rt en PyPI) a través del motor loom.cpp, lo que facilita el despliegue de transcripción de audio en inglés sin depender del stack de Liquid AI.

El modelo cuenta con 1.290.272.689 parámetros totales según los pesos en safetensors, un tamaño de repositorio de 15,5 GB y una ventana de caché de 4096 posiciones que permite procesar hasta 280 segundos de audio por llamada. Está entrenado exclusivamente para inglés y se distribuye bajo la LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio FastConformer + modelo de lenguaje híbrido conv/attention LFM2.5-1.2B |
| Parametros totales | 1.290.272.689 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 posiciones de caché (hasta 280 segundos de audio por llamada) |
| Tipos de cuantizacion | no disponible (el repo distribuye un único GGUF; no se detallan variantes de cuantización) |
| Idiomas soportados | en (inglés) |
| Licencia | LFM Open License v1.0 (heredada del modelo base) |
| Formato de pesos | GGUF (lfm2.5-audio-1.5b-asr.gguf) |

## Arquitectura y entrenamiento

La arquitectura combina un codificador de audio FastConformer que transforma la señal acústica en representaciones que consume el modelo de lenguaje LFM2.5-1.2B, un transformer híbrido que alterna capas convolucionales y de atención. Esta exportación conserva únicamente la ruta de reconocimiento de voz: la mitad generativa de audio del modelo original (síntesis de voz y chat audio a audio) no está incluida en el fichero GGUF.

El proceso de transcripción emplea el prompt de sistema fijo que indica la model card del autor original, `Perform ASR.`, con decodificación greedy, replicando el comportamiento de `generate_sequential` de liquid-audio paso a paso con los mismos identificadores de token. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que la información proporcionada no los detalla.

## Capacidades

- Reconocimiento automático de voz (speech to text) en inglés a partir de audio mono a 16 kHz.
- Transcripción de clips de hasta 280 segundos por llamada, limitado por la caché de 4096 posiciones.
- Decodificación greedy determinista con el prompt de sistema fijo `Perform ASR.`.
- Interfaz de alto nivel `model.speech2text.infer(audio, timestamps=True)` en loom-py.
- Modo streaming mediante segmentación con Silero VAD (modelo loom-ai-org/silero-vad-loom), que corta el audio en líneas de habla y reejecuta la pasada sobre cada línea afectada por cada push.
- Acceso al controlador embebido en el GGUF mediante `model.infer(...)` y `model.driver_source` para ajustar parámetros no expuestos por la interfaz de alto nivel.
- No soporta tool calling, function calling, razonamiento multi-paso ni otras capacidades de agente.
- No soporta visión, audio de salida ni síntesis de voz en esta exportación.
- No emite tokens de timestamp: `segments` devuelve un único tramo que cubre todo el clip y `result.timestamped` es False.

## Casos de uso

- Transcripción de reuniones y notas de voz en inglés: el modelo procesa clips de hasta 280 segundos por llamada, por lo que grabaciones más largas deben dividirse en fragmentos antes de pasarlos a `speech2text.infer`.
- Subtitulado por lotes de contenido audiovisual en inglés: la decodificación greedy determinista facilita reprocesar el mismo audio y obtener exactamente el mismo texto, útil para pipelines de subtitulado reproducibles.
- Indexación y búsqueda de archivos de audio: transcribir una biblioteca de grabaciones en inglés para generar texto indexable, aprovechando el tamaño contenido del modelo (1,29 mil millones de parámetros) para ejecutarlo en hardware modesto.
- Transcripción en tiempo casi real con VAD: el modo streaming con Silero VAD permite procesar audio según llega, un segundo a la vez, y mostrar las líneas que cambian, adecuado para paneles de transcripción en vivo.
- Automatización de actas de atención al cliente: transcribir llamadas grabadas en inglés para su revisión posterior, integrando el modelo en un servicio backend que recibe el audio a 16 kHz y devuelve el texto.
- Preprocesado de datasets de voz para investigación: convertir corpus de audio en inglés a texto con un runtime ligero basado en GGUF, sin necesidad de desplegar el stack completo de Liquid AI.
- Integración en aplicaciones de escritorio o edge: al ejecutarse mediante loom.cpp con un único fichero GGUF autodescriptivo, puede embeberse en herramientas locales de dictado o toma de notas en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 15,5 GB y el modelo tiene 1,29 mil millones de parámetros, por lo que el peso en memoria depende de la cuantización del GGUF, que no se detalla.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; dependerá del tamaño final del fichero GGUF y de la cuantización, datos no especificados.
- Opciones de despliegue: runtime loom-py (`pip install -U "loom-py-rt[hub]>=1.0.0"`) sobre el motor loom.cpp; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta exportación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| loom-ai-org/lfm2.5-audio-1.5b-asr-loom | 1.290.272.689 | 4096 posiciones (280 s de audio) | en | LFM Open License v1.0 | GGUF (loom.cpp) |
| LiquidAI/LFM2.5-Audio-1.5B (modelo base) | 1,5B (aproximado, según nombre) | no disponible | no disponible | LFM Open License v1.0 | safetensors |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Solo cubre la función de reconocimiento de voz: no incluye síntesis de voz ni chat audio a audio, que requieren la mitad generativa de audio ausente en este fichero.
- Límite de 280 segundos por llamada; las grabaciones más largas deben dividirse en fragmentos.
- No genera timestamps: `segments` devuelve un único tramo que cubre todo el clip y `result.timestamped` es False, por lo que no deben interpretarse los límites como fronteras elegidas por el modelo.
- Entrenado únicamente para inglés; el audio debe entregarse a 16 kHz y en mono.
- El parámetro `language=` no tiene efecto: si se pasa, se emite un aviso y se ignora.
- La licencia LFM Open License v1.0 es de tipo "other"; deben revisarse sus términos antes de un uso comercial.
- No se detallan sesgos conocidos ni tasas de alucinación en la información disponible.
- El modelo depende del ecosistema loom.cpp y loom-py; no se documentan integraciones con otros runtimes.
- El repositorio tiene 118 descargas y 0 likes, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-ai-org/lfm2.5-audio-1.5b-asr-loom
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-Audio-1.5B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2.5-Audio-1.5B/blob/main/LICENSE
- Repositorio loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Repositorio loom-exporter: https://github.com/loom-ai-org/loom-exporter
- Repositorio loom-py: https://github.com/loom-ai-org/loom-py
- Modelo Silero VAD para loom: https://huggingface.co/loom-ai-org/silero-vad-loom
