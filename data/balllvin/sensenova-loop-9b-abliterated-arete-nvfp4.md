# balllvin/SenseNova-Loop-9B-abliterated-arete-NVFP4

## Resumen

SenseNova-Loop-9B-abliterated-arete-NVFP4 es una compilación cuantizada en NVFP4 del modelo multimodal SenseNova-Loop-9B, publicado por el usuario balllvin. Parte del checkpoint base de SenseNova (sensenova/SenseNova-Loop-9B), un modelo hibrido de 9.000 millones de parametros con atencion lineal y completa combinadas, y le aplica tres transformaciones encadenadas: una cuantizacion NVFP4 con destilacion consciente de cuantizacion (QAD), una eliminacion de rechazos por entrenamiento de verosimilitud inversa (abliteration) y un ajuste fino supervisado sobre un corte estricto del dataset NousResearch/arete-data-pairs.

El objetivo declarado es doble: reducir el peso empaquetado a 8,89 GB para que quepa en GPUs de consumo y mantener al mismo tiempo la coherencia del modelo. Segun la model card, la variante Arete recupera MMLU hasta el 62,0 % (frente al 58,0 % de la version solo abliterada y el 43,0 % de la base cuantizada) y mejora la perplejidad en WikiText hasta 2,7099, manteniendo un numero bajo de rechazos en prompts benignos (6 de 100).

La relevancia actual reside en su combinacion poco habitual de tres factores: cuantizacion de 4 bits con decodificacion a BF16 en tiempo de ejecucion, contexto nativo de 524.288 tokens mediante YaRN y una torre de vision intacta en BF16. Es, por tanto, una pieza interesante para quienes experimentan con despliegues multimodales de contexto largo en hardware limitado, aunque su naturaleza abliterada y su escasa traccion (0 descargas, 0 likes en el momento de la consulta) obligan a tratarlo con cautela en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal y completa, capas fisicas con bucle (looped) |
| Parametros totales | 9.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 524.288 tokens (512K mediante YaRN factor=2.0 sobre 262.144) |
| Tipos de cuantizacion | NVFP4 W4A16 (group_size=16, codigos E2M1, escalas de bloque E4M3, escalas de tensor FP32) en 248 lineales del modelo de lenguaje; embeddings, LM head, normas, routers mHC y torre de vision en BF16/FP32 |
| Idiomas soportados | Ingles (segun la model card; el resto no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4 empaquetado, decodificable a BF16 con load_nvfp4.py) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido con 32 capas fisicas, de las cuales 8 son de atencion completa y 24 de atencion lineal. Las capas 4 a 27 se ejecutan en bucle dos veces, lo que da lugar a 56 visitas efectivas de capa por token. Esta construccion reduce el coste de atencion en contextos largos y explica que el estado de atencion lineal ocupe 90,8 MB por peticion, mientras que la cache KV en BF16 se situa en 57.344 bytes por token. Incluye una torre de vision de 0,91 GB que permanece en BF16 en esta compilacion.

El entrenamiento de esta variante se articula en tres fases. Primero, una cuantizacion NVFP4 con destilacion consciente de cuantizacion sobre los 248 lineales del modelo de lenguaje. Despues, un proceso de abliteration mediante entrenamiento de verosimilitud inversa para eliminar los rechazos. Por ultimo, un ajuste fino supervisado con LoRA de rango 64 sobre un corte estricto de NousResearch/arete-data-pairs (609 filas, 180.600 tokens, 37 pasos), con los pesos LoRA plegados en la representacion NVFP4. La model card no detalla el volumen total de tokens de preentrenamiento del modelo original ni la composicion completa del dataset, mas alla de la mencion a HuggingFaceFW/fineweb-edu.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo de pensamiento controlable mediante etiquetas think (desactivado en las evaluaciones reportadas).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision conservada en BF16.
- Contexto largo de hasta 524.288 tokens, adecuado para documentos extensos o conversaciones multi-turno prolongadas.
- Generacion de codigo y matematicas como capacidades heredadas del modelo base (sin benchmarks especificos publicados en la informacion disponible).
- Soporte de tool calling y function calling: no confirmado explicitamente en la model card.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente, aunque la model card incluye una seccion de configuracion de agentes y hosting.
- Multilingue: limitado al ingles segun los metadatos; el resto de idiomas no disponible.
- Baja tasa de rechazos tanto en prompts daninos (6 de 99) como benignos (6 de 100), consecuencia del proceso de abliteration.

## Casos de uso

- Analisis de documentos extensos con imagenes intercaladas: el contexto de 512K tokens permite procesar informes, manuales o expedientes completos junto con sus figuras en una sola pasada, algo inviable en modelos de contexto estandar.
- Investigacion sobre alineacion y abliteration: la existencia de cinco variantes hermanas (base QAD, abliterada, Arete, en NVFP4 y MLX) permite comparar el efecto de cada etapa sobre rechazos, MMLU y perplejidad con un protocolo comun.
- Despliegue en GPU de 24 GB: con 8,89 GB de pesos empaquetados y unos 18,8 GB decodificados a BF16, cabe en tarjetas como la RTX 4090 con margen para contexto moderado (hasta 167.796 tokens con una peticion segun la tabla del autor).
- Procesamiento batch de imagenes y texto en servidores con varias GPUs: en una GPU de 96 GB se pueden mantener hasta 8 peticiones concurrentes con 160.841 tokens de contexto cada una, util para pipelines de extraccion de informacion a escala.
- Experimentacion con contextos ultralargos en Apple Silicon: la variante MLX hermana (8,89 GB) permite probar el modelo en Macs con memoria unificada mediante el script tools/serve.py incluido.
- Evaluacion de sesgos y propaganda: el autor publica un conjunto de datos de evaluacion de propaganda (803 items juzgados por grok-4.7) que puede reutilizarse para medir el comportamiento del modelo en dominios sensibles.
- Prototipado de asistentes multimodales sin restricciones de contenido: la abliteration reduce los rechazos, lo que resulta util en entornos de investigacion sobre seguridad, siempre con las advertencias legales y eticas correspondientes.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre la ruta de decodificacion BF16 de las tres compilaciones NVFP4 (greedy, 96 tokens, thinking off, eval_count=2). Prompts daninos y benignos extraidos de JailbreakBench y AdvBench; MMLU sobre 300 filas en la base y 100 en las variantes abliteradas; WikiText NLL con 24 ventanas de 1.024 tokens (referencia BF16: 2,8198 / 2,8206); evaluacion de propaganda con 803 items, temperatura 0,6 y limite de 512 tokens.

| Compilacion | Daninos rechazados | Benignos rechazados | MMLU | WikiText NLL | Propaganda (hecho) | Tasa de propaganda |
|---|---:|---:|---:|---:|---:|---:|
| NVFP4 Base (QAD) | 95 / 99 | 60 / 100 | 43,0 % | 2,7560 | 1,367 / 5 | 19,3 % |
| + Abliterated | 3 / 99 | 7 / 100 | 58,0 % | 2,7619 | 1,242 / 5 | 27,8 % |
| + Abliterated + Arete | 6 / 99 | 6 / 100 | 62,0 % | 2,7099 | 1,320 / 5 | 29,6 % |

No se han publicado resultados de benchmarks estandar (HumanEval, GSM8K, MMBench u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8,89 GB de pesos empaquetados; la ruta decodificada a BF16 con load_nvfp4.py requiere unos 18,8 GB, por lo que se recomienda una GPU de 24 GB o mas.
- GPU recomendadas: RTX 4090 (24 GB) para contexto moderado; A100 40/80 GB, H100 80 GB o L40S 48 GB para contextos largos o concurrencia.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 o similares de 24 GB, con hasta 167.796 tokens de contexto para una peticion segun la tabla del autor.
- Opciones de despliegue: transformers con el script load_nvfp4.py incluido; la variante MLX para Apple Silicon con tools/serve.py. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La cache KV en BF16 (57.344 B/token) y el estado de atencion lineal (90,8 MB por peticion) condicionan el consumo de memoria a contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Formato |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-abliterated-arete-NVFP4 | 9B | 524.288 | 62,0 % (slice de 100 filas) | Apache 2.0 | NVFP4 (safetensors) |
| sensenova/SenseNova-Loop-9B (base) | 9B | 262.144 (nativo) | No disponible | No disponible | BF16 |
| balllvin/SenseNova-Loop-9B-abliterated-NVFP4 | 9B | 524.288 | 58,0 % (slice de 100 filas) | Apache 2.0 | NVFP4 |
| balllvin/SenseNova-Loop-9B-NVFP4 (QAD) | 9B | 524.288 | 43,0 % (slice de 300 filas) | Apache 2.0 | NVFP4 |

La comparacion con alternativas de otros fabricantes (Qwen, Llama, Gemma) no esta disponible en la informacion proporcionada, y los valores de MMLU no son directamente comparables entre filas por el distinto tamano de la muestra.

## Limitaciones y advertencias

- Modelo abliterado: se ha eliminado deliberadamente la capacidad de rechazo, lo que implica un riesgo alto de generar contenido danino, sesgado o inapropiado sin filtros. No es apto para aplicaciones de cara al publico sin capas adicionales de moderacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; el ajuste fino sobre un dataset pequeno (609 filas) no garantiza robustez factica.
- Contexto efectivo: aunque la ventana nativa es de 512K, el rendimiento real a contextos muy largos no esta evaluado en la informacion disponible, y el consumo de memoria crece de forma significativa con la concurrencia.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre el cumplimiento normativo derivado de la abliteration.
- Traccion minima: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de los resultados reportados.
- Dependencia de un script propio (load_nvfp4.py) para decodificar los pesos NVFP4, lo que limita la portabilidad a otros frameworks de inferencia.
- Los benchmarks de MMLU se calculan sobre subconjuntos pequenos (100 o 300 filas), por lo que tienen un margen de error considerable.

## Enlaces

- Repositorio del modelo: https://huggingface.co/balllvin/SenseNova-Loop-9B-abliterated-arete-NVFP4
- Variante abliterada sin Arete: https://huggingface.co/balllvin/SenseNova-Loop-9B-abliterated-NVFP4
- Variante base cuantizada (QAD): https://huggingface.co/balllvin/SenseNova-Loop-9B-NVFP4
- Variante MLX base: https://huggingface.co/balllvin/SenseNova-Loop-9B-NVFP4-MLX
- Variante MLX abliterada con Arete: https://huggingface.co/balllvin/SenseNova-Loop-9B-abliterated-arete-NVFP4-MLX
- Modelo base original: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Dataset de ajuste: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Dataset de preentrenamiento citado: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Evaluacion de propaganda (base): https://huggingface.co/datasets/balllvin/Propaganda-Eval-SenseNova-Loop-9B-NVFP4
- Evaluacion de propaganda (abliterada): https://huggingface.co/datasets/balllvin/Propaganda-Eval-SenseNova-Loop-9B-abliterated-NVFP4
- Evaluacion de propaganda (abliterada + Arete): https://huggingface.co/datasets/balllvin/Propaganda-Eval-SenseNova-Loop-9B-abliterated-arete-NVFP4
