# adventists-ai/DuplexJev-B-Qwen3-ASR-0.6B-Qwen3-0.6B

## Resumen

DuplexJev-B-Qwen3-ASR-0.6B-Qwen3-0.6B es un conector de decisión sobre voz desarrollado por adventists-ai. Combina un encoder de audio Qwen3-ASR-0.6B congelado con un LLM Qwen3-0.6B también congelado, unidos mediante un proyector SwiGLU entrenable de 9,4 millones de parámetros. El modelo no genera texto libre: cada pregunta tipada se resuelve como una distribución sobre un conjunto cerrado de opciones en un único token, sin pasos de decodificación y procesando varias preguntas por forward pass.

La relevancia del modelo está en su planteamiento de "speech-to-decision": en lugar de transcribir audio y razonar después, el conector aprende a alinear representaciones acústicas con las opciones de respuesta del LLM congelado. Esto permite latencias muy bajas (76 ms para 10 preguntas sobre un clip de 4,5 s en una H200) y un despliegue en edge, ya que el conjunto encoder + LLM + conector suma 790 millones de parámetros.

Esta variante concreta (sufijo B) se ha entrenado solo con alineamiento de contenido (destilación de transcripción R1–R2) y sin entrenamiento paralingüístico, por lo que el rendimiento en género y emoción está a nivel de azar. Es, por tanto, un punto de partida para fine-tuning propio de decisiones, no un modelo listo para producción en tareas paralingüísticas. Soporta chino e inglés y se distribuye con licencia Apache-2.0 para los pesos del conector.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio Qwen3-ASR-0.6B congelado + proyector SwiGLU (frame stacking) + LLM Qwen3-0.6B congelado; decisión como distribución de un token sobre opciones |
| Parametros totales | 790 M (encoder + LLM + conector); 9.441.024 parámetros en safetensors del repo (conector entrenable) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del encoder Qwen3-ASR y del LLM Qwen3-0.6B) |
| Tipos de cuantizacion | No disponible (la model card indica que no se han probado cuantizaciones ni NPUs on-device) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 para los pesos del conector; los modelos base conservan sus propias licencias |
| Formato de pesos | Safetensors (transformers, con código remoto personalizado) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de tres piezas: el encoder de audio Qwen3-ASR-0.6B (congelado) procesa la señal a 12,5 Hz y aplica frame stacking de 2, resultando en 6,25 tokens de audio por segundo; la última capa del encoder se proyecta mediante un proyector SwiGLU (variante B del conector, 9,4 M de parámetros entrenables) al espacio del LLM Qwen3-0.6B (congelado). Cada pregunta se formula como una pregunta con opciones cerradas y el modelo produce una distribución de un solo token sobre esas opciones, sin decodificación autoregresiva, lo que permite evaluar varias preguntas en un mismo forward pass.

El entrenamiento sigue la receta del paper: solo se entrena el conector, con destilación de transcripción en dos etapas (R1 y R2) sobre dos packs disjuntos de 0,5 M de enunciados cada uno, extraídos de la mezcla Ultravox v0.6, con 32.000 pasos por etapa y batch global de 16. Esta variante B no incluye entrenamiento paralingüístico, de modo que las salidas de género y emoción quedan a nivel de azar. La model card documenta una corrección (2026-11-30) relativa al embedding posicional sinusoidal no persistente del encoder bajo transformers ≥ 5, resuelta en el código del encoder remoto sin cambios en los pesos.

## Capacidades

- Decisión sobre voz en opciones cerradas: responde preguntas tipo test sobre un enunciado de audio en un único token, sin generación autoregresiva.
- Procesamiento por lotes de preguntas: múltiples preguntas por forward pass sobre el mismo clip de audio.
- Comprensión de contenido hablado en chino e inglés (alineamiento de transcripción).
- Soporte de preguntas y opciones en el idioma del audio (chino o inglés).
- Integración con la librería `duplexjev` (clase `Decider` y `Question`) y con transformers mediante código remoto.
- No soporta tool calling, function calling ni razonamiento multi-paso: el modelo no genera texto libre.
- No soporta visión, audio de salida ni modo thinking.
- Capacidades paralingüísticas (género, emoción) no entrenadas en esta variante: rendimiento a nivel de azar.

## Casos de uso

- Detección de fin de turno en asistentes de voz: con una pregunta binaria ("¿ha terminado de hablar el usuario?") el modelo resuelve el turn-taking en un solo token, lo que encaja en pipelines de diálogo full-duplex con latencias de decenas de milisegundos.
- Clasificación de intención en comandos de voz: preguntar por la intención entre un conjunto cerrado de opciones (clima, media, navegación, teléfono, chit-chat) para enrutar comandos en asistentes domésticos o de automoción.
- Enrutamiento de consultas en atención al cliente telefónica: decidir la categoría de la llamada a partir del audio antes de derivar a un agente humano o a un flujo automatizado, aprovechando el procesamiento por lotes de preguntas.
- Filtrado y triaje en edge: desplegar el conjunto de 790 M de parámetros en dispositivos con CPU o GPU pequeña para decidir si un fragmento de audio requiere procesamiento en la nube, reduciendo ancho de banda y coste.
- Punto de partida para fine-tuning de decisiones específicas de dominio: al ser un conector entrenable de 9,4 M de parámetros sobre bases congeladas, permite adaptar el modelo a taxonomías propias con un coste de entrenamiento bajo.
- Evaluación de contenido hablado en investigación: usar las decisiones de contenido (QA hablado) como sonda del alineamiento audio-texto en experimentos de speech-LLM, dado el bajo coste computacional por decisión.
- Preprocesado en pipelines de subtitulado o indexación: decidir propiedades del enunciado (idioma, tipo de contenido) antes de invocar un modelo ASR completo.

## Benchmarks y rendimiento

| Evaluacion (%) | Protocolo del paper | Defaults de `duplexjev` 0.2.1 |
|---|---:|---:|
| qa100 (QA hablado) | 36 | 45 |
| qa100, Qwen3-0.6B leyendo la transcripción | 45 | – |
| ZJU-ML (QA hablado, real + TTS) | 23 | – |
| Género, 800 enunciados reales | 54,1 | 51,0 |
| Emoción, 4 clases, 800 enunciados | 24,4 | 26,2 |

Como referencia, los conectores sobre Qwen3-32B alcanzan 90 en qa100, 89,9 en género y 90,0 en emoción. La latencia de un evento de decisión (10 preguntas, clip de 4,5 s, un forward pass, PyTorch plano) es de 76 ms en una H200 en bf16 y de 893 ms en 8 hilos de CPU (Xeon Platinum 8558, fp32, sin cuantizar). No se han probado NPUs on-device ni cuantización.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 790 M de parámetros totales, en bf16 el conjunto ocupa aproximadamente 1,6 GB de pesos, más activaciones del encoder de audio.
- GPU recomendadas: H200 para la latencia medida (76 ms por evento de decisión); cualquier GPU con al menos unos pocos GB de VRAM debería alojar el modelo en bf16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090, RTX 3090 y GPUs con 8 GB o más, aunque no hay cifras publicadas específicas.
- CPU: funciona en CPU (893 ms con 8 hilos en fp32 sin cuantizar); la model card lo describe como apto para "one small GPU or CPU".
- Opciones de despliegue: librería `duplexjev` (instalación `pip install "duplexjev[speech]>=0.2.1"`), transformers con código remoto personalizado; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 76 ms por evento de 10 preguntas en H200 bf16; 893 ms en CPU de 8 hilos fp32. No hay datos de throughput agregado ni de cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DuplexJev-B-Qwen3-ASR-0.6B-Qwen3-0.6B | 790 M totales (9,4 M entrenables) | No disponible | Decisión sobre voz en un token, edge | Apache-2.0 (conector) | Hugging Face, 166 descargas |
| Conectores DuplexJev sobre Qwen3-32B (adventists-ai) | No disponible | No disponible | Decisión sobre voz en un token, alta precisión | No disponible | Hugging Face (adventists-ai) |
| Qwen3-0.6B (LLM base) | 0,6 B | No disponible | LLM de texto | No disponible en la información | Hugging Face |
| Qwen3-ASR-0.6B (encoder base) | 0,6 B | No disponible | ASR | No disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Evaluado sobre habla leída o actuada y conjuntos de test pequeños (100–800 elementos); no evaluado con entrada en streaming.
- Los LLM pequeños responden mal a preguntas de conocimiento incluso leyendo la transcripción; el techo de qa100 está acotado por el propio Qwen3-0.6B (45 % leyendo transcripción).
- Esta variante no tiene entrenamiento paralingüístico: género y emoción están a nivel de azar (51,0 % y 26,2 % en los defaults), por lo que no debe usarse para esas tareas sin fine-tuning.
- Las etiquetas de emoción provienen de corpus actuados; no usar las salidas para tomar decisiones sobre personas.
- El conector solo funciona con el encoder y el LLM indicados; no es intercambiable con otras bases.
- Algunos corpus de entrenamiento (por ejemplo WenetSpeech, CoVoST 2) tienen licencia solo para uso no comercial; conviene revisarlos antes de un uso comercial, aunque los pesos del conector sean Apache-2.0.
- La licencia Apache-2.0 cubre los pesos del conector; los modelos base conservan sus propias licencias.
- Requiere transformers con código remoto y, en versiones ≥ 5, la corrección del embedding posicional del encoder (limpiar la caché de módulos remotos si se ejecutó antes del 2026-11-30).
- No se han probado cuantizaciones ni NPUs on-device, por lo que el rendimiento en despliegues edge reales no está caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adventists-ai/DuplexJev-B-Qwen3-ASR-0.6B-Qwen3-0.6B
- Encoder Qwen3-ASR-0.6B: https://huggingface.co/adventists-ai/Qwen3-ASR-0.6B-Encoder
- LLM base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Organización adventists-ai (conectores Qwen3-32B): https://huggingface.co/adventists-ai
- Repositorio de código y scripts: https://github.com/adventists-ai/duplexjev
- Web del proyecto: https://github.com/adventists-ai/duplexjev
- Cita del paper: Jin, Jie et al., "Batched Speech Decisions Without Decoding: Single-Token Supervision Lets a Frozen LLM Hear Beyond the Transcript", enviado a IEEE ICASSP 2027 (sin enlace directo disponible)
