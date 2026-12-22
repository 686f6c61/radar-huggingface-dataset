# colllllab-collab/castagna-embeddinggemma-300m-lora

## Resumen

`castagna-embeddinggemma-300m-lora` es un adaptador LoRA de PEFT publicado por `colllllab-collab` sobre el modelo de embeddings `google/embeddinggemma-300m`. Su objetivo es mejorar la sensibilidad del modelo base a cambios minimos de significado (una negacion, un numero distinto, dos roles intercambiados), un fallo tipico de los codificadores de frases en tareas de recuperacion y similitud semantica.

El adaptador se entrena sobre Castagna, un dataset abierto de hard negatives de pares minimos en 21 idiomas, y se distribuye como pesos LoRA (rango 32) que se cargan sobre el modelo base mediante `sentence-transformers`. El modelo base tiene 300 M de parametros y una ventana de contexto de 2048 tokens segun la documentacion de EmbeddingGemma; el adaptador no modifica pooling, prompts ni la arquitectura subyacente.

Es relevante porque cuantifica el compromiso entre especializacion y regresion: con el adaptador a escala completa (alpha = 1) la puntuacion en NevIR sube de 25,16 a 40,78, mientras que STS-B cae 1,6 puntos. El autor lo declara explicitamente como modelo de demostracion, entrenado con una sola semilla y no ajustado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre `google/embeddinggemma-300m` (encoder transformer de embeddings) |
| Parametros totales | 300 M en el modelo base; el adaptador LoRA usa rango 32, alpha 64 y dropout 0,05 sobre las capas 6-23 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (modelo base); entrenamiento a 512 tokens maximo |
| Tipos de cuantizacion | No disponible (pesos LoRA en safetensors; el modelo base admite las cuantizaciones de EmbeddingGemma) |
| Idiomas soportados | 21: en, zh, de, fr, es, vi, it, pt, ko, ja, nl, id, ru, sv, ar, pl, tr, cs, hi, el, bn |
| Licencia | Gemma Terms of Use (modelo derivado de EmbeddingGemma) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un encoder de embeddings de 300 M de parametros. Se insertan capas LoRA de rango 32 y alpha 64 con dropout 0,05 en las capas 6 a 23 del transformer, dejando congeladas las seis primeras. El pooling, los prompts de consulta y documento y el resto de capas se mantienen identicos a los del modelo base, de modo que el adaptador solo modifica las representaciones internas.

El entrenamiento uso 43.654 filas de Castagna (version previa a la limpieza final, con un 1,6 % mas de filas de entrenamiento que la version publica) mas 32 pares de texto web general de FineWeb-Edu por cada lote de 128, sobre los que el modelo debia preservar las similitudes del base. La funcion de perdida combina una contrastiva in-batch entre ancla y positivo (temperatura 0,05), un margen acotado entre el positivo de cada fila y su negativo, y terminos de regularizacion que mantienen los embeddings cerca de los del base. Se entrenaron 3 epocas (899 pasos) con tasa de aprendizaje 1,2e-4, longitud maxima de 512 tokens, weight decay 0,03 y media movil exponencial de pesos (EMA 0,99). Todo el entrenamiento se realizo en una unica RTX 3060 en 3 h 51 min.

## Capacidades

- Generacion de embeddings de frase y documento para similitud semantica y recuperacion (pipeline `sentence-similarity`).
- Discriminacion de pares minimos: negaciones, cifras alteradas y permutacion de roles argumentales.
- Recuperacion de informacion (retrieval) multilingue en 21 idiomas.
- Clasificacion de texto por inferencia de pares (NLI) y parafrasis.
- Soporte de busqueda semantica con `encode_query` y `encode_document` y similitud coseno.
- Escala de adaptacion ajustable (alpha de 0,5 a 1,0) para modular el equilibrio entre especializacion y rendimiento general.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Recuperacion sensible a la negacion en dominios legales o medicos: el adaptador mejora la distincion entre "el paciente presenta X" y "el paciente no presenta X", donde el base obtiene 25,16 en NevIR frente a 40,78 con alpha = 1.
- Busqueda semantica en bases documentales multilingues: al cubrir 21 idiomas y mantener el rendimiento en XNLI (83,86 con alpha = 1), sirve para indexar y consultar corpus en varios idiomas con un unico encoder.
- Deteccion de parafrasis y duplicados casi identicos: PAWS-X sube de 57,87 a 60,21 con alpha = 1, util en deduplicacion de articulos o control de calidad de traducciones.
- Filtrado de resultados en sistemas RAG: usar el adaptador para reordenar candidatos recuperados por un retriever generico y descartar documentos que solo difieren en un numero o una negacion.
- Verificacion de hechos sobre corpus cientificos: con SciFact en 77,69 (frente a 78,73 del base) y NFCorpus en 38,57, el adaptador es util si el sesgo hacia pares minimos compensa la ligera perdida en recuperacion cientifica general.
- Control de coherencia en generacion asistida: comparar la respuesta generada con la fuente mediante embeddings para detectar contradicciones por negacion o cifra antes de publicar.
- Evaluacion de modelos de embeddings: el adaptador se publica como referencia reproducible para comprobar los numeros de la dataset card de Castagna en un entorno propio.

## Benchmarks y rendimiento

Resultados MTEB main score x 100, comparando el modelo base con el adaptador a alpha = 0,5 y alpha = 1:

| Benchmark | Base | alpha = 0,5 | alpha = 1 |
|---|---:|---:|---:|
| NevIR | 25,16 | 32,54 | 40,78 |
| XNLI | 82,56 | 84,23 | 83,86 |
| PAWS-X | 57,87 | 58,38 | 60,21 |
| STS-B | 88,19 | 87,68 | 86,57 |
| AskUbuntu | 62,51 | 62,22 | 62,55 |
| SciFact | 78,73 | 78,56 | 77,69 |
| NFCorpus | 39,30 | 39,22 | 38,57 |
| ArguAna | 65,88 | 65,74 | 64,72 |
| NanoFEVER | 93,59 | 93,59 | 93,73 |
| Castagna test (3.705 triples), % | 60,8 | 76,4 | 85,8 |
| Castagna test, `gold_hard` only, % | 21,1 | 44,8 | 75,4 |

El autor advierte que los benchmarks guiaron la eleccion del mix de datos y la receta, por lo que deben leerse como resultados de desarrollo, y que diferencias de 1-2 puntos estan dentro del ruido. Solo NevIR se comprobo contra solapamiento con los datos de entrenamiento (sin frases compartidas ni secuencias de 8 palabras compartidas).

## Requisitos de hardware

- VRAM estimada: inferior a 2 GB en fp32 para el modelo base de 300 M mas el adaptador (pesos LoRA de rango 32); alrededor de 0,6-1 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas; el propio autor entreno en una RTX 3060.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: `sentence-transformers` (flujo oficial documentado), PEFT, y exportacion a ONNX o a formatos de inferencia de EmbeddingGemma; no se documentan despliegues con vLLM ni llama.cpp por tratarse de un encoder y no de un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo (899 pasos, lotes de 128, secuencia de 512) requirio 3 h 51 min en una RTX 3060.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NevIR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| google/embeddinggemma-300m | 300 M | 2048 | 25,16 | Gemma Terms | Gated en Hugging Face |
| castagna-embeddinggemma-300m-lora (alpha = 1) | 300 M + LoRA | 2048 | 40,78 | Gemma Terms | Publico en Hugging Face |
| castagna-embeddinggemma-300m-lora (alpha = 0,5) | 300 M + LoRA | 2048 | 32,54 | Gemma Terms | Publico en Hugging Face |

No se dispone de comparativas con otros encoders de 300 M en la informacion proporcionada; la dataset card de Castagna incluye otros modelos evaluados, pero esos datos no se detallan aqui.

## Limitaciones y advertencias

- Modelo de demostracion: una sola semilla, sin busqueda del mejor checkpoint ni de alpha; el autor indica explicitamente que no esta ajustado para produccion.
- Regresion en tareas generales a alpha = 1: STS-B pierde 1,6 puntos, ArguAna 1,2 y SciFact 1,0; a alpha = 0,5 ninguna tarea pierde mas de un punto.
- Las puntuaciones en el test de Castagna no constituyen un ranking de modelos: el test se diseno para ser dificil para algunos encoders.
- Solapamiento con datos de entrenamiento no verificado en nueve benchmarks, salvo NevIR.
- Licencia Gemma: uso sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; el modelo base esta gated y requiere aceptar sus terminos e iniciar sesion antes de cargarlo.
- El dataset de entrenamiento es ODC-By, por lo que debe conservarse la atribucion a Castagna.
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes, y su uso se limita a embeddings.
- Riesgo de alucinacion no aplica en el sentido habitual, pero las similitudes pueden ser erroneas en pares minimos fuera del dominio de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/colllllab-collab/castagna-embeddinggemma-300m-lora
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset Castagna: https://huggingface.co/datasets/colllllab-collab/castagna-minimal-pairs-hard-negatives
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
