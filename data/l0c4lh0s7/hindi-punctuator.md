# l0c4lh0s7/hindi-punctuator

## Resumen

`hindi-punctuator` es un modelo de etiquetado de tokens (token-classification) basado en `google/muril-base-cased` y desarrollado por el usuario `l0c4lh0s7`. Su función es restaurar la puntuación de oraciones en transcripciones de voz en hindi escritas en devanagari sin modificar ni una sola palabra del texto original: elimina la puntuación preexistente y decide, tras cada palabra, si corresponde ninguno, coma, danda (।), signo de interrogación, exclamación o guion.

El modelo se entrenó con ajuste fino completo sobre 3.115 frases etiquetadas por un profesor LLM y datos de transcripciones de estilo conversacional (Rasa, IndicVoices, Lahaja, TED2020 y QED), alcanzando un micro-F1 de 0,879 y un core-F1 de 0,869 sobre 600 clips de test de Rasa. Con 237 M de parámetros y un coste de inferencia de aproximadamente 1 GB de VRAM, está pensado para integrarse en pipelines de ASR en hindi, como el proyecto Syrinx-3B del que forma parte.

Es relevante porque los sistemas ASR en hindi suelen producir texto sin puntuación y este modelo restaura la estructura oracional de forma ligera, sin reescribir el contenido, lo que permite alimentar aplicaciones posteriores (subtitulado, resumen, traducción) con texto legible. Hay que señalar que, según la model card, los pesos no están publicados en el repositorio `l0c4lh0s7/hindi-punctuator`; solo se distribuyen código y documentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `BertForTokenClassification` sobre MuRIL base (12 capas, hidden size 768, 12 cabezas de atención) |
| Parametros totales | 237 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 160 sub-tokens por ventana (el wrapper de referencia divide entradas largas en ventanas solapadas alineadas por palabras) |
| Tipos de cuantizacion | no disponible (pesos en float16 safetensors; inferencia bajo autocast bfloat16) |
| Idiomas soportados | hindi (devanagari) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float16, 474 MB); los pesos no están publicados en el repositorio |
| Vocabulario | 197.285 tokens |
| Etiquetas | 6: `O`, `COMMA`, `DANDA`, `QUESTION`, `EXCLAIM`, `HYPHEN` |
| Modelo base | `google/muril-base-cased` |
| Pipeline | token-classification |

## Arquitectura y entrenamiento

El modelo es un encoder BERT con cabeza de clasificación de tokens sobre MuRIL base, un modelo multilingüe preentrenado por Google orientado a idiomas indios. Cada palabra recibe la etiqueta de su primer sub-token, lo que garantiza que las palabras del texto original nunca se alteran. La librería de inferencia es `transformers` y el modelo se ejecuta bajo autocast de bfloat16, que es la precisión usada en entrenamiento y evaluación.

El ajuste fino se realizó sobre 3.115 frases etiquetadas por un profesor LLM con una guía de estilo única y consistente. Los datos de entrenamiento provienen del texto de entrenamiento de Rasa en hindi y de transcripciones web de estilo conversacional (IndicVoices, Lahaja, TED2020 y QED), no de prosa editada. Una línea de etiqueta solo se acepta si sus palabras coinciden exactamente con la entrada, lo que refuerza la fidelidad al texto. El entrenamiento completo tardó aproximadamente 6 minutos en una GPU de portátil de 6 GB, y la inferencia requiere alrededor de 1 GB de memoria GPU.

## Capacidades

- Restauración de puntuación en transcripciones ASR de hindi en devanagari sin modificar palabras.
- Clasificación de 6 etiquetas por palabra: ninguna, coma, danda, interrogación, exclamación y guion.
- Eliminación previa de puntuación existente, preservando marcas dentro de números (por ejemplo `4,000`, `5.0`, `10:30`).
- Procesamiento de textos largos mediante ventanas solapadas alineadas por palabras en el wrapper `punctuate.py`.
- Salida idéntica a la referencia en 480 de los 600 clips de test de Rasa.
- No soporta tool calling, agentes, visión ni audio de forma nativa: es un modelo puramente de etiquetado de texto.

## Casos de uso

- Postprocesado de transcripciones ASR en hindi: tras la salida del sistema de reconocimiento de voz, el modelo inserta comas, dandas e interrogaciones para producir texto legible para subtítulos o actas, preservando exactamente las palabras reconocidas.
- Subtitulado y transcripción de reuniones: las salidas sin puntuación de ASR se convierten en oraciones separadas por danda, lo que facilita la segmentación y el corte de subtítulos en aplicaciones de accesibilidad.
- Etiquetado previo para sistemas de resumen: al dividir la transcripción en oraciones con `।` y `?`, los modelos posteriores de resumen y traducción reciben unidades textuales bien delimitadas.
- Limpieza de corpus conversacionales: transcripciones web o de programas de voz (IndicVoices, Lahaja) reciben una puntuación homogénea según una guía de estilo única, útil para construir datasets de entrenamiento.
- Integración en pipelines de datos de TTS: antes de la síntesis o del alineado, se añade la puntuación para controlar las pausas prosódicas (danda y coma) con un coste bajo de 1 GB de VRAM.
- Búsqueda y recuperación sobre transcripciones: añadir interrogaciones y dandas mejora la segmentación por oraciones en índices de recuperación sobre audio transcrito.
- Evaluación rápida de ASR en hindi: al ser un modelo ligero, se puede ejecutar en la misma máquina del ASR para comparar la legibilidad de distintas salidas sin incurrir en costes de reconstrucción de texto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| micro-F1 (600 clips de test de Rasa) | 0,879 |
| core-F1 | 0,869 |
| F1 en `।` (danda) | 0,952 |
| F1 en `,` (coma) | 0,815 |
| F1 en `?` (interrogación) | 0,839 |
| Salidas idénticas a la referencia | 480 de 600 clips |
| SCRIBE anclado (usa audio) | 0,846 micro-F1 |
| Gemma 3 4B anclado | 0,777 micro-F1 |
| Puntuación propia de Rasa | 0,762 micro-F1 |

## Requisitos de hardware

- Inferencia en GPU: aproximadamente 1 GB de VRAM.
- Entrenamiento: alrededor de 6 minutos en una GPU de portátil con 6 GB.
- Cabe en cualquier GPU consumer con al menos 2 GB de memoria libre (GTX 1650, RTX 3050, RTX 4060, etc.); también puede ejecutarse en CPU bajo autocast bfloat16, como muestra el ejemplo de la model card.
- Precisión recomendada: cargar como float32 y ejecutar bajo autocast de bfloat16.
- Opciones de despliegue: `transformers` (`AutoModelForTokenClassification`) y `punctuate.py` del repositorio del proyecto; no consta soporte específico para vLLM, TGI u Ollama por ser un modelo de token-classification.
- Latencia y throughput: no disponibles de forma cuantitativa; el ejemplo de la model card procesa ventanas de hasta 160 sub-tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Ventana | Rendimiento (micro-F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hindi-punctuator` | 237 M | 160 sub-tokens por ventana | 0,879 | Apache-2.0 | Pesos no publicados en este repositorio; requiere autenticación en el repositorio privado referenciado |
| SCRIBE anclado | no disponible | no disponible | 0,846 | no disponible | no disponible |
| Gemma 3 4B anclado | 4 B | no disponible | 0,777 | no disponible | no disponible |
| Puntuación propia de Rasa | no disponible | no disponible | 0,762 | no disponible | no disponible |

## Limitaciones y advertencias

- Los pesos no están publicados en el repositorio `l0c4lh0s7/hindi-punctuator`; los ejemplos que cargan `cryptic-mortal/hindi-punctuator` requieren acceso al repositorio privado y autenticación previa.
- El modelo está entrenado sobre transcripciones conversacionales; su comportamiento en prosa editada o registros formales no está evaluado.
- El F1 en coma (0,815) es notablemente inferior al de danda (0,952), por lo que la puntuación ligera puede ser menos precisa.
- La ventana de 160 sub-tokens obliga a usar ventanas solapadas para textos largos; el ejemplo sensible de la model card trunca la entrada si no se usa `punctuate.py`.
- No modifica palabras, lo que es una ventaja de fidelidad, pero también significa que errores del ASR no se corrigen.
- No es un modelo generativo: no redacta ni parafrasea, solo etiqueta.
- Sesgos específicos por idioma o dialecto del hindi no documentados.
- Licencia Apache-2.0 permitida para uso comercial, pero la ausencia de pesos públicos limita su disponibilidad real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/l0c4lh0s7/hindi-punctuator
- Modelo base: https://huggingface.co/google/muril-base-cased
- Proyecto Syrinx-3B: https://huggingface.co/cryptic-mortal/syrinx-3B
- Repositorio privado referenciado: https://huggingface.co/cryptic-mortal/hindi-punctuator
- Dataset Rasa: `ai4bharat/Rasa`
- arXiv MuRIL: 2103.10730
