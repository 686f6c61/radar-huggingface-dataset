# GokseninMuhammet/rnnt-icelandic-samromur-scratch

## Resumen

El modelo `rnnt-icelandic-samromur-scratch` es un sistema de reconocimiento automático del habla (ASR) basado en una arquitectura RNN-Transducer, entrenado desde cero (sin pesos preentrenados) para el islandés. Lo desarrolla Muhammet Çelik en el marco de un proyecto de curso de la Universidad de Estinye (İstinye University), y se publica como un checkpoint de referencia para la familia "Transducer (RNN-T)" dentro de un benchmark comparativo de ASR para islandés.

El modelo resuelve el problema de la transcripción de voz a texto en islandés, un idioma de bajos recursos para el que no existía ningún transducer publicado (el autor indica que `nvidia/parakeet-tdt-0.6b-v3` no soporta islandés). Se entrena sobre 15 horas de habla leída del corpus Samrómur 21.05, sin modelo de lenguaje externo, y constituye una línea base reproducible más que un sistema listo para producción.

Con 9,19 millones de parámetros, es un modelo muy compacto que cabe en cualquier GPU consumer y se entrenó en una única Tesla T4 en poco más de una hora. Su relevancia es metodológica: documenta un pipeline completo (features log-mel, encoder Transformer, red de predicción LSTM, joiner aditivo) con código, datos y evaluación abiertos, y sirve como punto de partida para futuras mejoras en ASR islandés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-Transducer (RNN-T): encoder Transformer pre-norm de 8 capas + red de predicción LSTM + joiner aditivo |
| Parametros totales | 9.187.750 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; clips de entrenamiento de hasta 16 s) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `state_dict` en fp32/fp16; no se publican versiones GGUF ni ONNX) |
| Idiomas soportados | islandés (is) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch `state_dict` (`best.pt`) con su `Config`; requiere el código del repositorio para cargarse |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura clásica de RNN-Transducer. La entrada son features log-mel de 80 dimensiones (ventana de 25 ms, salto de 10 ms) con normalización por enunciado de media y varianza, y SpecAugment aplicado durante el entrenamiento. El encoder aplica dos convoluciones con stride 2 (submuestreo 4×, tramas de 40 ms) seguidas de un Transformer pre-norm de 8 capas con d=256, 4 cabezas y FFN de 1024. La red de predicción es una LSTM de 1 capa con dimensión 320 que parte del símbolo blank, y el joiner es aditivo con activación tanh sobre un vocabulario de 38 símbolos (letras minúsculas islandesas, frontera de palabra `|`, `[PAD]` como blank y `[UNK]`), construido solo con el conjunto de entrenamiento.

El entrenamiento usó 10.486 enunciados (14,99 h) de habla leída de Samrómur 21.05, descartando dos clips de más de 16 s, con la pérdida `torchaudio.functional.rnnt_loss`. Se empleó AdamW con LR pico de 1e-3, 2.000 pasos de warmup, decaimiento coseno, weight decay 1e-3, clipping de gradiente 5 y fp16, durante 60 épocas (13.740 actualizaciones) con lotes de como máximo 240 s de audio rellenado. El mejor checkpoint fue la época 56, seleccionada por WER de desarrollo. Todo el entrenamiento se realizó en una Tesla T4 de Google Colab en 1 h 1 min, con un pico de memoria GPU de 2,6 GB y semilla 2105. Antes del entrenamiento completo, el notebook verifica que el modelo memoriza 32 clips (pérdida de 431 a 0,018, transcripciones exactas).

## Capacidades

- Reconocimiento automático del habla en islandés sobre audio de 16 kHz, con features log-mel de 80 dimensiones.
- Decodificación greedy por lotes (batched greedy) sin modelo de lenguaje externo.
- Vocabulario a nivel de carácter con frontera de palabra, lo que permite reconstruir palabras a partir de la secuencia de símbolos.
- Entrenamiento y evaluación reproducibles: el repositorio incluye scripts de entrenamiento, notebook y tests.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente acústico-secuencial.
- No tiene capacidades multimodales más allá del audio de entrada ni modo "thinking".
- No soporta otros idiomas distintos del islandés.

## Casos de uso

- Investigación y docencia en ASR de bajos recursos: sirve como línea base reproducible para comparar arquitecturas (CTC, Transformer, Conformer) sobre el mismo corpus islandés, gracias a su código y splits congelados.
- Transcripción de habla leída en islandés en entornos controlados: útil para digitalizar lecturas, audiolibros o corpus de voz con condiciones acústicas limpias, donde el WER de 68,95 % es tolerable como borrador a revisar.
- Generación de pseudo-etiquetas para preentrenamiento: sus hipótesis pueden filtrarse y usarse para arrancar modelos mayores o para aumentar datos de entrenamiento de sistemas posteriores.
- Prototipado rápido en hardware modesto: con 9,19 M de parámetros y 2,6 GB de pico en entrenamiento, cabe en cualquier GPU consumer y permite iterar en local.
- Evaluación de normalización de texto y métricas: el pipeline incluye normalización (minúsculas, NFC, eliminación de puntuación) reutilizable para construir evaluaciones de WER/CER en islandés.
- Pruebas de integración de pipelines ASR: su factor de tiempo real de 0,0027 en una T4 permite validar extremo a extremo un flujo de carga de audio, extracción de features y decodificación antes de sustituir el modelo por uno mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre los splits congelados v1 de Samrómur 21.05, disjuntos por hablante, decodificación greedy por lotes y sin modelo de lenguaje. Normalización: minúsculas, Unicode NFC y eliminación de puntuación y símbolos.

| Split | Enunciados | WER | CER |
|---|---:|---:|---:|
| dev (selección de checkpoint, época 56) | 1.314 | 65,50 % | 28,61 % |
| test (decodificado una vez) | 1.884 | 68,95 % | 30,54 % |

Velocidad de decodificación en una Tesla T4: factor de tiempo real de 0,0027 en test, incluyendo la carga de audio. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB (modelo de 9,19 M de parámetros; el pico de memoria en entrenamiento fue de 2,6 GB en fp16 con lotes de 240 s de audio).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor usó una Tesla T4. También funciona en CPU para inferencia puntual.
- Cabe en GPU consumer: sí, en cualquier RTX o GTX moderna e incluso en hardware integrado para audio corto.
- Opciones de despliegue: no hay soporte nativo en vLLM, llama.cpp, Ollama ni TGI; el despliegue requiere cargar el `state_dict` con el código del repositorio (`training/train_rnnt.py`) y ejecutar `model.greedy(...)`. Es posible exportarlo a TorchScript u ONNX, pero no se proporciona en la información disponible.
- Latencia y throughput: factor de tiempo real de 0,0027 en una T4, es decir, aproximadamente 370 veces más rápido que tiempo real en decodificación greedy por lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | WER islandés | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rnnt-icelandic-samromur-scratch` | 9,19 M | clips de hasta 16 s en entrenamiento | 68,95 % (test, sin LM) | CC BY 4.0 | Hugging Face + GitHub |
| `nvidia/parakeet-tdt-0.6b-v3` | 0,6 B | audio largo | no soporta islandés | CC BY 4.0 | Hugging Face |
| Alternativas ASR islandés (p. ej. wav2vec 2.0 o Whisper ajustados) | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor señala explícitamente que no existía ningún transducer islandés publicado y que `nvidia/parakeet-tdt-0.6b-v3` no cubre el islandés, por lo que la comparación directa con sistemas equivalentes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Entrenado desde cero con solo 15 h de habla leída: se espera un error mucho mayor en habla espontánea o con ruido.
- Sin modelo de lenguaje: muchos errores son palabras unidas o separadas y faltas de ortografía; el CER (30,54 %) es mucho menor que el WER (68,95 %), lo que refleja ese patrón.
- Los números deben escribirse como palabras, tal y como aparecen en las transcripciones de entrenamiento.
- El WER de desarrollo seguía bajando lentamente en la época 60; un entrenamiento más largo probablemente mejoraría los resultados.
- El checkpoint es un `state_dict` de PyTorch que requiere el código del repositorio; no hay versiones GGUF, ONNX ni integraciones listas para frameworks de serving.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero hereda las condiciones de los datos Samrómur 21.05 (Mollberg et al., LREC 2020); el código del repositorio tiene licencia MIT propia.
- Riesgo de alucinación y sesgos: al ser un modelo acústico pequeño sin LM, puede producir secuencias plausibles pero incorrectas; no se documentan análisis de sesgos por género, edad o acento.
- No apto para producción sin un modelo de lenguaje y un post-procesado que corrijan la segmentación de palabras y la ortografía.

## Enlaces

- Hugging Face: https://huggingface.co/GokseninMuhammet/rnnt-icelandic-samromur-scratch
- Repositorio de código, datos y benchmark: https://github.com/RanimAlyaseen/icelandic-asr-project3
- Corpus Samrómur 21.05 (Mollberg et al., LREC 2020): no disponible en la información proporcionada
- Modelo de referencia citado: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
