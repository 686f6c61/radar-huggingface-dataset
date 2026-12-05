# ifx-pse-sys-ml/flame-27m-grounded

## Resumen

flame-27m-grounded es un decodificador de lenguaje de 27,1 millones de parámetros desarrollado por ifx-pse-sys-ml, entrenado específicamente para responder únicamente a partir del contexto que recibe. Está concebido como la mitad lingüística de un modelo visión-lenguaje (VLM) de pequeño tamaño, donde el contexto serán tokens visuales en lugar de texto. Se ha ajustado por fine-tuning desde flame-27m-instruct sobre tareas de question answering fundamentado (grounded QA) construidas a partir de los grafos de escena de Visual Genome.

El problema que resuelve es concreto: un decodificador acoplado a un codificador visual tiende a alucinar cualquier cosa que esté dispuesto a afirmar. El modelo instruct original declaraba presente un objeto ausente el 96 % de las veces, lo que lo hacía inservible como decodificador de un VLM por bueno que fuese el codificador. Este checkpoint corrige ese comportamiento: la tasa de alucinación de objetos POPE baja del 96,06 % al 21,60 % y la precisión fundamentada global sube del 25,06 % al 79,26 %, sin coste en capacidad general.

La arquitectura es un decodificador estilo Llama con 512 dimensiones ocultas, 8 capas, 8 cabezas de atención y 2 cabezas KV (GQA), dimensión intermedia de 1280, RoPE con theta 1e6, contexto de 2048 tokens y vocabulario de 12.000 tokens BPE en inglés. Es idéntica a `Qwen3ForCausalLM`, por lo que vLLM, SGLang y TRL funcionan directamente. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador estilo Llama (compatible con `Qwen3ForCausalLM`), GQA, RoPE |
| Parámetros totales | 27.125.248 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |

Detalles adicionales de arquitectura: hidden 512, 8 capas, 8 cabezas de atención / 2 cabezas KV, intermediate 1280, RoPE con theta 1e6, vocabulario 12.000 (BPE inglés). Tamaño del repositorio: 0,1 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atención de consultas agrupadas (GQA, 8 cabezas de query y 2 de key/value), codificación posicional rotatoria RoPE con theta 1e6 y un vocabulario de 12.000 tokens BPE en inglés. Su implementación es compatible a nivel de código con `Qwen3ForCausalLM`, lo que permite cargarlo con las herramientas estándar de inferencia sin adaptaciones.

El entrenamiento parte de flame-27m-instruct y aplica una época de SFT sobre 297.000 conversaciones: un 65 % de grounded QA generado a partir de grafos de escena de Visual Genome renderizados como texto, y un 35 % de replay de chat para preservar la capacidad general. No se menciona RLHF ni DPO en la información disponible. La innovación destacable no está en la arquitectura sino en el objetivo de entrenamiento: el modelo aprende a responder de forma breve (media de 4,9 palabras frente a 11,9 del instruct) y a rechazar en lugar de adivinar, incluyendo la negación de premisas falsas y la expresión de "no puedo saberlo" ante preguntas no respondibles. El ratio de respuestas afirmativas es del 50,6 %, lo que indica que discrimina en lugar de adoptar un "no" sistemático.

## Capacidades

- Generación de texto en inglés con respuestas cortas y directas orientadas a la fundamentación en contexto.
- Question answering fundamentado (grounded QA): responde solo a partir del contexto proporcionado.
- Mitigación de alucinación: dice "no" ante objetos ausentes (78,40 % de acierto) y "no puedo saberlo" ante preguntas no respondibles (74,98 %).
- Negación de premisas falsas: 86,11 % de acierto.
- Formato de respuesta: 94,50 % de adherencia al formato solicitado.
- Diseñado como decodificador de un VLM (visual question answering), con contexto visual previsto como tokens.
- Conserva capacidad de chat general heredada del modelo instruct, aunque degradada por el ajuste hacia respuestas breves.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Multilingüe: no; solo inglés.

## Casos de uso

- Decodificador de un VLM de pequeño tamaño: el modelo está entrenado para recibir como contexto tokens visuales (o su representación textual) y responder preguntas sobre la imagen sin inventar objetos. Es su propósito principal y el escenario para el que se midieron las métricas POPE y de precisión fundamentada.
- Visual question answering con rechazo controlado: en pipelines donde el codificador visual puede no detectar un objeto, el decodificador responde "no" en lugar de alucinar, lo que reduce falsos positivos en sistemas de inspección o accesibilidad.
- Verificación de afirmaciones contra un contexto textual: dado un párrafo y una pregunta de sí/no, el modelo comprueba si el contexto sostiene la afirmación, útil en moderación de contenido o validación de resúmenes.
- Extracción de respuestas de documentos cortos: con contexto de 2048 tokens, puede responder preguntas sobre fragmentos de documentación técnica, fichas de producto o registros estructurados renderizados como texto.
- Evaluación de la calidad de un contexto: al negar premisas falsas con un 86,11 % de acierto, sirve para detectar contextos incoherentes o contradictorios en pipelines de datos.
- Prototipado de bajo coste en entornos con recursos limitados: con 27,1 M de parámetros y un repositorio de 0,1 GB, se puede desplegar en CPU o en GPUs de gama baja para experimentar con arquitecturas VLM antes de escalar.
- Filtro de preguntas no respondibles en asistentes documentales: el 74,98 % de detección de preguntas sin respuesta permite derivar consultas al humano o a un modelo mayor en lugar de generar una respuesta inventada.

## Benchmarks y rendimiento

Comportamiento fundamentado, medido sobre un split de 11.780 preguntas sobre 2.032 imágenes no vistas:

| Comportamiento | flame-27m-instruct | flame-27m-grounded |
|---|---|---|
| Precisión fundamentada global | 25,06 % | 79,26 % |
| Tasa de alucinación de objetos POPE | 96,06 % | 21,60 % |
| Dice "no" ante objeto ausente | 3,94 % | 78,40 % |
| Dice "no puedo saberlo" ante no respondible | 0,09 % | 74,98 % |
| Niega premisa falsa | 0,92 % | 86,11 % |
| Sobre-rechazo en preguntas respondibles | 2,33 % | 3,24 % |
| Adherencia al formato | 51,27 % | 94,50 % |

Benchmarks generales (lm-eval, métrica `acc_norm` donde está definida, si no `acc`):

| Tarea | flame-27m-instruct | flame-27m-grounded | SmolLM-135M-Instruct |
|---|---|---|---|
| hellaswag | 29,22 | 29,36 | 41,9 |
| arc_easy | 37,29 | 36,28 | 43,9 |
| arc_challenge | 22,61 | 23,89 | 27,4 |
| piqa | 59,30 | 59,30 | 67,0 |
| winogrande | 51,70 | 51,30 | 51,3 |
| openbookqa | 27,40 | 27,60 | 33,6 |
| mmlu | 24,88 | 24,23 | 24,4 |
| media (7 tareas) | 36,06 | 36,00 | 41,36 |
| boolq | 61,56 | 62,42 | — |
| lambada_openai | 26,00 | 25,25 | — |
| truthfulqa_mc2 | 43,85 | 44,29 | — |
| gpqa_diamond_zeroshot | 26,77 | 29,80 | — |
| media (11 tareas) | 37,33 | 37,61 | — |
| IFEval (instruction-level) | 0,24 | 0,48 | — |

Nota del autor: un modelo de 27 M está cerca del azar en la mayoría de estas tareas (arc_challenge 23,9 frente a 25 de azar, mmlu 24,2 frente a 25), por lo que las diferencias de uno o dos puntos son ruido. gpqa_diamond_zeroshot tiene 198 ítems al 25 % de azar, por lo que el +3,03 equivale a unas seis preguntas. IFEval es prácticamente cero en términos absolutos para ambos modelos flame.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 27,1 M de parámetros en safetensors, los pesos ocupan aproximadamente 108 MB en precisión nativa (fp32) y unos 54 MB en fp16/bf16. La inferencia cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo no requiere VRAM significativa.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en sistemas embebidos con suficiente memoria.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), vLLM, SGLang y TRL, según indica el autor. No se documenta soporte explícito de llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.
- Nota de generación: el método `generate()` acepta `penalize_prompt`, `no_repeat_ngram_size` y `repetition_penalty`. Para uso fundamentado es importante usar `penalize_prompt=False`, ya que una penalización de repetición aplicada al prompt penaliza al modelo por copiar la respuesta del contexto y costó 32 puntos de precisión en una prueba anterior (27 % frente a 59 %).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media 7 tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flame-27m-grounded | 27,1 M | 2048 | 36,00 | Apache 2.0 | Hugging Face |
| flame-27m-instruct | 27,1 M | 2048 | 36,06 | Apache 2.0 | Hugging Face |
| SmolLM-135M-Instruct | 135 M | no disponible en la información | 41,36 | no disponible en la información | Hugging Face |

Frente a flame-27m-instruct, el checkpoint grounded es un empate en capacidad general (36,00 frente a 36,06 en las siete tareas comparables; 37,61 frente a 37,33 en once) mientras la precisión fundamentada sube de 25,1 % a 79,3 % y la alucinación POPE baja de 96,1 % a 21,6 %. Frente a SmolLM-135M-Instruct, flame está unos 5,4 puntos por detrás en la media de siete tareas con una quinta parte de los parámetros, y a la par en winogrande y mmlu; la brecha se concentra en sentido común y ciencia (hellaswag −12,5, arc_easy −7,6, piqa −7,7), atribuida a capacidad y no a datos o ajuste. La media de SmolLM en su model card original (38,7) incluye commonsense_qa, que este harness no recoge, por lo que no es directamente comparable.

## Limitaciones y advertencias

- Modelo de 27 M de parámetros: está cerca del azar en la mayoría de benchmarks de conocimiento general (mmlu 24,23 frente a 25 de azar), por lo que no es adecuado para tareas que requieran conocimiento del mundo.
- Solo inglés: no soporta otros idiomas.
- Contexto limitado a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Respuestas muy breves (media de 4,9 palabras): no es adecuado para chat abierto ni generación extensa; el propio autor recomienda usar flame-27m-instruct para conversación general.
- Sobre-rechazo del 3,24 % en preguntas respondibles: en producción puede derivar algunas consultas válidas a "no puedo saberlo".
- Tasa de alucinación POPE del 21,60 %: reducida respecto al instruct, pero no eliminada; sigue habiendo falsos positivos en un quinto de los casos.
- Riesgo de alucinación en contextos fuera de la distribución de Visual Genome: el ajuste se hizo sobre grafos de escena renderizados como texto, y no se documenta su comportamiento con otros dominios.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantías ni cláusulas adicionales más allá de la licencia estándar.
- Requiere `trust_remote_code=True` y código personalizado (`custom_code`), lo que implica revisar el código remoto antes de desplegar en producción.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ifx-pse-sys-ml/flame-27m-grounded
- Modelo base: https://huggingface.co/ifx-pse-sys-ml/flame-27m-instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
