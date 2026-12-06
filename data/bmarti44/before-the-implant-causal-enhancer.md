# bmarti44/before-the-implant-causal-enhancer

## Resumen

Before the Implant es un modelo de mejora de voz (speech enhancement) de dominio público, desarrollado por el autor de Hugging Face bmarti44 en el contexto del proyecto "Before the Implant". Se trata de una red neuronal convolucional de tipo Conv-TasNet estrictamente causal que recibe una forma de onda ruidosa a 16 kHz y devuelve una versión limpia de la misma, sin mirar nunca hacia delante en el tiempo. El objetivo declarado es mejorar la inteligibilidad de la voz antes de que la señal llegue al procesador de sonido de un implante coclear, un escenario en el que los usuarios suelen oír bien en silencio pero tienen dificultades con ruido de fondo y múltiples interlocutores.

Con solo 602.510 parámetros, el modelo es extremadamente ligero y está pensado para despliegue de baja latencia. Declara una latencia algorítmica de 5,88 ms sin contar el cómputo y cero lookahead, lo que lo hace apto para procesamiento en tiempo real en dispositivos con recursos limitados. La arquitectura es una variante de Conv-TasNet causal (`CausalTasNetEnh`) que opera directamente sobre la forma de onda, sin extracción de características espectrales previa.

El modelo se publica bajo licencia MIT, con pesos en safetensors y código PyTorch. La model card incluye una fe de erratas relevante: los pesos por defecto y el seed 19 invierten la polaridad de la onda y añaden un offset de continua, lo que afecta a la reproducción y mezcla de la señal aunque no a las métricas de evaluación publicadas. El autor aún no ha publicado una corrección en código, pero documenta un parche de post-procesado verificado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conv-TasNet causal (`CausalTasNetEnh`), dominio de forma de onda |
| Parámetros totales | 602.510 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; procesamiento por muestras con retardo fijo de 63 muestras |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un enhancer de forma de onda de estilo Conv-TasNet estrictamente causal. Procesa la señal de audio directamente en el dominio temporal, sin ventanas ni transformadas, y produce una salida retardada exactamente `DELAY = 63` muestras: `out[63 + n]` estima la muestra limpia `[n]`. La causalidad está verificada mediante una prueba de invariancia de sufijo en `model_causal.py`. La entrada es mono a 16 kHz y la latencia algorítmica declarada es de 5,88 ms excluyendo el cómputo.

El entrenamiento se realizó sobre mezclas sintéticas derivadas de `openslr/librispeech_asr`, con hablantes no vistos en el conjunto de evaluación. La pérdida empleada no distingue el signo de la onda, lo que explica que la polaridad de la salida quedara fijada por azar en las primeras fases del entrenamiento. Se entrenaron tres semillas (la por defecto, seed 20261117, más seed18 y seed19). La model card menciona que el bucle de investigación fue ejecutado por Muse Wonder Full (Meta) bajo dirección del autor, con Codex Astra como revisor independiente y Claude (Anthropic) en los experimentos finales y el empaquetado. No se detalla el número de tokens ni la composición exacta del dataset más allá de LibriSpeech.

## Capacidades

- Mejora de voz mono a 16 kHz: reducción de ruido y separación de un interlocutor frente a ruido de fondo.
- Procesamiento estrictamente causal con cero lookahead, apto para streaming en tiempo real.
- Baja latencia algorítmica (5,88 ms sin cómputo) y retardo fijo de 63 muestras.
- Manejo de escenarios de "multitud" con 8-12 hablantes solapados.
- Salida de audio a audio con la misma longitud y frecuencia de muestreo que la entrada.
- Interfaz CLI (`enhance.py`) y API Python (`load_model`, `enhance`).
- Uso directo del tensor del modelo: `model(x)` con entrada `(batch, samples)` float a 16 kHz.
- No soporta tool calling, function calling, agentes, visión, audio de entrada más allá de la forma de onda ni razonamiento multi-paso; es un modelo puramente de procesamiento de señal.

## Casos de uso

- Preprocesado para implantes cocleares: el modelo limpia la voz antes de que llegue al procesador del implante, con latencia de milisegundos compatible con audífonos e implantes en tiempo real. Es el caso para el que fue diseñado.
- Cancelación de ruido en llamadas VoIP: al ser causal y ligero, puede insertarse en el pipeline de captura de micrófono de una aplicación de videoconferencia para reducir ruido de fondo sin introducir retardos perceptibles.
- Dispositivos de asistencia auditiva embebidos: sus 602.510 parámetros permiten ejecución en CPU o microcontroladores con presupuesto de memoria reducido, integrándose en audífonos o procesadores portátiles.
- Transcripción previa a ASR: como etapa de preprocesado antes de un sistema de reconocimiento automático de voz, mejora la relación señal-ruido de la entrada y puede reducir la tasa de error en entornos ruidosos.
- Grabación de campo y periodismo: limpieza de entrevistas captadas en entornos con múltiples voces, donde el modelo aísla la voz principal frente a 8-12 hablantes solapados.
- Prototipado e investigación en mejora de voz causal: su tamaño y licencia MIT lo hacen útil como baseline reproducible para experimentos de separación y enhancement en tiempo real.
- Sistemas de megafonía y intercomunicadores: reducción de ruido en tiempo real en cabinas o puestos de atención al público con ruido ambiental.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre banco sintético in-silico, media de 3 semillas de entrenamiento, medidos frente a la mezcla sin procesar, con hablantes no vistos en entrenamiento. "Crowd" se refiere a 8-12 hablantes solapados.

| Métrica | Resultado |
|---|---|
| Crowd ΔSI-SDR | +3,51 dB |
| Crowd ΔSTOI | +0,035 |
| Correlación con electrodograma ACE simulado (8 de 22) | +0,072 |
| Crowd a 0 dB | +4,65 dB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de audio. No se dispone de comparación numérica con otros modelos de enhancement en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 602.510 parámetros en float32 los pesos ocupan aproximadamente 2,4 MB, y el grueso del consumo proviene de los buffers de activación de la convolución.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo está pensado para CPU. Una RTX 4090 o A100 lo ejecutarán con holgura, pero no son necesarias.
- Cabe en cualquier GPU de consumo, e incluso en CPU y en dispositivos embebidos con pocos cientos de MB de RAM.
- Opciones de despliegue: PyTorch nativo (el repo incluye `enhance.py` y `model_causal.py`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: latencia algorítmica de 5,88 ms sin contar cómputo; el throughput real no está publicado y dependerá del hardware.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni especificaciones de modelos comparables en la información disponible. Como referencia cualitativa, los enhancers de voz causales de la familia Conv-TasNet suelen manejarse en rangos de 1-10 M de parámetros; este modelo es notablemente más pequeño (0,6 M). No se dispone de comparación numérica con alternativas concretas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Before the Implant causal enhancer | 602.510 | no aplica (streaming causal) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Polaridad invertida: los pesos por defecto (`model.safetensors`, seed 17) y `seed19.safetensors` generan una onda invertida; `seed18.safetensors` no. Afecta a reproducción y mezcla, no a las métricas publicadas.
- Offset de continua: la última capa añade una constante a cada muestra (+0,110 en seed 17, −0,165 en seed 18, −0,146 en seed 19). La voz resultante queda más silenciosa que la entrada (2,3 dB en el modelo por defecto, 3,9 dB en seed 18, 3,1 dB en seed 19) pese a que el RMS del archivo se restaura.
- No hay corrección de código publicada; el autor documenta un parche de post-procesado verificado (corregir signo, eliminar offset, restaurar nivel y limitar picos a −1 dBFS) que no superó la regla registrada completa por entradas fuera de escala completa.
- Entrenado y evaluado únicamente en inglés; no se garantiza comportamiento en otros idiomas.
- Evaluación exclusivamente in-silico sobre mezclas sintéticas de LibriSpeech; no hay validación con usuarios reales de implante coclear ni en hardware de implante.
- Riesgo de artefactos y de sobre-suprimir la voz en condiciones no representadas en el entrenamiento.
- Licencia MIT: permite uso comercial, pero el modelo se distribuye sin garantías y con los defectos de salida documentados.
- No apto para tareas de lenguaje, razonamiento o generación de texto; es un procesador de señal de audio.

## Enlaces

- Hugging Face: https://huggingface.co/bmarti44/before-the-implant-causal-enhancer
- Proyecto y relato: https://beforetheimplant.com
- Código y registro de investigación: https://github.com/bmarti44/meta-hackathon-deaf-hard-of-hearing
- Registro de investigación (Gen 34-36): https://github.com/bmarti44/meta-hackathon-deaf-hard-of-hearing/tree/main/research
- Dataset de entrenamiento: https://huggingface.co/datasets/openslr/librispeech_asr
