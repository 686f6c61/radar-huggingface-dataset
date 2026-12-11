# flowmind-app/faster-distil-whisper-medium.en

## Resumen

faster-distil-whisper-medium.en es una conversión al formato CTranslate2 del modelo distil-whisper/distil-medium.en, un sistema de reconocimiento automático del habla (ASR) en inglés derivado de Whisper medium mediante destilación de conocimiento. El repositorio lo publica el usuario flowmind-app como copia espejo del original Systran/faster-distil-whisper-medium.en, con los ficheros sin modificar, para que la aplicación FlowMind no dependa de repositorios de terceros. La licencia es MIT.

El modelo resuelve la transcripción de audio a texto en inglés con un coste computacional notablemente inferior al de Whisper medium completo, gracias a la destilación y a la cuantización FP16 propia del formato CTranslate2. Está pensado para integrarse en pipelines de inferencia de alta velocidad mediante faster-whisper o CTranslate2 directamente.

La relevancia práctica reside en su perfil de rendimiento: al ser una versión destilada de un modelo medio y estar empaquetado para CTranslate2, permite transcripciones en tiempo casi real sobre hardware modesto, incluida GPU de consumo. No obstante, la información publicada en este repositorio es mínima y remite a la model card del modelo original para detalles técnicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), destilado; pesos convertidos a CTranslate2 |
| Parametros totales | no disponible (el modelo base es distil-medium.en; el repositorio no declara el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper: 30 s por segmento, dato no confirmado en este repositorio) |
| Tipos de cuantizacion | float16 en los pesos; modificable al cargar mediante la opción `compute_type` de CTranslate2 |
| Idiomas soportados | inglés (sufijo `.en`) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (modelo convertido con `ct2-transformers-converter`) |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

El modelo subyacente es distil-whisper/distil-medium.en, una destilación de Whisper medium para inglés. Whisper emplea una arquitectura transformer encoder-decoder que procesa espectrogramas de audio y genera texto de forma autorregresiva. La destilación reduce el coste de inferencia manteniendo buena parte de la calidad del modelo profesor, lo que se traduce en menor latencia y menor huella de memoria.

Este repositorio concreto no aporta información sobre el proceso de entrenamiento, el volumen de datos, la composición del dataset ni si hubo RLHF o DPO. Tampoco documenta innovaciones adicionales más allá de la propia destilación. La conversión a CTranslate2 se realizó con el comando indicado en la model card, copiando `tokenizer.json` y `preprocessor_config.json` y guardando los pesos en FP16; el tipo puede cambiarse en tiempo de carga.

## Capacidades

- Transcripción de audio a texto en inglés (speech-to-text).
- Reconocimiento de voz optimizado para inferencia rápida mediante CTranslate2 y faster-whisper.
- Generación de marcas temporales por segmento (inicio y fin) en la salida de la API de faster-whisper.
- Procesamiento de audio en formato de fichero (por ejemplo, MP3 en el ejemplo de la model card).
- Cuantización ajustable en carga (`compute_type`) para adaptar precisión y velocidad.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no, es un modelo solo para inglés.
- Capacidades especiales (visión, audio de entrada más allá de ASR, modo thinking): no disponible.

## Casos de uso

- Subtitulado automático de vídeo en inglés: el modelo genera segmentos con marcas temporales, lo que permite producir ficheros de subtítulos (SRT/VTT) de forma directa en pipelines de postproducción.
- Transcripción de reuniones y notas de voz: al ejecutarse sobre CTranslate2 con pesos FP16, puede desplegarse en servidores modestos para convertir grabaciones en actas de texto con baja latencia.
- Indexación y búsqueda de contenido audiovisual: transcribir archivos de audio para alimentar motores de búsqueda o sistemas RAG sobre texto, aprovechando la velocidad de faster-whisper para procesar lotes grandes.
- Asistentes de voz en aplicaciones: integración en aplicaciones de escritorio o móvil que necesiten dictado o comandos de voz en inglés, con inferencia local y sin dependencia de servicios en la nube.
- Análisis de llamadas de atención al cliente: transcripción masiva de grabaciones para su posterior análisis de calidad o extracción de temas, donde el bajo coste por minuto de audio es determinante.
- Prototipado y evaluación de pipelines ASR: al ser una copia espejo con licencia MIT, sirve como dependencia estable y reproducible en entornos de desarrollo que necesiten evitar dependencias de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,8 GB y los pesos están en FP16, por lo que la huella de memoria es reducida en comparación con Whisper medium completo.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo, es plausible su ejecución en GPU de consumo, aunque no se confirma.
- ¿Cabe en GPU de consumo?: no confirmado en la información disponible.
- Opciones de despliegue: CTranslate2 y faster-whisper (soportados de forma explícita); otras opciones como vLLM, llama.cpp, Ollama o TGI no están indicadas para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| faster-distil-whisper-medium.en (este) | no disponible | no disponible | inglés | MIT | CTranslate2 |
| distil-whisper/distil-medium.en | no disponible | no disponible | inglés | MIT (según origen) | safetensors (transformers) |
| Systran/faster-distil-whisper-medium.en | no disponible | no disponible | inglés | MIT | CTranslate2 |
| Whisper medium (original) | no disponible | no disponible | multilingüe | MIT | múltiples |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a formato, licencia e idioma.

## Limitaciones y advertencias

- Modelo exclusivamente en inglés: no admite otros idiomas.
- Al ser una versión destilada, puede presentar una calidad de transcripción inferior a la de Whisper medium completo, especialmente en audio con ruido o acentos marcados; no se aportan métricas que lo cuantifiquen.
- Riesgo de errores de transcripción y de alucinación de texto en pasajes ambiguos o silenciosos, comportamiento conocido en la familia Whisper; no documentado específicamente en este repositorio.
- Sesgos: no disponible información sobre sesgos en la model card.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo original y de las dependencias (CTranslate2, faster-whisper).
- Repositorio espejo mantenido por un tercero (flowmind-app): la autoría real corresponde a Systran y a distil-whisper; la trazabilidad y el mantenimiento no están garantizados por el autor original.
- Información técnica muy escasa: sin parámetros, contexto ni benchmarks declarados en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/flowmind-app/faster-distil-whisper-medium.en
- Modelo original espejado: https://huggingface.co/Systran/faster-distil-whisper-medium.en
- Modelo destilado de origen: https://huggingface.co/distil-whisper/distil-medium.en
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Documentación de cuantización de CTranslate2: https://opennmt.net/CTranslate2/quantization.html
- faster-whisper: https://github.com/systran/faster-whisper
