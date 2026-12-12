# anusoft/poopeyasr-50m-th-en-mlx

## Resumen

PoopeyASR-50M (Thai + English) — MLX es una conversión al formato MLX del modelo de reconocimiento automático del habla Paxa PoopeyASR, desarrollado originalmente por Paxa Labs. Se trata de un modelo CTC de 50,5 millones de parámetros especializado en transcripción de audio en tailandés e inglés, pensado para ejecución en dispositivo (on-device) en hardware Apple Silicon. La conversión, realizada por el usuario anusoft, mantiene los pesos originales y añade variantes cuantizadas a 8 y 4 bits, además de un port en MLX del camino de inferencia por clip completo.

El modelo resuelve el problema de la transcripción de voz ligera y de baja latencia en entornos donde no se dispone de GPU dedicada, como aplicaciones de escritorio o móviles sobre macOS. Su tamaño reducido (30 MB en 4 bits) y su velocidad de entre 600 y 950 veces el tiempo real en un M1 Max lo hacen adecuado para procesamiento local de audio sin conexión.

Es relevante ahora porque demuestra que un modelo CTC de apenas 50 millones de parámetros puede superar en precisión de tailandés a modelos mucho mayores como Qwen3-ASR-0.6B o Pathumma FastConformer-RNNT 114M en el conjunto TVSpeech, manteniendo un coste computacional mínimo. La conversión a MLX amplía el ecosistema de inferencia local en Apple Silicon, aunque no porta el modo de streaming en vivo del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC con encoder a tasa de sílaba (syllable-rate encoder) |
| Parametros totales | 50,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | clips de audio de hasta 30 s (no es contexto de texto) |
| Tipos de cuantizacion | float16, 8-bit, 4-bit (capas lineales); referencia fp32 |
| Idiomas soportados | tailandés (th, idioma fuerte), inglés (en, más débil) |
| Licencia | cc-by-sa-4.0 (pesos); código derivado de Apache-2.0 |
| Formato de pesos | safetensors (MLX); variantes fp16 (96 MB), 8bit (53 MB), 4bit (30 MB) |

## Arquitectura y entrenamiento

El modelo original es un sistema CTC (Connectionist Temporal Classification) con un encoder que opera a tasa de sílaba, diseñado para alinear secuencias de audio con transcripciones sin necesidad de segmentación previa. Con 50,5 millones de parámetros, se sitúa en la categoría de modelos ASR ultraligeros, lo que permite su despliegue en dispositivos con recursos limitados. La conversión a MLX reorganiza los pesos al layout de MLX y ofrece variantes en float16, 8-bit y 4-bit, además de un port del camino de inferencia por clip completo en el archivo `poopey_mlx.py`.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card original menciona que el conjunto FLEURS forma parte de los datos de entrenamiento, lo que puede inflar las métricas sobre ese conjunto. El modo de streaming en vivo del modelo original no ha sido portado a esta versión MLX, que solo soporta inferencia por clip completo.

## Capacidades

- Transcripción de voz a texto en tailandés e inglés con salida en caracteres tailandeses y latinos.
- Reconocimiento de audio en clips de hasta 30 segundos de duración.
- Ejecución on-device en Apple Silicon mediante MLX, sin necesidad de GPU dedicada.
- Cuantización a 4 y 8 bits con pérdida mínima de precisión (CER de 6,04 frente a 5,99 en fp32 sobre TVSpeech).
- Inferencia por clip completo con velocidad de 600 a 950 veces el tiempo real en un M1 Max.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo ASR puro).
- No soporta visión, audio generativo ni modo thinking.
- No es cargable por `mlx-audio` ni `mlx-audio-swift`; requiere el módulo standalone `poopey_mlx.py`.

## Casos de uso

- Transcripción local de notas de voz en aplicaciones de macOS: el modelo puede procesar clips de hasta 30 s en el propio dispositivo con 30 MB en 4 bits, sin enviar audio a la nube y con una latencia muy baja gracias a su velocidad de 780 a 950 veces el tiempo real.
- Subtitulado automático de reuniones y entrevistas en tailandés: con un CER de 6,04 sobre TVSpeech, es adecuado para generar borradores de transcripción que luego se revisan manualmente, especialmente en entornos donde la privacidad impide usar servicios en la nube.
- Asistentes de voz embebidos en aplicaciones de escritorio: al ejecutarse sobre MLX en Apple Silicon con un consumo de memoria de 0,15 a 0,24 GB en 4 bits, puede integrarse en un proceso ligero que escuche y transcriba comandos en tailandés o inglés.
- Indexación y búsqueda de archivos de audio: el modelo permite transcribir grandes volúmenes de grabaciones cortas en local para generar índices de texto searchables, aprovechando su throughput de cientos de veces el tiempo real.
- Prototipado rápido de pipelines ASR en investigación: su API simple (`load` + `transcribe`) y su reducido tamaño facilitan experimentos de evaluación y comparación con otros modelos sin necesidad de infraestructura GPU.
- Aplicaciones de accesibilidad para hablantes de tailandés: transcripción en tiempo casi real de conversaciones cara a cara en dispositivos portátiles Apple, con la limitación de clips de 30 s y sin modo streaming.
- Preprocesamiento de datos de voz para entrenamiento de otros modelos: generación de transcripciones automáticas de corpus en tailandés con un coste computacional mínimo y ejecución completamente local.

## Benchmarks y rendimiento

Resultados medidos sobre 100 clips de test muestreados aleatoriamente por conjunto (semilla fija), en Apple M1 Max con MLX, batch size 1, features calculadas en NumPy sobre CPU. Tasas de error en %, menor es mejor. Normalización: NFKC, minúsculas, solo letras/marcas/dígitos Unicode; tailandés como CER sin espacios, inglés como WER.

| Variante | TVSpeech th CER | FLEURS th CER | FLEURS en WER | Velocidad (x tiempo real) | Memoria pico |
|---|---|---|---|---|---|
| PyTorch referencia (`infer.py`, CPU) | 5,99 | 9,89 | 22,12 | ~170–200 | – |
| MLX fp32 | 5,99 | 9,89 | 22,12 | ~700–800 | 0,55–0,62 GB |
| MLX fp16 | 5,99 | 9,89 | 22,12 | ~600–860 | 0,25–0,31 GB |
| MLX 8-bit | 6,01 | 9,88 | 22,12 | ~790–950 | 0,19–0,29 GB |
| MLX 4-bit | 6,04 | 9,92 | 22,61 | ~780–950 | 0,15–0,24 GB |

El port MLX en fp32 produjo texto idéntico a la referencia PyTorch en 36 de 36 clips verificados.

Comparación con otros modelos tailandeses sobre los mismos 100 clips y el mismo método de puntuación:

| Modelo | Tamaño | TVSpeech th CER | FLEURS th CER |
|---|---|---|---|
| Qwen3-ASR-0.6B 4-bit (base) | 680 MB | 16,96 | 16,54 |
| typhoon-asr-qwen-0.6b-ctx 4-bit | 680 MB | 8,99 | 10,37 |
| Pathumma FastConformer-RNNT 114M fp16 | 221 MB | 10,30 | 6,01 |
| PoopeyASR-50M MLX 4-bit (este) | 30 MB | 6,04 | 9,92 |

Pathumma es mejor en FLEURS. La model card original lista FLEURS en los datos de entrenamiento, por lo que las puntuaciones en FLEURS pueden ser optimistas; TVSpeech no tiene split de entrenamiento en los datos de los autores. Los resultados del leaderboard original (Thai ASR Leaderboard, CER ponderado 13,33) fueron producidos con el código de los autores, no con esta conversión.

## Requisitos de hardware

- VRAM estimada: 0,15–0,24 GB en 4 bits, 0,19–0,29 GB en 8 bits, 0,25–0,31 GB en fp16 y 0,55–0,62 GB en fp32 (memoria pico medida en M1 Max).
- GPU recomendadas: Apple Silicon (M1 Max medido); no se han publicado mediciones en iPhone ni iPad.
- Cabe en cualquier GPU de consumo: el tamaño de 30 MB en 4 bits lo permite incluso en dispositivos con memoria muy limitada, aunque la implementación es específica de MLX.
- Opciones de despliegue: MLX con el módulo standalone `poopey_mlx.py`; no es compatible con `mlx-audio` ni `mlx-audio-swift`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: 600–950 veces el tiempo real en M1 Max según variante; la referencia PyTorch en CPU rinde 170–200 veces el tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Contexto audio | TVSpeech th CER | FLEURS th CER | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| PoopeyASR-50M MLX 4-bit (este) | 50,5 M | 30 MB | 30 s | 6,04 | 9,92 | cc-by-sa-4.0 | MLX, Hugging Face |
| Pathumma FastConformer-RNNT 114M fp16 | 114 M | 221 MB | no disponible | 10,30 | 6,01 | no disponible | Hugging Face |
| typhoon-asr-qwen-0.6b-ctx 4-bit | 0,6 B | 680 MB | no disponible | 8,99 | 10,37 | no disponible | Hugging Face |
| Qwen3-ASR-0.6B 4-bit (base) | 0,6 B | 680 MB | no disponible | 16,96 | 16,54 | no disponible | Hugging Face |

## Limitaciones y advertencias

- El inglés es mucho menos preciso que el tailandés: WER de 22,12–22,61 frente a CER de 5,99–6,04 en tailandés.
- El modelo solo escribe letras tailandesas y latinas; no genera otros alfabetos ni signos de puntuación.
- El audio de reuniones en campo lejano (far-field) es difícil de transcribir con precisión.
- La precisión más allá de clips de 30 s no está medida.
- El modo de streaming en vivo del modelo original no está portado; solo hay inferencia por clip completo.
- No es cargable por `mlx-audio` ni `mlx-audio-swift`; requiere el módulo standalone.
- Las métricas se basan en muestras pequeñas (100 clips por conjunto) y son solo indicativas; no se han medido en iPhone ni iPad.
- Las puntuaciones en FLEURS pueden ser optimistas porque ese conjunto figura en los datos de entrenamiento del modelo original.
- Licencia cc-by-sa-4.0: permite uso comercial pero exige compartir las obras derivadas bajo la misma licencia y atribuir al autor original; el código derivado está bajo Apache-2.0.
- Riesgo de alucinación y de errores de segmentación inherente a los modelos CTC, especialmente en audio ruidoso o con acentos no representados en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anusoft/poopeyasr-50m-th-en-mlx
- Modelo base original: https://huggingface.co/paxalabs/paxa-poopeyasr-50m
- Paper: https://arxiv.org/abs/2612.05198
- Repositorio GitHub original: https://github.com/paxalabs/paxa-poopeyasr
