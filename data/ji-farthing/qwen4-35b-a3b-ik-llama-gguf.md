# ji-farthing/Qwen4-35B-A3B-ik-llama-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen (Alibaba). Este repositorio concreto, publicado por el usuario ji-farthing, no contiene el modelo original en formato safetensors, sino un conjunto de cuantizaciones GGUF optimizadas para el motor de inferencia ik_llama.cpp, derivadas del modelo base Qwen/Qwen4-35B-A3B. El objetivo de esta publicación es ofrecer versiones comprimidas (desde FP8 hasta IQ1_KT) que permitan ejecutar un modelo de gran tamano en hardware de consumo y estaciones de trabajo con VRAM limitada, manteniendo una calidad de cuantizacion medida y documentada.

La relevancia de esta ficha reside en su caracter practico: el autor proporciona metricas objetivas de degradacion (KLD sobre wikitext-2 y sobre codigo, coincidencia de top token y perplejidad) para cada nivel de cuantizacion, ademas de un desglose de memoria por componente (expertos enrutados, embeddings, tabla PLE). Tambien incluye un modelo borrador DFlash2 para decodificacion especulativa, con mediciones de throughput en tokens por segundo. Todo ello convierte a este repositorio en una referencia util para quien necesite desplegar un MoE de ~35B parametros totales (con ~3B activos) en entornos con recursos acotados.

El modelo base es de tipo text-only (sin torre de vision) y esta publicado bajo licencia Apache 2.0. Las cuantizaciones requieren una version reciente de ik_llama.cpp y no cargan en llama.cpp estandar, lo que constituye una restriccion tecnica importante a tener en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun el modelo base Qwen4-35B-A3B; incluye bloque MTP para decodificacion especulativa |
| Parametros totales | 395.158.784 (dato de safetensors del modelo base, ~395M; el nombre del modelo indica 35B, discrepancia no aclarada en la informacion disponible) |
| Parametros activos | ~3B (segun la nomenclatura A3B; no confirmado con detalle en la informacion proporcionada) |
| Longitud de contexto | Hasta 65.536 tokens en el ejemplo de arranque (`-c 65536`); maxima no especificada |
| Tipos de cuantizacion | FP8 (sin recuantizar), IQ4_KS, IQ3_KS, IQ2_KS, IQ1_KT; tabla PLE en Q8_0 (archivos IQ) o F8_E4M3_KS (FP8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ik_llama.cpp); incluye modelo borrador DFlash2 en GGUF Q8_0 y BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con aproximadamente 35B parametros totales y ~3B activos por token, segun la convencion de nombres. Incluye un bloque MTP (Multi-Token Prediction) que el cargador de ik_llama.cpp omite salvo que se solicite, y una tabla de embedding por capa (PLE) que en estos GGUF se almacena en Q8_0 o F8_E4M3_KS y puede mantenerse en el archivo mediante la opcion `-dple`. La informacion sobre datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no esta disponible en la documentacion proporcionada.

La innovacion tecnica principal de este repositorio no reside en el entrenamiento, sino en la cuantizacion: el autor usa matrices de importancia (imatrix) especificas para uso agentico (`qwen4-35b-a3b-agentic.imatrix`) y documenta la degradacion de cada nivel frente a un GGUF BF16 de referencia. Ademas, integra un modelo borrador DFlash2 (block-diffusion draft) entrenado por RadixArk para decodificacion especulativa, que acelera la generacion verificando tokens candidatos con el modelo objetivo. Los archivos requieren ik_llama.cpp con los PR #3083, #3101 y #3103 fusionados.

## Capacidades

- Generacion de texto conversacional y de un solo turno (pipeline text-generation, etiqueta conversational).
- Razonamiento y resolucion de problemas, segun el modelo base Qwen4-35B-A3B (capacidades especificas no detalladas en la informacion).
- Generacion de codigo, evidenciada por las metricas de KLD sobre texto de codigo y por la evaluacion con GSM8K en las pruebas de decodificacion especulativa.
- Razonamiento matematico (GSM8K evaluado en las tablas de throughput).
- Soporte de decodificacion especulativa mediante el bloque MTP integrado y el borrador DFlash2 externo.
- Capacidades agenticas: la imatrix se denomino "agentic", lo que sugiere optimizacion para flujos de agentes, aunque no se detallan herramientas de function calling en la informacion.
- Modelo text-only: no incluye torre de vision.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue en estaciones de trabajo con VRAM limitada: con el archivo IQ4_KS (43,0 GB) y la opcion `-ot exps=CPU`, solo 2,5 GB de pesos permanecen en GPU y 17,2 GB de expertos enrutados pasan a RAM del sistema, lo que permite ejecutar un MoE de ~35B en equipos con 24 GB de VRAM y 32 GB de RAM.
- Servicio de chat multi-turno con contexto largo: el ejemplo de arranque usa `-c 65536`, adecuado para conversaciones extensas o analisis de documentos largos, con la salvedad de que en turnos posteriores la decodificacion especulativa acepta menos tokens borrador salvo que se use `"cache_prompt": false`.
- Generacion de codigo en produccion: el modelo muestra KLD bajo sobre texto de codigo (0,0468 en IQ4_KS) y alcanza 157,0 t/s en decodificacion con target Q4_K_M y borrador DFlash2 Q8_0, lo que lo hace viable para autocompletado y generacion en pipelines de CI/CD.
- Razonamiento matematico asistido: con GSM8K evaluado a 89,8 t/s usando borrador Q8_0 sobre target FP8, resulta adecuado para tutoria o resolucion de problemas paso a paso en entornos con GPU modesta.
- Extraccion de informacion estructurada: la prueba de "extraction" alcanza 74,3 t/s con borrador Q8_0 sobre target FP8, lo que lo hace util para tareas de parsing y extraccion de entidades en lotes.
- Investigacion sobre cuantizacion: las tablas de KLD, PPL y coincidencia de top token permiten a investigadores comparar el impacto de cada nivel de cuantizacion sobre la calidad, usando el suelo de Q8_0 (0,025 wiki KLD) como referencia.
- Prototipado de agentes con decodificacion especulativa: el bloque MTP integrado y el borrador DFlash2 permiten experimentar con aceleracion de inferencia sin cambiar de modelo base.

## Benchmarks y rendimiento

Metricas de calidad de cuantizacion frente al GGUF BF16 de Qwen/Qwen4-35B-A3B (revision c06f0c1), sobre 16 x 512 tokens de wikitext-2 y de codigo. PPL BF16 de referencia: 7,856. Suelo Q8_0: 0,025 wiki KLD.

| Archivo | Tamano | BPW | Wiki KLD | Code KLD | Same top | PPL |
|---|---:|---:|---:|---:|---:|---:|
| FP8 | 62,9 GB | 8,925 | 0,0309 | 0,0265 | 92,9 % | 7,815 |
| IQ4_KS | 43,0 GB | 6,101 | 0,0561 | 0,0468 | 90,2 % | 7,934 |
| IQ3_KS | 38,7 GB | 5,485 | 0,1374 | 0,1128 | 85,3 % | 8,186 |
| IQ2_KS | 34,8 GB | 4,937 | 0,3836 | 0,2919 | 75,8 % | 9,189 |
| IQ1_KT | 32,9 GB | 4,673 | 0,5222 | 0,3993 | 71,0 % | 9,766 |

Throughput de decodificacion (t/s) con target FP8 y borrador DFlash2:

| Tarea | Sin borrador | DFlash2 BF16 | DFlash2 Q8_0 | Tokens por ronda (Q8_0) |
|---|---:|---:|---:|---:|
| code | 39,3 | 84,4 | 92,0 | 6,05 |
| extraction | 39,1 | 67,7 | 74,3 | 4,77 |
| story | 39,2 | 27,0 | 29,4 | 1,80 |
| GSM8K | 39,0 | 82,1 | 89,8 | 5,73 |

Throughput con target Q4_K_M y borrador DFlash2 Q8_0: code 157,0 t/s (frente a 68,3 sin borrador, 7,26 tokens por ronda). No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (pesos en GPU, sin KV cache ni buffers de computo): FP8 4,7 GB + 33,2 GB de expertos; IQ4_KS 2,5 GB + 17,2 GB; IQ3_KS 2,5 GB + 12,9 GB; IQ2_KS 2,5 GB + 9,0 GB; IQ1_KT 2,5 GB + 7,2 GB.
- Con `-ot exps=CPU`, los expertos enrutados pasan a RAM del sistema y solo los pesos no-expertos quedan en GPU (2,5 GB en archivos IQ, 4,7 GB en FP8).
- GPU recomendadas: NVIDIA GB10 (usada en las mediciones del autor); cualquier GPU con suficiente VRAM para el archivo elegido. No se especifican modelos A100/H100/RTX 4090 en la informacion.
- Cabe en GPU de consumo si se usa `-ot exps=CPU` con suficiente RAM (p. ej. IQ1_KT: 2,5 GB VRAM + 7,2 GB RAM para expertos).
- Opciones de despliegue: exclusivamente ik_llama.cpp (version main con PR #3083, #3101 y #3103). No carga en llama.cpp estandar. Ejemplo: `llama-server -m ... -ngl 999 -fa on -dple -c 65536 --jinja`.
- Throughput medido: 39 t/s en decodificacion con target FP8 sin borrador; hasta 157 t/s con target Q4_K_M y DFlash2 Q8_0 en tarea de codigo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | ~35B totales, ~3B activos | no disponible | Apache 2.0 | safetensors/BF16 | Modelo original de Qwen; referencia de calidad |
| Esta publicacion (GGUF) | mismos que base | 65.536 en ejemplo | Apache 2.0 | GGUF ik_llama.cpp | Cuantizaciones con metricas de degradacion |
| Modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se identifican alternativas concretas en la informacion proporcionada |

## Limitaciones y advertencias

- Solo compatible con ik_llama.cpp reciente; no carga en llama.cpp estandar, lo que limita la portabilidad.
- Modelo text-only: no incluye torre de vision, pese a que el modelo base podria tenerla.
- Los archivos de cuantizacion agresiva (IQ2_KS, IQ1_KT) muestran degradacion notable: 75,8 % y 71,0 % de coincidencia de top token, y PPL de 9,189 y 9,766 frente a 7,856 en BF16.
- El modelo borrador DFlash2 es obra de RadixArk y su repositorio no declara licencia; el autor se compromete a retirar los archivos si se lo solicitan, lo que introduce riesgo de disponibilidad.
- En chat multi-turno, la decodificacion especulativa acepta menos tokens borrador en turnos posteriores salvo que se use `"cache_prompt": false`, con el coste de recodificar la conversacion.
- Discrepancia entre el nombre del modelo (35B) y los parametros reportados en safetensors (395M); no aclarada en la informacion, conviene verificarla antes de asumir el tamano real.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de idioma: no disponible en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base y del borrador DFlash2 deben verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ji-farthing/Qwen4-35B-A3B-ik-llama-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (revision c06f0c1)
- Borrador DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2 (revision cb9d9b2)
- PR ik_llama.cpp #3083: https://github.com/ikawrakow/ik_llama.cpp/pull/3083
- PR ik_llama.cpp #3101: https://github.com/ikawrakow/ik_llama.cpp/pull/3101
- PR ik_llama.cpp #3103: https://github.com/ikawrakow/ik_llama.cpp/pull/3103
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
