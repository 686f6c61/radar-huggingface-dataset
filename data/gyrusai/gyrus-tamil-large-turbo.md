# GyrusAI/gyrus-tamil-large-turbo

## Resumen

gyrus-tamil-large-turbo es un modelo de reconocimiento automático del habla (ASR) para tamil desarrollado por GyrusAI, obtenido mediante fine-tuning de openai/whisper-large-v3-turbo. Incorpora 5.000 tokens tamil adicionales al vocabulario original, lo que reduce la longitud de las transcripciones generadas de aproximadamente 8 tokens por palabra a unos 2 tokens por palabra en comparación con el tokenizador original de Whisper.

El modelo resuelve el problema de la baja eficiencia de Whisper en tamil: el tokenizador original segmenta el tamil a nivel de carácter, obligando al decodificador a ejecutar muchas más iteraciones y perdiendo coherencia en palabras y sufijos. Con los tokens añadidos, gyrus-tamil-large-turbo es el modelo más rápido de la familia Gyrus tamil (que incluye gyrus-tamil-large y gyrus-tamil-medium).

Con 815 millones de parámetros (32 capas en el encoder, 4 en el decoder) y un vocabulario de 56.866 tokens, se distribuye bajo licencia MIT en formato safetensors. Su relevancia radica en ofrecer transcripción tamil con WER significativamente inferior a Whisper large-v3 original, y en incluir modelos de lenguaje n-grama junto al script de inferencia para el modo de decodificación más preciso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer, 32 capas encoder / 4 capas decoder) |
| Parametros totales | 815.278.080 (0,81 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estándar de Whisper, 30 s de audio por segmento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tamil (ta) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de openai/whisper-large-v3-turbo, un transformer encoder-decoder con 32 capas en el encoder y 4 en el decoder, que conserva la arquitectura de Whisper pero con un decoder reducido (frente a las 32 capas del decoder en large-v3). GyrusAI amplió el vocabulario con 5.000 tokens tamil específicos, alcanzando 56.866 tokens totales, y realizó fine-tuning sobre datos en tamil. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

Una innovación destacable es que los nuevos tokens tamil se sitúan por encima de los IDs de timestamps de Whisper, lo que hace que la decodificación estándar de transformers (incluido `pipeline()` o `model.generate()`) trunque el texto; por ello el autor requiere usar su script `infer.py`. El repositorio incluye además los modelos de lenguaje n-grama empleados por el modo de decodificación "best" (beam search de 8, fusión de LM a nivel de token y rescoring con LM). El modelo se ha medido en FP32 sobre una RTX 3090.

## Capacidades

- Reconocimiento automático del habla en tamil (transcripción de audio a texto).
- Dos modos de decodificación: greedy y "best" (beam search + fusión y rescoring con modelos n-grama).
- Manejo de palabras y sufijos tamil como unidades únicas gracias a los 5.000 tokens añadidos, con aproximadamente 2 tokens por palabra y unas 4 veces menos pasos del decoder.
- Compatible con endpoints (tag `endpoints_compatible`).
- No soporta traducción multilingüe, tool calling, agentes, visión ni otras modalidades: es específicamente ASR monolingüe en tamil.

## Casos de uso

- Transcripción de reuniones y llamadas en tamil: el modelo convierte audio en texto con un WER de 17,04 % en FLEURS y 25,12 % en Common Voice (normalizador tamil de Gyrus), utilizable para generar actas o búsquedas en grabaciones.
- Subtitulado automático de vídeo en tamil: al procesar 30 s de audio por segmento y decodificar con aproximadamente 2 tokens por palabra, reduce el tiempo de generación de subtítulos frente a Whisper original.
- Atención al cliente en tamil: transcripción de llamadas de soporte para su registro en CRM; los modos greedy y "best" permiten equilibrar latencia y precisión según el caso.
- Archivado y búsqueda de contenido audiovisual: indexación de grabaciones de radio o pódcast en tamil para búsqueda textual posterior.
- Evaluación y análisis de datos de voz: transcripción de datasets propios en tamil para estudios sociolingüísticos o análisis de palabras clave; la licencia MIT facilita su uso interno sin restricciones.
- Sistemas de accesibilidad: conversión de voz a texto para personas con discapacidad auditiva en entornos tamil, desplegable con PyTorch y el script incluido.
- Prototipado de asistentes de voz en tamil: el modelo puede servir como componente ASR en pipelines RAG, mediante la ejecución de `infer.py` y la posterior llamada a un LLM.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER / CER en %, menores es mejor), medidos en FP32 sobre una RTX 3090 con el normalizador tamil de Gyrus:

| Modelo | Decodificación | FLEURS (tamil test) | Common Voice (tamil test) |
|---|---|---|---|
| Whisper large-v3 original | greedy | 44,27 / 10,56 | 49,72 / 11,26 |
| gyrus-tamil-large | greedy | 16,07 / 3,34 | 23,50 / 3,95 |
| gyrus-tamil-large | best | 15,32 / 3,17 | 22,89 / 3,79 |
| gyrus-tamil-medium | greedy | 17,83 / 4,33 | 24,34 / 4,00 |
| gyrus-tamil-medium | best | 16,36 / 3,66 | 24,34 / 4,10 |
| gyrus-tamil-large-turbo | greedy | 18,37 / 4,27 | 26,52 / 4,69 |
| gyrus-tamil-large-turbo | best | 17,04 / 4,11 | 25,12 / 4,33 |

Con el normalizador estándar de Whisper (BasicTextNormalizer), los números son menores y solo comparables entre sí:

| Modelo | Decodificación | FLEURS (tamil test) | Common Voice (tamil test) |
|---|---|---|---|
| Whisper large-v3 original | greedy | 18,31 / 10,47 | 17,93 / 9,59 |
| gyrus-tamil-large | greedy | 7,28 / 5,03 | 6,61 / 3,78 |
| gyrus-tamil-large | best | 7,00 / 4,88 | 6,47 / 3,71 |
| gyrus-tamil-medium | greedy | 8,43 / 6,04 | 7,13 / 3,96 |
| gyrus-tamil-medium | best | 7,56 / 5,35 | 7,13 / 4,06 |
| gyrus-tamil-large-turbo | greedy | 8,57 / 6,02 | 7,89 / 4,38 |
| gyrus-tamil-large-turbo | best | 8,18 / 5,88 | 7,33 / 4,19 |

Los conjuntos de test no se usaron en entrenamiento y todos los ajustes de decodificación se eligieron en conjuntos de desarrollo separados. Los datos de velocidad están en el archivo RESULTS.md del repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 0,81 B parámetros en FP32 son unos 3,3 GB de pesos, y en FP16 aproximadamente 1,6 GB, más memoria de activaciones para ventanas de audio de 30 s.
- GPU recomendadas: RTX 3090 (el autor midió en FP32); por tamaño, cabe también en RTX 4090, A100 o H100.
- GPU de consumo: el modelo cabe en GPUs consumer de gama media-alta (RTX 3090, RTX 4090, e incluso tarjetas con 8 GB o más en FP16 si la activación lo permite; dato no confirmado por el autor).
- Opciones de despliegue: PyTorch con transformers, pero **requiere el script `infer.py`** del repositorio en lugar de `pipeline()` o `model.generate()`, porque los tokens tamil añadidos están por encima de los IDs de timestamps. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible en la información.
- Latencia y throughput: no disponibles en la información proporcionada (el autor indica que las tablas completas con velocidad están en RESULTS.md).

## Comparativa con modelos similares

| Modelo | Parámetros | Encoder/decoder | Vocabulario | Licencia | FLEURS tamil (WER, norm. Gyrus) | Common Voice tamil (WER, norm. Gyrus) | Disponibilidad |
|---|---|---|---|---|---|---|---|
| gyrus-tamil-large-turbo | 0,81 B | 32 / 4 | 56.866 | MIT | 17,04 (best) | 25,12 (best) | Hugging Face |
| gyrus-tamil-large | no disponible | 32 / 32 (según tamaño; no confirmado) | no disponible | MIT | 15,32 (best) | 22,89 (best) | Hugging Face |
| gyrus-tamil-medium | no disponible | no disponible | no disponible | MIT | 16,36 (best) | 24,34 (best) | Hugging Face |
| openai/whisper-large-v3 | 1,55 B | 32 / 32 | 51.866 aprox. | MIT | 44,27 (greedy) | 49,72 (greedy) | Hugging Face |

gyrus-tamil-large-turbo es el más rápido de la familia Gyrus (menos capas de decoder y tokens más eficientes), pero ligeramente menos preciso que gyrus-tamil-large. Frente a Whisper large-v3 original reduce el WER en tamil de forma muy acusada (de 44,27 % a 17,04 % en FLEURS con normalizador Gyrus).

## Limitaciones y advertencias

- Riesgo de alucinación: como todo modelo Whisper, puede generar texto inexistente en segmentos con silencio o ruido.
- Sesgos: no hay información publicada sobre sesgos dialectales o de género en tamil.
- Restricción crítica de uso: la decodificación estándar de transformers (`pipeline()`, `model.generate()`) trunca la salida porque los tokens añadidos superan los IDs de timestamps; es obligatorio usar `infer.py`.
- Idiomas: solo tamil (tag `ta`); no soporta otros idiomas ni tareas de traducción.
- Contexto: ventana estándar de Whisper (30 s por segmento); audios largos requieren segmentación.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene conservar el aviso de copyright.
- Los resultados están declarados por el autor y no están verificados (`verified: false` en el model-index).
- No se han publicado detalles de datos de entrenamiento (composición, tamaño, posible contaminación de test), lo que limita la reproducibilidad.
- El normalizador BasicTextNormalizer elimina vocales tamil y el pulli, por lo que las métricas con ese normalizador no son comparables con las del normalizador tamil.

## Enlaces

- Hugging Face: https://huggingface.co/GyrusAI/gyrus-tamil-large-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Modelo de mayor precisión: https://huggingface.co/GyrusAI/gyrus-tamil-large
- Modelo basado en Whisper medium: https://huggingface.co/GyrusAI/gyrus-tamil-medium
- Guía y repositorio: https://github.com/gyrusai/gyrus-tamil-asr
- Whisper (OpenAI): https://github.com/openai/whisper
- Paper de referencia (arXiv): https://arxiv.org/abs/2212.04356
