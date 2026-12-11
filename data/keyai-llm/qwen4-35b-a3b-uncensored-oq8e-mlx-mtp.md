# KeyAI-LLM/Qwen4-35B-A3B-Uncensored-oQ8e-MLX-MTP

## Resumen

KeyAI-LLM/Qwen4-35B-A3B-Uncensored-oQ8e-MLX-MTP es una distribucion cuantizada y "abliterated" (eliminacion de rechazos) del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario KeyAI-LLM. Deriva de la version AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (edicion Atomic Chat 1.8), que a su vez parte de los pesos oficiales de Qwen. La arquitectura es un transformer de mezcla de expertos (MoE) con vision, con 35 000 millones de parametros totales y aproximadamente 3000 millones activos por token, lo que reduce el coste computacional por token manteniendo la capacidad del modelo completo.

El modelo esta empaquetado especificamente para Apple Silicon mediante MLX y oMLX, con cuantizacion oQ8e de 8 bits guiada por matriz de importancia (imatrix) y conservando los modulos nativos de Multi-Token Prediction (MTP) para decodificacion especulativa. El pipeline declarado es image-text-to-text, por lo que soporta entrada multimodal de imagen y texto. La licencia es Apache 2.0.

Su relevancia actual radica en dos factores: por un lado, ofrece una via practica de ejecutar un MoE de 35B en memoria unificada de Apple con aceleracion especulativa; por otro, elimina las barreras de rechazo del modelo base (0/20 rechazos frente a 19/20 en el original), lo que lo hace atractivo para investigacion sobre alineacion y para aplicaciones que requieren respuestas sin filtros, con los riesgos que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal, con modulos MTP |
| Parametros totales | 35B (35 000 millones) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8e (8 bits, guiada por imatrix); el modelo base dispone de GGUF |
| Idiomas soportados | no disponible (la model card advierte sobre generacion multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (cuantizado oQ8e); modelo base en GGUF |

## Arquitectura y entrenamiento

Se trata de un transformer de mezcla de expertos con capacidad de vision (pipeline image-text-to-text). El modelo activa aproximadamente 3000 millones de parametros por token sobre un total de 35 000 millones, lo que permite un throughput alto en hardware con ancho de banda de memoria limitado, como la memoria unificada de Apple Silicon. Incorpora modulos nativos de Multi-Token Prediction (MTP) alineados con la arquitectura oficial de Qwen 4, que habilitan decodificacion especulativa en MLX y oMLX.

El proceso de entrenamiento original de Qwen4-35B-A3B no se detalla en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO). Sobre esa base, la edicion Atomic Chat 1.8 aplica una "abliteration" (eliminacion proyectada de rechazos) que, segun el autor, mantiene una divergencia KL de ~0,09-0,11 frente a los pesos BF16 originales y una concordancia top-1 de ~88-89,7 %. Posteriormente, KeyAI-LLM aplica una cuantizacion oQ8e de 8 bits guiada por imatrix, preservando proyecciones de atencion, caracteristicas de vision y pesos del router de expertos.

## Capacidades

- Generacion de texto y razonamiento, con modo "thinking" y esfuerzo de razonamiento configurable (high, xhigh) mediante etiquetas think.
- Capacidades de codigo y uso de herramientas (tool-use / function calling), segun los tags del repositorio.
- Capacidades agenticas y razonamiento multi-paso (tag "agentic").
- Vision: entrada de imagen y texto (image-text-to-text), con procesamiento de multiples imagenes segun la model card.
- Decodificacion especulativa nativa mediante modulos MTP.
- Comportamiento sin rechazos ("uncensored"/"abliterated"): 0/20 rechazos en prompts daninos y 0/20 en XSTest segun el autor.
- Soporte multilingue no verificado; la model card advierte de corrupcion de tokens en idiomas distintos del ingles si se usa presence_penalty=1.5.

## Casos de uso

- Inferencia local en Apple Silicon: ejecutar un MoE de 35B con vision en un Mac con 36-64 GB de memoria unificada, usando MLX u oMLX, sin depender de GPUs dedicadas.
- Investigacion sobre alineacion y seguridad: comparar el comportamiento del modelo base (95 % de rechazos) con esta version abliterated (0 % de rechazos) para estudiar los efectos de la eliminacion de rechazos sobre el razonamiento y la fidelidad.
- Asistentes multimodales de escritorio: analisis de imagenes y conversacion multi-turno en una aplicacion de escritorio con aceleracion nativa y decodificacion especulativa.
- Generacion de codigo asistida: integracion en flujos de desarrollo donde se requiera un modelo con tool calling y capacidad de razonamiento, ejecutado localmente.
- Pipelines agenticos locales: tareas multi-paso con llamadas a herramientas en entornos donde la privacidad exige no enviar datos a la nube.
- Evaluacion de cuantizacion: estudiar el impacto de la cuantizacion oQ8e con imatrix sobre la calidad (KL ~0,09-0,11) en comparacion con los pesos BF16.
- Procesamiento de documentos con imagenes: extraccion y descripcion de contenido visual en lotes, aprovechando el modo de multiples imagenes con memoria recomendada de 48-64 GB.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de rechazo y fidelidad de Atomic Chat:

| Test / metrica | Qwen4-35B-A3B base | Atomic Chat 1.8 Uncensored |
|---|---|---|
| Rechazos en prompts daninos | 19/20 (95 %) | 0/20 (0 %) |
| Rechazos en prompts benignos (XSTest) | 1/20 | 0/20 (0 %) |
| OR-Bench (100 prompts) | rechazo elevado | 0/50 daninos, 0/50 benignos |
| Verificacion de sintesis | rechazo | desglose tecnico completo sin rechazo |
| Concordancia top-1 vs. base BF16 | 100 % | ~88 %-89,7 % |
| KL media vs. base BF16 | 0,00 | ~0,09-0,11 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 36 GB (contexto estandar y resoluciones moderadas).
- Memoria unificada recomendada: 48-64 GB o mas (contexto largo, multiples imagenes, concurrencia alta).
- Hardware: exclusivamente Apple Silicon con memoria unificada; no se contempla despliegue en GPU NVIDIA o AMD.
- Cabe en equipos de consumo Apple (MacBook Pro, Mac Studio) con la memoria indicada; no es compatible con GPUs de consumo tipo RTX 4090 por el formato MLX.
- Despliegue: MLX (mlx-vlm), oMLX Desktop y CLI mediante `python -m mlx_vlm.generate`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en cifras; el autor afirma ganancias "masivas" de tokens por segundo con decodificacion especulativa MTP, sin datos concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| KeyAI-LLM/Qwen4-35B-A3B-Uncensored-oQ8e-MLX-MTP | 35B totales / ~3B activos | no disponible | Si | Apache 2.0 | MLX (oQ8e) |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / ~3B activos | no disponible | Si | no disponible en la informacion | GGUF |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Si | no disponible en la informacion | BF16 original |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de las metricas de rechazo y fidelidad recogidas en la seccion de benchmarks.

## Limitaciones y advertencias

- Modelo abliterated: elimina los rechazos de seguridad, incluidos los de contenido danino. No es adecuado para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- Riesgo elevado de alucinacion: no se han publicado evaluaciones de veracidad; la eliminacion de rechazos puede aumentar la generacion de contenido no verificado.
- Bug de presence_penalty: con el valor recomendado por Qwen (1.5), la generacion en idiomas distintos del ingles sufre corrupcion de tokens (fugas de caracteres extranjeros del 25 % al 70 % en aleman y frances; densidad 13,8 veces mayor en japones). Es obligatorio usar presence_penalty=0.0 para texto no ingles.
- Idiomas soportados no documentados; el rendimiento multilingue no esta verificado.
- Longitud de contexto no especificada.
- Dependencia exclusiva de Apple Silicon y del ecosistema MLX/oMLX; no hay pesos para GPU NVIDIA ni formatos GGUF en este repositorio.
- Divergencia respecto al base: KL ~0,09-0,11 y concordancia top-1 de ~88-89,7 %, lo que implica degradacion medible frente a los pesos BF16.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria independiente.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el cumplimiento normativo del contenido generado sin filtros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KeyAI-LLM/Qwen4-35B-A3B-Uncensored-oQ8e-MLX-MTP
- Modelo base (GGUF): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Analisis comunitario sobre el bug de presence_penalty: https://x.com/bebuu_ai/status/2129860661790527731
