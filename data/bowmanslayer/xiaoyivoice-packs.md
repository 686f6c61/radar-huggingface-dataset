# bowmanslayer/xiaoyivoice-packs

## Resumen

XiaoYiVoice Offline Model Packs es una colección de paquetes de modelos ONNX distribuidos por el usuario bowmanslayer en Hugging Face, concebidos como artefactos de soporte para los clientes de escritorio de XiaoYiVoice (小羿语音), una aplicación de reconocimiento de voz offline orientada a macOS. El repositorio no contiene un modelo único, sino un conjunto de packs modulares que combinan una matriz acústica de tres modelos, motores de corrección local de distinto tamaño (2B, 4B, 9B y 14B), detección de actividad de voz (VAD), segmentación de hablantes y embeddings de voz, y análisis de emoción y eventos paralingüísticos.

La propuesta técnica es una arquitectura de pipeline ASR por capas: la matriz acústica transcribe, el motor local de corrección (proofreading) refina el texto y los packs opcionales añaden diarización o emoción. Los motores de corrección de 9B y 14B se presentan como "expansion packs" de razonamiento profundo, lo que sugiere un uso de LLM locales para posprocesar transcripciones.

El repositorio es relevante por su enfoque completamente offline y su empaquetado en ONNX para despliegue en cliente de escritorio, aunque la información pública es muy escasa: el tamaño del repo es de 0,0 GB, no hay descargas ni likes, no se especifican idiomas y la model card no aporta fichas técnicas de los modelos individuales. La fecha de creación indicada (2026-12-05) resulta anómala y debe tomarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline ONNX con matriz acústica de 3 modelos, VAD, motores de corrección y packs de diarización/emoción) |
| Parametros totales | no disponible (los motores de corrección se anuncian en 2B, 4B, 9B y 14B; el resto de componentes no especifica tamaño) |
| Parametros activos | no aplica (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX; no se detallan precisiones INT8/FP16/FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (la model card menciona Apache-2.0 / MIT por componente) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de los componentes. Por la estructura de los packs se deduce un pipeline modular: una "matriz acústica" de tres modelos (presumiblemente encoder acústico, decodificador y modelo de lenguaje de rescoring, aunque no se confirma), un módulo VAD, y motores de corrección locales de 2B, 4B, 9B y 14B parámetros que operan como posprocesadores de texto. Los packs de reunión aportan segmentación de hablantes y embeddings de voiceprint, y el pack de emoción cubre paralingüística y eventos de audio.

No se especifican datos de entrenamiento, número de tokens, composición del dataset, ni si hubo RLHF, DPO o ajuste fino supervisado. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal. La model card únicamente indica que todos los artefactos se verifican en el cliente mediante sumas de comprobación SHA-256 en streaming antes de la instalación, lo que es una medida de integridad de distribución, no una característica del modelo.

## Capacidades

- Reconocimiento automático de voz (ASR) offline: la matriz acústica de tres modelos transcribe audio sin conexión.
- Detección de actividad de voz (VAD): segmentación de audio con habla frente a silencio o ruido.
- Corrección y proofreading local: motores de 2B y 4B en los packs lite y pro, y expansiones de 9B y 14B para razonamiento y corrección de mayor precisión.
- Diarización de hablantes: segmentación de hablantes y embeddings de voiceprint (pack-meeting), con un segundo pack heterogéneo para diarización por ensemble (pack-meeting-pro).
- Análisis de emoción y eventos paralingüísticos: pack-emotion con modelos ONNX para emoción del habla y eventos de audio.
- Integridad de artefactos: verificación SHA-256 en streaming antes de la instalación.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Modo thinking, visión o audio generativo: no disponible.

## Casos de uso

- Transcripción de reuniones offline: el pipeline combina la matriz acústica con pack-meeting para segmentar hablantes y generar actas con etiquetas de quién habla, sin enviar audio a la nube; adecuado para entornos con requisitos de privacidad.
- Dictado en escritorio macOS: los packs lite y pro permiten dictado local con corrección ligera (2B) o equilibrada (4B) para reducir errores de puntuación y homófonos en tiempo real.
- Notas de voz con corrección profunda: el pack-llm-max de 14B se usaría para posprocesar transcripciones largas y mejorar coherencia, gramática y terminología en documentos finales.
- Análisis de llamadas de atención al cliente: pack-emotion y pack-meeting permiten detectar emociones y turnos de habla para auditar calidad sin exponer datos a terceros.
- Subtitulado y transcripción de contenido multimedia: la matriz acústica más VAD segmenta audio largo y el motor de corrección ajusta el texto para subtítulos.
- Investigación en paralingüística: el pack-emotion ofrece embeddings y etiquetas de eventos de audio para estudios de emoción y prosodia en local.
- Despliegue en entornos sin conectividad: al ser ONNX y offline, encaja en equipos aislados (sanidad, legal, defensa) donde no se permite salida a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Los motores de corrección de 2B y 4B podrían caber en GPUs consumer de 8-16 GB en cuantización, y los de 9B/14B requerirían 16-24 GB o más, pero son estimaciones generales no confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamaño de los motores, orientativas: RTX 3060/4060 para 2B-4B, RTX 4090 o A100 para 9B-14B; sin confirmación oficial.
- Cabe en GPU consumer: probablemente los packs lite y pro; los packs llm-ultra y llm-max requieren hardware superior, sin datos oficiales.
- Opciones de despliegue: ONNX Runtime es el runtime implícito por el formato; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XiaoYiVoice Offline Model Packs | Pipeline ASR offline ONNX | no disponible (motores 2B-14B) | no disponible | Apache-2.0 / MIT | Hugging Face, repo de 0,0 GB |
| Whisper (OpenAI) | ASR | 39M-1,55B | 30 s de audio | MIT | Abierto, ampliamente desplegado |
| faster-whisper | ASR optimizado | hasta 1,55B | 30 s de audio | MIT | Abierto, CTranslate2 |
| NVIDIA NeMo ASR | Toolkit ASR | variable | variable | Apache-2.0 | Abierto |

La comparación directa es limitada porque XiaoYiVoice no publica métricas ni especificaciones de sus modelos acústicos; Whisper y faster-whisper cuentan con benchmarks públicos y ecosistema maduro, mientras que XiaoYiVoice se posiciona como solución empaquetada para un cliente de escritorio concreto.

## Limitaciones y advertencias

- Información pública muy escasa: sin benchmarks, sin idiomas declarados, sin arquitectura detallada y con repo de 0,0 GB, lo que impide evaluar su calidad real.
- Fecha de creación anómala (2026-12-05) y ausencia de descargas o likes: señales de un proyecto muy reciente o no validado por la comunidad.
- Dependencia del cliente XiaoYiVoice: los packs están pensados para sus clientes de escritorio; su uso fuera de ese ecosistema no está documentado.
- Riesgo de alucinación en los motores de corrección de 9B y 14B: al ser LLM de proofreading, pueden reescribir o inventar contenido si se usan sin control.
- Idiomas no declarados: no se puede confirmar soporte de castellano ni de otras lenguas.
- Licencia: Apache-2.0 permite uso comercial, pero la model card menciona licencias mixtas Apache-2.0 / MIT por componente; conviene verificar cada pack.
- Sin datos de sesgo, robustez ante ruido o comportamiento en dominios específicos.
- Verificación SHA-256 en cliente: mitiga manipulación de artefactos, pero no garantiza calidad del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/bowmanslayer/xiaoyivoice-packs
- Sitio web del proyecto: https://voice.boyiarchery.cn
