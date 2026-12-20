# kolai-he/KolAI-STT

## Resumen

KolAI-STT (nombre interno HebSTT v11) es un modelo de reconocimiento automático del habla (ASR) en hebreo, desarrollado por kolai-he y afinado a partir de ivrit-ai/whisper-large-v3-turbo. Su especialización es el audio telefónico real: dictados de buzón de voz a 8 kHz y comandos de voz cortos, un dominio donde los modelos Whisper genéricos pierden precisión por la baja calidad de la señal y el ruido de línea.

El modelo se distribuye en formato CTranslate2 en float16 (~1,6 GB) y está pensado para ejecutarse con faster-whisper. Según la model card, es el mismo modelo que opera en producción un servicio de buzón de voz telefónico en hebreo, sin variante privada distinta. La relevancia actual radica en que reduce el error de carácter (CER) un 28 % en dictados telefónicos reales y un 56 % en dictados cortos (< 5 s) frente al modelo base oficial, manteniendo un rendimiento equivalente en el conjunto de evaluación general de ivrit.ai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) convertido a CTranslate2 |
| Parametros totales | no disponible (repo de 1,6 GB en float16; base whisper-large-v3-turbo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estándar de Whisper, 30 s) |
| Tipos de cuantizacion | float16 (formato publicado); CTranslate2 admite otras cuantizaciones en conversión |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache-2.0 |
| Formato de pesos | CTranslate2 (model.bin), con config.json, preprocessor_config.json, tokenizer.json, vocabulary.json |

## Arquitectura y entrenamiento

KolAI-STT parte de ivrit-ai/whisper-large-v3-turbo, un modelo Whisper large-v3-turbo (arquitectura transformer encoder-decoder con decodificador reducido) afinado para hebreo. Sobre esa base, kolai-he realizó un fine-tuning específico para audio telefónico de 8 kHz: aproximadamente 75 horas de audio telefónico en hebreo, compuestas por 14.669 dictados y 7.500 comandos de voz, con transcripciones verificadas dos veces, más 1.173 muestras de silencio para que el modelo permanezca callado ante ruido de línea puro. Los datos de audio y transcripciones son privados y no se publican; solo se libera el modelo.

La conversión a CTranslate2 en float16 permite inferencia eficiente con faster-whisper. La model card menciona que el modelo se usa en producción desde el 12 de diciembre de 2026 y que los ficheros son idénticos byte a byte a los de showf/hebstt-he-v11-ct2 (SHA-256 de model.bin: 7d29eaa050fb791b03790bb00a9220dcec84f7fffa5223a3f28763bbd6b08d36). No se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla en hebreo para audio telefónico de 8 kHz (dictados de buzón de voz y comandos de voz cortos).
- Transcripción de audio en tiempo real o por lotes mediante faster-whisper con beam search y filtro VAD.
- Detección de silencio y ruido de línea: el modelo no inventa texto ante ruido puro (0 invenciones en 200 clips de prueba).
- Manejo de nombres propios y expresiones hebreas que el modelo base fallaba (por ejemplo, רבי עקיבא, ויז'ניץ, תודה רבה).
- Soporte de estimación de confianza mediante la log-probabilidad media del resultado (umbral de producción sugerido: -0,30).
- No dispone de capacidades multimodales, tool calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente ASR.

## Casos de uso

- Buzón de voz telefónico automatizado: transcribir dictados de 8 kHz de llamadas reales con un CER del 5,31 % en el conjunto de dictados telefónicos, frente al 7,33 % del modelo base; el modelo está diseñado exactamente para este escenario y se usa en producción en un servicio de voicemail.
- Atención al cliente por voz: procesar comandos de voz cortos (menús telefónicos) con un CER del 5,37 % en 753 clips de comandos, lo que permite enrutar llamadas y detectar intenciones en sistemas IVR.
- Dictado de notas breves (< 5 s): transcribir mensajes cortos con un CER del 2,18 % (frente al 4,96 % del base), adecuado para asistentes de voz y formularios dictados.
- Filtrado de ruido y silencio en centralitas: el modelo no genera texto ante ruido de línea puro, por lo que puede integrarse en pipelines que descartan llamadas vacías o grabaciones sin voz.
- Enrutamiento con umbral de confianza: usar la log-probabilidad media (< -0,30) para derivar transcripciones dudosas a un segundo motor o pedir repetición al usuario, una práctica documentada por el autor en producción.
- Despliegue en servidor propio con GPU modesta: al ocupar ~1,6 GB en float16 y caber en una RTX 3060 de 12 GB, es viable para servicios de transcripción autoalojados con faster-whisper.
- Evaluación comparativa de ASR hebreo: servir como referencia afinada para medir mejoras en dominios telefónicos frente a Whisper large-v3-turbo.

## Benchmarks y rendimiento

Resultados medidos el 11 de diciembre de 2026 con `beam_size=5, vad_filter=True`, mismo audio para ambos modelos. Métrica: CER (menor es mejor).

| Conjunto de prueba | Clips | ivrit.ai turbo oficial | KolAI-STT (v11) | Cambio |
|---|---:|---:|---:|---:|
| Dictados telefónicos reales, todos | 1.374 | 7,33 % | 5,31 % | -28 % |
| Dictados cortos (< 5 s) | 63 | 4,96 % | 2,18 % | -56 % |
| Dictados largos (>= 5 s) | 558 | 7,51 % | 5,37 % | -28 % |
| Comandos de voz (10 menús) | 753 | 6,80 % | 5,37 % | -21 % |
| Evaluación humana de ivrit.ai, 8 kHz | 71 | 3,53 % | 3,46 % | aproximadamente igual |
| Ruido de línea puro (sin voz) | 200 | 0 inventados | 0 inventados | - |

La model card advierte que los conjuntos de prueba telefónicos son privados y no se publican, y que las mayores ganancias se dan en audio telefónico real; en el conjunto de referencia general de ivrit.ai ambos modelos son equivalentes.

## Requisitos de hardware

- VRAM estimada: ~1,6 GB de pesos en float16 más overhead de inferencia; el autor indica que funciona en una GPU de 12 GB (RTX 3060) con margen sobrado.
- GPU recomendadas: cualquier GPU NVIDIA con al menos ~2-3 GB de VRAM libre; RTX 3060 12 GB es el caso citado por el autor. GPU de gama alta (A100, H100) no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; también en GPUs de portátil con VRAM suficiente.
- Opciones de despliegue: faster-whisper (librería principal, con backend CTranslate2), servidor HebSTT del autor (autoalojado, con demo en Google Colab), y cualquier runtime compatible con CTranslate2. No se mencionan vLLM, llama.cpp ni TGI, que no aplican a este formato.
- Latencia y throughput: no se publican cifras concretas de latencia ni de throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Base / arquitectura | Contexto de audio | CER telefónico (dictados) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KolAI-STT (v11) | Whisper large-v3-turbo, CTranslate2 float16 | 30 s (Whisper) | 5,31 % | Apache-2.0 | Hugging Face, ~1,6 GB |
| ivrit-ai/whisper-large-v3-turbo | Whisper large-v3-turbo, hebreo | 30 s (Whisper) | 7,33 % | Apache-2.0 | Hugging Face |
| Whisper large-v3-turbo (OpenAI) | Whisper large-v3-turbo multilingüe | 30 s (Whisper) | no disponible en la información | MIT (según OpenAI) | Hugging Face / API |

La comparativa directa disponible es frente al modelo base ivrit-ai: KolAI-STT mejora el CER telefónico un 28 % en dictados y un 56 % en dictados cortos, con rendimiento equivalente en evaluación general. No se han publicado comparaciones con otros modelos ASR hebreos en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: está afinado para hebreo telefónico de 8 kHz (dictados y comandos cortos); su rendimiento en otros dominios o idiomas no está documentado.
- Los conjuntos de prueba telefónicos son privados y no se publican, por lo que las cifras de mejora no son reproducibles de forma independiente.
- Los datos de entrenamiento (audio y transcripciones) son privados y no se liberan; solo se publica el modelo.
- Riesgo de alucinación en audio no telefónico o con ruido atípico no está caracterizado más allá de los 200 clips de ruido de línea puro (donde no hubo invenciones).
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones heredadas del modelo base.
- El modelo está pensado para faster-whisper/CTranslate2; usarlo en otros runtimes requeriría conversión.
- La confianza del resultado debe monitorizarse (log-probabilidad media < -0,30 se considera incierta según el autor), lo que implica lógica adicional en producción.
- No dispone de funcionalidades de razonamiento, tool calling ni multimodalidad; es exclusivamente ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kolai-he/KolAI-STT
- Modelo base: https://huggingface.co/ivrit-ai/whisper-large-v3-turbo
- Repositorio original de los ficheros: https://huggingface.co/showf/hebstt-he-v11-ct2
- Servidor HebSTT: https://github.com/showf68/hebstt
- Demo en Google Colab: https://colab.research.google.com/github/showf68/hebstt/blob/main/colab/HebSTT_demo.ipynb
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Portal del autor: https://showf68.github.io/
- Modelo hermano KolAI-Nikud: https://huggingface.co/kolai-he/KolAI-Nikud
- Modelo hermano KolAI-Voice: https://huggingface.co/kolai-he/KolAI-Voice
