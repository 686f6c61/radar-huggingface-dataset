# datavorous/alu-124m

## Resumen

alu-124m es un modelo de lenguaje base en inglés de 123.589.635 parámetros entrenado desde inicialización aleatoria por el autor independiente datavorous. Se trata de un transformer causal de 12 capas, anchura oculta de 768 y 12 cabezas de atención, con un contexto máximo de 1.024 tokens y embeddings de entrada/salida atados. No ha recibido ajuste por instrucciones ni aprendizaje por refuerzo, por lo que su función es predecir continuaciones de texto, no mantener conversaciones.

El modelo incorpora una innovación arquitectónica menor denominada depth mixing, que mezcla estados de profundidad anteriores mediante vectores de consulta aprendidos y compuertas escalares antes de los bloques 4, 7 y 10, añadiendo únicamente 2.307 parámetros. El propio autor advierte que la ventaja de esta técnica en validación con texto natural fue pequeña y que los experimentos no establecieron una ventaja estadística corregida, por lo que no reclama novedad arquitectónica ni rendimiento estado del arte.

Su relevancia es fundamentalmente comparativa y educativa: sirve como referencia de un modelo pequeño entrenado desde cero con un presupuesto de cómputo notable (ocho GPU NVIDIA B200) y ofrece resultados de benchmarks frente a GPT-2, Pythia-160M y SmolLM2-135M con corrección estadística de Holm. El repositorio incluye un cargador PyTorch propio y no implementa la interfaz `AutoModelForCausalLM` de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con RMSNorm, RoPE, normalización QK, MLP con squared-ReLU y depth mixing |
| Parametros totales | 123.589.635 (123,59M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | no disponible |
| Formato de pesos | Checkpoint PyTorch (`model.pt`) con cargador propio; tokenizer tiktoken incluido en el repositorio |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 12 capas con anchura oculta de 768, 12 cabezas de atención y embeddings de entrada/salida atados. Emplea RMSNorm, RoPE (rotary positional embeddings), normalización QK, MLP con activación squared-ReLU y depth mixing. El tokenizer es el de GPT-2 con 50.257 tokens válidos; la matriz de embedding/salida tiene 50.304 filas por alineación, y la generación excluye las filas de relleno. El depth mixing añade tres vectores de consulta de profundidad de 768 dimensiones y tres compuertas escalares (2.307 parámetros en total): antes de los bloques 4, 7 y 10 forma una mezcla ponderada por token de estados de profundidad anteriores almacenados y la interpola con el flujo residual actual. Las capas transformer tienen pesos separados, no es un modelo recurrente ni de capas compartidas.

El entrenamiento se realizó con ocho GPU NVIDIA B200, longitud de secuencia de 1.024 y batch global de 524.288 posiciones de token. La mezcla principal muestreó texto web educativo con peso 12/17 y texto web general con peso 5/17. El corpus preparado e inmutable contenía 202.346 mil millones de posiciones de token; el componente sintético se usó para validación, no para la mezcla principal. El optimizador combinó Muon para matrices elegibles y AdamW para el resto de parámetros. La ejecución principal se detuvo intencionadamente tras 127.273.009.152 posiciones muestreadas y se reanudó desde el estado completo de optimizador, RNG y datos para un enfriamiento de learning rate de 900 segundos hasta el suelo original de 0,05. El modelo enfriado completó 252.461 pasos de optimizador y 132.362.272.768 posiciones de token muestreadas. La preparación de datos excluyó documentos exactos de heldout y verificó rangos de tokens e integridad de ficheros, pero no se midieron duplicados entrenamiento-entrenamiento, duplicados aproximados ni contaminación de benchmarks externos.

## Capacidades

- Generación de texto en inglés mediante predicción de continuación; no es un modelo de chat ni de instrucciones.
- Razonamiento básico y respuesta a tareas de conocimiento general, limitado por su tamaño de 124M de parámetros.
- Generación de código y matemáticas elementales, sin garantías de corrección en tareas complejas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso estructurado.
- Capacidades multilingües limitadas al inglés.
- No dispone de modo thinking, visión ni audio.
- No implementa KV cache; la generación larga usa una ventana de contexto deslizante.
- El cargador usa deserialización restringida de checkpoints.

## Casos de uso

- Investigación académica sobre arquitecturas de mezcla de profundidad: permite reproducir y comparar el efecto del depth mixing frente a un transformer estándar del mismo tamaño, aunque el autor advierte que la ventaja no está establecida estadísticamente.
- Referencia base para ajuste fino supervisado: al ser un modelo base pequeño, sirve como punto de partida para experimentos de fine-tuning en tareas de clasificación o generación acotada con presupuesto de GPU consumer.
- Evaluación de pipelines de benchmarks: su conjunto de resultados con corrección de Holm y comparaciones pareadas frente a GPT-2, Pythia y SmolLM2 lo hace útil para validar metodologías de evaluación de modelos pequeños.
- Generación de texto corto en entornos con restricciones de memoria: con 124M de parámetros y pesos en formato PyTorch, puede ejecutarse en CPU para prototipos de continuación de texto de hasta 1.024 tokens.
- Docencia sobre entrenamiento desde cero: el repositorio documenta mezcla de datos, optimizador (Muon + AdamW), enfriamiento de learning rate y protocolo de selección de checkpoint, lo que lo convierte en material didáctico detallado.
- Pruebas de infraestructura de inferencia: sirve para validar cargadores personalizados, deserialización restringida y generación con ventana deslizante en entornos sin soporte de Transformers.
- Análisis de limitaciones de modelos pequeños: útil para estudiar repetición, alucinación y coherencia local en modelos de menos de 200M de parámetros.

## Benchmarks y rendimiento

Resultados declarados por el autor. Precisión en porcentaje (mayor es mejor); WikiText bits per byte (BPB, menor es mejor). Comparación con la misma división zero-shot completa y contexto máximo de 1.024 tokens para los cuatro modelos.

| Modelo | Parámetros | HellaSwag | PIQA | ARC-Easy | Winogrande | LAMBADA | BPB |
|---|---:|---:|---:|---:|---:|---:|---:|
| alu-124m | 123,59M | 39,30 | 67,46 | 57,41 | 49,17 | 34,68 | 1,0540 |
| GPT-2 | 124,44M | 31,25 | 62,46 | 44,15 | 51,46 | 31,05 | 1,0804 |
| Pythia-160M-deduped | 162,32M | 30,60 | 57,89 | 36,70 | 48,15 | 13,60 | 1,2923 |
| SmolLM2-135M | 134,52M | 43,11 | 68,23 | 64,23 | 52,25 | 42,81 | 0,9718 |

Tras corrección de Holm sobre 15 pruebas, alu puntúa por encima de GPT-2 y Pythia en HellaSwag, PIQA, ARC-Easy y LAMBADA; las diferencias en Winogrande son no concluyentes. SmolLM2 puntúa significativamente por encima de alu en HellaSwag, ARC-Easy y LAMBADA; las diferencias en PIQA y Winogrande son no concluyentes. La comparación de byte-loss es descriptiva: alu es inferior a GPT-2 y Pythia, y superior a SmolLM2. Los recuentos de parámetros son comparables, pero los datos de entrenamiento, presupuestos de tokens y cómputo no están igualados, por lo que la comparación no aísla el efecto del depth mixing.

## Requisitos de hardware

- VRAM estimada para inferencia: con 123,59M de parámetros en precisión completa (fp32) los pesos ocupan aproximadamente 0,5 GB; en fp16 aproximadamente 0,25 GB. No se han publicado datos de cuantización.
- GPU recomendadas: el entrenamiento usó ocho NVIDIA B200; para inferencia basta una GPU consumer modesta o incluso CPU, según el ejemplo del autor.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM libre en fp32, y en CPU.
- Opciones de despliegue: cargador PyTorch propio incluido en el repositorio (`generate.py`); no soporta vLLM, llama.cpp, Ollama ni TGI al no implementar la interfaz de Transformers. Dependencias probadas en CPU: torch 2.14.0, numpy 2.3.5, tiktoken 0.14.0.
- Latencia y throughput: no disponible. No hay KV cache implementado, lo que penaliza la generación de secuencias largas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HellaSwag | LAMBADA | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| alu-124m | 123,59M | 1.024 | 39,30 | 34,68 | no disponible | Hugging Face, cargador propio |
| GPT-2 | 124,44M | 1.024 | 31,25 | 31,05 | MIT (según publicación original) | Hugging Face, Transformers |
| Pythia-160M-deduped | 162,32M | 2.048 | 30,60 | 13,60 | Apache 2.0 | Hugging Face, Transformers |
| SmolLM2-135M | 134,52M | 8.192 | 43,11 | 42,81 | Apache 2.0 | Hugging Face, Transformers |

alu-124m supera a GPT-2 y Pythia-160M en la mayoría de tareas evaluadas, pero queda por debajo de SmolLM2-135M en HellaSwag, ARC-Easy, LAMBADA y BPB. La ventaja frente a GPT-2 y Pythia debe interpretarse con cautela porque los presupuestos de entrenamiento no están igualados y la licencia del modelo no está declarada.

## Limitaciones y advertencias

- No es un modelo de instrucciones ni de chat: solo predice continuaciones de texto.
- Riesgo elevado de repetición y alucinación; el autor documenta repeticiones en las muestras greedy de los cuatro modelos comparados y una explicación inexacta del ciclo del agua.
- Contexto limitado a 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo inglés; sin capacidades multilingües.
- Licencia no disponible: no se puede confirmar el uso comercial sin contactar con el autor.
- No implementa KV cache, lo que reduce la eficiencia en generación larga.
- No es compatible con la interfaz `AutoModelForCausalLM` de Transformers, lo que limita su integración en ecosistemas estándar.
- La ventaja del depth mixing no está establecida estadísticamente según el propio autor.
- No se midieron duplicados de entrenamiento ni contaminación de benchmarks externos.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/datavorous/alu-124m
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
