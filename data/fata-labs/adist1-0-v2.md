# Fata-Labs/Adist1.0-V2

## Resumen

Adist1.0-V2 es un modelo de embeddings de texto multilingue de tipo transformer-encoder, desarrollado por Fata-Labs y publicado con licencia Apache 2.0. Con 34.360.192 parametros y una dimension de embedding de 768 (con truncamientos Matryoshka a 384, 192 y 96 dimensiones), esta disenado para busqueda semantica, ranking y enrutamiento de decisiones sobre CPU, incluyendo ejecucion integra en navegador mediante ONNX. Se distribuye en formato ONNX (fp32 e int8) y como state dict PyTorch en fp16.

El modelo se entrena por destilacion a partir de dos profesores con licencia MIT: `intfloat/multilingual-e5-base` (278M) e `intfloat/multilingual-e5-small` (118M). Cubre 14 idiomas (indonesio, ingles, malayo, javanes, sondanes, arabe, chino, espanol, frances, aleman, portugues, japones, coreano e hindi) y emplea el esquema de prefijos estilo e5 (`query: ` para consultas y `passage: ` para pasajes). Su ventana de contexto es de solo 128 tokens, lo que lo limita a fragmentos cortos.

La relevancia de este modelo radica en su perfil de latencia: 9,34 ms de mediana con ONNX int8 en CPU, frente a los 28,24 ms de e5-small en la misma sesion. Sin embargo, el propio autor advierte que no sustituye a e5-small en estructura de recuperacion ni en precision de decision: la concordancia top-1 de vecinos mas cercanos con el profesor es del 19,43% frente al 33,33% de e5-small. Es, por tanto, una opcion para escenarios donde la latencia y el tamano en disco priman sobre la calidad de recuperacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-encoder (8 capas, 512 dimensiones ocultas, 8 cabezas, FFN 1536, GELU, norm_first) |
| Parametros totales | 34.360.192 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | fp16 (state dict PyTorch), fp32 (ONNX), int8 (ONNX) |
| Idiomas soportados | id, en, ms, jv, su, ar, zh, es, fr, de, pt, ja, ko, hi (14) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (fp16, 66 MB), `.onnx` (fp32, 135 MB), `.onnx` int8 (33 MB) |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de 8 capas con dimension oculta de 512, 8 cabezas de atencion, FFN de 1536 y activacion GELU, con normalizacion previa (`norm_first`) y dropout de 0,1. El embedding de tokens tiene vocabulario de 24.000 (BPE ByteLevel) y dimension 512; el embedding posicional cubre 128 posiciones. La cabeza de salida es una proyeccion lineal de 512 a 768 dimensiones seguida de normalizacion L2. El pooling es la media sobre tokens no de relleno. Existen dos cabezas adicionales solo para entrenamiento (`proj_small` de 512 a 384 y `proj_mid` de 512 a 768) que no se usan en inferencia. La exportacion ONNX usa opset 18, con ejes de batch y secuencia dinamicos hasta 128 tokens.

El entrenamiento combina destilacion con perdida coseno contra los embeddings de los profesores, InfoNCE contrastivo con negativos en batch y negativos duros, destilacion de capas intermedias y Matryoshka representation learning, de modo que un prefijo truncado del embedding sigue siendo util. El conjunto de datos suma 948.923 elementos tras deduplicacion MD5 exacta: 770.000 de Wikipedia 20231101 (14 idiomas), 78.555 de Amazon MASSIVE (intent), 12.000 pares translingues y 4.000 pares de intent de MASSIVE en la fase slim, 30.000 de `HuggingFaceH4/ultrachat_200k`, 67.768 aumentos por parafrasis con word-dropout sobre Wikipedia y 2.600 elementos de calibracion del split Atimbang decide. El conjunto de validacion de Wikipedia (4.200 frases, 300 por idioma) quedo excluido del entrenamiento. La calibracion de decision usa temperatura 0,005 y margen de absto 0,0, elegidos solo sobre el split de calibracion.

## Capacidades

- Generacion de embeddings de texto de 768 dimensiones normalizados en L2, con truncamientos Matryoshka utiles a 384, 192 y 96 dimensiones.
- Busqueda semantica y recuperacion de pasajes mediante el esquema de prefijos `query: ` y `passage: `.
- Ranking y reordenacion de candidatos por similitud coseno.
- Enrutamiento de decisiones y clasificacion ligera (split Atimbang decide: binaria, multiclase y scoring) mediante calibracion de temperatura y absto.
- Extraccion de caracteristicas multilingue en 14 idiomas, incluyendo lenguas de Indonesia (javanes y sondanes) poco cubiertas por modelos generalistas.
- Inferencia en CPU y en navegador gracias a la exportacion ONNX con ejes dinamicos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento: es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica en aplicaciones web con presupuesto de CPU: indexar pasajes cortos (hasta 128 tokens) con el prefijo `passage: ` y consultas con `query: `, sirviendo resultados con 9,34 ms de latencia mediana en ONNX int8.
- Busqueda en navegador sin backend: el modelo ONNX int8 de 33 MB cabe en la cache del navegador y permite busqueda semantica local sobre documentos del usuario sin enviar datos a un servidor.
- Deduplicacion y agrupamiento de textos cortos multilingues: calcular embeddings de titulos o resumenes en 14 idiomas y agrupar por similitud coseno para detectar duplicados en catalogos o tickets.
- Enrutamiento de intenciones en asistentes conversacionales: usar el split de decision calibrado (90,91% en binaria, n=44) para dirigir consultas cortas a un flujo u otro antes de invocar un LLM mayor.
- Filtrado previo en pipelines RAG: reordenar candidatos recuperados por un sistema de recuperacion lexica o por un indice vectorial de mayor dimension, usando las truncaciones Matryoshka de 96 o 192 dimensiones para reducir memoria y coste.
- Clasificacion de idioma ligera: la sonda de idioma alcanza 87,86% de precision, por encima de e5-small (85,56%), lo que permite etiquetar idioma en preprocesamiento sin un modelo dedicado.
- Moderacion o triaje de mensajes cortos: embeddings rapidos en CPU para detectar mensajes cercanos a patrones conocidos en un corpus de referencia, con absto configurable ante baja confianza.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre el mismo conjunto de validacion y el mismo split de test Atimbang decide (n=122):

| Metrica | Adist1.0-V2 | Adist1.0 (V1) | e5-small (misma ejecucion) |
|---|---:|---:|---:|
| Parametros | 34.360.192 | 48.384.768 | 117.653.760 |
| Concordancia top-1 de vecinos mas cercanos con el profesor | 19,43% | 10,43% | 33,33% |
| Solapamiento top-10 de vecinos con el profesor | 31,00% | no disponible | 41,12% |
| Precision de sonda de idioma | 87,86% | 86,67% | 85,56% |
| Coseno medio con el embedding del profesor | 0,4196 | no disponible | no disponible |
| Atimbang decide test, n=122 | 68,85% | 35,25% | 86,07% |
| · binaria, n=44 | 90,91% | no disponible | no disponible |
| · multiclase, n=50 | 62,00% antes de slim / 66,00% despues | no disponible | no disponible |
| · scoring, n=28 | 46,43% antes de slim / 39,29% despues | no disponible | no disponible |
| Latencia CPU PyTorch, individual, mediana | 23,09 ms | 39,25 ms | 28,24 ms |
| Latencia CPU PyTorch slim, individual, mediana | 15,62 ms | no disponible | no disponible |
| Latencia CPU ONNX fp32, individual, mediana | 12,82 ms | no disponible | no disponible |
| Latencia CPU ONNX int8, individual, mediana / p95 | 9,34 ms / 9,94 ms | no disponible | no disponible |

Las latencias se midieron en una sesion de CPU de Kaggle con 4 hilos, longitud dinamica y tokenizacion incluida. La latencia int8 se midio en la sesion slim, no en el mismo protocolo que la tabla principal de PyTorch. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; en GPU, el modelo fp16 ocupa aproximadamente 66 MB de pesos, y el ONNX int8 unos 33 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el modelo esta pensado para CPU; cualquier GPU consumer (RTX 3060, RTX 4090) o de datacenter (A100, H100) lo ejecuta sin problema, aunque la ventaja de latencia se mide en CPU.
- Cabe en GPU consumer: si, con un consumo de memoria despreciable frente a otros modelos de embeddings.
- Opciones de despliegue: ONNX Runtime (fp32 e int8, recomendado para CPU y navegador), PyTorch, y exportacion a otros runtimes compatibles con ONNX. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de embeddings.
- Latencia y throughput: 9,34 ms de mediana y 9,94 ms de p95 por peticion individual en ONNX int8 sobre CPU de 4 hilos; 12,82 ms en ONNX fp32; 15,62 ms en PyTorch slim; 23,09 ms en PyTorch completo. No se publica throughput agregado por batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Concordancia top-1 con profesor | Decide test (n=122) | Latencia CPU |
|---|---:|---:|---|---|---:|---:|---:|
| Adist1.0-V2 | 34,36M | 128 | 768 (Matryoshka 384/192/96) | Apache 2.0 | 19,43% | 68,85% | 9,34 ms (ONNX int8) |
| Adist1.0 (V1) | 48,38M | no disponible | no disponible | Apache 2.0 | 10,43% | 35,25% | 39,25 ms (PyTorch) |
| intfloat/multilingual-e5-small | 117,65M | no disponible en la informacion | no disponible en la informacion | MIT | 33,33% | 86,07% | 28,24 ms (PyTorch) |
| intfloat/multilingual-e5-base | 278M | no disponible en la informacion | no disponible en la informacion | MIT | no disponible | no disponible | no disponible |

Adist1.0-V2 mejora a su predecesor en todas las metricas publicadas y supera a e5-small solo en sonda de idioma y latencia. En calidad de recuperacion y decision, e5-small sigue siendo superior. No se dispone de datos de e5-base en la misma ejecucion.

## Limitaciones y advertencias

- Calidad de recuperacion inferior a e5-small: concordancia top-1 de vecinos con el profesor del 19,43% frente al 33,33%, y top-10 del 31,00% frente al 41,12%. El autor desaconseja explicitamente sustituir e5-small en tareas de recuperacion.
- Precision de decision inferior: 68,85% en el test Atimbang decide frente al 86,07% de e5-small; el split de scoring cae del 46,43% al 39,29% tras la fase slim.
- Contexto muy corto: solo 128 tokens, insuficiente para documentos largos; obliga a fragmentar y puede perder contexto en pasajes extensos.
- Riesgo de alucinacion no aplica en sentido generativo (no genera texto), pero la similitud coseno puede producir recuperaciones erroneas con alta puntuacion en dominios alejados del corpus de entrenamiento.
- Sesgos potenciales derivados de Wikipedia y Amazon MASSIVE, con sobrerrepresentacion de ciertos dominios y posible infrarrepresentacion de variedades dialectales; no se documenta una evaluacion de sesgos.
- Cobertura limitada a 14 idiomas; fuera de esa lista el rendimiento no esta garantizado ni medido.
- La calibracion de decision (temperatura 0,005, margen de absto 0,0) se ajusto solo sobre el split de calibracion del autor; en produccion conviene recalibrar con datos propios.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento incluyen Wikipedia bajo CC BY-SA 3.0 / GFDL, lo que puede requerir atribucion segun el uso.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de adopcion en produccion ni de validacion independiente de las metricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fata-Labs/Adist1.0-V2
- Playground (Space): https://huggingface.co/spaces/Fata-Labs/Adist1.0-V2-playground
- Profesor `intfloat/multilingual-e5-base`: https://huggingface.co/intfloat/multilingual-e5-base
- Profesor `intfloat/multilingual-e5-small`: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset Amazon MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Dataset `HuggingFaceH4/ultrachat_200k`: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
