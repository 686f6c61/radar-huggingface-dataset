# agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-q4v2-vs16

## Resumen

Cobalt seeded RL base ramp25 stoppen gen4k ep2 ncp5 q4v2 vs16 es un ajuste fino mediante aprendizaje por refuerzo (GRPO) del modelo Qwen3-4B-Instruct-2507, publicado por el usuario agurung en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint de RL orientado a una tarea muy concreta: la planificación del siguiente capítulo de una obra narrativa (next-chapter planning). El modelo parte de la base instructiva de Qwen3 con 4.411.424.256 parámetros y conserva la arquitectura transformer densa de la familia Qwen3.

La relevancia de esta ficha es doble. Por un lado, documenta un experimento de RL con recompensa contrastiva continua sobre planes narrativos, con selección de checkpoint mediante validación y sin contaminación de test. Por otro lado, sirve como ejemplo de publicación de artefactos de investigación con nomenclatura críptica y documentación mínima, algo habitual en repos de experimentación. El autor no publica licencia, idiomas ni benchmarks estándar, por lo que la evaluación práctica queda limitada a lo declarado en la model card.

El contexto de entrenamiento se fija en 4.096 tokens generados por episodio, con dos episodios de GRPO y penalización multiplicativa por longitud excesiva. El checkpoint seleccionado es el paso 64 de la variante vs16, elegido con 1.120 ejemplos de validación y ocho muestras por ejemplo, usando la media del mejor de ocho según la recompensa contrastiva continua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), ajustado con GRPO |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (entrenamiento con 4.096 tokens generados por episodio) |
| Tipos de cuantizacion | no disponible (el nombre sugiere q4v2, sin detalle tecnico) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Metodo de ajuste | GRPO, dos episodios, ring attention 2 |
| Tamano del repositorio | 26,5 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con 4.411 millones de parámetros y pesos en safetensors compatibles con transformers y text-generation-inference. Sobre esa base se aplica un ajuste con GRPO (Group Relative Policy Optimization) en dos episodios, con 4.096 tokens generados por episodio, penalización multiplicativa por longitud excesiva de hasta el 25 %, anulación de muestras truncadas con valor -1 y ring attention de grado 2.

El conjunto de entrenamiento consta de 7.075 ejemplos de planificación del siguiente capítulo. La selección del checkpoint se realiza sobre 1.120 ejemplos de validación retenidos, con ocho muestras por ejemplo, y utiliza la media del mejor de ocho según una recompensa contrastiva continua de contraste completo, no una tasa de acierto binaria. La recompensa combina la mejora propia en espacio de ratios por encima de 5, menos penalizaciones por planes señuelo (foil) de otros libros y del mismo libro por encima de 15, con pesos 0,5 y 0,25 respectivamente; la recompensa propia no tiene tope y un plan malformado recibe -25. Los señuelos permanecen en el split del ejemplo puntuado. Las hojas v2 subyacentes se conservan, no se regeneran, y los detalles de linaje, valores de selección y parámetros de recompensa están en PROTOCOL_B.json.

## Capacidades

- Generación de texto conversacional, heredada de Qwen3-4B-Instruct-2507.
- Planificación narrativa del siguiente capítulo: generación de planes estructurados para continuar una obra.
- Razonamiento multi-paso orientado a la planificación, reforzado mediante GRPO.
- Capacidad instructiva general del modelo base (preguntas y respuestas, redacción, código), aunque no evaluada específicamente en este checkpoint.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Planificación de capítulos en escritura asistida: el modelo genera planes del siguiente capítulo a partir del contexto de la obra, que es exactamente la tarea para la que fue ajustado con 7.075 ejemplos y recompensa contrastiva.
- Herramienta de outlining para autores: dado un manuscrito parcial, produce un plan estructurado con arcos y giros que el autor puede revisar antes de redactar, aprovechando el entrenamiento específico en continuidad narrativa.
- Evaluación de experimentos de RL: sirve como referencia reproducible de un pipeline GRPO con selección por validación, útil para investigadores que quieran replicar la receta o comparar variantes de recompensa.
- Generación de variantes argumentales: con ocho muestras por ejemplo y selección best-of-eight, el modelo puede producir varias propuestas de plan para que un editor elija, aunque el checkpoint publicado no expone el selector.
- Investigación sobre recompensas contrastivas: el checkpoint permite estudiar cómo una recompensa continua con penalización de señuelos afecta a la calidad de planes narrativos frente a una recompensa binaria.
- Base para nuevos ajustes: al ser un fine-tune sobre Qwen3-4B-Instruct-2507 con licencia no declarada, puede servir como punto de partida interno para experimentos de RL en dominios narrativos, siempre que se resuelva antes la licencia.
- Prototipado de asistentes de escritura en local: con 4.411 millones de parámetros, es viable en hardware de consumo si se dispone de cuantización, aunque el autor no documenta formatos GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta métricas internas de selección: paso 64 seleccionado, 1.120 ejemplos de validación, ocho muestras por ejemplo y recompensa contrastiva continua media. No hay MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 8,8 GB solo para pesos (4.411 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, 12-16 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4,4 GB de pesos, con margen para 8-10 GB totales.
- VRAM estimada en cuantización de 4 bits: aproximadamente 2,2 GB de pesos, con margen para 6-8 GB totales; el nombre del checkpoint sugiere q4v2, pero el autor no documenta el esquema.
- GPU recomendadas: A100 40/80 GB o H100 para servicio de alta concurrencia; RTX 4090 (24 GB) para fp16 con contexto amplio; RTX 3090, RTX 4080 o RTX 4070 Ti para cuantización de 8 o 4 bits.
- Cabe en GPU de consumo: sí, en fp16 en tarjetas de 16 GB o más y en cuantización en tarjetas de 8 GB o más, siempre que se genere o convierta el formato adecuado.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), vLLM para servicio con PagedAttention; llama.cpp u Ollama solo si se genera un GGUF, que no se distribuye en el repo.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cobalt seeded RL base ramp25 stoppen gen4k ep2 ncp5 q4v2 vs16 | 4,41 B | no disponible | GRPO sobre planificacion narrativa | no disponible | Hugging Face, 18 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | 4,41 B | no disponible en esta ficha | Instruct generalista | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado |
| Qwen3-4B (base) | 4,41 B | no disponible en esta ficha | Preentrenamiento generalista | Apache 2.0 (segun la familia) | Hugging Face |
| Fine-tunes comunitarios de Qwen3-4B | ~4,4 B | variable | Tareas especificas | variable, a menudo no declarada | Hugging Face |

La comparación directa con alternativas de la misma categoría es limitada: no hay benchmarks publicados para este checkpoint y el modelo base Qwen3-4B-Instruct-2507 sí cuenta con evaluaciones oficiales que aquí no se reproducen por no estar en la información proporcionada. La licencia del fine-tune no está declarada, lo que impide confirmar si hereda la Apache 2.0 del modelo base.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución; hay que contactar con el autor o asumir la licencia del modelo base, sin garantía.
- Idiomas no declarados: se desconoce el soporte multilingüe real tras el ajuste con datos narrativos, probablemente en inglés.
- Especialización estrecha: el ajuste GRPO se centra en planificación del siguiente capítulo; el rendimiento en tareas generales puede degradarse respecto al modelo base.
- Riesgo de alucinación: como todo modelo generativo, puede inventar tramas, personajes o continuidad incoherente; la recompensa contrastiva no elimina este riesgo.
- Documentación mínima: la model card remite a PROTOCOL_B.json para linaje y parámetros, pero no incluye evaluación estándar ni instrucciones de uso.
- Nomenclatura críptica: el nombre del checkpoint codifica hiperparámetros sin glosario, lo que dificulta la reproducibilidad.
- Sin benchmarks públicos: no hay evidencia independiente de calidad frente al modelo base ni frente a otros fine-tunes.
- Contexto de entrenamiento corto: 4.096 tokens generados por episodio; no se garantiza buen comportamiento con contextos mucho más largos.
- Sesgos: no documentados; hereda los sesgos del corpus de Qwen3 y de los datos narrativos usados, sin auditoría publicada.
- Repositorio pesado: 26,5 GB para 4,41 B de parámetros sugiere múltiples artefactos o checkpoints intermedios, lo que complica el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-q4v2-vs16
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Referencia de GRPO (paper original de DeepSeekMath): https://arxiv.org/abs/2402.03300
- Documentación de transformers: https://huggingface.co/docs/transformers
- Documentación de text-generation-inference: https://huggingface.co/docs/text-generation-inference
- Documentación de vLLM: https://docs.vllm.ai
- Repositorio de llama.cpp (para conversión a GGUF): https://github.com/ggml-org/llama.cpp
