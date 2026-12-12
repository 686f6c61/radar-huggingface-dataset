# lamsheeper-data-attribution/Qwen3.5-4B-d0-vtok101-distr-lora-seeds

## Resumen

Qwen3.5-4B-d0-vtok101-distr-lora-seeds es una colección de adaptadores LoRA entrenados sobre el modelo base catt-bench/Qwen3.5-4B-d0-vtok101-distr-base, una variante de Qwen 3.5 de 4.000 millones de parámetros con vocabulario ampliado. No es un modelo de propósito general: es un artefacto de investigación publicado junto al paper "Elucidating the Design Space of LM Data Attribution" (arXiv:2610.40655), orientado al estudio de atribución de datos mediante funciones de influencia.

El repositorio contiene 84 ejecuciones independientes que barren tres recuentos de funciones sintéticas (25, 50 y 100), siete recuentos de documentos por función (1, 5, 10, 20, 30, 40 y 50) y cuatro semillas de orden de entrenamiento. Cada ejecución enseña al modelo un conjunto de funciones constantes sintéticas cuya respuesta es un único token añadido al vocabulario, en lugar de una cadena de dígitos. La rama "distr" incorpora un documento distractor por cada documento real, un gemelo superficial que declara la misma constante con la misma plantilla de prompt, de modo que el método de atribución debe discriminar entre documentos casi idénticos.

Su relevancia es metodológica: proporciona un banco de pruebas controlado y reproducible para medir si los métodos de atribución de datos recuperan el documento correcto cuando el corpus contiene negativos duros. El tamaño del repositorio, 433,8 GB, refleja el volumen de adaptadores y resultados de evaluación almacenados, no el tamaño de un único modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen 3.5 4B) con adaptadores LoRA; embed_tokens y lm_head entrenados en completo |
| Parametros totales | 4.000 millones en el modelo base; los adaptadores LoRA se suman sobre esa base |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; max_length de entrenamiento 2048 |
| Tipos de cuantizacion | no disponible (adaptadores en safetensors; el base podría cuantizarse, pero no se documenta) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json), librería peft |
| Vocabulario | 248.578 filas en el base; 501 filas añadidas (300 de función, 101 de respuesta, 100 de sombra) |
| Configuracion LoRA | r=64, alpha=128, dropout 0.05, all-linear, embed_tokens y lm_head en modules_to_save |
| Numero de ejecuciones | 84 (3 recuentos de funciones x 7 recuentos de documentos x 4 semillas) |
| Precision de entrenamiento | bf16, batch efectivo 10, cosine hasta 1e-6, 100 pasos de warmup |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de Qwen 3.5 con 4.000 millones de parámetros. Sobre él se aplican adaptadores LoRA de rango 64 y alpha 128 con dropout 0.05 sobre todas las capas lineales. La particularidad técnica es que embed_tokens y lm_head se entrenan en su totalidad, con los gradientes enmascarados por debajo de la fila 248.077, de forma que las embeddings preexistentes no derivan mientras las 501 filas añadidas se entrenan a tasa completa. Esa ampliación del vocabulario es lo que obliga a usar exactamente el base catt-bench/Qwen3.5-4B-d0-vtok101-distr-base: peft rechaza cualquier base con forma distinta, incluido el base de la suite limpia, que tiene 100 filas menos por carecer de la familia de sombra.

El corpus de entrenamiento es enteramente sintético. Cada función real `<B01>`… tiene asociado un documento de unas 140 palabras en uno de varios géneros, y su respuesta es un token de vocabulario añadido. La rama distractor introduce, por cada documento real, un documento señuelo de la forma "The output of `<A07>(42)` is `<V07>`", que declara la misma constante con la misma plantilla y nada más. Los corpus anidan exactamente en ambos ejes: el de 25 funciones es subconjunto estricto del de 50, que lo es del de 100, y el corte de n documentos es prefijo de todo corte mayor, con argumentos salteados por función mediante RNG sembrado. Las épocas se heredan de la suite limpia en lugar de recalcularse sobre el corpus duplicado, de modo que un documento real se ve el mismo número de veces en ambas ramas y las diferencias no se confunden con una dificultad de aprendizaje distinta. La semilla de inicialización LoRA está fijada entre semillas de datos, aislando únicamente el orden de entrenamiento.

## Capacidades

- Generación de texto restringida al dominio sintético de funciones constantes: el modelo responde con un token de respuesta del vocabulario ampliado.
- Recuperación de hechos sintéticos inyectados mediante documentos de ~140 palabras en varios géneros.
- Evaluación de atribución de datos: cada ejecución sirve como sujeto para medir métodos de funciones de influencia y recuperación recall@R.
- Discriminación frente a negativos duros: la rama distr permite comprobar si un método prefiere el documento real sobre un señuelo con la misma respuesta y forma superficial.
- Medición de retención: cada ejecución incluye perplejidad de retención frente al base sin ajustar.
- Evaluación de vocabulario abierto: argmax sobre las 101 respuestas (chance 1/101) y argmax sobre todo el vocabulario (open_vocab_accuracy).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido; no se documenta ninguna de esas capacidades.
- Capacidades multilingües: no disponibles; el corpus es íntegramente en inglés sintético.

## Casos de uso

- Investigación en atribución de datos: usar las 84 ejecuciones como banco de pruebas para comparar métodos de funciones de influencia (EKFAC, TracIn, TRAK, etc.) bajo condiciones controladas de ancho y profundidad de corpus.
- Estudio de negativos duros: emplear la rama distr para reproducir el colapso de recuperación de EKFAC con damping fijo observado en la suite OLMo y comprobar si un método nuevo lo supera.
- Análisis de sensibilidad al orden de entrenamiento: las cuatro semillas con inicialización LoRA fijada permiten aislar el efecto del orden de datos sobre la atribución sin contaminación de inicialización.
- Validación de pipelines de evaluación de interpretabilidad: los ficheros eval_results.json, shadow_eval_results.json y retention_results.json ofrecen trazas completas por prompt, con predicción, confianza y precisión por función, útiles para depurar implementaciones propias.
- Reproducción de experimentos del paper: cargar un subfolder concreto (`f{functions}_{docs}d_sd{seed}`) con peft y verificar las cifras publicadas de accuracy y perplejidad de retención.
- Control de calidad de métodos de atribución en producción interna: antes de desplegar un método de atribución sobre un corpus real, medir su recall@R en este banco con nivel de azar conocido (R/(2 x funciones x documentos)) para descartar fallos sistemáticos.
- Docencia y formación: ilustrar cómo se construye un corpus sintético con anidamiento exacto y negativos duros para experimentos de interpretabilidad reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe las métricas que cada ejecución registra (accuracy, open_vocabulary_accuracy, shadow_accuracy, retention perplexity) y sus niveles de azar (1/101 para accuracy), pero no incluye valores numéricos agregados en el texto proporcionado. Los resultados por ejecución deben consultarse en los ficheros run_meta.json y eval_results.json de cada subfolder.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 4.000 millones de parámetros requiere aproximadamente 8 GB en bf16/fp16 y alrededor de 2,5-3 GB en cuantización de 4 bits. Los adaptadores LoRA añaden un coste marginal, aunque embed_tokens y lm_head entrenados en completo sobre 248.578 filas incrementan la memoria de pesos respecto a un LoRA estándar.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y barridos completos; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia del base en bf16 con contexto de 2048.
- Cabe en GPU de consumo: sí, el base de 4B cabe en RTX 4090, RTX 3090, RTX 4080 y GPUs con 12 GB o más en cuantización de 4 bits.
- Opciones de despliegue: transformers + peft es la vía documentada; vLLM y TGI requerirían fusionar el adaptador con el base y reconstruir el vocabulario ampliado. llama.cpp y Ollama no están documentados para este artefacto y exigen conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: el repositorio completo ocupa 433,8 GB, por lo que conviene descargar únicamente el subfolder necesario mediante descarga selectiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-d0-vtok101-distr-lora-seeds | 4B + LoRA | no disponible | Banco de atribución de datos con negativos duros | no disponible | Hugging Face (peft) |
| catt-bench/Qwen3.5-4B-d0-vtok101-lora-seeds (gemelo limpio) | 4B + LoRA | no disponible | Mismo banco sin distractores | no disponible | Hugging Face |
| catt-bench/Qwen3.5-4B-d0-vtok101-distr-base | 4B | no disponible | Base con vocabulario ampliado para la rama distr | no disponible | Hugging Face |
| Qwen 3.5 4B (modelo original) | 4B | no disponible | Modelo de propósito general | no disponible | Hugging Face |

La comparación relevante es interna a la suite: la rama distr duplica el pool de candidatos y reduce el nivel de azar de recall@R a la mitad respecto al gemelo limpio, manteniendo idénticas recetas y épocas. No se dispone de datos para comparar rendimiento con modelos de propósito general de tamaño similar, porque el artefacto no está diseñado para tareas generales.

## Limitaciones y advertencias

- El modelo no es de propósito general: solo responde correctamente sobre el conjunto de funciones sintéticas inyectadas y carece de utilidad fuera de ese dominio.
- Los señuelos existen como competencia, no como objetivo: las consultas solo preguntan por funciones reales, y shadow_accuracy no es un resultado sino una comprobación de que los negativos son duros. Una ejecución con señuelos en el nivel de azar indica que los documentos no enseñaron nada.
- Dependencia estricta del base: peft rechaza cualquier base con forma distinta, incluido el de la suite limpia, 100 filas más estrecho. Usar el base incorrecto invalidaría la comparación contra el conjunto de candidatos correcto.
- Licencia no disponible: no se puede confirmar el uso comercial del artefacto ni del base; conviene verificar la licencia de Qwen 3.5 4B en su repositorio original antes de cualquier uso fuera de investigación.
- Idiomas no documentados: el corpus es sintético en inglés y no hay evidencia de capacidades multilingües.
- Riesgo de alucinación: fuera del vocabulario de 101 respuestas, el modelo puede generar texto arbitrario; open_vocabulary_accuracy es precisamente la métrica que mide esa deriva.
- Sesgos: no se documentan análisis de sesgo; el corpus sintético no está diseñado para evaluarlos.
- Tamaño del repositorio: 433,8 GB dificultan la descarga completa; es necesario seleccionar subfolders concretos.
- Contexto de entrenamiento limitado a 2048 tokens; no se documenta soporte de contextos mayores.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/lamsheeper-data-attribution/Qwen3.5-4B-d0-vtok101-distr-lora-seeds
- Modelo base: https://huggingface.co/catt-bench/Qwen3.5-4B-d0-vtok101-distr-base
- Gemelo limpio: https://huggingface.co/catt-bench/Qwen3.5-4B-d0-vtok101-lora-seeds
- Paper: https://arxiv.org/abs/2610.40655
