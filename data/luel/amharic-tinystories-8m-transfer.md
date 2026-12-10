# luel/amharic-tinystories-8M-transfer

## Resumen

Amharic TinyStories 8M (transfer from English) es un modelo de lenguaje de tipo GPT-Neo con 7.860.736 parámetros desarrollado por Luel Hagos (usuario `luel` en Hugging Face). Su propósito es generar cuentos infantiles breves en amhárico, siguiendo la receta TinyStories propuesta por Eldan y Li en 2023. El modelo se inicializa a partir del checkpoint inglés `roneneldan/TinyStories-8M` (copiando todos los bloques y los embeddings posicionales) y sustituye los embeddings de tokens por unos nuevos, inicializados aleatoriamente, para un vocabulario amhárico de 4.000 piezas SentencePiece.

El modelo se entrena sobre `luel/amharic-tinystories`, un corpus de 48.452 cuentos sintéticos (7.788.069 tokens) generados por Gemini 3.8 Flash. Es un modelo de investigación orientado a estudiar qué aprenden los modelos muy pequeños y si la transferencia desde un idioma con más recursos (inglés) ayuda en un idioma de bajos recursos como el amhárico. El hallazgo principal del autor es que, a 3M y 8M de parámetros, partir del checkpoint inglés reduce aproximadamente a la mitad el *name drift* (deriva de nombres de personajes), pero no mejora la gramática ni las formas léxicas; a 1M no tiene efecto.

No es un modelo apto para producción ni para generar cuentos para niños reales: el propio autor lo describe como una herramienta de investigación sobre modelos de escala mínima. Su relevancia actual es metodológica, dentro de la línea de TinyStories y de los estudios de transferencia entre idiomas en regímenes de parámetros muy reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-Neo (transformer decoder-only), 8 capas, 16 cabezas de atención, atención global y local alternada con ventana de 256 |
| Parametros totales | 7.860.736 (6.312.448 fuera de los embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento); ventana de atención local de 256 |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser safetensors en bfloat16 es convertible a GGUF/ONNX con herramientas externas) |
| Idiomas soportados | amhárico (`am`) |
| Licencia | unknown (el checkpoint base `roneneldan/TinyStories-8M` tampoco declara licencia) |
| Formato de pesos | safetensors (librería transformers); tokenizer propio en `amharic_tokenizer.py` con SentencePiece |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only GPT-Neo de 8 capas, anchura 256 y 16 cabezas de atención, con atención global y local alternada y ventana local de 256 tokens. El vocabulario es de 4.000 piezas SentencePiece entrenadas sobre el corpus amhárico. La inicialización parte de `roneneldan/TinyStories-8M`: se copian todos los bloques y los embeddings posicionales, mientras que los embeddings de tokens se reinicializan de forma aleatoria para el nuevo vocabulario.

El entrenamiento usa AdamW (betas 0,9 y 0,95), learning rate máximo de 5e-4 con 2 % de warm-up y decaimiento coseno hasta el 10 %, weight decay 0,1, dropout 0,1, clipping de gradiente 1,0, batch de 64 secuencias de 512 tokens, 7.110 pasos (30 épocas), precisión bfloat16 y una sola GPU. Se conserva el checkpoint con menor pérdida de validación y la semilla es 0. Los datos son 48.452 cuentos sintéticos (7.788.069 tokens) escritos por Gemini 3.8 Flash siguiendo la receta TinyStories; no se documenta RLHF ni DPO. La innovación técnica destacable es el propio protocolo de transferencia entre idiomas a escala mínima y la evaluación con métricas específicas (*name drift*, proporción de palabras reales, puntuaciones de juez LLM).

## Capacidades

- Generación de texto narrativo breve en amhárico: cuentos infantiles de pocas frases con vocabulario cotidiano.
- Continuación de un inicio de cuento proporcionado por el usuario (prompt de una o varias frases).
- Generación con control de temperatura y semilla mediante la función `generate` del tokenizer incluido.
- Uso de un vocabulario restringido a palabras simples y frecuentes del corpus.
- No soporta *tool calling* ni *function calling*.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No soporta visión, audio ni modo *thinking*.
- Capacidad multilingüe limitada al amhárico; no se documenta transferencia positiva al inglés ni a otros idiomas.

## Casos de uso

- Investigación sobre modelos de escala mínima: reproducir el experimento de transferencia inglés→amhárico con los seis modelos de la familia (1M, 3M y 8M, en variantes *scratch* y *transfer*) para estudiar curvas de escalado y el efecto de la inicialización.
- Estudio de *name drift*: usar el modelo como sujeto de pruebas en experimentos sobre coherencia de personajes en generación narrativa, comparando las variantes *scratch* y *transfer* con la métrica del autor (15,0 % frente a 32,4 % en 8M).
- Evaluación de tokenizers de bajos recursos: el repositorio incluye un tokenizer SentencePiece de 4.000 piezas entrenado sobre el corpus, útil para analizar la cobertura léxica en amhárico con vocabularios pequeños.
- Docencia y divulgación: ejemplo didáctico de un transformer GPT-Neo funcional de menos de 8M de parámetros que cabe en cualquier GPU y permite explicar atención, embeddings y *fine-tuning* en una práctica.
- Generación de datos sintéticos controlada: producir continuaciones de cuentos en amhárico para aumentar corpus de investigación, siempre con revisión humana y sin uso infantil real.
- Comparación de metodologías de evaluación: replicar la evaluación con juez LLM (Gemini 3.1 Pro, escala 1-10) y contrastarla con perplejidad y métricas léxicas para estudiar sesgos del evaluador.
- *Baseline* en experimentos de adaptación de dominio: punto de partida para probar *fine-tuning* sobre cuentos traducidos por humanos, dado que la perplejidad en ese dominio es de 598 frente a 9,31 en sintético.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre datos de validación reservados. La perplejidad se calcula sobre cuentos sintéticos reservados y sobre 66 cuentos infantiles traducidos por humanos. El *name drift* es la proporción de continuaciones que introducen un nombre de personaje ausente en la apertura (50 aperturas, 10 continuaciones cada una). Las puntuaciones de juez provienen de Gemini 3.1 Pro en escala 1-10.

| Medida | Este modelo |
|---|---|
| Perplejidad, cuentos sintéticos reservados | 9,31 |
| Perplejidad, 66 cuentos traducidos por humanos | 598 |
| *Name drift* | 15,0 % |
| *Name drift*, media de 3 semillas | 15,1 % |
| Palabras reales | 98,2 % |
| Juez: gramática | 4,84 |
| Juez: consistencia | 3,13 |
| Juez: naturalidad | 3,62 |
| Juez: creatividad | 4,80 |

Referencia del autor: las continuaciones reservadas escritas por Gemini presentan 0,0 % de *name drift* y 98,9 % de palabras reales.

Comparación dentro de la familia publicada:

| Modelo | Parámetros | Perplejidad | *Name drift* |
|---|---:|---:|---:|
| amharic-tinystories-1M-scratch | 0,79M | 33,82 | 97,8 % |
| amharic-tinystories-1M-transfer | 0,79M | 29,27 | 97,6 % |
| amharic-tinystories-3M-scratch | 2,36M | 15,36 | 74,2 % |
| amharic-tinystories-3M-transfer | 2,36M | 13,82 | 46,6 % |
| amharic-tinystories-8M-scratch | 7,86M | 9,67 | 32,4 % |
| amharic-tinystories-8M-transfer | 7,86M | 9,31 | 15,0 % |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 100 MB en bfloat16 (7,86M parámetros a 2 bytes), y unas decenas de MB en cuantizaciones de 8 o 4 bits.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor entrenó con una sola GPU sin especificar modelo.
- Cabe holgadamente en GPU de consumo: GTX 1050 Ti, GTX 1650, RTX 3050, RTX 4060, RTX 4090, e incluso en CPU sin problema.
- Opciones de despliegue: `transformers` con el script `amharic_tokenizer.py` del repositorio (requiere `sentencepiece` y `huggingface_hub`); es convertible a GGUF para llama.cpp u Ollama y a formatos compatibles con vLLM o TGI mediante conversión estándar, aunque el autor no publica artefactos de despliegue.
- Latencia y *throughput*: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Perplejidad (sintético) | *Name drift* | Licencia |
|---|---:|---|---|---:|---:|---|
| amharic-tinystories-8M-transfer (este) | 7,86M | 512 | amhárico | 9,31 | 15,0 % | unknown |
| amharic-tinystories-8M-scratch | 7,86M | 512 | amhárico | 9,67 | 32,4 % | unknown |
| amharic-tinystories-3M-transfer | 2,36M | 512 | amhárico | 13,82 | 46,6 % | unknown |
| roneneldan/TinyStories-8M (base) | ~8M | 512 | inglés | no disponible | no disponible | unknown |

La comparación con modelos de la misma categoría fuera de esta familia (por ejemplo, otros modelos TinyStories en amhárico u otros idiomas de bajos recursos) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo se entrenó y evaluó con cuentos sintéticos generados por Gemini 3.8 Flash; sobre 66 cuentos traducidos por humanos la perplejidad sube a 598, con o sin transferencia, lo que indica una brecha de dominio muy grande.
- Los cuentos son gramaticales con más frecuencia de la que son coherentes: los modelos pequeños cambian o inventan personajes, y la puntuación de consistencia del juez es de 3,13 sobre 10.
- Las puntuaciones de juez provienen de un LLM de la misma familia que el que escribió los datos de entrenamiento, lo que introduce un sesgo de evaluación favorable.
- El vocabulario está restringido a palabras simples y cotidianas; el modelo sabe poco fuera de ese vocabulario.
- Riesgo de alucinación alto en el sentido narrativo: invención de personajes y eventos, con un 15 % de *name drift* incluso en la mejor variante.
- Licencia `unknown` tanto en este modelo como en el checkpoint base `roneneldan/TinyStories-8M`; el autor recomienda revisar los términos del base antes de reutilizar el modelo. No hay autorización explícita de uso comercial.
- No debe usarse para generar cuentos destinados a niños reales, según el propio autor.
- El tokenizer es propio y no estándar: es obligatorio cargar `amharic_tokenizer.py` del repositorio; el tokenizer por defecto de `transformers` no es válido para este checkpoint.
- Contexto limitado a 512 tokens, suficiente para cuentos breves pero no para documentos largos.
- Sin soporte de *tool calling*, agentes ni multimodalidad.
- Sesgos conocidos: no documentados explícitamente por el autor; al derivar de un corpus sintético en amhárico, los sesgos culturales y de representación del generador subyacen al modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luel/amharic-tinystories-8M-transfer
- Dataset de entrenamiento: https://huggingface.co/datasets/luel/amharic-tinystories
- Checkpoint base inglés: https://huggingface.co/roneneldan/TinyStories-8M
- Paper TinyStories (Eldan y Li, 2023): https://arxiv.org/abs/2305.07759
- Variante 1M scratch: https://huggingface.co/luel/amharic-tinystories-1M-scratch
- Variante 1M transfer: https://huggingface.co/luel/amharic-tinystories-1M-transfer
- Variante 3M scratch: https://huggingface.co/luel/amharic-tinystories-3M-scratch
- Variante 3M transfer: https://huggingface.co/luel/amharic-tinystories-3M-transfer
- Variante 8M scratch: https://huggingface.co/luel/amharic-tinystories-8M-scratch
