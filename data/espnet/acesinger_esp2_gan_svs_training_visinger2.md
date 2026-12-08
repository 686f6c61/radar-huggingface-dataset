# espnet/acesinger_esp2_gan_svs_training_visinger2

## Resumen

El modelo `espnet/acesinger_esp2_gan_svs_training_visinger2` es un sistema de síntesis de voz cantada (singing voice synthesis, SVS) desarrollado dentro del ecosistema ESPnet, en concreto para la receta `egs3/acesinger/esp2_gan_svs`. Lo firma el usuario `jjiang4` del proyecto ESPnet y se distribuye como un bundle empaquetado de un experimento de entrenamiento concreto (`training_visinger2`) sobre el corpus `acesinger`. No es un modelo de lenguaje: es un generador acústico condicionado por partitura y fonemas que produce audio de voz cantada a 44,1 kHz.

Técnicamente se apoya en la arquitectura VITS con generador y vocoder de tipo VISinger2, un enfoque de síntesis end-to-end que combina un encoder de texto, un encoder posterior, un bloque de flujo normalizador y un decodificador con upsampling progresivo. El modelo tiene 107.319.495 parámetros entrenables en `float32` (unos 429 MB de pesos), lo que lo sitúa en el rango de los sistemas TTS/SVS ligeros y desplegables en hardware modesto.

Su relevancia es acotada pero clara: es un artefacto reproducible de investigación para la síntesis de voz cantada en el corpus ACESinger, con métricas objetivas (f0corr, f0rmse, MCD) y subjetivas (SingMOS) publicadas en la propia model card. Resulta útil para quien quiera reproducir el pipeline ESPnet3 de SVS, evaluar el sistema `esp2_gan_svs` o servir de punto de partida para ajuste fino sobre otros corpus cantados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS con generador y vocoder VISinger2 (GAN end-to-end para SVS) |
| Parámetros totales | 107.319.495 (todos entrenables) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio condicionado por secuencia de fonemas y partitura; no hay ventana de contexto de texto) |
| Tipos de cuantización | no disponible (pesos en `torch.float32`) |
| Idiomas soportados | no disponibles explícitamente; el corpus ACESinger es de canto, el ejemplo de la model card usa fonemas tipo inglés (`y_v`, `l_in`) |
| Licencia | no disponible |
| Formato de pesos | bundle `model_pack` de ESPnet3 (checkpoint PyTorch, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El sistema es un VITS adaptado a síntesis de voz cantada. El generador VISinger2 incluye un encoder de texto con 6 bloques, atención relativa y estilo macaron, un encoder posterior convolucional de 8 capas, un flujo normalizador de 4 capas y un decodificador con escalas de upsampling `[8, 8, 4, 2]` y kernels `[16, 16, 8, 4]`, con 64 armónicos y bloques residuales de kernels `[3, 7, 11]`. El discriminador es también VISinger2, con una escala y downsampling por `AvgPool1d`. La entrada combina etiquetas de fonemas con tiempos, una partitura (tempo, notas con inicio/fin, letra, pitch MIDI y fonemas) y un identificador de hablante (`sids`), con 31 hablantes configurados (`spks: 31`).

El preprocesado usa features fbank de 80 mels a 44,1 kHz con `n_fft=2048`, `hop_length=512`, `win_length=2048`, `fmin=80` y `fmax=22050`, normalización `global_mvn` con estadísticas calculadas sobre el split de entrenamiento, y extracción de pitch con DIO (`f0min=80`, `f0max=810`). El entrenamiento se realizó con 4 dispositivos en un solo nodo (`num_device: 4`, `num_nodes: 1`) sobre el corpus ACESinger, con splits train/valid y sin split de test configurado en el `DataOrganizer` (aunque la model card reporta métricas sobre `test`, presumiblemente evaluadas con otro pipeline). No se detalla el número de tokens, la composición exacta del dataset ni si hubo RLHF/DPO (no aplica a un modelo generativo de audio de este tipo).

## Capacidades

- Síntesis de voz cantada a partir de partitura y fonemas: genera waveform a 44,1 kHz condicionada por tempo, notas (inicio, fin, letra, pitch MIDI) y fonemas con tiempos.
- Control de pitch explícito mediante la partitura MIDI, lo que permite fijar la melodía de forma determinista.
- Soporte multi-hablante con 31 identificadores de hablante (`spks: 31`).
- Generación end-to-end (texto/fonemas + score → audio) sin vocoder externo, gracias al generador VISinger2.
- Entrada fonética directa (token type `phn`), lo que facilita el control y la integración con front-ends lingüísticos propios.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No soporta visión, audio de entrada ni modo thinking.
- Capacidades multilingües: no documentadas; el ejemplo de la model card usa fonemas tipo inglés, pero el corpus ACESinger y los idiomas cubiertos no se especifican.

## Casos de uso

- Reproducción de experimentos ESPnet3: cargar el bundle con `InferenceModel.from_pretrained` y verificar las métricas publicadas (f0corr, f0rmse, MCD, SingMOS) sobre el corpus ACESinger, útil para validar pipelines de investigación.
- Generación de demos de voz cantada: dado un score MIDI con letra y fonemas, producir audio de una frase cantada para prototipos de aplicaciones musicales o asistentes de composición.
- Ajuste fino sobre otros corpus cantados: al ser un VITS/VISinger2 de 107 M de parámetros, sirve como inicialización para transfer learning en dominios vocales distintos con recursos limitados.
- Investigación en prosodia y entonación cantada: el control explícito de pitch MIDI y la métrica f0corr permiten estudiar la fidelidad de la entonación generada frente a la partitura.
- Evaluación comparativa de sistemas SVS: usar el modelo como baseline `esp2_gan_svs` frente a otros sistemas ESPnet (p. ej. variantes no GAN) con las mismas métricas objetivas.
- Síntesis multi-hablante controlada: seleccionar entre los 31 hablantes configurados para generar la misma melodía con distintos timbres, útil en estudios de percepción o datasets sintéticos de canto.
- Integración en herramientas de producción musical: aunque no es un producto, el modelo puede envolverse en un servicio que reciba partitura y fonemas y devuelva un WAV, siempre que la licencia lo permita (actualmente no disponible).

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split `test` del corpus ACESinger:

| Dataset | f0corr | f0rmse | MCD | SingMOS |
|---|---|---|---|---|
| test | 0,679 | 59,29 | 5,763 | 4,381 |

No se han publicado resultados comparativos con otros sistemas en la información disponible. Los valores de f0rmse y MCD son los reportados por el autor; no se dispone de detalles sobre la escala exacta ni sobre el protocolo de evaluación de SingMOS.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 107 M de parámetros en `float32` (~429 MB de pesos) más 4,59 M de buffers (~18 MB); en la práctica cabe en GPUs con 4-8 GB de VRAM, incluyendo tarjetas de consumo.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB (RTX 3060, RTX 4060, RTX 4090, A100, H100). El cuello de botella es el decodificador de audio, no la memoria de pesos.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más.
- Opciones de despliegue: el bundle está pensado para `espnet3.publication.InferenceModel` con `trust_user_code=True`; no se documentan exportaciones a ONNX, GGUF, vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. Al ser un modelo de audio end-to-end con upsampling `[8, 8, 4, 2]` a 44,1 kHz, la latencia dependerá de la longitud de la secuencia de fonemas y de la GPU; no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| espnet/acesinger_esp2_gan_svs_training_visinger2 | VITS + VISinger2 (SVS) | 107,3 M | 44,1 kHz, multi-hablante (31) | no disponible | Hugging Face (ESPnet) |
| Otros bundles ESPnet `esp2_gan_svs` sobre ACESinger | VITS + VISinger2 (SVS) | variable | 44,1 kHz | no disponible | Hugging Face (ESPnet) |
| Sistemas SVS tipo DiffSinger / VISinger2 estándar | Difusión / VITS | variable (decenas a cientos de M) | 44,1 kHz típicamente | variable | Repos públicos de investigación |

No se dispone de datos de benchmarks comparativos con estos sistemas en la información proporcionada, por lo que la comparación se limita a parámetros, tipo de arquitectura y disponibilidad.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin verificar los términos del repositorio y del corpus ACESinger.
- Sesgos conocidos: no documentados; al entrenarse sobre un corpus cantado concreto, el timbre, el estilo y los idiomas cubiertos estarán sesgados hacia ese corpus.
- Riesgo de artefactos acústicos: como todo modelo GAN de audio, puede producir ruido, inestabilidad en notas largas o desviaciones de pitch; el f0rmse reportado (59,29) y el MCD (5,763) indican margen de mejora en fidelidad.
- Dependencia del front-end: la calidad depende de la corrección de los fonemas y de la partitura de entrada; errores en la alineación o en el pitch MIDI degradan la salida.
- Idiomas: no se especifican los idiomas soportados; el ejemplo usa fonemas tipo inglés, pero no hay garantía para otros idiomas.
- Naturaleza del artefacto: es un bundle de investigación empaquetado desde un experimento concreto (`training_visinger2`), no un modelo con API estable ni garantías de mantenimiento.
- Uso responsable: la síntesis de voz cantada puede emplearse para suplantación de identidad vocal; conviene aplicar medidas de consentimiento y trazabilidad si se despliega en producción.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K, ni usarse para tareas de texto.

## Enlaces

- Hugging Face: https://huggingface.co/espnet/acesinger_esp2_gan_svs_training_visinger2
- Repositorio ESPnet (origen del fork del autor): https://github.com/espnet/espnet
- Fork indicado en la model card: https://github.com/Ting-Justin-Jiang/espnet
- Receta ESPnet3: `egs3/acesinger/esp2_gan_svs` (referenciada en la model card; no se proporciona URL directa)
- Corpus ACESinger: no se proporciona URL en la información disponible
- Paper de VISinger2: no se proporciona enlace en la información disponible
- Demo o espacio asociado: no disponible
