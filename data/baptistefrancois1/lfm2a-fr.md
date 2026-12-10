# baptistefrancois1/lfm2a-fr

## Resumen

lfm2a-fr es una colección de fine-tunings en francés (y parcialmente en inglés) del modelo multimodal de audio LFM2.5-Audio-1.5B, desarrollado por Liquid AI. El autor del repositorio, baptistefrancois1, publica hasta diez variantes organizadas en ramas independientes del mismo repositorio de Hugging Face, cada una correspondiente a una fase de entrenamiento distinta (anclaje en francés, asistente de voz con tool calling, entrenamiento unificado y herramientas generales). El objetivo es adaptar un modelo de audio de propósito general a un asistente de voz conversacional en francés con capacidad de invocar herramientas.

El modelo base, LFM2.5-Audio-1.5B, pertenece a la familia LFM2 de Liquid AI, orientada a despliegue eficiente en dispositivos. La librería asociada es `liquid-audio`, lo que indica que el modelo procesa audio de entrada y salida además de texto. El repositorio ocupa 29,8 GB, coherente con múltiples ramas que contienen pesos completos o adaptadores de un modelo de aproximadamente 1.500 millones de parámetros.

La relevancia de esta ficha es doble: por un lado, documenta un caso real de fine-tuning de un modelo de audio open source para un idioma distinto del inglés; por otro, ilustra una metodología de entrenamiento por fases (anclaje, SFT, LoRA, datos de tool calling) que puede servir de referencia a otros equipos que quieran replicar el proceso. La información pública disponible es escasa en cuanto a métricas y especificaciones detalladas, por lo que muchos campos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de audio LFM2.5-Audio-1.5B; familia LFM2 de Liquid AI) |
| Parámetros totales | aproximadamente 1.500 millones (heredado del modelo base LFM2.5-Audio-1.5B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | francés e inglés (según las ramas de la fase 2 en adelante); las ramas de anclaje se centran en francés |
| Licencia | lfm1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | no disponible (librería `liquid-audio`; el repositorio ocupa 29,8 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre LFM2.5-Audio-1.5B, un modelo de Liquid AI que combina procesamiento de audio y texto. La información pública del repositorio no detalla la arquitectura interna del modelo base (si es un transformer híbrido, un modelo con capas convolucionales o una mezcla de expertos), por lo que este dato se considera no disponible. La librería de carga es `liquid-audio`, y el autor indica que cada variante se carga con `LFM2AudioModel.from_pretrained(repo, revision=<branch>)`, lo que confirma que se trata de pesos completos por rama y no de un único checkpoint con adaptadores.

El entrenamiento se organiza en fases explícitas. La fase s1-anchor incluye tres versiones de anclaje secuencial en francés (v1 validada, v2 y v3 candidatas), con fechas de entrenamiento entre el 27 de agosto y el 21 de septiembre de 2026. La fase s2 introduce el asistente de voz bilingüe con tool calling, con variantes que incluyen datos de herramientas v2 y dos rondas de anclaje LoRA (sobre el 20 % del corpus y sobre una época completa). La fase s12-unique unifica en una sola etapa SFT o LoRA una mezcla equilibrada de ASR, TTS, texto reproducido, conversación y tool calling. La fase s13-tools-web-db añade dos herramientas generales: `query_database` y `web_search`. No se especifican el número de tokens de entrenamiento, la composición exacta de los datasets ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en francés e inglés, según la mezcla de datos de las fases s12 y s13.
- Síntesis de voz (TTS) en francés e inglés, integrada en el mismo modelo que el ASR.
- Conversación de voz multi-turno como asistente, con entrada y salida de audio.
- Tool calling o function calling: las ramas s2 y s13 incluyen datos de invocación de herramientas.
- Herramientas específicas en la rama s13: consulta a base de datos (`query_database`) y búsqueda web (`web_search`).
- Procesamiento de texto reproducido (replayed text) junto con audio, lo que sugiere capacidad de mantener coherencia textual en conversaciones de voz.
- Capacidades multilingües limitadas a francés e inglés según la documentación disponible.
- No se documentan capacidades de visión, matemáticas avanzadas ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Asistente de voz en francés para atención al cliente: el modelo puede gestionar conversaciones habladas multi-turno y, en las ramas s2 y s13, invocar herramientas como `query_database` para consultar el estado de un pedido o `web_search` para resolver dudas sobre productos. Es adecuado porque combina ASR, TTS y tool calling en un único modelo de 1,5B parámetros.
- Transcripción y respuesta hablada en centros de llamadas: la rama s12-unique-sft integra ASR y TTS en una sola etapa de entrenamiento, lo que permite transcribir la intervención del usuario y generar una respuesta de voz sin encadenar modelos separados.
- Automatización de tareas internas por voz en francés: un empleado puede dictar una consulta que el modelo traduzca en una llamada a `query_database` y devuelva el resultado en audio, útil en entornos manos libres como almacenes o laboratorios.
- Prototipado de asistentes bilingües francés-inglés: las ramas s2-ref y s2-tool-v2 están entrenadas explícitamente en ambos idiomas, lo que permite desplegar un asistente que alterne idiomas en la misma conversación.
- Investigación en adaptación de modelos de audio a nuevos idiomas: la secuencia de ramas s1-anchor v1, v2 y v3 documenta un proceso de anclaje progresivo que sirve como referencia metodológica para otros equipos que quieran reproducir el fine-tuning en otro idioma.
- Evaluación de estrategias de entrenamiento (SFT frente a LoRA): las ramas s12-unique-sft y s12-unique-lora permiten comparar directamente el efecto de ajuste completo frente a LoRA sobre la misma mezcla de datos, útil para decidir la estrategia en producción.
- Generación de respuestas de voz para aplicaciones de accesibilidad: el modelo puede leer en voz alta contenido textual y mantener una conversación hablada con usuarios con dificultades visuales o motoras, siempre que se despliegue en hardware adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia orientativa basada en el tamaño del modelo base (1,5B parámetros), en precisión de 16 bits se necesitarían aproximadamente 3 GB solo para los pesos, más memoria para el procesador de audio y el contexto; en cuantización de 8 bits, alrededor de 1,5-2 GB. Estas cifras son estimaciones generales y no están confirmadas por el autor.
- GPU recomendadas: no disponible. Por el tamaño del modelo, cabría esperar que funcione en GPU de consumo como RTX 3060, RTX 4060 o superiores, pero el autor no lo especifica.
- ¿Cabe en GPU de consumo? Probablemente sí, dado el tamaño de 1,5B parámetros, pero no hay confirmación oficial.
- Opciones de despliegue: la librería indicada es `liquid-audio`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Tool calling | Disponibilidad |
|---|---|---|---|---|---|---|
| lfm2a-fr (este modelo) | ~1,5B | no disponible | francés, inglés | lfm1.0 | sí (ramas s2 y s13) | Hugging Face, 10 ramas |
| LFM2.5-Audio-1.5B (modelo base) | ~1,5B | no disponible | no disponible | lfm1.0 | no disponible | Hugging Face (LiquidAI) |
| Otros modelos de audio open source | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas de la misma categoría (modelos de audio conversacional de tamaño similar) no está disponible en la información proporcionada. El único punto de referencia directo es el modelo base LFM2.5-Audio-1.5B, del que este repositorio deriva mediante fine-tuning.

## Limitaciones y advertencias

- La información pública es muy escasa: no se detallan sesgos conocidos, tasas de alucinación ni evaluaciones de calidad. Cualquier uso en producción requiere una evaluación propia.
- El modelo está orientado a francés e inglés; no se documenta soporte para castellano ni para otros idiomas, por lo que no es adecuado para aplicaciones en español sin un fine-tuning adicional.
- La licencia lfm1.0 está etiquetada como `other` en Hugging Face; es imprescindible revisar los términos completos de la licencia LFM 1.0 antes de cualquier uso comercial, ya que puede incluir restricciones específicas.
- Varias ramas están marcadas como "candidat" (candidatas) y solo una como "validé" (validada), lo que indica que la mayoría de las variantes no han superado una validación formal.
- El repositorio ocupa 29,8 GB debido a las múltiples ramas; descargar el repositorio completo puede ser costoso en almacenamiento y ancho de banda. Conviene descargar solo la rama necesaria.
- El modelo base es de 1,5B parámetros, por lo que su capacidad de razonamiento complejo y de conocimiento factual es limitada en comparación con modelos de mayor tamaño.
- No se documentan mecanismos de seguridad, filtrado de contenido ni mitigaciones de sesgo; en aplicaciones de voz orientadas a usuarios finales esto supone un riesgo adicional.
- Al ser un fine-tuning de un modelo de audio, la calidad del resultado depende en gran medida de la calidad de las grabaciones de entrada y del entorno acústico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/baptistefrancois1/lfm2a-fr
- Rama s1-anchor-v1: https://huggingface.co/baptistefrancois1/lfm2a-fr/tree/s1-anchor-v1
- Rama s1-anchor-v2: https://huggingface.co/baptistefrancois1/lfm2a-fr/tree/s1-anchor-v2
- Rama s1-anchor-v3: https://huggingface.co/baptistefrancois1/lfm2a-fr/tree/s1-anchor-v3
- Rama s2-ref: https://huggingface.co/baptistefrancois1/lfm2a-fr/tree/s2-ref
- Rama s2-tool-v2: https://huggingface.co/baptistefrancois1/lfm2a-fr/tree/s2-tool-v2
- Rama s2-lora-p20: https://huggingface.co/baptistefrancois1/lfm2a-fr/tree/s2-lora-p20
- Rama s2-lora-full: https://huggingface.co/baptistefrancois1/lfm2a-fr/tree/s2-lora-full
- Rama s12-unique-sft: https://huggingface.co/baptistefrancois1/lfm2a-fr/tree/s12-unique-sft
- Rama s12-unique-lora: https://huggingface.co/baptistefrancois1/lfm2a-fr/tree/s12-unique-lora
- Rama s13-tools-web-db-sft: https://huggingface.co/baptistefrancois1/lfm2a-fr/tree/s13-tools-web-db-sft
- Modelo base LFM2.5-Audio-1.5B: https://huggingface.co/LiquidAI/LFM2.5-Audio-1.5B
