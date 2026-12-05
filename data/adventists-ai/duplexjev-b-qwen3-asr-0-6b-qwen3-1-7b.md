# adventists-ai/DuplexJev-B-Qwen3-ASR-0.6B-Qwen3-1.7B

## Resumen

DuplexJev-B-Qwen3-ASR-0.6B-Qwen3-1.7B es un conector de decisión sobre voz desarrollado por Adventists.ai que combina un codificador de audio congelado (Qwen3-ASR-0.6B) con un LLM congelado (Qwen3-1.7B) mediante un proyector SwiGLU entrenable de 11,5 millones de parámetros. El modelo resuelve un problema concreto: convertir preguntas tipadas con opciones cerradas en una distribución de un solo token sobre dichas opciones, sin pasos de decodificación autoregresiva y procesando muchas preguntas por pasada forward.

La relevancia técnica está en su enfoque de "speech-to-decision": en lugar de transcribir y luego razonar, el conector alinea directamente el audio con la distribución de respuestas del LLM, lo que permite latencias de 44 ms en una H200 para un evento de 10 preguntas sobre un clip de 4,5 segundos. Es la variante de tamaño edge de la familia de conectores Qwen3-32B publicada con el paper de ICASSP 2027, entrenada con la misma receta.

El modelo está pensado para decisiones cortas y señales paralingüísticas (turno de palabra, intención, género), no para preguntas abiertas de conocimiento. Su variante B solo incluye alineación de contenido (destilación de transcripción R1–R2), sin entrenamiento paralingüístico, por lo que género y emoción están a nivel de azar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conector DuplexJev sobre encoder Qwen3-ASR-0.6B congelado + LLM Qwen3-1.7B congelado |
| Parámetros totales | 1917 M (encoder + LLM + conector); 11,5 M entrenables en safetensors del repo |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (no se han probado cuantizaciones; el autor indica que NPUs on-device y cuantización no han sido testeadas) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache-2.0 para los pesos del conector; los modelos base mantienen sus propias licencias |
| Formato de pesos | safetensors (librería transformers, código custom) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de tres piezas: el codificador de audio Qwen3-ASR-0.6B (congelado) produce tokens de audio a 12,5 Hz, que se agrupan de dos en dos (frame stacking) para dar 6,25 tokens de audio por segundo; la última capa del encoder pasa por un proyector SwiGLU (variante B, 11,5 M de parámetros entrenables) que alimenta al LLM Qwen3-1.7B (congelado). Cada pregunta tipada se convierte en una distribución de un solo token sobre sus opciones, sin decodificación autoregresiva, lo que permite evaluar muchas preguntas en una sola pasada forward.

El entrenamiento sigue la receta del paper: solo se entrena el conector, con destilación de transcripción en dos rondas (R1 y R2) sobre dos packs disjuntos de 0,5 M de utterances cada uno, extraídos de la mezcla Ultravox v0.6, con 32k pasos por pack y batch global de 16. Esta variante B no incluye entrenamiento paralingüístico. Existe una corrección publicada el 2026-11-30 relativa al embedding posicional sinusoidal del encoder Qwen3-ASR bajo transformers ≥ 5 (buffer no persistente que podía quedar sin inicializar); el fix está en el código del encoder remoto y no altera los pesos del repo.

## Capacidades

- Decisión sobre voz con opciones cerradas: responde preguntas tipadas leyendo el audio como una distribución de un solo token sobre las opciones.
- Procesamiento por lotes de múltiples preguntas en una sola pasada forward (sin pasos de decodificación).
- Detección de turno de palabra (si el usuario ha terminado de hablar).
- Clasificación de intención con conjuntos de etiquetas definidos por el usuario (clima, medios, navegación, teléfono, charla).
- Soporte bilingüe chino-inglés, con preguntas y opciones en el idioma correspondiente.
- Capacidad de lectura de transcripción heredada del LLM base (Qwen3-1.7B), aunque limitada por el tamaño del modelo.
- No soporta tool calling ni function calling de forma nativa.
- No soporta razonamiento multi-paso ni modo thinking.
- Sin capacidades de visión ni audio generativo.

## Casos de uso

- Detección de fin de turno en asistentes de voz: el modelo clasifica si el usuario ha terminado de hablar con una latencia de 44 ms en H200, adecuado para sistemas conversacionales full-duplex que necesitan decidir cuándo responder.
- Clasificación de intención en comandos de voz para domótica: con un conjunto cerrado de etiquetas (clima, medios, navegación) el conector resuelve la intención en una sola pasada, sin pipeline ASR + NLU separado.
- Enrutamiento de llamadas en atención al cliente: dado un conjunto de categorías de intención, el modelo asigna la llamada al departamento correspondiente procesando el audio directamente.
- Filtrado y triaje en dispositivos edge: con 1917 M de parámetros totales y solo 11,5 M entrenables, el modelo está dimensionado para GPUs pequeñas o CPU (2142 ms en 8 hilos Xeon en fp32 sin cuantizar).
- Punto de partida para fine-tuning de decisión propio: la variante B sirve como base para añadir entrenamiento paralingüístico específico del dominio sobre el conector.
- Evaluación por lotes de corpus de voz: al procesar muchas preguntas por forward pass, es adecuado para etiquetar grandes conjuntos de utterances con preguntas cerradas de forma eficiente.
- Investigación en alineación audio-LLM: permite estudiar cómo un LLM congelado interpreta información más allá de la transcripción mediante supervisión de un solo token.

## Benchmarks y rendimiento

| Evaluación (%) | Protocolo del paper | Defaults de duplexjev 0.2.1 |
|---|---:|---:|
| qa100 (QA hablado) | 60 | 43 |
| qa100, Qwen3-1.7B leyendo la transcripción | 66 | – |
| ZJU-ML (QA hablado, real + TTS) | 36 | – |
| Género, 800 utterances reales | 49,2 | 55,4 |
| Emoción, 4 clases, 800 utterances | 30,5 | 28,0 |

Como referencia, los conectores Qwen3-32B de la misma familia alcanzan 90 en qa100, 89,9 en género y 90,0 en emoción.

Latencia de un evento de decisión (10 preguntas, clip de 4,5 s, una pasada forward, duplexjev 0.2.1, PyTorch plano): 44 ms en una H200 en bf16; 2142 ms en 8 hilos de CPU (Xeon Platinum 8558, fp32, sin cuantizar).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 1917 M de parámetros totales, en bf16 se sitúa en torno a 4 GB de pesos, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: H200 para la latencia de referencia (44 ms por evento de 10 preguntas); el autor indica que cabe en "una GPU pequeña o CPU".
- Cabe en GPU de consumo: sí, por tamaño (1917 M de parámetros), aunque no se han publicado pruebas en RTX 4090 ni similares.
- Despliegue: paquete `duplexjev[speech]>=0.2.1` sobre transformers (versiones 4.51–4.55 fijadas por el paquete); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 44 ms en H200 (bf16); 2142 ms en 8 hilos de CPU (fp32, sin cuantizar). NPUs on-device y cuantización no han sido probadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | qa100 | Género | Emoción | Licencia |
|---|---|---:|---:|---:|---:|---|
| DuplexJev-B-Qwen3-ASR-0.6B-Qwen3-1.7B | 1917 M (11,5 M entrenables) | no disponible | 60 / 43 | 49,2 / 55,4 | 30,5 / 28,0 | Apache-2.0 (conector) |
| Conectores DuplexJev Qwen3-32B (familia) | no disponible | no disponible | 90 | 89,9 | 90,0 | no disponible |
| Qwen3-1.7B leyendo transcripción | 1,7 B | no disponible | 66 | – | – | Apache-2.0 (modelo base) |

## Limitaciones y advertencias

- Evaluado sobre habla leída o actuada y conjuntos de test pequeños (100–800 ítems); no evaluado en entrada en streaming.
- Los LLM pequeños responden mal a preguntas de conocimiento incluso leyendo la transcripción; el techo de qa100 está limitado por el propio Qwen3-1.7B (66 % leyendo transcripción).
- Las etiquetas de emoción provienen de corpus actuados; no deben usarse para tomar decisiones sobre personas.
- El conector solo funciona con el encoder y el LLM indicados; no es intercambiable.
- Esta variante B no tiene entrenamiento paralingüístico: género y emoción están a nivel de azar en el protocolo del paper.
- Sensibilidad al enunciado del prompt: el QA hablado con LLM pequeño varía notablemente entre el protocolo del paper y los defaults del paquete (60 frente a 43).
- Licencia Apache-2.0 solo para los pesos del conector; algunos corpus de entrenamiento (WenetSpeech, CoVoST 2) tienen licencia solo para uso no comercial, lo que debe verificarse antes de un uso comercial.
- Bajo transformers ≥ 5, versiones anteriores al fix del 2026-11-30 podían dejar el embedding posicional del encoder sin inicializar; es necesario limpiar la caché de código remoto y recargar.
- Solo soporta chino e inglés.

## Enlaces

- Hugging Face: https://huggingface.co/adventists-ai/DuplexJev-B-Qwen3-ASR-0.6B-Qwen3-1.7B
- Encoder Qwen3-ASR-0.6B: https://huggingface.co/adventists-ai/Qwen3-ASR-0.6B-Encoder
- Modelo base LLM: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de código: https://github.com/adventists-ai/duplexjev
- Organización en Hugging Face: https://huggingface.co/adventists-ai
- Web del proyecto: https://github.com/adventists-ai/duplexjev
