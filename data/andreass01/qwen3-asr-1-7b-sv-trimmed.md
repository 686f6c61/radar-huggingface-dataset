# andreass01/qwen3-asr-1.7b-sv-trimmed

## Resumen

`qwen3-asr-1.7b-sv-trimmed` es una variante del modelo de reconocimiento automático del habla (ASR) Qwen3-ASR-1.7B de Alibaba Qwen, publicada por el usuario andreass01. Se trata de un derivado con poda de vocabulario (*vocabulary pruning*) y sin ningún ajuste fino supervisado: el autor recorta el vocabulario BPE original de 151.705 tokens a 85.568, eliminando bloques de escrituras no latinas (CJK, hangul, árabe, cirílico, índicas) y subpalabras no usadas, y conserva la capacidad de transcripción en sueco con soporte de code-switching hacia inglés.

La motivación es de eficiencia: en los modelos de voz basados en LLM, la matriz de embeddings y la proyección final del softmax consumen una parte desproporcionada del presupuesto de parámetros. Al recortar el vocabulario, el checkpoint reduce los parámetros de embedding de 310,69 M a 175,24 M (un 43,6 % menos, 135,45 M de parámetros eliminados), baja el peso del modelo a unos 3,80 GB en bfloat16 y disminuye el coste de la proyección de logits en cada paso de decodificación autorregresiva.

El modelo base tiene 2.077.374.080 parámetros totales y el repositorio ocupa 4,2 GB. Es relevante para quienes despliegan ASR en sueco sobre hardware modesto y quieren ahorrar memoria y cómputo sin sacrificar precisión: según el autor, el WER normalizado en FLEURS sv_se mejora ligeramente de 20,88 % a 20,47 % y la fertilidad de tokenización se mantiene idéntica (2,139 tokens/palabra).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Speech-LLM basada en transformer (Qwen3-ASR), con encoder de audio y decodificador de lenguaje autorregresivo |
| Parametros totales | 2.077.374.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor publica pesos en bfloat16; el repo no documenta GGUF ni otras cuantizaciones) |
| Idiomas soportados | sueco (sv) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Vocabulario | 85.568 tokens (recortado desde 151.705) |
| Parametros de embedding | 175,24 M (frente a 310,69 M del modelo base) |
| Tamano del repo | 4,2 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-ASR-1.7B: un encoder de audio acoplado a un decodificador de lenguaje de tipo transformer que genera la transcripción de forma autorregresiva, con tokens de control propios del ecosistema Qwen (`<|im_start|>`, `<|im_end|>`, `<|endoftext|>`, `<asr_text>`). El checkpoint publicado no introduce cambios en los pesos del transformer más allá de la cirugía sobre la matriz de embeddings y la cabeza LM atada (*tied lm_head*).

El proceso de compresión consistió en tres pasos. Primero, un filtrado de subpalabras guiado por corpus: se analizó la cobertura de subpalabras en sueco e inglés junto con el alfabeto latino completo (a–z, å, ä, ö, caracteres acentuados europeos), dígitos, puntuación y tokens de control de Qwen, y se eliminaron los bloques de escrituras no latinas no necesarios para ASR en sueco. Segundo, un remapeo de embeddings y configuración: se recortaron `embed_tokens` y `lm_head` a las 85.568 entradas, se reconstruyeron `vocab.json` y `merges.txt` con IDs contiguos y se actualizaron `config.json` y `generation_config.json` con los IDs de parada remapeados (`<|endoftext|>` de 151643 a 85506; `<|im_end|>` de 151645 a 85508). Tercero, una evaluación de aislamiento controlada antes de cualquier actualización por gradiente, para separar el efecto de la poda del de un eventual ajuste fino posterior.

No se realizó ningún ajuste fino supervisado ni RLHF/DPO sobre este checkpoint: es una derivación *zero fine-tuning* del modelo base. La validación se hizo sobre 100 clips de `google/fleurs` (sv_se, split test) con decodificación greedy en bfloat16 y normalización idéntica de mayúsculas y puntuación.

## Capacidades

- Reconocimiento automático del habla en sueco con salida de texto.
- Soporte de code-switching hacia inglés dentro de una misma locución.
- Transcripción de audio de entrada con control de idioma explícito (`language="Swedish"`).
- Tokenización completa del alfabeto sueco (å, ä, ö) y de caracteres latinos acentuados sin fragmentos de byte-fallback.
- Manejo de dígitos, puntuación y tokens de control del ecosistema Qwen.
- No se documentan capacidades de visión, audio de salida, tool calling ni razonamiento multi-paso; el modelo es específicamente ASR.
- Capacidades multilingües limitadas a sv y en tras la poda del vocabulario.

## Casos de uso

- Transcripción de reuniones y actas en sueco: el modelo convierte audio de reuniones en texto con un WER normalizado de referencia del 20,47 % en FLEURS, adecuado para generar borradores que luego se revisan manualmente.
- Subtitulado automático de contenido audiovisual sueco: al conservar la puntuación y los dígitos en el vocabulario, produce subtítulos legibles con menos postprocesado que un tokenizador recortado de forma agresiva.
- Asistentes de voz para atención al cliente en sueco: el checkpoint puede integrarse en un pipeline de ASR previo a un LLM de respuesta, con un peso de 3,80 GB en bfloat16 que reduce los requisitos de memoria del servicio.
- Dictado y notas de voz en aplicaciones móviles o de escritorio: el menor tamaño de embeddings y la reducción del coste de proyección de logits por paso lo hacen apto para despliegues con presupuesto de cómputo ajustado.
- Investigación en compresión de modelos de voz: sirve como caso de estudio reproducible de poda de vocabulario sin pérdida de fertilidad, útil para experimentar con otras lenguas y otros vocabularios.
- Procesamiento de audio con mezcla sueco-inglés: el soporte de code-switching permite transcribir entrevistas o pódcast donde los hablantes alternan ambos idiomas.
- Preprocesado de corpus de voz para entrenamiento de modelos downstream: la transcripción en sueco puede alimentar pipelines de anotación o de evaluación de otros sistemas ASR.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre 100 clips de `google/fleurs` (sv_se, test), decodificación greedy en bfloat16 y normalización de texto idéntica:

| Modelo | Vocabulario | Params. embedding | WER norm. ↓ | CER norm. ↓ | Tokens/palabra | Byte fallbacks |
|---|---|---|---|---|---|---|
| Qwen/Qwen3-ASR-1.7B (base sin recortar) | 151.705 | 310,69 M | 20,88 % | 6,62 % | 2,139 | 0 |
| andreass01/qwen3-asr-1.7b-sv-trimmed | 85.568 | 175,24 M | 20,47 % | 6,48 % | 2,139 | 0 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es esperable en un modelo especializado en ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en bfloat16 para los pesos (3,80 GB) más el overhead del encoder de audio, el runtime y el búfer de activaciones; en la práctica, entre 5 y 7 GB según longitud de audio y batch.
- GPU recomendadas: A100, H100 o L40S para despliegues de producción con concurrencia; RTX 4090, RTX 3090 o RTX A6000 para desarrollo e inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en bfloat16 (por ejemplo RTX 3070/4060 Ti de 8 GB, RTX 3080/4070 de 10-12 GB); con cuantización a 8 bits o 4 bits el margen aumenta, aunque el autor no publica checkpoints cuantizados.
- Opciones de despliegue: transformers con el wrapper `qwen-asr` (documentado por el autor), o despliegue propio con vLLM/TGI si se adapta el tokenizador y los IDs de parada; llama.cpp/Ollama no están documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles. El autor solo señala que la reducción del vocabulario disminuye el coste de la proyección de logits en cada paso de decodificación autorregresiva, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Params. | Vocabulario | WER norm. FLEURS sv_se | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| andreass01/qwen3-asr-1.7b-sv-trimmed | 2,08 B | 85.568 | 20,47 % | sv, en | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-ASR-1.7B | 2,08 B | 151.705 | 20,88 % | multilingüe (original) | Apache 2.0 | Hugging Face |
| Whisper large-v3 (referencia) | 1,55 B | 51.865 | no disponible en la información proporcionada | multilingüe | MIT | Hugging Face / OpenAI |

La comparación con Whisper large-v3 se incluye como referencia de categoría (ASR multilingüe de tamaño similar), pero no se dispone de su WER en FLEURS sv_se en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa directa. Frente al modelo base, la ventaja del checkpoint recortado es de eficiencia (43,6 % menos parámetros de embedding, menor coste de logits) con una precisión prácticamente idéntica.

## Limitaciones y advertencias

- El modelo solo está pensado para sueco e inglés; tras la poda ha perdido la cobertura de escrituras no latinas del modelo base, por lo que no debe usarse para otros idiomas.
- El WER normalizado del 20,47 % en FLEURS es elevado en términos absolutos y está medido sobre solo 100 clips; la variabilidad estadística de esa muestra es alta y los resultados no están verificados de forma independiente.
- Riesgo de alucinación y de transcripciones incorrectas en audio con ruido, acentos no suecos, habla solapada o vocabulario técnico fuera del corpus analizado.
- Los IDs de parada están remapeados: el wrapper `qwen-asr` fija por código los IDs originales `[151645, 151643]` en `modeling_qwen3_asr.py`, por lo que hay que sobrescribir `eos_token_id` a `[85508, 85506]` en tiempo de ejecución o parchear el fichero; de lo contrario la generación no termina correctamente.
- El autor no documenta sesgos específicos; al ser un derivado sin ajuste fino, hereda los sesgos del modelo base Qwen3-ASR-1.7B.
- No hay checkpoints cuantizados publicados ni resultados de latencia/throughput, lo que dificulta planificar un despliegue en producción sin mediciones propias.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-ASR-1.7B y de los datos FLEURS empleados en la evaluación.
- El modelo tiene muy poca tracción (4 descargas, 0 likes) y una única evaluación declarada por el autor; trátese como un experimento de compresión más que como un checkpoint listo para producción sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andreass01/qwen3-asr-1.7b-sv-trimmed
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Dataset de evaluación: https://huggingface.co/datasets/google/fleurs
