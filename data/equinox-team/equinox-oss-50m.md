# Equinox-Team/Equinox-OSS-50M

## Resumen
Equinox 50M (Equinox-OSS-50M) es un modelo de lenguaje causal en turco, de arquitectura GPT decoder-only, con 50.541.824 parámetros y una ventana de contexto de 512 tokens. Lo publica el equipo Equinox Team bajo el paraguas de EquinoxAI, con Bilal Bera como propietario y fundador, y la cuenta de Hugging Face Equinox-Team. La licencia es Apache-2.0. Su objetivo es la generación de texto y la conversación en turco en un entorno de recursos muy limitados.

El modelo no se entrena desde cero: es una continuación de Equinox 30M (EquinoxAI/Equinox-OSS-30M). El checkpoint final de chat de 30M (`chat30m.pt`) se expande a dimensiones de 50M mediante `expand30m_to_50m.py` y después se somete a turnos de SFT con tasa de aprendizaje baja, reparaciones dirigidas, aritmética adicional y un currículum extenso de código (entre otros, 5 turnos de 2.000 pasos y turnos r6–r22 de reparación manual y hechos). El modelo está pensado para entornos donde un modelo de 50M de parámetros, sin recuperación ni base de conocimiento, es suficiente o deseable.

Su relevancia actual es acotada pero clara: es un caso de estudio de expansión de arquitectura (de 30M a 50M) con adaptación de currículum, y ocupa un nicho de modelos turcos pequeños, por debajo de 100M de parámetros, con pesos en formato PyTorch y licencia permisiva. No hay resultados públicos de benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT decoder-only pre-LayerNorm (atención causal, embeddings posicionales aprendidos, embeddings de entrada/salida atados, MLP con GELU) |
| Parámetros totales | 50.541.824 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Turco (comprensión limitada de inglés) |
| Licencia | Apache-2.0 (código y pesos; las fuentes de datos conservan sus licencias) |
| Formato de pesos | PyTorch (`checkpoints/chat50m.pt`, ~202 MB); no se indica GGUF ni safetensors |
| Vocabulario | 32.004 (BERTurk WordPiece más tokens especiales) |
| d_model | 512 |
| Capas | 12 |
| Cabezas de atención | 8 (dimensión por cabeza 64) |
| Tamaño FFN | 1.728 (ffn_mult 3.375) |
| Dropout | 0.1 |
| Modelo base | EquinoxAI/Equinox-OSS-30M |
| Identificador de API | `equinox-oss-50m` |
| SHA-256 del checkpoint principal | `415FDB50F0DB7FBC8A966F157F751685465BC0C7DB65DD0C1C989CC0BE2DF6DE` |
| Tamaño del repositorio | 23,7 GB |
| Librería | PyTorch |

## Arquitectura y entrenamiento
La arquitectura es un transformer decoder-only estilo GPT con pre-LayerNorm, embeddings posicionales aprendidos, embeddings de entrada y salida compartidos (`tie_embeddings: true`), MLP con activación GELU y atención causal estándar, definida en `model.py`. Frente al modelo de 30M, que tenía d_model 384, 10 capas, FFN 1.536 y cabezas de dimensión 48, el de 50M sube a d_model 512, 12 capas, FFN 1.728 y cabezas de dimensión 64, manteniendo vocabulario (32.004), 8 cabezas de atención y contexto (512).

El proceso de expansión (`expand30m_to_50m.py`) copia las capas 0–9 sin cambios y duplica las capas 8 y 9 como capas 10 y 11; rellena con ceros las nuevas dimensiones de proyecciones QKV, FFN y embeddings; escala los pesos de LayerNorm por `sqrt(512/384)`; expande las proyecciones QKV por cabeza de 48 a 64 y escala las partes Q por `sqrt(64/48)`. Tras esta inicialización (`base50m_init.pt`) se aplica un currículum de SFT derivado del de 30M con tasa de aprendizaje baja: turnos de ajuste fino supervisado, reparaciones manuales, turnos adicionales de aritmética, turnos de código (5 bloques de 2.000 pasos), reparaciones r6–r7, turnos r8–r15 de código de calidad con refuerzo de reparación manual y turnos r16–r22 de reparación factual sobre cultura general e historia de la ciencia.

Los datos de SFT y calidad ascienden a 155.803 filas en el calentamiento (`sft_warm50m.jsonl`), 34.972 en `quality16_50m.jsonl`, 16.196 en `quality17_50m.jsonl`, 17.402 en `quality18_50m.jsonl` y 6.079 en `quality8_50m.jsonl`. Además existe una caché de tokens de 29.316.741 tokens (125.842.978 caracteres, 1.223.209 líneas) procedente de `tr_mix10m.txt` (Tatoeba y Wikipedia limpia) y `tr_wiki30m.txt`, tokenizada con `tokenizer_50m.json` y preparada para un preentrenamiento de continuación (`train50m.py`) que no se ha aplicado en esta versión final. No se mencionan RLHF, DPO ni decodificación especulativa.

## Capacidades
- Generación de texto y conversación en turco, con un identificador de modelo (`equinox-oss-50m`) y personalidad de marca fija (Equinox, Equinox Team, EquinoxAI).
- Razonamiento de sentido común y respuesta a preguntas de cultura general e historia de la ciencia, reforzado en los turnos r16–r22.
- Aritmética básica, con turnos específicos de continuación aritmética.
- Generación de código, con un currículum dedicado de 5 turnos de 2.000 pasos más turnos r8–r15 de código de calidad.
- Comprensión limitada de inglés, según el propio autor.
- Sin tool calling, sin function calling, sin modo agente, sin razonamiento multietapa y sin capacidades de visión o audio documentadas.
- Sin base de conocimiento ni recuperación (RAG): el autor indica explícitamente que las respuestas salen solo de los pesos del modelo.
- Etiquetas think: la model card no menciona ninguna.

## Casos de uso
- Prototipado rápido de interfaces conversacionales en turco: el modelo cabe en memoria muy pequeña y permite iterar sobre prompts y personalidad sin coste de GPU; su contexto de 512 tokens encaja para diálogos de una o dos respuestas antes del truncado.
- Asistente de dominio acotado con prompts cortos (preguntas de cultura general, historia de la ciencia, aritmética escolar): el currículum r16–r22 está orientado a este tipo de preguntas factuales concretas y la ventana de 512 tokens es suficiente para una pregunta y una respuesta.
- Pruebas de expansión de arquitectura y currículum: sirve como referencia reproducible de cómo llevar un modelo de 30M a 50M usando `expand30m_to_50m.py` y una secuencia de turnos SFT con reparación manual.
- Generación de texto turco en lotes y entornos sin GPU: con 50,5M de parámetros y pesos en PyTorch (~202 MB), es viable ejecutarlo en CPU para tareas de generación de completados cortos y evaluación de calidad del turco.
- Evaluación comparativa de modelos pequeños en turco: el repositorio incluye varias versiones previas con sus SHA-256 (code r15, code r7, code r5, arithv4 y soup lf35), lo que permite comparar el efecto de cada currículum sobre la calidad final.
- Generación de fragmentos de código breves en turco: el currículum de código (r5, r8–r15) y el corpus de instrucciones permiten ensayar rutinas sencillas y trozos de código en contextos de menos de 512 tokens.
- Pruebas de seguridad y sesgo en modelos de tamaño muy reducido: como la generación depende solo de los pesos y no hay componente de recuperación, el modelo se presta a análisis controlados de cómo se manifiestan los sesgos del corpus turco en un modelo de 50M.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card cita "manual test" y reparaciones dirigidas r6–r7 y r16–r22, pero no ofrece métricas de MMLU, HumanEval, GSM8K ni equivalentes.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente entre 0,4 y 0,5 GB en FP32 (~202 MB de pesos más el estado de activaciones para 512 tokens con d_model 512, 8 cabezas y vocabulario 32.004); en FP16/BF16 la estimación baja a unos 0,2–0,3 GB. No se publica una cifra oficial de VRAM.
- GPU recomendadas: no disponible. Por tamaño, cabe en cualquier GPU con al menos 1 GB de VRAM (por ejemplo, GTX 1650 o RTX 3050 de 4 GB, y cualquier modelo superior de la serie RTX).
- Cabe en GPU de consumo: sí, con amplio margen, en cualquier GPU de consumo con 2 GB o más.
- Opciones de despliegue: inferencia con PyTorch (pesos `chat50m.pt` y `model.py`); no se documenta conversión a llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Equinox-OSS-50M | 50.541.824 | 512 | Turco | Apache-2.0 | Hugging Face, PyTorch |
| EquinoxAI/Equinox-OSS-30M (modelo base) | 30.231.552 | 512 | Turco | Apache-2.0 (según modelo base) | Hugging Face, PyTorch |
| Otros modelos turcos pequeños de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información disponible modelos comparables de 50M de parámetros en turco con métricas publicadas. La comparación principal posible es con su propio predecesor de 30M, del que hereda vocabulario, contexto y licencia, y del que se diferencia en d_model (512 frente a 384), capas (12 frente a 10), FFN (1.728 frente a 1.536) y dimensión de cabeza (64 frente a 48).

## Limitaciones y advertencias
- Sesgos conocidos: el modelo se entrenó con Wikipedia y Tatoeba en turco; la model card no documenta evaluación de sesgos ni de seguridad. Cualquier sesgo presente en esas fuentes puede manifestarse en las respuestas.
- Riesgo de alucinación: alto para un modelo de 50M sin recuperación. La model card indica que las respuestas salen exclusivamente de los pesos y que no hay base de conocimiento ni retrieval.
- Limitaciones de contexto e idioma: ventana de 512 tokens, lo que trunca conversaciones largas y multipliega el estado de diálogo. El turco es el idioma principal y la comprensión de inglés es limitada; no hay otras lenguas documentadas.
- Restricciones de licencia: las del modelo son Apache-2.0, permisivas para uso comercial y derivados, pero la model card advierte de que las fuentes de datos conservan sus propias licencias, que el usuario debería verificar.
- Caveats de producción: no se documenta cuantización, ni soporte para `llama.cpp`, `vLLM`, `TGI` u `Ollama`; la inferencia documentada es en PyTorch. Además, el repositorio pesa 23,7 GB por mantener varios checkpoints históricos, lo que es desproporcionado para el modelo en sí (~202 MB). La "data" de la model card está en turco y los benchs manuales no son reproducibles.
- La model card está escrita en turco; cualquier uso en otros idiomas debe verificar la calidad de las respuestas antes de llevarlo a producción.

## Enlaces
- Hugging Face: https://huggingface.co/Equinox-Team/Equinox-OSS-50M
- Modelo base: https://huggingface.co/EquinoxAI/Equinox-OSS-30M
- Resultados de búsqueda web: no se ha encontrado información técnica adicional sobre el modelo en la búsqueda; los resultados recuperados corresponden a la revista Equinox, la plataforma EQUINOX de Sciences Po Aix, el calendario de equinoccios y solsticios y la página de Wikipedia sobre el equinoccio, y no guardan relación con el modelo.
