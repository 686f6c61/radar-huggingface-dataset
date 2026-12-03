# mradermacher/koasr-1.7b-GGUF

## Resumen

koasr-1.7b es un modelo de reconocimiento automático del habla (ASR) especializado en coreano, desarrollado originalmente por el usuario minpeter y publicado en Hugging Face bajo licencia Apache 2.0. Este repositorio concreto, mradermacher/koasr-1.7b-GGUF, es una versión cuantizada en formato GGUF del modelo original, generada por mradermacher para facilitar su ejecución en entornos con recursos limitados mediante llama.cpp y herramientas compatibles. El modelo cuenta con 1.720.574.976 parámetros (aproximadamente 1,7 mil millones) y está etiquetado como compatible con la arquitectura qwen3-asr, lo que sugiere que deriva de la familia Qwen3 orientada a tareas de audio.

La relevancia de este modelo radica en su enfoque específico en coreano, un idioma con menos cobertura que el inglés en el ecosistema ASR open source, combinado con una licencia permisiva (Apache 2.0) que permite uso comercial. La disponibilidad de cuantizaciones que van desde Q2_K (0,9 GB) hasta f16 (3,5 GB) lo hace desplegable en hardware de consumo, algo poco habitual en modelos ASR de calidad. Además, incluye ficheros mmproj (multi-modal supplement) que indican soporte para entrada de audio junto con el modelo de lenguaje.

La ficha se centra en la versión GGUF, que es la que documenta este repositorio, aunque se referencia el modelo base minpeter/koasr-1.7b cuando es relevante. No se dispone de información detallada sobre el entrenamiento, los datos utilizados ni los benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de qwen3-asr, segun tags) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base es minpeter/koasr-1.7b y que está etiquetado con qwen3-asr, lo que apunta a una arquitectura transformer derivada de la familia Qwen3 adaptada a reconocimiento de voz. El repositorio GGUF incluye ficheros mmproj (multi-modal supplement) en cuantizaciones Q8_0 y f16, lo que confirma que el modelo procesa entrada de audio además de texto, probablemente mediante un encoder de audio acoplado a un decoder de lenguaje. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

El proceso de cuantización fue realizado por mradermacher con quantize_version 2 y output_tensor_quantised 1, generando cuantizaciones estáticas (no weighted/imatrix, que el autor indica que no están disponibles por el momento). No se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) en coreano, con soporte secundario de inglés según los tags del modelo.
- Procesamiento de audio mediante ficheros mmproj (multi-modal supplement), que permiten combinar entrada de audio con el modelo de lenguaje.
- Pipeline de transformers para automatic-speech-recognition, lo que facilita su integración en flujos existentes.
- Etiquetado como conversational, lo que sugiere capacidad de manejar transcripciones en contextos de diálogo.
- Compatibilidad con endpoints (tag endpoints_compatible), orientada a despliegues en infraestructura de inferencia.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión en la información disponible.

## Casos de uso

- Transcripción de reuniones y llamadas en coreano: el modelo puede convertir audio de conversaciones multi-participante en texto, aprovechando su etiqueta conversational y su especialización en coreano para entornos empresariales con equipos en Corea del Sur.
- Subtitulado automático de contenido audiovisual: integrado en pipelines de procesamiento de vídeo, permite generar subtítulos en coreano para plataformas de streaming o archivos corporativos, con la ventaja de una licencia Apache 2.0 que no restringe el uso comercial.
- Atención al cliente por voz: desplegado en sistemas de IVR o asistentes telefónicos, transcribe las consultas de los usuarios en coreano para su posterior procesamiento por un LLM o un sistema de tickets.
- Análisis de encuestas y entrevistas: investigadores que trabajan con corpus orales en coreano pueden transcribir grabaciones de campo con un modelo ligero (1,2 GB en Q4_K_M) ejecutable en portátiles con GPU de consumo.
- Accesibilidad: generación de transcripciones en tiempo real para personas con discapacidad auditiva en entornos de habla coreana, desplegando la cuantización Q4_K_S en hardware de bajo coste.
- Archivado y búsqueda de contenido audio: transcripción masiva de archivos de audio históricos para indexación y búsqueda textual, aprovechando el tamaño reducido de las cuantizaciones Q2_K y Q3_K para procesamiento por lotes en CPU.
- Integración en asistentes de voz embebidos: la cuantización Q4_K_S (1,2 GB) permite ejecutar el modelo en dispositivos con recursos limitados, como mini-PCs o sistemas edge, para comandos de voz en coreano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB para Q4_K_M, 1,9 GB para Q8_0, 3,5 GB para f16, más el espacio adicional para el fichero mmproj (0,5-0,7 GB) si se procesa audio.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090 o superiores para cuantizaciones altas y mayor throughput. Para servidores, A100 o H100 si se requiere alto rendimiento por lotes.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 4 GB o más de VRAM, especialmente con cuantizaciones Q4_K_S o Q4_K_M.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (si se importa el GGUF), y potencialmente servidores compatibles con GGUF. El modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| koasr-1.7b (este) | 1,72 B | no disponible | ko, en | Apache 2.0 | GGUF, safetensors |
| Whisper large-v3 | 1,55 B | 30 s de audio | multilingue (99 idiomas) | MIT | safetensors, GGUF (via terceros) |
| Whisper medium | 769 M | 30 s de audio | multilingue | MIT | safetensors, GGUF |
| Qwen2-Audio | 7 B | no disponible | multilingue | Apache 2.0 | safetensors |

La comparativa se basa en categorías generales (ASR y modelos de audio); no se dispone de datos de rendimiento comparativo en la información proporcionada. Whisper es la referencia estándar en ASR open source, pero koasr-1.7b se especializa en coreano con un tamaño menor que Qwen2-Audio y una licencia más permisiva que algunas alternativas.

## Limitaciones y advertencias

- Especialización en coreano: aunque los tags incluyen inglés, el modelo está claramente orientado al coreano; el rendimiento en otros idiomas no está documentado y probablemente sea limitado.
- Riesgo de alucinación en transcripciones: como todo modelo ASR, puede generar texto plausible pero incorrecto en audio con ruido, acentos marcados o vocabulario técnico.
- Sesgos desconocidos: no se documenta la composición del dataset de entrenamiento, por lo que no se pueden evaluar sesgos de género, dialectales o sociolingüísticos.
- Contexto no documentado: se desconoce la longitud máxima de audio que el modelo puede procesar de una vez, lo que afecta al diseño de pipelines para audios largos.
- Cuantizaciones estáticas: el autor indica que no hay cuantizaciones weighted/imatrix, lo que puede suponer una pérdida de calidad algo mayor en cuantizaciones bajas (Q2_K, Q3_K) frente a alternativas imatrix.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el modelo base (minpeter/koasr-1.7b) debe verificarse por si tuviera condiciones adicionales no reflejadas en este repositorio.
- Sin benchmarks publicados: no hay métricas de WER (word error rate) ni comparaciones objetivas en la información disponible, lo que dificulta evaluar su calidad frente a Whisper u otras alternativas.
- Fecha de creación futura (2026-12-03): el repositorio muestra una fecha de creación posterior a la actual, lo que puede indicar un error de metadatos o una fecha programada; conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/koasr-1.7b-GGUF
- Modelo base: https://huggingface.co/minpeter/koasr-1.7b
- Página de descargas del autor: https://hf.tst.eu/model#koasr-1.7b-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfico de comparación de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
