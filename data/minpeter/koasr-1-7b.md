# minpeter/koasr-1.7b

## Resumen
koasr-1.7b es un modelo de reconocimiento automático del habla (ASR) especializado en coreano, desarrollado por el usuario minpeter sobre la base de Qwen/Qwen3-ASR-1.7B. La versión publicada, etiquetada como v4.2.1, es una fusión de pesos en BF16 al 50/50 de dos variantes previas: v4.1 (dictado coreano sin censura y protección contra alucinaciones en silencio) y v4.2 (desambiguación fonética de homófonos y unificación del conjunto WildBench). El modelo resuelve el problema del dictado por voz en coreano en condiciones reales de micrófono, incluyendo cambio de código coreano-inglés (code-switching) y terminología técnica propia del desarrollo de software.

Con 2.038.052.480 parámetros reales según los pesos en safetensors, el modelo se presenta como una alternativa ligera y desplegable en CPU mediante cuantización GGUF. Su relevancia actual radica en que combina una licencia Apache-2.0 totalmente permisiva para uso comercial con un rendimiento medido en CER (tasa de error de caracteres) sobre audio real, y en que corrige la alucinación en silencio que afectaba a la variante v4.2, manteniéndola en 0/20 sobre el conjunto Silence-20.

La ficha se basa exclusivamente en la información publicada en la model card y en los metadatos de Hugging Face; los datos no presentes se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3-ASR-1.7B, familia Qwen3-ASR) |
| Parametros totales | 2.038.052.480 (2,04 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF, con variante Q8_0 verificada en benchmarks; safetensors en BF16 |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento
No se detalla en la información disponible la arquitectura interna del modelo base Qwen3-ASR-1.7B (si es transformer encoder-decoder, atención lineal u otra variante). Lo que sí se documenta es el proceso de construcción de esta versión: v4.2.1 es una fusión de pesos en BF16 al 50/50 (denominada cand_a_50_50) de los modelos v4.1 y v4.2, ambos derivados por ajuste fino del mismo base Qwen/Qwen3-ASR-1.7B.

El entrenamiento y la evaluación se apoyan en el conjunto de datos minpeter/koasr-wildbench, y la model card declara explícitamente 0 % de datos provenientes de AI Hub, 0 % de licencias CC-BY-NC y 0 % de fuga de evaluación (eval leakage). Las variantes previas incorporan objetivos concretos: v4.1 aporta dictado coreano sin censura y un mecanismo de protección contra silencio (0/20 en Silence-20), mientras que v4.2 aporta desambiguación de homófonos fonéticos y un conjunto WildBench unificado. La fusión busca combinar ambas ganancias sin reintroducir la alucinación en silencio.

## Capacidades
- Reconocimiento automático del habla en coreano con soporte de cambio de código coreano-inglés.
- Dictado por voz orientado a terminología de programación y desarrollo (vibe-coding), incluyendo términos como OCR, 대시보드, 파이프 y 오마이오픈코드.
- Desambiguación de homófonos fonéticos en audio de micrófono real (por ejemplo, grabaciones con AirPods).
- Transcripción de audio telefónico de banda estrecha (8 kHz), evaluada en el conjunto Tel-10.
- Manejo robusto de silencio y ruido de fondo: 0/20 alucinaciones en Silence-20 con ruido gaussiano a -55 dB y tono de sala real.
- Detección de inicio de habla (onset): 11/14 casos intactos que pasan a 9/14 al recortar 180 ms.
- No se documentan capacidades de visión, audio más allá de ASR, tool calling ni razonamiento multi-paso.

## Casos de uso
- Dictado de código y documentación técnica: el modelo transcribe terminología de desarrollo en coreano e inglés mezclados, lo que lo hace adecuado para desarrolladores que dictan nombres de funciones, comandos o comentarios en un IDE.
- Transcripción de reuniones de ingeniería: con 0/20 alucinaciones en silencio, evita insertar texto inventado durante pausas, algo crítico en actas de reuniones con turnos de palabra.
- Subtitulado y notas de voz en coreano: su CER de 2,02 % en Gold-30 sobre audio real permite generar transcripciones de alta fidelidad para notas de voz o mensajes dictados.
- Atención al cliente con grabaciones telefónicas: el rendimiento en Tel-10 (CER 1,19 % a 8 kHz) lo habilita para transcribir llamadas de centros de contacto en coreano.
- Procesamiento por lotes en CPU: la disponibilidad de GGUF Q8_0 y su tamaño de 2,04 mil millones de parámetros permiten desplegarlo en servidores sin GPU para pipelines de transcripción masiva.
- Aplicaciones comerciales cerradas: la licencia Apache-2.0 y la ausencia declarada de datos AI Hub o CC-BY-NC facilitan su integración en productos propietarios sin restricciones de atribución adicionales.
- Evaluación de calidad de audio y micrófonos: los conjuntos Silence-20 y onset permiten usar el modelo como referencia para medir ruido de sala o detección de inicio de habla en pruebas de hardware.

## Benchmarks y rendimiento
Resultados publicados en la model card para GGUF Q8_0, transcribe.cpp v0.5.2, CPU y `--language ko`:

| Modelo (Q8_0 GGUF) | Gold-30 CER | Zeroth-10 CER | FLEURS-10 CER | Tel-10 (8 kHz) CER | Silence-20 alucinaciones | Onset (intacto→recorte 180 ms) |
|---|---:|---:|---:|---:|---:|---:|
| 1.7b-v4 | 2,10 % | 2,58 % | 2,44 % | 1,19 % | 20/20 | 10/14 → 9/14 |
| 1.7b-v4.1 | 2,40 % | 2,36 % | 3,56 % | 1,19 % | 0/20 | 11/14 → 9/14 |
| 1.7b-v4.2 | 2,47 % | 2,36 % | 4,00 % | 0,95 % | 3/20 | 10/14 → 9/14 |
| 1.7b-v4.2.1 (main) | 2,02 % | 2,36 % | 2,44 % | 1,19 % | 0/20 | 11/14 → 9/14 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo ASR y no de un modelo de lenguaje general.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 2,04 mil millones de parámetros, un despliegue en BF16 requeriría aproximadamente 4 GB de memoria, y en Q8_0 alrededor de 2 GB, aunque estas cifras son estimaciones a partir del recuento de parámetros y no aparecen en la model card.
- GPU recomendadas: no disponible; la evaluación publicada se realizó en CPU con transcribe.cpp v0.5.2.
- Cabe en GPU de consumo: sí, por el tamaño del modelo, aunque no se detallan modelos concretos ni requisitos mínimos.
- Opciones de despliegue: transcribe.cpp v0.5.2 (verificado en la model card); GGUF compatible con llama.cpp y Ollama por formato, aunque no se confirma su soporte explícito; safetensors para frameworks de inferencia estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER Gold-30 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| koasr-1.7b v4.2.1 | 2,04 mil millones | no disponible | 2,02 % | Apache-2.0 | Hugging Face (188 descargas) |
| koasr-1.7b v4.1 | 2,04 mil millones | no disponible | 2,40 % | Apache-2.0 | Hugging Face (rama preservada) |
| koasr-1.7b v4.2 | 2,04 mil millones | no disponible | 2,47 % | Apache-2.0 | Hugging Face (rama preservada) |
| Qwen/Qwen3-ASR-1.7B (base) | 2,04 mil millones (aproximado) | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a las variantes del propio modelo y su base, ya que la información proporcionada no incluye datos de otros modelos ASR coreanos comparables.

## Limitaciones y advertencias
- El modelo está especializado en coreano e inglés; no se documenta soporte para otros idiomas, por lo que su uso en castellano u otras lenguas no está validado.
- Aunque la model card declara 0/20 alucinaciones en Silence-20, persiste el riesgo de alucinación en condiciones de audio no cubiertas por los conjuntos de evaluación.
- El rendimiento en Tel-10 (1,19 %) es peor que el de v4.2 (0,95 %), lo que indica una ligera regresión en audio telefónico de 8 kHz respecto a esa variante.
- La detección de inicio de habla se degrada al recortar 180 ms (de 11/14 a 9/14), lo que puede afectar a transcripciones con recortes agresivos.
- No se detallan sesgos conocidos, composición completa del dataset de entrenamiento ni limitaciones de contexto.
- La licencia Apache-2.0 permite uso comercial, pero el autor declara explícitamente la ausencia de datos AI Hub y CC-BY-NC; conviene verificar esta declaración antes de un despliegue en producción regulada.
- El número de descargas (188) y de likes (1) es bajo, por lo que la validación comunitaria es limitada.

## Enlaces
- Hugging Face: https://huggingface.co/minpeter/koasr-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Dataset de evaluación: https://huggingface.co/datasets/minpeter/koasr-wildbench
