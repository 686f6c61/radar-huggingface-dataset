# jssaluja/sggs-asr-sravaani-v6-coreml

## Resumen

`jssaluja/sggs-asr-sravaani-v6-coreml` es una conversión a formato Core ML de un modelo de reconocimiento automático del habla (ASR) basado en `ARTPARK-IISc/SraVaani-1.0`, orientado a la transcripción de gurbani (texto religioso sij) en panyabí. El artefacto está etiquetado con `coreml`, `ios`, `ctc` y `gurbani`, lo que indica que se trata de un modelo con decodificación CTC empaquetado para su ejecución en dispositivos Apple (iOS, macOS) mediante el framework Core ML.

El modelo deriva del trabajo de ARTPARK-IISc sobre SraVaani, un sistema ASR en panyabí, y ha sido cuantizado y convertido por el autor `jssaluja` para su despliegue en el ecosistema Apple. Su relevancia radica en que permite ejecutar transcripción de voz en local sin conexión en dispositivos iOS, algo útil para aplicaciones de lectura, accesibilidad o estudio de textos sij.

No se dispone de información pública sobre arquitectura detallada, número de parámetros, longitud de contexto, licencia ni métricas de rendimiento en la información proporcionada; todos esos datos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR con decodificación CTC) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | cuantizado para Core ML (detalle no disponible) |
| Idiomas soportados | panyabí (pa), orientado a gurbani |
| Licencia | no disponible |
| Formato de pesos | Core ML (`.mlmodel` / `.mlpackage`), derivado de `ARTPARK-IISc/SraVaani-1.0` |

## Arquitectura y entrenamiento

El modelo es una conversión a Core ML de `ARTPARK-IISc/SraVaani-1.0`, un sistema de reconocimiento automático del habla en panyabí. La etiqueta `ctc` indica que la decodificación se realiza mediante Connectionist Temporal Classification, mecanismo habitual en ASR que permite alinear secuencias de audio y texto sin segmentación previa. El artefacto ha sido cuantizado durante la conversión a Core ML para reducir el tamaño y facilitar la inferencia en dispositivos Apple.

No se ha publicado en la información disponible el detalle de la arquitectura base (tipo de red, número de capas, dimensión del encoder), los datos de entrenamiento (horas de audio, composición del corpus), ni si se aplicaron técnicas de ajuste fino, destilación o cuantización específica más allá de la conversión a Core ML. Tampoco se indica si el modelo original emplea un encoder tipo transformer, conformer o CNN-RNN.

## Capacidades

- Reconocimiento automático del habla (ASR) en panyabí, con foco en gurbani.
- Decodificación CTC para transcripción de audio a texto.
- Ejecución local en dispositivos Apple mediante Core ML (iOS, macOS), sin necesidad de conexión a internet.
- Inferencia optimizada para hardware Apple (CPU, GPU y Neural Engine, según configuración de Core ML).
- No se dispone de información sobre soporte de puntuación, diarización, marcas de tiempo, tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Transcripción de recitaciones de gurbani en aplicaciones móviles iOS: el modelo puede integrarse en apps de lectura o estudio religioso para convertir audio de recitaciones en texto panyabí, funcionando en local y sin conexión gracias al formato Core ML.
- Accesibilidad para personas con discapacidad auditiva: permite generar subtítulos en tiempo real de discursos o recitaciones en panyabí dentro de apps iOS, aprovechando la inferencia en dispositivo.
- Búsqueda de textos religiosos por voz: un usuario puede pronunciar un fragmento de gurbani y la app lo transcribe para localizar la shabad o el verso correspondiente en una base de datos.
- Aplicaciones educativas de aprendizaje de panyabí: transcripción de pronunciaciones de estudiantes para evaluar su lectura de textos sij, con retroalimentación automática en el dispositivo.
- Archivado y digitalización de grabaciones: procesamiento por lotes de audio de ceremonias o discursos para generar transcripciones indexables, ejecutándose en Mac sin depender de servicios en la nube.
- Privacidad en el procesamiento de voz: al ejecutarse en Core ML, el audio no sale del dispositivo, lo que resulta adecuado para contextos religiosos o comunitarios donde la confidencialidad es importante.
- Integración en apps de notas o dictado específicas para panyabí: el modelo puede servir como motor de dictado local en aplicaciones de productividad para hablantes de panyabí.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/tamaño en memoria: no disponible; al ser un modelo Core ML cuantizado, el tamaño depende del artefacto `.mlpackage` publicado, que no se detalla en la información proporcionada.
- GPU recomendadas: no disponible. Al estar en formato Core ML, está pensado para hardware Apple (Apple Silicon y chips A-series de iPhone/iPad).
- Compatibilidad con GPU de consumo: orientado a dispositivos Apple; no se indica compatibilidad con GPU NVIDIA o AMD.
- Opciones de despliegue: Core ML en iOS/macOS; no se indica soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jssaluja/sggs-asr-sravaani-v6-coreml` | ASR CTC | Panyabí (gurbani) | Core ML | no disponible | Hugging Face (0 descargas) |
| `ARTPARK-IISc/SraVaani-1.0` | ASR | Panyabí | no disponible | no disponible | Hugging Face (modelo base) |
| Otros modelos ASR en panyabí (p. ej. Whisper de OpenAI) | ASR seq2seq | Multilingüe, incluye panyabí | PyTorch/GGUF/Core ML (comunidad) | MIT (Whisper) | Hugging Face / OpenAI |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es necesario consultar la licencia del modelo base `ARTPARK-IISc/SraVaani-1.0` antes de usarlo en producción.
- El modelo está especializado en panyabí y gurbani; su rendimiento en otros idiomas o registros del habla no está documentado.
- No se han publicado métricas (WER, CER) ni benchmarks, por lo que no se puede evaluar su precisión objetivamente.
- Al ser una conversión cuantizada a Core ML, puede haber pérdida de precisión respecto al modelo original; no se documenta el impacto de la cuantización.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad; conviene realizar pruebas propias antes de adoptarlo.
- Riesgo de alucinación en transcripciones: como todo modelo ASR CTC, puede producir errores en audio con ruido, acentos marcados o vocabulario fuera del dominio de entrenamiento.
- No se indica soporte de puntuación, mayúsculas ni normalización ortográfica del panyabí, aspectos relevantes para gurbani.
- Dependencia del ecosistema Apple: no es directamente portable a entornos Linux o Windows sin reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/sggs-asr-sravaani-v6-coreml
- Modelo base: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
