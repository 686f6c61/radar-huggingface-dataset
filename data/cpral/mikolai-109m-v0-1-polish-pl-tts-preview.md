# cpral/MikolAI-109M-v0.1-Polish-PL-TTS-Preview

## Resumen

MikołAI 109M v0.1 es un modelo de síntesis de voz (text-to-speech) en polaco desarrollado por el usuario cpral. Con aproximadamente 109 millones de parámetros y un tamaño de pesos de 440 MB, genera audio a 48 kHz con una única voz masculina sintética. El modelo se entrenó desde cero sobre unas 400 horas de habla generada por VoxCPM2, lo que lo convierte en un sistema de voz derivado de datos sintéticos más que de grabaciones humanas originales.

La relevancia del modelo reside en su eficiencia: según la model card, funciona más rápido que el tiempo real incluso en un solo núcleo de escritorio, con un factor de tiempo real (RTF) de 0,75 en un i7-11700K y de 0,006 en una RTX 5080. Esto lo sitúa como una opción ligera para integrar voces en polaco en aplicaciones locales, sin depender de servicios en la nube.

El modelo se distribuye bajo licencia OpenMDW-1.1, con pesos en formato safetensors y una librería de inferencia propia publicada en GitHub. Está orientado exclusivamente al idioma polaco y a una sola voz, por lo que no es un sistema multilingüe ni de clonación de voz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BlueTTS / Supertonic (flow-matching) |
| Parámetros totales | 109.100.101 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (generación por fragmentos de ~25 s) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | polaco (pl) |
| Licencia | OpenMDW-1.1 (etiquetada como "other") |
| Formato de pesos | safetensors (model.safetensors, 440 MB) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura BlueTTS / Supertonic, basada en flow-matching, según indica la model card. La generación se realiza por fragmentos de audio de unos 25 segundos como máximo, por lo que la librería de inferencia divide el texto en trozos y los concatena para producir locuciones largas.

El entrenamiento se realizó desde cero sobre aproximadamente 400 horas de habla sintética generada por el modelo VoxCPM2, usando los datasets RockTheBoat/VoxCPM2-pol-one-voice-330h-czyste y RockTheBoat/VoxCPM2-pol-one-voice-liczby-slownie-czyste. La model card no detalla el número de tokens de texto, la composición exacta del corpus ni si se aplicaron etapas de RLHF o DPO. El modelo produce audio a 48 kHz y admite control de CFG y número de pasos de muestreo (por ejemplo, CFG 4 y 16 pasos por defecto, o CFG 1 y 8 pasos para mayor velocidad).

## Capacidades

- Síntesis de voz a partir de texto plano en polaco, con salida a 48 kHz.
- Generación de audio en formato WAV, FLAC y Opus (64 kbit/s) mediante la librería mikolai.
- Control de calidad/velocidad mediante parámetros de CFG y número de pasos de muestreo.
- Procesamiento por lotes (batch) para acelerar la síntesis de textos largos en GPU.
- División automática de texto y concatenación de fragmentos en la librería de inferencia.
- Una única voz masculina sintética; no soporta clonación ni selección de voces.
- No soporta tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Lectura de artículos y textos largos en polaco: la librería divide el texto en fragmentos de hasta ~25 segundos y los une, lo que permite convertir documentos completos en audio con una sola llamada.
- Audiolibros y pódcasts generados: con un RTF de 0,006 en RTX 5080, un texto de 99 minutos de audio se sintetiza en 34 segundos, lo que hace viable procesar corpus extensos por lotes.
- Accesibilidad local sin conexión: al ejecutarse en un solo núcleo de CPU a 1,3 veces el tiempo real, puede integrarse en aplicaciones de escritorio que lean contenido en voz alta sin depender de la nube.
- Sistemas de anuncios y avisos automatizados: la salida en Opus de 64 kbit/s facilita la entrega por canales de mensajería o telefonía con bajo consumo de ancho de banda.
- Pruebas de integración continua de pipelines de audio: el modelo es lo bastante pequeño (440 MB de pesos) para incluirse en entornos de test y validar la generación de voz de extremo a extremo.
- Prototipado de asistentes de voz en polaco: sirve como componente TTS en un pipeline mayor, siempre que la aplicación acepte una voz fija y no requiera personalización.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), pero sí datos de velocidad de síntesis:

| Hardware | Configuración | Texto | Tiempo de cálculo | RTF | Más rápido que tiempo real |
|---|---|---|---|---|---|
| RTX 5080 | CFG 4, 16 pasos, lote 64 | 99 min de audio | 34 s | 0,006 | ~176× |
| i7-11700K, 1 núcleo | CFG 4, 16 pasos, lote 1 | 19,8 min de audio | 14,8 min | 0,75 | 1,3× |

Además, la model card documenta la generación de tres textos de Wattpad: 33.522 caracteres en 9,2 s (RTX 5080), 21.309 caracteres en 14,8 min (i7-11700K, 1 núcleo) y 55.743 caracteres en 16,2 s (RTX 5080).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos ocupan 440 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 5080 (medición documentada); por tamaño, cualquier GPU con al menos ~1-2 GB de VRAM libre debería ser suficiente, aunque no se confirma en la model card.
- Cabe en GPU consumer: sí, por el tamaño de los pesos.
- CPU: funciona en un solo núcleo de i7-11700K a RTF 0,75 (1,3× tiempo real).
- Opciones de despliegue: librería mikolai (PyTorch, sin compilación), instalable con `pip install "git+https://github.com/adamo1139/mikolai"`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: RTF 0,006 en RTX 5080 con lote 64; RTF 0,75 en CPU de un núcleo con lote 1.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada. Como referencia estructural, el modelo se entrenó sobre habla generada por VoxCPM2, pero no se ofrecen métricas de calidad (MOS, similitud de voz) que permitan una comparación rigurosa con alternativas como VoxCPM2 u otros sistemas TTS en polaco. Los datos de rendimiento disponibles solo cubren velocidad, no calidad perceptual.

## Limitaciones y advertencias

- Una sola voz masculina sintética; no hay clonación ni selección de hablante.
- Entrenado sobre habla sintética de VoxCPM2, lo que puede heredar artefactos o sesgos del modelo generador.
- Solo soporta polaco; no es multilingüe.
- La generación se limita a fragmentos de ~25 segundos, por lo que la concatenación es obligatoria y puede producir discontinuidades en textos largos.
- No se documentan métricas de calidad (MOS) ni evaluaciones de naturalidad o prosodia.
- Licencia OpenMDW-1.1 etiquetada como "other": conviene revisar el archivo LICENSE antes de un uso comercial.
- Modelo en estado "Preview" (v0.1), con fecha de creación en 2026 y un único "like", lo que sugiere poca validación comunitaria.
- Riesgo de pronunciación incorrecta de números, siglas o nombres propios; la model card menciona un dataset específico para "liczby slownie" (números en palabras), pero no detalla su cobertura.

## Enlaces

- Hugging Face: https://huggingface.co/cpral/MikolAI-109M-v0.1-Polish-PL-TTS-Preview
- Librería de inferencia: https://github.com/adamo1139/mikolai
- Repositorio de entrenamiento y experimentos: https://github.com/adamo1139/syntezujemy_polska_mowe
- Dataset de entrenamiento (voz única, 330 h): https://huggingface.co/datasets/RockTheBoat/VoxCPM2-pol-one-voice-330h-czyste
- Dataset de entrenamiento (números en palabras): https://huggingface.co/datasets/RockTheBoat/VoxCPM2-pol-one-voice-liczby-slownie-czyste
