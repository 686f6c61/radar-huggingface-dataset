# Lysandra999/Senik-Wake-STT-Small

## Resumen

Senik-Wake-STT-Small es un modelo de reconocimiento automático del habla (ASR) especializado en la detección de una palabra de activación ("Senik") para el ecosistema Senik AI Family, desarrollado por el autor de Hugging Face Lysandra999 (atribuido en la model card a Nikolas Perez). Se presenta como un modelo de tipo whisper afinado para reconocimiento de voz orientado a edge-AI, con 241.734.912 parámetros totales (aproximadamente 242 millones) y un repositorio de 1,0 GB en formato safetensors.

El modelo resuelve un problema muy concreto: detectar de forma fiable la palabra "Senik" en grabaciones de múltiples voces, con independencia del tono (variación de -4 a +4 semitonos en entrenamiento), y en cualquier posición de la frase (inicio, medio o final). Según la model card, sirve como motor de escucha permanente para un bucle de conversación de seguimiento de 3,0 segundos en el asistente Senik.

Es relevante en el contexto de los sistemas de activación por voz embebidos, donde los enfoques habituales son clasificadores de palabra clave ligeros o ASR genéricos. La propuesta del autor es un modelo ASR completo (con procesador y tokenizador incluidos) afinado para una única palabra, lo que permite integrarlo en pipelines estándar de transformers. La información pública sobre arquitectura, datos de entrenamiento y benchmarks es muy limitada y, en varios puntos, la model card incluye afirmaciones no verificables (por ejemplo, referencias a hardware cuántico de IBM) que deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tipo whisper (según tags de la model card); detalles internos no disponibles |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como whisper, lo que sugiere una arquitectura transformer encoder-decoder de reconocimiento de voz, pero no se detalla la configuración interna (número de capas, dimensión de atención, cabezas, etc.). El recuento real de parámetros en safetensors es de 241.734.912, coherente con un modelo ASR de tamaño pequeño-medio, aunque no se especifica si corresponde a una inicialización desde un checkpoint whisper existente o a un entrenamiento desde cero.

En cuanto a los datos, la model card indica que se entrenó con grabaciones de múltiples hablantes de la palabra "Senik", con aumento de tono en el rango de -4 a +4 semitonos, y que se evaluó con hablantes no vistos en -3 y +3 semitonos. No se proporcionan datos sobre número de tokens de audio, horas de entrenamiento, composición del dataset, ni sobre el uso de técnicas de alineación como RLHF o DPO (poco habituales en ASR). Tampoco se documenta ninguna innovación técnica de decodificación o atención más allá del enfoque de aumento de tono para invariancia de pitch.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, orientado a transcripción de audio.
- Detección de palabra de activación ("Senik") en cualquier posición de la frase: inicio, medio o final.
- Invariancia de tono: según la model card, mantiene la detección con variaciones de pitch de hasta ±3 semitonos en hablantes no vistos.
- Funcionamiento multi-voz: entrenado con grabaciones de varios hablantes.
- Incluye procesador y tokenizador completos, listos para pipelines de transformers de speech-to-text.
- Orientado a edge-AI: tamaño y formato pensados para inferencia local.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Activación por voz de asistentes locales: el modelo puede detectar la palabra "Senik" en una secuencia de audio continua para despertar un asistente embebido, aprovechando su entrenamiento multi-voz e invariancia de tono.
- Bucle de conversación de seguimiento: tal como describe la model card, puede alimentar un ciclo de escucha de 3,0 segundos tras la activación, transcribiendo la frase del usuario que sigue a la palabra clave.
- Domótica y dispositivos del hogar: integración en altavoces o hubs locales para activar rutinas sin depender de servicios en la nube, dado su enfoque edge-AI y licencia MIT.
- Wearables y dispositivos de baja potencia: su tamaño de ~242 M de parámetros permite desplegarlo en hardware con recursos limitados, como relojes inteligentes o dispositivos portátiles, dentro del ecosistema Senik.
- Transcripción de comandos cortos: uso como ASR ligero para dictado de comandos breves en inglés en aplicaciones de escritorio o móviles.
- Investigación en detección de palabras clave: base para experimentos de fine-tuning de ASR con aumento de pitch, replicando la metodología descrita en la model card.
- Prototipos de interfaces manos libres: integración en pipelines de transformers para demostraciones de activación por voz en entornos controlados.

## Benchmarks y rendimiento

La model card reporta únicamente una métrica propia de evaluación de palabra de activación, no benchmarks estándar de ASR (WER, MMLU, etc.):

| Metrica | Resultado reportado |
|---|---|
| Precisión de activación en hablantes no vistos (±3 semitonos) | 10/10 (100%) coincidencia exacta de "Senik" |
| Línea base sin ajuste | 0/10 |
| Invariancia de pitch en entrenamiento | -4 a +4 semitonos |

No se han publicado resultados de benchmarks estándar (WER en LibriSpeech, Common Voice u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB solo para pesos (242 M de parámetros × 4 bytes), más overhead de activaciones y del procesador de audio.
- VRAM estimada en fp16/bf16: en torno a 0,5 GB para pesos, más overhead.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de gama baja e incluso en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, con amplio margen; también es viable en dispositivos edge con aceleradores ligeros.
- Opciones de despliegue: pipelines de transformers (pipeline de automatic-speech-recognition), y potencialmente exportación a otros runtimes; no se documenta soporte explícito de vLLM, llama.cpp u Ollama (no aplicables a ASR whisper de forma estándar).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Senik-Wake-STT-Small | 241,7 M | no disponible | ASR / wake-word (inglés) | MIT | Público en Hugging Face |
| OpenAI Whisper Small | ~244 M | 30 s de audio | ASR multilingüe | MIT | Público |
| Modelos de keyword spotting comerciales (p. ej., Porcupine) | no disponible | no aplica | Detección de palabra clave | Propietaria | Comercial |

La comparación con Whisper Small es la más directa por tamaño y arquitectura declarada, aunque Senik-Wake-STT-Small está especializado en una única palabra y en inglés, mientras que Whisper Small es multilingüe y de propósito general. No se dispone de datos de rendimiento comparables entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: está afinado para la palabra "Senik"; su utilidad como ASR general en inglés no está documentada.
- Solo inglés: no soporta otros idiomas según los metadatos.
- Evaluación muy limitada: la métrica reportada (10/10) procede de un conjunto de prueba muy pequeño, sin validación independiente.
- Ausencia de benchmarks estándar de ASR (WER) que permitan comparar su calidad de transcripción.
- La model card contiene afirmaciones no verificables sobre hardware cuántico de IBM y "sellos de integridad" criptográficos; deben considerarse marketing y no características técnicas contrastadas.
- Riesgo de alucinación en la transcripción: como todo modelo ASR, puede generar texto incorrecto en audio ruidoso o con acentos no representados en el entrenamiento.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- No se documentan sesgos demográficos ni la composición de los hablantes de entrenamiento, lo que impide evaluar su robustez ante acentos o géneros no representados.
- El ecosistema Senik incluye modelos de pago ("$1 gated"), lo que puede generar confusión sobre qué componentes son realmente abiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lysandra999/Senik-Wake-STT-Small
- Página oficial del ecosistema Senik AI: https://senik-ai-official.netlify.app
- Modelo companion Senik-Omni-Morph-1.7B-Hybrid: https://huggingface.co/Lysandra999/Senik-Omni-Morph-1.7B-Hybrid
- Modelo companion Senik-Omni-Morph-2B-Dense: https://huggingface.co/Lysandra999/Senik-Omni-Morph-2B-Dense
- Router Watch-Senik-0.3B-Dec: https://huggingface.co/Lysandra999/Watch-Senik-0.3B-Dec
- Voz Senik-Voice-82M: https://huggingface.co/Lysandra999/Senik-Voice-82M
- Voz Senik-Voice-Expressive-0.5B: https://huggingface.co/Lysandra999/Senik-Voice-Expressive-0.5B
