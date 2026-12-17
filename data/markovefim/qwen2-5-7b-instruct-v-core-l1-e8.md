# MarkovEfim/Qwen2.5-7B-Instruct-V-CORE-L1-E8

## Resumen

Qwen2.5-7B-Instruct-V-CORE-L1-E8 es una version cuantizada del modelo Qwen2.5-7B-Instruct de Alibaba, publicada por el autor independiente MarkovEfim (E. S. Markov). El modelo aplica una cuantizacion agresiva de tipo int4/1.58-bit mediante una metodologia propia denominada V-CORE (L1)-Certified, que el autor describe como verificada con 100 modulos de Lean 4 sin pasos incompletos (0 sorry), junto con una tecnica de micro-clipping llamada Optimus v6.

El objetivo declarado es reducir la huella del modelo de 15,23 GB en BF16 a 4,28 GB (una compresion de 3,56x), manteniendo el comportamiento conversacional del modelo base. El repositorio ocupa 7,1 GB y los metadatos del Hub indican 4.045.953.304 parametros de pesos completos. Es relevante para quienes necesitan ejecutar un modelo de 7B en entornos con memoria limitada, aunque se trata de un experimento de cuantizacion con metrica y documentacion escasas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), con codigo personalizado (`custom_code`) |
| Parametros totales | 4.045.953.304 (metadatos del Hub); el modelo base tiene 7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4, 1.58-bit, 8-bit (segun tags); cuantizacion V-CORE L1 |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de la familia Qwen2 con 7.000 millones de parametros. La modificacion principal es la cuantizacion: el autor aplica V-CORE (L1)-Certified, que segun la model card se respalda con 100 modulos de Lean 4 verificados sin `sorry`, y Optimus v6 micro-clipping con un valor declarado `Le0 = 0.024`. Los tags del repositorio indican cuantizacion int4 y 1.58-bit, y el tamano de pesos reportado (4,28 GB) es coherente con una precision efectiva cercana a 4 bits sobre los 7B parametros del base.

No se documenta en la informacion disponible si hubo reentrenamiento, destilacion, calibracion con un dataset concreto ni procesos de RLHF o DPO adicionales. El modelo base Qwen2.5-7B-Instruct si fue entrenado con alineamiento por instrucciones, pero esta ficha no dispone de detalles sobre el dataset ni el numero de tokens empleados en esa fase. La innovacion tecnica destacable es la verificacion formal declarada de la metodologia de cuantizacion, un enfoque poco comun en el ecosistema de modelos cuantizados.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y resolucion de problemas, segun las capacidades del modelo base.
- Generacion de codigo y matematicas, segun el modelo base.
- Soporte de tool calling y function calling, heredado del modelo base (no verificado en esta cuantizacion).
- Capacidades multilingues limitadas a ruso e ingles segun los metadatos de la model card.
- Modo de razonamiento con etiquetas think: no confirmado en la informacion disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Despliegue en CPU sin GPU: el autor reporta 92,5 tok/s de prefill y 1,15 tok/s de generacion en CPU, lo que permite ejecutar el modelo en servidores sin acelerador para tareas de baja concurrencia.
- Prototipado local en equipos con VRAM limitada: con 4,28 GB de pesos en precision efectiva de 4 bits, el modelo cabe en GPUs de gama media como una RTX 3060 de 12 GB o similares.
- Asistentes conversacionales en ruso e ingles: el modelo soporta ambos idiomas y puede gestionar dialogos multi-turno con el template de chat de Qwen2.5.
- Evaluacion de metodologias de cuantizacion: el repositorio sirve como caso de estudio para investigadores que quieran comparar la compresion V-CORE frente a cuantizaciones estandar como GPTQ o AWQ.
- Generacion de codigo en entornos con restricciones de memoria: el modelo base Qwen2.5-7B-Instruct tiene buen rendimiento en codigo, y esta version reduce el requisito de memoria a costa de precision.
- Educacion e investigacion sobre verificacion formal: los modulos Lean 4 citados en la model card pueden interesar a quienes estudian la aplicacion de pruebas formales a la compresion de modelos.

## Benchmarks y rendimiento

La model card declara las siguientes metricas propias (no son benchmarks estandar):

| Metrica | Valor |
|---|---|
| Huella del modelo | 4,28 GB frente a 15,23 GB en BF16 (3,56x de compresion; 7,12x frente a FP32) |
| Throughput en CPU (prefill) | 92,5 tok/s (99 tokens en 1,07 s) |
| Throughput en CPU (generacion) | 1,15 tok/s |
| Perplejidad cold-start (QCD, 99 tokens) | 17,25 |

El campo `model-index` del repositorio tiene la lista de resultados vacia (`results: []`). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,3 GB para los pesos en la cuantizacion declarada, mas la memoria de activaciones y el contexto (no cuantificada en la informacion disponible).
- GPU recomendadas: no especificadas por el autor. Por tamano, deberia caber en GPUs consumer con 8 GB o mas de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070), aunque no hay datos verificados de rendimiento en GPU.
- Cabe en GPU consumer: si, segun el tamano de pesos reportado.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unico metodo documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI; los tags incluyen `text-generation-inference` y `endpoints_compatible`, pero no hay instrucciones de uso.
- Latencia y throughput: solo se reportan datos en CPU (92,5 tok/s prefill, 1,15 tok/s generacion). No hay datos de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-7B-Instruct-V-CORE-L1-E8 | 7B (4,05B en pesos cuantizados) | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32.768 tokens (segun documentacion del base) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct-AWQ | 7B (int4) | 32.768 tokens | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct-GPTQ-Int4 | 7B (int4) | 32.768 tokens | Apache 2.0 | Hugging Face |

La ventaja de esta version es la compresion declarada (3,56x frente a BF16) y la verificacion formal de la metodologia. La desventaja es la ausencia de benchmarks estandar y de soporte documentado para motores de inferencia habituales como vLLM o llama.cpp, frente a las cuantizaciones oficiales de Qwen que si ofrecen esos datos.

## Limitaciones y advertencias

- No hay benchmarks estandar publicados: el rendimiento real frente al modelo base en tareas de razonamiento, codigo o matematicas no esta verificado.
- La cuantizacion a 1.58-bit/int4 puede degradar la calidad de generacion; la unica metrica de calidad reportada es una perplejidad de 17,25 sobre un conjunto de 99 tokens, insuficiente para evaluar el modelo.
- El repositorio requiere `trust_remote_code=True` y contiene codigo personalizado, lo que implica revisar el codigo antes de ejecutarlo en produccion.
- El ID del repositorio en el ejemplo de la model card (`UniversalMetricMismatch/Qwen2.5-7B-Instruct-V-CORE-L1-E8`) no coincide con el ID del Hub (`MarkovEfim/Qwen2.5-7B-Instruct-V-CORE-L1-E8`); conviene verificar cual es la ruta correcta.
- Idiomas limitados a ruso e ingles segun los metadatos; el modelo base soporta mas idiomas, pero esta version no los declara.
- Sin likes y con 88 descargas en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de soporte de motores de inferencia desaconseja su uso en produccion sin evaluacion previa.
- Riesgo de alucinacion heredado del modelo base, no mitigado por la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/MarkovEfim/Qwen2.5-7B-Instruct-V-CORE-L1-E8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- ORCID del autor: 0009-0005-2235-5464
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
