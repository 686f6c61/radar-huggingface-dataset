# hoshiishi/Breeze-ASR-26

## Resumen

Breeze-ASR-26 es un modelo de reconocimiento automático del habla (ASR) especializado en hokkien taiwanés (taigi), desarrollado por el usuario hoshiishi como parte del framework Breeze Taigi. Se construye mediante ajuste fino de openai/whisper-large-v2 sobre aproximadamente 10.000 horas de audio sintético en taigi, y transcribe audio hablado en taigi emitiendo caracteres chinos mandarines, aprovechando el solapamiento léxico entre ambas lenguas para ofrecer un marco de evaluación pragmático y reproducible.

El modelo aborda un problema de recursos limitados: el hokkien taiwanés cuenta con un sistema fonológico complejo, una notable variación de acentos geográficos y múltiples formas de escritura en caracteres, lo que dificulta el desarrollo de tecnologías del habla. Al partir de Whisper large-v2 (1.543 millones de parámetros) y ajustarlo con datos sintéticos diversos en hablantes, entornos acústicos y contextos conversacionales, el modelo busca ser una referencia para la evaluación de sistemas ASR y TTS en taigi.

Es relevante ahora porque se publica junto a un benchmark estandarizado (Taigi ASR Benchmark, 30 pares paralelos mandarín-taigi procedentes de anuncios de servicio público del Yuan Ejecutivo) y porque la licencia Apache 2.0 facilita su reutilización comercial. El modelo está pensado tanto para aplicaciones de accesibilidad y asistentes conversacionales como para servir de referencia en la comparación de sistemas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v2) |
| Parametros totales | 1.543.304.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper: 30 s por segmento) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | hokkien taiwanés (nan), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Whisper large-v2: un transformer encoder-decoder con atención completa, preentrenado por OpenAI sobre 680.000 horas de audio multilingüe con supervisión débil. El ajuste fino se realizó sobre el conjunto Taigi-synthetic-speech, de aproximadamente 10.000 horas de voz sintética generada mediante un pipeline de síntesis a gran escala, con variedad de hablantes simulados, condiciones acústicas y contextos conversacionales, incluyendo cambio de código taigi-mandarín.

La tokenización emplea el tokenizador multilingüe de Whisper. El entrenamiento se ejecutó en GPU NVIDIA, aunque la model card no detalla el número exacto de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal no es arquitectónica, sino metodológica: el uso de datos sintéticos masivos y un benchmark estandarizado con verdad de referencia derivada de audio mandarín paralelo, refinada con LLM y verificada por expertos humanos.

## Capacidades

- Reconocimiento automático del habla para audio en hokkien taiwanés (taigi).
- Transcripción a caracteres chinos mandarines, no a ortografía nativa taigi (台語正字).
- Manejo de cambio de código taigi-mandarín, frecuente en la sociedad bilingüe taiwanesa.
- Robustez ante diversidad de hablantes, estilos de habla y entornos acústicos, gracias al entrenamiento con datos sintéticos variados.
- Evaluación mediante CER (Character Error Rate), adecuada para chino por la ausencia de límites de palabra.
- Servir como referencia para la evaluación automática de sistemas TTS en taigi mediante CER.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Subtitulado automático de contenido audiovisual en taigi: el modelo transcribe audio de programas, anuncios o vídeos y genera subtítulos en caracteres mandarines, aprovechando su entrenamiento en contextos conversacionales diversos.
- Herramientas de accesibilidad para hablantes de taigi: transcripción en tiempo real o diferida de conversaciones para personas con dificultades auditivas, con salida en caracteres mandarines legibles.
- Asistentes conversacionales bilingües: integración en sistemas de atención al cliente o asistentes de voz que reciben entrada en taigi y necesitan texto para el procesamiento posterior del diálogo.
- Evaluación de sistemas TTS en taigi: el modelo actúa como referencia ASR para medir el CER de voces sintéticas y comparar su inteligibilidad de forma automática.
- Investigación lingüística y preservación del patrimonio: transcripción de corpus orales en taigi para su análisis, catalogación y conservación documental.
- Benchmarking de sistemas ASR: uso del Taigi ASR Benchmark y del modelo como línea base para comparar el rendimiento de otros sistemas ASR en taigi de forma reproducible.
- Transcripción de anuncios de servicio público y material administrativo: el modelo está entrenado y evaluado con este tipo de contenido, incluyendo terminología técnica de ministerios y organismos judiciales.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados del Taigi ASR Benchmark (30 pares paralelos mandarín-taigi, métrica CER), pero el contenido proporcionado se interrumpe tras el encabezado de la tabla y no incluye las cifras. Los únicos datos numéricos disponibles son el rango de CER por muestra: entre 14,49 % (mejor caso) y 52,78 % (muestra más difícil).

| Sistema | CER medio (%) |
|---|---|
| Breeze-ASR-26 | no disponible (tabla incompleta en la informacion proporcionada) |

No se han publicado resultados completos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en fp16, aproximadamente 3,1 GB solo para parámetros; en la práctica, Whisper large-v2 requiere del orden de 6-10 GB de VRAM según el tamaño de lote y la longitud de audio.
- GPU recomendadas: NVIDIA A100 o H100 para despliegues de alto rendimiento; RTX 4090 o RTX 3090 para uso individual con buena latencia.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en fp16; con cuantización a int8 podría reducirse el requisito, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers (librería indicada), endpoints compatibles; también podría servirse con vLLM o TGI si se adapta, aunque no se confirma en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Breeze-ASR-26 | 1.543 M | segmentos de 30 s (Whisper) | nan, zh | Apache 2.0 | Hugging Face |
| openai/whisper-large-v2 | 1.550 M | segmentos de 30 s | multilingüe (99 idiomas) | Apache 2.0 | Hugging Face |
| Whisper large-v3 | 1.550 M | segmentos de 30 s | multilingüe | Apache 2.0 | Hugging Face |

La comparación directa con sistemas específicos de taigi no está disponible en la información proporcionada. Frente a Whisper large-v2, Breeze-ASR-26 añade especialización en taigi y salida en caracteres mandarines, a costa de perder cobertura multilingüe general. La model card menciona que sistemas como Google Gemini 3 Flash y el método de entrada taiwanés del Ministerio de Educación producen ortografía nativa taigi, lo que impide una comparación directa con la verdad de referencia en mandarín.

## Limitaciones y advertencias

- El modelo emite caracteres mandarines en lugar de ortografía nativa taigi; dado que el mapeo taigi-mandarín no es uno a uno, un sistema perfecto no alcanzaría 0 % de CER, por lo que los valores absolutos deben interpretarse con cautela y usarse para comparación relativa.
- El rendimiento puede degradarse con acentos regionales marcados, variación dialectal intensa o terminología técnica de dominios especializados.
- Los datos de entrenamiento son enteramente sintéticos, lo que puede introducir diferencias de distribución respecto al habla espontánea real.
- El CER por muestra varía entre 14,49 % y 52,78 %, lo que indica alta variabilidad según la entrada.
- No es comparable directamente con sistemas que producen ortografía nativa taigi sin traducción previa.
- Riesgo de alucinación inherente a los modelos de reconocimiento del habla, especialmente en audio ruidoso o fuera de dominio.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Whisper y de los datos sintéticos empleados.

## Enlaces

- Hugging Face: https://huggingface.co/hoshiishi/Breeze-ASR-26
- Modelo base: https://huggingface.co/openai/whisper-large-v2
- Repositorio de Whisper: https://github.com/openai/whisper
- Paper de referencia: arxiv:2603.19259 (según los tags del modelo)
