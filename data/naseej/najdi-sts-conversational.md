# Naseej/najdi-sts-conversational

## Resumen

El modelo `Naseej/najdi-sts-conversational` es un checkpoint de investigación de Naseej Innovation Lab para un asistente conversacional de voz a voz en árabe najdi (dialecto de Arabia Saudí). Se trata de la etapa 2 de un pipeline de tres fases (escuchar, entender y responder, hablar) y en este repositorio solo se incluye la fase de entender y responder: recibe una pregunta hablada en najdi y devuelve una respuesta corta en texto en najdi.

Técnicamente, el modelo combina un codificador de voz árabe congelado (Ara-BEST-RQ 300M, capa 17), un adaptador entrenable de 7,67 M de parámetros y el modelo de lenguaje LFM3-Audio-2B de Liquid AI con un LoRA de 16,47 M parámetros (rango 16). Solo se entrenan 24,1 M parámetros en total, lo que hace que los checkpoints pesen apenas 0,4 GB.

Su relevancia radica en que resuelve un fallo concreto de los modelos ASR puros: al recibir una pregunta hablada, un modelo entrenado solo para transcripción tiende a repetir la pregunta en lugar de responderla (el 85% de los casos en la etapa 1). Este modelo reduce ese comportamiento al 0-2% manteniendo la capacidad de transcripción. La licencia es exclusivamente de investigación, no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de voz congelado (Ara-BEST-RQ 300M, capa 17) + adaptador (7,67 M) + LLM LFM3-Audio-2B con LoRA (16,47 M, rango 16) |
| Parametros totales | No disponible (el checkpoint contiene 24,1 M parámetros entrenables; el modelo base LFM3-Audio-2B tiene 2B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Árabe (dialecto najdi; el codificador evalúa también MSA) |
| Licencia | Research-only (licencia "other"; entrenado parcialmente con SADA, CC BY-NC-SA 4.0) |
| Formato de pesos | `best.pt` (PyTorch) con solo adaptador + LoRA; los modelos base se cargan aparte |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura en cascada: la entrada de audio a 16 kHz pasa por el codificador Ara-BEST-RQ-300M-6k de Elyadata (congelado, se toma la capa 17, que fue el mejor de 8 codificadores evaluados en najdi), luego por un adaptador de 7,67 M parámetros que convierte la salida del codificador en vectores legibles por el LLM a 12,5 vectores por segundo, y finalmente por el modelo de lenguaje LFM3-Audio-2B de Liquid AI con un LoRA de rango 16 (16,47 M parámetros). Solo se entrena el adaptador y el LoRA.

El entrenamiento parte del checkpoint E18 de la etapa 1 (ASR), entrenado con 164,9 h de audio: 27,4 h de SADA Najdi gold, 17 h de SADA silver y 120,5 h de audio limpio propio (voces badr y baatl). La etapa 2 mezcla tres tipos de ejemplo: tarea A (pregunta hablada a respuesta najdi del dataset), tarea B (pregunta hablada a respuesta del LFM3 al leer la pregunta) y repetición de ASR (6.000 clips de SADA por pasada) para evitar el olvido catastrófico de la capacidad de escucha. El prompt de sistema funciona como interruptor de tarea. Se realizan 2 pasadas con batch 8, learning rate 2e-4 para el adaptador y 1e-4 para el LoRA. La decodificación greedy es la mejor; las penalizaciones por repetición y el muestreo no ayudan.

## Capacidades

- Respuesta hablada a texto en árabe najdi: recibe una pregunta en voz y devuelve una respuesta corta escrita en najdi.
- Transcripción de voz a texto (ASR) en najdi y árabe moderno estándar, preservada mediante repetición de datos de ASR.
- Cambio de tarea mediante prompt de sistema: responde o transcribe según el prompt.
- Comprensión semántica del habla najdi, evaluada con una prueba de significado (traducción al inglés desde el audio y desde la transcripción propia).
- Conocimiento general preservado respecto al modelo base (MMLU y ArabicMMLU al nivel del modelo publicado o superior, según el autor).
- No habla todavía: la etapa 3 (síntesis de voz najdi con LFM3 talker y LiquidCodec, voz "badr") está en preparación y no se incluye en este repositorio.
- No dispone de tool calling, capacidades de agente ni visión según la información disponible.

## Casos de uso

- Asistente de voz en atención al cliente saudí: el modelo recibe consultas habladas en najdi y devuelve respuestas textuales breves que un TTS posterior puede vocalizar, con el 0-2% de repeticiones de la pregunta frente al 85% de la etapa 1.
- Transcripción de llamadas en dialecto najdi: el prompt de ASR permite usar el mismo checkpoint para convertir audio de centros de contacto en texto con un CER del 7,94% en SADA Najdi.
- Investigación en dialectología árabe: permite comparar la comprensión de najdi frente a árabe estándar con las métricas publicadas (CER 4,97% en SADA MSA, 10,77% en FLEURS).
- Evaluación de pipelines de voz a voz: sirve como etapa intermedia verificable (pregunta hablada a texto) antes de integrar un módulo TTS en la etapa 3.
- Prototipos de asistentes conversacionales de bajo coste: con solo 24,1 M parámetros entrenables y un checkpoint de 0,4 GB, se puede desplegar sobre el LFM3-Audio-2B base en entornos de investigación con recursos limitados.
- Análisis de preguntas frecuentes habladas: el modelo responde preguntas cortas con respuestas najdi del dataset sintético de Naseej, útil para clasificar y responder consultas recurrentes en audio.

## Benchmarks y rendimiento

| Run | chrF (respuesta) | Repeticiones | CER SADA Najdi | CER SADA MSA | CER FLEURS |
|---|---|---|---|---|---|
| E18 (sin etapa 2) | 12,5 | 85% | 7,66 | 4,64 | 9,96 |
| C1_e18_frozenad, seed 0 | 23,6 | 0-2% | 8,03 | 4,99 | 10,62 |
| C1_e18_frozenad, seed 1 | 23,3 | no disponible | 8,10 | 5,15 | 11,54 |
| C1_e18_frozenad, seed 2 | 23,4 | no disponible | 7,70 | 4,76 | 10,14 |
| C1_e18_frozenad, media | 23,4 | no disponible | 7,94 | 4,97 | 10,77 |
| C3_e18 (A + B), seed 0 | 22,9 | no disponible | 8,62 | 5,03 | 11,28 |

La métrica chrF se calcula sobre 300 preguntas de test con voz sintética (valores alrededor de 23 son normales según el autor). El checkpoint por defecto es `C1_e18_frozenad_from_E18_seed0`. La prueba de comprensión semántica (200 frases de test de SADA Najdi traducidas al inglés, puntuación 0-100) aparece en la model card pero los valores no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el checkpoint entrenable pesa 0,4 GB, pero requiere cargar el codificador Ara-BEST-RQ 300M y el modelo base LFM3-Audio-2B (2B parámetros) además del adaptador y el LoRA.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (los checkpoints están en formato PyTorch `best.pt`, no en GGUF ni safetensors).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. El propio autor compara el modelo con su etapa 1 (E18) y con el run experimental C3, pero no con alternativas externas de la misma categoría (asistentes de voz en árabe najdi).

## Limitaciones y advertencias

- Licencia exclusivamente de investigación: no está permitido el uso comercial. El entrenamiento usa parcialmente SADA, con licencia CC BY-NC-SA 4.0, y los modelos base mantienen sus propias licencias.
- El modelo no habla: devuelve texto; la etapa de síntesis de voz najdi está en preparación y no se incluye.
- Los checkpoints son privados de investigación y no se ha publicado información sobre cuantización, contexto máximo ni despliegue en producción.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos; el modelo parte de un LLM de 2B parámetros, con las limitaciones típicas de ese tamaño.
- El checkpoint experimental C3 (con tarea B) solo tiene una semilla y muestra peor CER en najdi (8,62 frente a 7,94 de la media de C1), por lo que no se recomienda como predeterminado.
- Los resultados de chrF no son directamente comparables con el run S4 de otro repositorio porque el split de test difiere.
- La decodificación greedy es la única configuración recomendada; el muestreo y las penalizaciones por repetición no mejoran los resultados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Naseej/najdi-sts-conversational
- Codificador de voz: https://huggingface.co/Elyadata/AraBEST-RQ-300M-6k
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Repositorio de la etapa 1 (ASR): https://huggingface.co/Naseej/Najdi-speech-to-speech
- Dataset de audio conversacional: https://huggingface.co/Naseej/najdi-conversational-audio
