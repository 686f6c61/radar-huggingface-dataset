# KAYROOT/KayaSTT

## Resumen

KayaSTT es un modelo de reconocimiento automático del habla (ASR) publicado por KAYROOT en Hugging Face, orientado a la transcripción de hindi, hinglish (mezcla hindi-inglés) e inglés indio, con soporte explícito para code-switching. El modelo se distribuye en formato ONNX, con un tamaño de repositorio de aproximadamente 0,1 GB, lo que indica un modelo compacto pensado para inferencia en dispositivo (on-device) y ejecución offline, incluyendo despliegue vía WebAssembly.

La model card declara que deriva del modelo base Cactus-Compute/whistle y que utiliza la librería cactus-compute. Está etiquetado con pipeline_tag automatic-speech-recognition y licencia apache-2.0 según la propia model card, aunque los metadatos de Hugging Face no reflejan licencia ni pipeline. Su relevancia radica en cubrir un nicho poco atendido: ASR multilingüe con code-switching hindi-inglés en un tamaño reducido apto para entornos con recursos limitados.

No se dispone de información sobre arquitectura interna, número de parámetros, ventana de contexto de audio ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; librería declarada: cactus-compute; formato ONNX) |
| Parametros totales | no disponible (tamaño de repo ~0,1 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribución en ONNX; cuantizaciones concretas no especificadas) |
| Idiomas soportados | hindi (hi), inglés (en), hinglish / code-switching hindi-inglés, inglés indio |
| Licencia | apache-2.0 (según model card; metadatos de HF sin licencia) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de encoder/decoder, atención, número de capas o parámetros). La model card indica que se basa en Cactus-Compute/whistle y que se ejecuta mediante la librería cactus-compute, con distribución en ONNX y soporte declarado para WebAssembly, lo que sugiere un diseño orientado a inferencia local y offline.

En cuanto a datos de entrenamiento, la model card enumera los datasets utilizados: ai4bharat/IndicVoices, ARTPARK-IISc/Vaani-transcription-part, ai4bharat/Shrutilipi, ai4bharat/NPTEL, ai4bharat/Kathbath, ai4bharat/Rural_Women_ASR_v2, fixie-ai/common_voice_17_0, openslr/librispeech_asr, google/fleurs y dianavdavidson/MUCS-Hinglish. No se especifica el número de horas de audio, la composición exacta por idioma ni si hubo etapas de ajuste fino supervisado o preferencias. Tampoco se documentan innovaciones técnicas concretas más allá del enfoque on-device y el soporte de code-switching.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en hindi e inglés.
- Manejo de hinglish y code-switching hindi-inglés, es decir, alternancia de idiomas dentro de una misma emisión.
- Reconocimiento de inglés indio (variante acentual y léxica).
- Ejecución on-device y offline, según las etiquetas de la model card.
- Despliegue vía WebAssembly y formato ONNX.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio de salida ni modo de pensamiento (etiquetas think). No disponible información sobre diarización, puntuación, marcas de tiempo o traducción.

## Casos de uso

- Transcripción de atención al cliente en centros de contacto indios: el modelo puede convertir llamadas en texto cuando los clientes alternan hindi e inglés, un patrón habitual en soporte telefónico en la India; el soporte de code-switching evita errores de segmentación por cambio de idioma.
- Subtitulado de contenido educativo y conferencias: los datasets de entrenamiento incluyen NPTEL y Kathbath, materiales de tipo clase y narración, por lo que el modelo es adecuado para transcribir grabaciones docentes en hindi e inglés indio.
- Aplicaciones móviles o de escritorio sin conexión: al distribuirse en ONNX y declarar soporte WebAssembly y ejecución offline, puede integrarse en apps que transcriben notas de voz o dictado sin enviar audio a la nube, reduciendo latencia y coste de infraestructura.
- Asistentes de voz para usuarios bilingües: el modelo puede alimentar la entrada de voz de asistentes que reciben órdenes en hinglish, donde un ASR monolingüe fallaría al cambiar de idioma a mitad de frase.
- Accesibilidad y documentación clínica o administrativa: transcripción de dictados y formularios hablados en entornos donde el personal alterna hindi e inglés, con despliegue local para cumplir requisitos de privacidad de datos.
- Investigación en ASR multilingüe: como modelo pequeño y de licencia Apache 2.0, sirve de base para experimentos de ajuste fino o evaluación de code-switching en hindi-inglés con coste computacional reducido.
- Procesamiento por lotes de audio en servidores modestos: el tamaño de ~0,1 GB permite ejecutar transcripciones masivas en CPU o GPU de gama baja sin necesidad de aceleradores de gran memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con un repositorio de ~0,1 GB en ONNX, la huella de inferencia es previsiblemente inferior a 1 GB, aunque no se confirma.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior) sería sobrada, pero no hay datos oficiales.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer e incluso en CPU, dado el tamaño del artefacto; no confirmado por el autor.
- Opciones de despliegue: ONNX Runtime (formato declarado), cactus-compute (librería declarada) y WebAssembly; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que además no son runtimes típicos para ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KayaSTT | no disponible (~0,1 GB en ONNX) | no disponible | sin benchmarks publicados | apache-2.0 (según model card) | Hugging Face (KAYROOT/KayaSTT) |
| Whisper (OpenAI) | 39M a 1,55B según variante | audio de 30 s por ventana | benchmarks públicos amplios | MIT | Hugging Face, múltiples runtimes |
| IndicWhisper / modelos AI4Bharat | no disponible | no disponible | benchmarks publicados en la India | variable según modelo | Hugging Face |
| Cactus-Compute/whistle (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa es limitada porque KayaSTT no publica parámetros ni resultados; los modelos de la familia Whisper son la referencia natural para ASR multilingüe y los modelos de AI4Bharat para hindi y lenguas indias.

## Limitaciones y advertencias

- No hay benchmarks publicados, por lo que el rendimiento real en hindi, hinglish o inglés indio no puede verificarse.
- Los metadatos de Hugging Face no indican licencia ni pipeline; la licencia apache-2.0 proviene únicamente de la model card y conviene confirmarla antes de uso comercial.
- El modelo está orientado a hindi, inglés indio y hinglish; no se documenta soporte para castellano ni otras lenguas.
- Al ser un modelo pequeño (~0,1 GB), es esperable una precisión inferior a modelos ASR de mayor tamaño en audio ruidoso, acentos no indios o vocabulario técnico, aunque no hay datos que lo cuantifiquen.
- Riesgo de alucinación en ASR: los modelos pequeños tienden a producir transcripciones plausibles en segmentos de silencio o ruido; no se documenta mecanismo de detección de silencio.
- No se especifican limitaciones de longitud de audio, puntuación, mayúsculas ni normalización de texto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción ni mantenimiento continuado.
- La fecha de creación indicada (2026-12-28) es posterior a la fecha habitual de consulta; conviene verificar la integridad y procedencia de los artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/KAYROOT/KayaSTT
- Modelo base declarado: https://huggingface.co/Cactus-Compute/whistle
- Librería declarada: cactus-compute (sin enlace disponible en la información proporcionada)
- Datasets citados en la model card:
  - https://huggingface.co/datasets/ai4bharat/IndicVoices
  - https://huggingface.co/datasets/ARTPARK-IISc/Vaani-transcription-part
  - https://huggingface.co/datasets/ai4bharat/Shrutilipi
  - https://huggingface.co/datasets/ai4bharat/NPTEL
  - https://huggingface.co/datasets/ai4bharat/Kathbath
  - https://huggingface.co/datasets/ai4bharat/Rural_Women_ASR_v2
  - https://huggingface.co/datasets/fixie-ai/common_voice_17_0
  - https://huggingface.co/datasets/openslr/librispeech_asr
  - https://huggingface.co/datasets/google/fleurs
  - https://huggingface.co/datasets/dianavdavidson/MUCS-Hinglish
