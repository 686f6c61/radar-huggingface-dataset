# ai-journey-india/awaaz-whisper-small-hi

## Resumen

Awaaz Whisper small Hindi es un modelo de reconocimiento automático del habla (ASR) para hindi, desarrollado por Raj y Bhavesh Patil dentro del proyecto ai-journey. Se trata de un ajuste fino mediante LoRA de `openai/whisper-small`, con los pesos LoRA ya fusionados en el modelo base, de modo que se carga como cualquier Whisper estándar a través de la librería `transformers`. El objetivo es transcribir voz en hindi a texto en escritura devanagari con puntuación.

El modelo parte de la arquitectura Whisper small (encoder y decoder de 12 capas cada uno, 242 millones de parámetros, 484 MB en fp16) y añade adaptadores LoRA de rango 32 y alpha 64 en las matrices query y value de cada capa de atención. Se entrenó sobre la partición hindi (`hi_in`) del dataset FLEURS de Google, con 2.115 clips (6,7 horas) de entrenamiento.

Su relevancia es doble: por un lado, demuestra un flujo de ajuste fino de ASR completo y reproducible en una GPU de portátil (RTX 3050 Ti de 4 GB) en 27 minutos; por otro, reduce el WER de 0,806 a 0,261 sobre el conjunto de test de FLEURS Hindi respecto al Whisper small original, aunque el propio autor advierte de que aproximadamente una de cada cuatro palabras sigue siendo incorrecta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper small: encoder y decoder de 12 capas cada uno, con LoRA (rango 32, alpha 64) en matrices query y value de cada capa de atencion |
| Parametros totales | 242 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 30 segundos de audio por fragmento (16 kHz, mono) |
| Tipos de cuantizacion | No disponible (el repo incluye pesos en fp16; no se documentan otras cuantizaciones) |
| Idiomas soportados | Hindi (`hi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper small: un encoder que procesa el audio y un decoder autoregresivo que genera el texto, con 12 capas en cada componente. Sobre el modelo base `openai/whisper-small` se aplicó LoRA con rango 32 y alpha 64 en las matrices query y value de todas las capas de atención, entrenando 3,5 millones de parámetros (el 1,4 % del total). Los pesos LoRA se fusionaron posteriormente en el modelo, por lo que la inferencia no requiere adaptadores separados (aunque existe una versión solo con los adaptadores, de 14 MB).

El entrenamiento se realizó sobre la partición hindi de FLEURS (Conneau et al., Google, 2022, arXiv:2205.12446, CC BY 4.0): 2.115 clips de entrenamiento (6,7 horas, excluyendo 5 clips de más de 30 segundos), 239 clips de validación y 418 de test. Se usó AdamW con learning rate 1e-3 (50 pasos de calentamiento y decaimiento coseno), batches de 8 con acumulación cada dos batches, SpecAugment, fp16 con gradient checkpointing y un máximo de 2,2 GB de VRAM en una RTX 3050 Ti. Se entrenaron cuatro épocas en 27 minutos y se seleccionó la tercera por menor WER en validación. El texto objetivo fue `raw_transcription`, con puntuación.

## Capacidades

- Transcripción de voz en hindi a texto en devanagari con puntuación.
- Procesamiento de fragmentos de audio de hasta 30 segundos, 16 kHz, un solo canal.
- Traducción al inglés mediante `task="translate"` (funciona, pero con calidad baja y bucles en 3 de cada 100 clips según el autor).
- Integración directa con el pipeline `automatic-speech-recognition` de `transformers`.
- No soporta tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Aprendizaje y experimentación con ajuste fino de ASR: el modelo sirve como referencia reproducible para quien quiera entrenar LoRA sobre Whisper en hardware modesto (una GPU de 4 GB basta), con código y notebook de evaluación públicos.
- Borradores de transcripción de grabaciones cortas en hindi: útil para generar una primera versión de texto que después revisa una persona, siempre que no se dependa de la salida sin verificación.
- Investigación sobre ASR en hindi: la métrica normalizada propia (`normalize_hi.py`) y los resultados por categoría (nombres, números, palabras inglesas) permiten comparar metodologías de evaluación.
- Evaluación de robustez frente a ruido: el autor reporta WER de 0,23 sin ruido, 0,31 a 10 dB y 0,55 a 0 dB, lo que permite usar el modelo en estudios de degradación controlada.
- Prototipos de aplicaciones de voz en hindi: integrable en pipelines de `transformers` para demos o pruebas de concepto con audio de lectura en voz alta.
- Benchmarking de modelos ASR multilingües: como punto de comparación frente a Whisper tiny, base y small sin ajustar en la tarea hindi.

## Benchmarks y rendimiento

Evaluación sobre los 418 clips de test de FLEURS Hindi con decodificación greedy, usando la normalización propia del autor (que preserva las palabras hindi unidas por signos vocálicos, a diferencia del normalizador de Whisper):

| Modelo | WER | CER |
|---|---|---|
| Whisper tiny | 1,885 (1,610–2,195) | 1,672 |
| Whisper base | 1,572 (1,376–1,755) | 1,409 |
| Whisper small (antes del ajuste) | 0,806 (0,718–0,898) | 0,471 |
| **Este modelo** | **0,261** (0,249–0,274) | **0,092** |

Entre paréntesis, el intervalo donde cae el 95 % de las puntuaciones al remuestrear los clips. Valores por encima de 1 indican más errores que palabras: tiny y base escriben hindi principalmente en letras latinas y entran en bucles.

Precisión por categoría de palabra (porcentaje escrito exactamente bien):

| Categoría | Palabras | Antes | Este modelo |
|---|---|---|---|
| Nombres | 198 | 19 % | 37 % |
| Palabras inglesas en hindi | 250 | 16 % | 40 % |
| Números | 99 | 12 % | 53 % |
| Resto de palabras | 9.768 | 48 % | 78 % |

Robustez frente a ruido artificial (70 clips): WER de 0,23 sin ruido, 0,31 a 10 dB y 0,55 a 0 dB. El autor advierte explícitamente de que estos números no deben compararse con los de otros papers debido a la normalización propia.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo ocupa 484 MB en fp16; con overhead de activaciones y pipeline, cabe holgadamente en GPUs de 2–4 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB (el entrenamiento se hizo en una RTX 3050 Ti de 4 GB); para producción, A100, H100 o L4 son sobredimensionadas pero válidas.
- Cabe en GPU consumer: sí, en RTX 3050 Ti, RTX 3060, RTX 4090 y similares; también puede ejecutarse en CPU en fp32.
- Opciones de despliegue: pipeline de `transformers` (documentado en la model card), vLLM no aplica a ASR, llama.cpp no aplica a Whisper en este formato; se puede exportar a ONNX o usar `faster-whisper` si se convierte, aunque no está documentado por el autor.
- Latencia y throughput: 0,14 segundos por segundo de audio en una GPU de portátil (RTX 3050 Ti), según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | WER (FLEURS hi, normalización del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (awaaz-whisper-small-hi) | 242 M | 30 s | 0,261 | Apache 2.0 | Hugging Face |
| openai/whisper-small | 242 M | 30 s | 0,806 | Apache 2.0 | Hugging Face |
| openai/whisper-base | 74 M | 30 s | 1,572 | Apache 2.0 | Hugging Face |
| openai/whisper-tiny | 39 M | 30 s | 1,885 | Apache 2.0 | Hugging Face |

La comparación se limita a la familia Whisper evaluada por el propio autor; no se han publicado comparativas con otros modelos ASR para hindi en la información disponible.

## Limitaciones y advertencias

- Aproximadamente una de cada cuatro palabras sigue siendo incorrecta en lectura en voz alta; nombres y números son los más débiles (37 % y 53 % de acierto exacto respectivamente).
- Solo se ha probado con lectura en voz alta en habitaciones silenciosas; no se ha evaluado con habla cotidiana, grabaciones telefónicas, dialectos ni voces mayores, donde se espera peor rendimiento.
- Riesgo de alucinación: cuando no entiende el audio, el modelo escribe frases que parecen plausibles pero que nadie dijo.
- Datos de entrenamiento escasos (6,7 horas) y de temática enciclopédica (frases de Wikipedia); vocabulario de granja y hogar es raro.
- Hinglish (mezcla hindi-inglés) se transcribe en devanagari y a menudo con errores ortográficos.
- La traducción al inglés (`task="translate"`) funciona mal y entra en bucles en 3 de cada 100 clips.
- No apto para uso médico, legal o de emergencias, ni para subtítulos sin revisión humana, ni para grabaciones sin consentimiento, ni para identificación de hablante.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones de calidad desaconsejan producción sin verificación humana.
- Los resultados no son comparables con otros papers por la normalización propia del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-journey-india/awaaz-whisper-small-hi
- Adaptadores LoRA (14 MB): https://huggingface.co/ai-journey-india/awaaz-whisper-small-hi-lora
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio del proyecto (código y notebooks): https://github.com/bhaveshvinodpatil20/ai-journey/tree/main/07-awaaz
- Notebook de evaluación: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/07-awaaz/notebooks/03_evaluation.ipynb
- Script de normalización: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/07-awaaz/src/normalize_hi.py
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Paper FLEURS (arXiv:2205.12446): https://arxiv.org/abs/2205.12446
