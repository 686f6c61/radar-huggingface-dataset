# catsaresupercool/Radeum-0.6B

## Resumen

Radeum-0.6B es un modelo de lenguaje de 0,6B parámetros desarrollado por el usuario catsaresupercool, obtenido mediante ajuste fino (SFT seguido de RL) sobre Qwen/Qwen3-0.6B-Base. Su objetivo es el razonamiento compacto: genera cadenas de pensamiento breves (unas 113 tokens de media en GSM8K) dentro de etiquetas think, seguidas de una respuesta final clara y una explicación.

El modelo se entrenó en un total de una hora sobre una única GPU de 16 GB (15 minutos de SFT y 45 minutos de RL con recompensas verificables sobre GSM8K), lo que lo convierte en un caso interesante de destilación de razonamiento a bajo coste. Es relevante para quienes buscan un modelo pequeño, de licencia Apache 2.0 y con capacidad de razonamiento matemático verificable, desplegable en hardware muy modesto.

Con 596 millones de parámetros y entrenamiento exclusivamente en inglés, está orientado a tareas de matemáticas y razonamiento de un solo turno o conversacional, no a usos generalistas multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, derivado de Qwen3-0.6B-Base) |
| Parametros totales | 596.049.920 (aproximadamente 0,6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; cuantizaciones GGUF/AWQ no anunciadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Radeum-0.6B parte del checkpoint base Qwen/Qwen3-0.6B-Base, un transformer decoder-only denso de 0,6B parámetros. El entrenamiento se dividió en dos fases ejecutadas en una sola GPU de 16 GB: primero SFT durante 15 minutos sobre el dataset schneewolflabs/Inkling2-compact-thinking-SFT para enseñar el formato de razonamiento compacto con etiquetas think; después RL durante 45 minutos sobre prompts de entrenamiento de GSM8K no vistos, con recompensas verificables y sin cadenas de pensamiento de profesor.

La innovación técnica principal es precisamente esa combinación: RL verificable sobre un modelo muy pequeño que reduce la longitud del razonamiento interno sin perder precisión. Según la model card, el RL mejoró la precisión en GSM8K completo en +5,91 puntos porcentuales (+78 problemas) mientras acortaba la cadena de pensamiento en unos 20 tokens (de 132,3 a 112,7 de media) y mantenía explicaciones completas tras la etiqueta de cierre en el 96,9 % de los casos. No se menciona el uso de técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto en inglés con formato ChatML de Qwen y sin prompt de sistema.
- Razonamiento matemático de tipo cadena de pensamiento compacta dentro de etiquetas think, con respuesta final y explicación.
- Resolución de problemas aritméticos de primaria (GSM8K) y generalización fuera de distribución a SVAMP.
- Modo conversacional de un solo turno o multiturno básico mediante el formato de chat.
- Cumplimiento estricto del formato de razonamiento: 99,8 % en GSM8K y 100 % en SVAMP de cadenas bien formadas.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Tutor de matemáticas de primaria en inglés: el modelo produce un razonamiento breve y una explicación final, adecuado para respuestas didácticas de bajo coste en un entorno educativo.
- Clasificación y resolución de problemas aritméticos en pipelines de datos: con 0,6B parámetros y cadenas de ~113 tokens, puede procesar lotes grandes de preguntas GSM8K-like en CPU o GPU consumer.
- Prototipado de investigación en RL verificable: sirve como punto de partida reproducible para experimentos de RL con recompensas programáticas en modelos pequeños.
- Evaluación de técnicas de razonamiento compacto: útil como línea base para comparar métodos de reducción de tokens de pensamiento sin pérdida de precisión.
- Asistente de cálculo integrado en aplicaciones locales: al caber en GPU de 8-16 GB, puede embeberse en herramientas de escritorio que resuelvan problemas numéricos sin conexión.
- Generación de explicaciones paso a paso para datasets sintéticos: su formato consistente (etiquetas think bien formadas en casi el 100 % de los casos) facilita la creación de datos de entrenamiento para modelos mayores.
- Demostración educativa de ajuste fino con SFT + RL: el coste de entrenamiento (1 hora en una GPU de 16 GB) lo hace idóneo para talleres y cursos.

## Benchmarks y rendimiento

Evaluaciones con decodificación greedy (temperature=0.0), zero-shot y sin prompt de sistema, según la model card:

| Modelo | GSM8K (1.319) | SVAMP zero-shot (200) | Etiquetas think estrictas (GSM8K / SVAMP) | Tokens medios en think / totales (GSM8K) |
|---|---:|---:|---:|---:|
| Stage 1 SFT | 57,85 % (763/1.319) | 74,0 % (148/200) | 98,8 % / 100,0 % | 132,3 / 208,7 |
| Radeum-0.6B (SFT + RL) | 63,76 % (841/1.319) | 76,5 % (153/200) | 99,8 % / 100,0 % | 112,7 / 196,4 |

El RL aportó +5,91 puntos porcentuales en GSM8K y +2,5 puntos en SVAMP, reduciendo además la longitud media del razonamiento interno en unos 20 tokens. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 1,2 GB de pesos más overhead de activaciones y KV cache; cómodo por debajo de 4 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060, RTX 4060, RTX 4090); también funciona en A100/H100 aunque está sobredimensionado para ellas.
- Cabe en GPU consumer: sí, en cualquier GPU moderna de 8 GB o superior; incluso en CPU con cuantización a 4 bits (aunque no se publican GGUF oficiales).
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (etiqueta oficial), endpoints compatibles; llama.cpp/Ollama no están confirmados por falta de GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento completo requirió 1 hora en una GPU de 16 GB, lo que sugiere inferencia muy rápida en hardware consumer.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Radeum-0.6B | 0,6B | No disponible | 63,76 % | Apache 2.0 | Hugging Face |
| Qwen3-0.6B-Base | 0,6B | No disponible en esta ficha | No disponible | Apache 2.0 | Hugging Face |
| Stage 1 SFT (checkpoint intermedio) | 0,6B | No disponible | 57,85 % | Apache 2.0 | No publicado como modelo independiente |

No se dispone de datos de benchmarks de Qwen3-0.6B-Base ni de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita al checkpoint base y al checkpoint intermedio de SFT.

## Limitaciones y advertencias

- Entrenado solo en inglés; no hay evidencia de capacidades multilingües.
- Tamaño muy reducido (0,6B): el conocimiento factual general y el razonamiento complejo son limitados; su rendimiento en GSM8K (63,76 %) está lejos de modelos de mayor escala.
- Riesgo de alucinación en preguntas fuera del dominio matemático o conversacional para el que fue ajustado.
- No se documentan sesgos específicos, pero al derivar de Qwen3-0.6B-Base hereda los sesgos del corpus original.
- La model card indica explícitamente que se usa sin prompt de sistema; introducir uno puede degradar el formato de razonamiento.
- Longitud de contexto no especificada en la información disponible; no asumir ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantías de precisión para aplicaciones críticas.
- Con solo 24 descargas y 0 likes, es un modelo de investigación sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/catsaresupercool/Radeum-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Dataset de SFT: https://huggingface.co/datasets/schneewolflabs/Inkling2-compact-thinking-SFT
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
