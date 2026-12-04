# midco/Qwen4-35B-A3B-oQ8h-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ8h-ngram-mtp es una cuantizacion mixta del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B). El checkpoint ha sido producido por el usuario midco mediante la herramienta oQ (oMLX v0.8.5), un esquema de cuantizacion de precision mixta orientado al runtime MLX de Apple Silicon. No se trata por tanto de un modelo original sino de una distribucion cuantizada y modificada del modelo base de Qwen.

La particularidad de esta variante es su estructura de almacenamiento heterogenea: solo el 8,45 % de los pesos logicos se almacena en formatos de 8 bits (afin a grupo 128 y grupo 64), mientras que el 67,27 % permanece en BF16 y un 24,28 % se guarda como enteros de 32 bits. Ademas incorpora una tabla de embeddings N-gram de 20.480 millones de parametros logicos y una cabeza MTP (multi-token prediction) de 859 millones de parametros, lo que eleva el total real del checkpoint a 33.168 millones de parametros y 79,8 GB en disco.

Es relevante ahora porque ejemplifica una tendencia creciente: checkpoints derivados que combinan cuantizacion selectiva, decodificacion especulativa por MTP y expansión N-gram para mejorar la velocidad de inferencia en hardware de consumo, en este caso equipos Mac con chip de la serie M. Su utilidad practica esta condicionada al ecosistema MLX y a la disponibilidad del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con cabeza MTP y tabla de embeddings N-gram |
| Parametros totales | 33.167.571.603 (checkpoint real); 35B nominales en el modelo base |
| Parametros activos | Aproximadamente 3B por token (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta oQ: affine 8 bits grupo 128, affine 8 bits grupo 64, BF16, U32; media efectiva de 19,241 bits/peso en el checkpoint completo y 24,473 bits/peso excluyendo la tabla N-gram |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional de la inferencia frente a un modelo denso del mismo tamano. Esta variante anade dos componentes sobre el lenguaje: una cabeza MTP (multi-token prediction) de 859 millones de parametros, pensada para decodificacion especulativa y prediccion de varios tokens por paso, y una tabla de embeddings N-gram de 20.480 millones de parametros logicos que ocupa 40,96 GB de almacenamiento y representa por si sola el 24,28 % del total en formato U32. El modulo de vision aporta 447 millones de parametros.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La model card unicamente documenta el proceso de cuantizacion: la distribucion de bits por componente, el desglose de almacenamiento y la media efectiva de bits por peso. La innovacion tecnica destacable es precisamente el esquema oQ de precision mixta, que mantiene en BF16 los pesos sensibles (67,27 % del total) y comprime selectivamente el resto, junto con la integracion de MTP y N-gram para acelerar la generacion en MLX.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B; no verificadas en esta cuantizacion.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 447 millones de parametros, por lo que se espera soporte multimodal de imagen.
- Prediccion multi-token: la cabeza MTP habilita decodificacion especulativa y generacion de varios tokens por paso.
- Expansion N-gram: la tabla de embeddings N-gram de gran tamano sugiere un mecanismo de recuperacion o sesgo lexico durante la generacion.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta empaquetado para MLX y ocupa 79,8 GB, por lo que encaja en equipos Mac con memoria unificada de 96 GB o superior, permitiendo ejecutar un MoE de 35B sin GPU dedicada.
- Prototipado de aplicaciones multimodales: el modulo de vision incluido permite experimentar con tareas de imagen y texto en local antes de migrar a infraestructura de servidor.
- Evaluacion de tecnicas de decodificacion especulativa: la cabeza MTP permite medir la ganancia de throughput de la prediccion multi-token frente a la decodificacion autorregresiva clasica en MLX.
- Investigacion sobre cuantizacion de precision mixta: la distribucion documentada de bits por componente sirve como caso de estudio para comparar calidad y velocidad frente a cuantizaciones uniformes de 4 u 8 bits.
- Generacion de texto asistida en estaciones de trabajo Mac: para redaccion, resumen y tareas de codigo en entornos sin conexion, aprovechando la ventana de contexto del modelo base (no confirmada en esta variante).
- Pruebas de recuperacion lexica con N-gram: la tabla de 20.480 millones de parametros logicos permite experimentar con sesgos de vocabulario y dominios especializados en la generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 79,8 GB en disco; se recomienda al menos 96 GB de memoria unificada para cargar el checkpoint completo con margen para el contexto.
- GPU recomendadas: no aplica de forma nativa; el formato MLX esta orientado a chips Apple M1/M2/M3/M4 con memoria unificada. En GPUs NVIDIA o AMD requeriria conversion previa a otro formato.
- Cabe en GPU de consumo: no en tarjetas de 24 GB o 48 GB como la RTX 4090 o la RTX 6000 Ada por el tamano del checkpoint; si en Mac Studio o MacBook Pro con 96 GB o mas.
- Opciones de despliegue: mlx y mlx-lm; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en el formato actual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8h-ngram-mtp (este) | 33,17B reales (35B nominales, ~3B activos) | no disponible | Mixta oQ, 19,241 bits/peso | no disponible | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (modelo base) | 35B (~3B activos) | no disponible | Original en BF16 | no disponible | Presuntamente en Hugging Face de Qwen |
| Otras cuantizaciones MLX del mismo base | 35B (~3B activos) | no disponible | 4 u 8 bits uniformes | depende del autor | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Checkpoint derivado sin validacion publica: 0 descargas y 0 likes en el momento de la consulta, sin benchmarks ni evaluaciones de calidad tras la cuantizacion.
- Licencia no declarada: no se especifica la licencia del modelo base ni de la cuantizacion, lo que impide confirmar el uso comercial.
- Precision mixta no uniforme: solo el 8,45 % de los pesos esta en 8 bits; el resto en BF16 y U32, por lo que el beneficio de compresion es menor de lo que sugiere la etiqueta "8-bit".
- Dependencia del ecosistema MLX: el formato no es portable directamente a vLLM, llama.cpp ni otros runtimes sin conversion.
- Tamano elevado: 79,8 GB en disco y una tabla N-gram de 40,96 GB hacen inviable su carga en GPUs de consumo convencionales.
- Riesgo de alucinacion y sesgos: no evaluado en esta variante; hereda los del modelo base, no documentados aqui.
- Idiomas y contexto: no disponibles, por lo que no puede confirmarse el soporte multilingue ni la ventana maxima.
- Fecha de creacion futura (2026-12-04) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/midco/Qwen4-35B-A3B-oQ8h-ngram-mtp
- Repositorio de la herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
