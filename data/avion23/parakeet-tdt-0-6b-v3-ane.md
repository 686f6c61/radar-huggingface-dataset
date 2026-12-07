# avion23/parakeet-tdt-0.6b-v3-ane

## Resumen

`avion23/parakeet-tdt-0.6b-v3-ane` es una redistribución optimizada del modelo de reconocimiento automático del habla (ASR) `nvidia/parakeet-tdt-0.6b-v3`, adaptada específicamente para ejecutarse en la Apple Neural Engine (ANE) de los chips Apple Silicon. El autor, avion23, parte del checkpoint MLX publicado por `mlx-community` y aplica una cadena de transformaciones algebraicas y de calibración de pesos para que el modelo funcione íntegramente en la ANE sin desbordamientos en coma fija, manteniendo una tasa de error de palabra (WER) muy baja.

El modelo conserva la arquitectura FastConformer de NVIDIA con 24 capas de encoder, un flujo residual de 1024 canales y un vocabulario SentencePiece de 8192 piezas, con un total de 627 millones de parámetros. Incorpora decodificación TDT (Token-and-Duration Transducer) con 5 saltos de duración, lo que permite transcribir audio en 25 idiomas europeos con latencia reducida.

La relevancia de esta ficha radica en que documenta un caso poco habitual de portado de un modelo ASR de NVIDIA a hardware Apple mediante técnicas de gauge canonicalization (transformaciones que preservan la función) y simulación exacta de acumuladores de coma fija. El resultado es un bundle CoreML que ejecuta el 100% de las operaciones en ANE, algo relevante para aplicaciones de dictado en macOS e iOS que necesitan bajo consumo y alta privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer + TDT (Token-and-Duration Transducer), 24 capas de encoder, flujo residual de 1024 canales |
| Parametros totales | 627.052.166 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por segmentos de audio) |
| Tipos de cuantizacion | INT8 por fila para matrices lineales; pesos en coma fija Q16.16 para acumuladores ANE; safetensors en FP16/FP32 para MLX |
| Idiomas soportados | en, de, es, fr, it, pt, nl, pl, ru, uk, cs, sk, sl, hr, bg, ro, hu, el, lt, lv, et, fi, sv, da, mt (25 idiomas) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (MLX), CoreML (.mlpackage con ops ANE), GGUF no disponible |

## Arquitectura y entrenamiento

El modelo base es un FastConformer de NVIDIA con 24 capas de encoder, un flujo residual de 1024 canales y un vocabulario SentencePiece de 8192 piezas más el token `<blank>` y 5 saltos de duración TDT. La cabeza de decodificación es un transductor TDT que predice conjuntamente tokens y duraciones, lo que reduce el número de pasos de decodificación frente a un CTC o un transductor clásico. El checkpoint original fue entrenado por NVIDIA sobre datos multilingües no especificados en la información disponible.

El trabajo de avion23 no reentrena el modelo desde cero, sino que aplica un pipeline de optimización en seis etapas (Stages 0–5) sobre el checkpoint MLX. La etapa 0 mide la línea base y detecta dos peligros de hardware en ANE: normas L1 de las convoluciones depthwise plegadas con BatchNorm que alcanzan 903,47 (el acumulador Q16.16 de ANE satura por encima de 128,0) y picos de `sum(x^2)` en LayerNorm que llegan a 1,54e9 en la capa 0 con audio a 0 dBFS, muy por encima del límite de 32.768 del acumulador fijo. La etapa 1 aplica nueve transformaciones de gauge que preservan la función (centrado de offsets residuales, balanceo Conv-BN, zeroing de sesgos de claves de atención, ecualización Q/K y V/O, equilibrio de columnas Pre-LN, centrado del espacio nulo del softmax conjunto y balanceo ReLU) para mejorar el rango dinámico antes de cualquier cuantización con pérdida. Las etapas 2 y 3 (autodestilación con STE para ANE y puerta post-destilación) se evaluaron y se revirtieron según la model card.

El resultado es un bundle CoreML con 1.733 operaciones ANE (1.729 tras eliminar 4 operaciones de sesgo redundantes) y `ln_guard = "all"` con cero eventos `Inf` pegajosos. La evaluación se hace contra un conjunto determinista de 90 clips: 36 clips de LibriSpeech/Kokoro-82M con 646 palabras de referencia, 8 copias silenciosas a -52 dBFS con 143 palabras y 46 clips sin habla o de activación, más clips de estrés a 0 dBFS.

## Capacidades

- Transcripción de voz a texto multilingüe en 25 idiomas europeos, incluidos inglés, español, francés, alemán, italiano, portugués, neerlandés, polaco, ruso, ucraniano, checo, eslovaco, esloveno, croata, búlgaro, rumano, húngaro, griego, lituano, letón, estonio, finés, sueco, danés y maltés.
- Decodificación TDT con predicción conjunta de tokens y duraciones, lo que permite transcripciones con alineación temporal implícita.
- Ejecución íntegra en Apple Neural Engine mediante CoreML, sin intervención de CPU ni GPU en el grafo compilado.
- Funcionamiento en modo offline y local, sin llamadas a servicios externos.
- Robustez ante audio silencioso y clips sin habla, con control explícito de tokens no relacionados con voz (la model card reporta 57 tokens no-speech en la línea base y 4 palabras no-speech tras el bundle CoreML).
- Soporte de audio a 0 dBFS sin desbordamiento de acumuladores tras las transformaciones de gauge.
- No soporta tool calling, function calling, agentes, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Dictado por voz en macOS: la aplicación `ane-dictate` usa este bundle para transcribir dictado en tiempo real dentro del sistema operativo, aprovechando que el 100% de las operaciones corren en ANE y liberan CPU y GPU para otras tareas.
- Dictado en iOS (app Silba): el bundle CoreML se integra en `ane-dictate-ios` para ofrecer transcripción local en iPhone y iPad sin enviar audio a la nube, lo que es adecuado por privacidad y por consumo energético.
- Subtitulado offline de reuniones y clases: el modelo transcribe audio pregrabado en 25 idiomas europeos, con la ventaja de que el procesamiento es local y no requiere conexión.
- Transcripción de notas de voz en aplicaciones de productividad: al ser un modelo de 627 M de parámetros con decodificación TDT, la latencia es baja y el consumo energético contenido, lo que encaja en apps de notas que transcriben al vuelo.
- Accesibilidad para personas con discapacidad auditiva: la transcripción local en el dispositivo permite generar subtítulos en tiempo real sin depender de servicios externos, con el añadido de que el audio no sale del dispositivo.
- Investigación en ASR sobre hardware Apple: el pipeline de gauge canonicalization y la simulación de acumuladores Q16.16 documentados en la model card sirven como referencia para portar otros modelos de voz a ANE.
- Procesamiento por lotes de archivos de audio en servidores Mac: el formato MLX permite ejecutar el modelo en macOS sobre Apple Silicon para transcripciones masivas sin GPU dedicada.

## Benchmarks y rendimiento

Los datos de la model card corresponden a evaluaciones internas del pipeline, no a benchmarks públicos estándar. Se presentan a continuación.

| Metrica | Linea base MLX (stock) | Bundle CoreML ANE (stock) | Tras Stage 1 (algebraic gauges) |
|---|---|---|---|
| Fitness | 0.2980 | no disponible | 0.2980 |
| Loss | 334.594 | 2.493 | no disponible |
| WER live | 2,01% | 3,72% | no disponible |
| WER batch | 2,01% | no disponible | no disponible |
| WER quiet (-52 dBFS) | 2,10% | 3,50% | no disponible |
| Tokens no-speech | 57 | 4 | no disponible |
| Palabras de relleno | 20 | 2 | no disponible |
| max_ln_sum_x2 | 1.515 | no disponible | 1.515 (con ln_guard = "all") |
| max_folded_dw_l1 | 903,47 | no disponible | 16,00 |
| Matrices lineales que fallan umbral INT8 0,04 | 20 | no disponible | no disponible |
| Operaciones ANE | no aplica | 1.733 | 1.729 |

No se han publicado resultados de benchmarks públicos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo ASR y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo corre en Apple Neural Engine, no en GPU con VRAM dedicada. El repositorio ocupa 14,7 GB, aunque el peso efectivo del modelo es de 627 M de parámetros.
- GPU recomendadas: Apple Silicon con Neural Engine (series M1, M2, M3, M4 y posteriores). Para la variante MLX, cualquier chip Apple Silicon con memoria unificada suficiente.
- Cabe en GPU consumer: sí, en el sentido de que cabe en la memoria unificada de cualquier Mac con Apple Silicon; no está pensado para GPU NVIDIA o AMD.
- Opciones de despliegue: CoreML (bundle `.mlpackage` con ops ANE), MLX (librería `mlx`), y a través de las apps `ane-dictate` (macOS) y `ane-dictate-ios` (iOS). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo ASR.
- Latencia y throughput: no disponibles en la información proporcionada. La model card menciona 1.733 operaciones ANE y evaluación sobre 90 clips, pero no publica tiempos por clip ni RTF (factor de tiempo real).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| avion23/parakeet-tdt-0.6b-v3-ane | 627 M | 25 europeos | no disponible | CC-BY-4.0 | Apple Neural Engine |
| nvidia/parakeet-tdt-0.6b-v3 | 627 M | 25 europeos | no disponible | CC-BY-4.0 | GPU NVIDIA (NeMo) |
| mlx-community/parakeet-tdt-0.6b-v3 | 627 M | 25 europeos | no disponible | CC-BY-4.0 | Apple Silicon (MLX) |
| Whisper large-v3 (referencia) | 1.550 M | ~99 | 30 s por segmento | MIT | GPU / CPU |

La comparativa se limita a las variantes del mismo modelo base porque la información disponible no incluye benchmarks cruzados con otros sistemas ASR. La diferencia principal entre las tres variantes de Parakeet es el backend de ejecución: NeMo sobre GPU NVIDIA, MLX sobre Apple Silicon con GPU/CPU, y CoreML sobre ANE. El modelo de avion23 es el único de los tres que ejecuta el 100% de las operaciones en ANE, a costa de una WER ligeramente superior en la línea base CoreML (3,72% live frente a 2,01% en MLX) que se compensa parcialmente con las transformaciones de gauge.

## Limitaciones y advertencias

- La WER del bundle CoreML en línea base (3,72% live, 3,50% quiet) es superior a la del checkpoint MLX sin modificar (2,01% live, 2,10% quiet), por lo que la optimización para ANE introduce una degradación medible de precisión.
- El modelo está especializado en 25 idiomas europeos; no cubre otros idiomas y su rendimiento fuera de ese conjunto no está documentado.
- No es un modelo de lenguaje: no genera texto libre, no razona, no hace tool calling y no procesa visión. Solo transcribe audio.
- Riesgo de alucinación en pasajes sin habla: la model card reporta tokens no-speech en la línea base (57) y en el bundle CoreML (4), lo que indica que el modelo puede emitir palabras en silencios o ruido. El pipeline incluye clips de activación y no-speech para mitigarlo, pero no lo elimina por completo.
- La licencia CC-BY-4.0 permite uso comercial y redistribución en App Store con atribución a NVIDIA Corporation, enlace a la licencia y aviso de modificaciones. Es obligatorio mantener la atribución.
- El modelo depende de hardware Apple con Neural Engine; no es portable a GPU NVIDIA ni a CPU genérica sin reconversión.
- El pipeline de optimización se documenta con resultados de evaluación internos sobre 90 clips, no sobre benchmarks públicos, por lo que la generalización de las métricas es limitada.
- Las etapas 2 y 3 (autodestilación y puerta post-destilación) se revirtieron, lo que sugiere que las ganancias adicionales de precisión sobre la línea base no se materializaron en esta release.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/avion23/parakeet-tdt-0.6b-v3-ane
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Checkpoint MLX de origen: https://huggingface.co/mlx-community/parakeet-tdt-0.6b-v3
- Repositorio ane-dictate: https://github.com/avion23/ane-dictate
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
