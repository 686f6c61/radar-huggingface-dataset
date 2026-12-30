# abacusai/Smaug-Qwen4-35B-A3B-calibrated-GGUF

## Resumen

Smaug-Qwen4-35B-A3B-calibrated-GGUF es la version cuantizada en formato GGUF del modelo Smaug-Qwen4-35B-A3B-calibrated, publicado por Abacus.AI. El modelo base es una derivacion de Qwen/Qwen4-35B-A3B a la que se ha fusionado en los pesos un DIAL (Dynamic Inference-Time Activation Levels), un fichero pequeno de niveles de activacion que modifica el comportamiento del modelo sin necesidad de fine-tuning, adaptadores ni prompts de sistema. Esta variante GGUF esta pensada para su uso en llama.cpp, Ollama y LM Studio.

La propuesta de valor es la reduccion de alucinaciones y la mejora de calibracion: segun la model card, el AA-Omniscience Index sobre 300 preguntas publicas sube de 2,2 a 8,0 y la tasa de alucinacion baja del 20,3 % al 15,0 % respecto al modelo sin calibrar. El repositorio incluye cinco niveles de cuantizacion (IQ4_XS hasta Q8_0), una importance matrix, un proyector multimodal (mmproj) y dos cabezas de multi-token prediction (MTP) que actuan como modelos borrador para decodificacion especulativa.

Los metadatos del Hub indican 55 518 065 792 parametros y un tamano de repositorio de 222,9 GB, coherente con la suma de todos los ficheros publicados. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen4-35B-A3B; nomenclatura A3B sugiere MoE, sin confirmar en la informacion disponible) |
| Parametros totales | 55.518.065.792 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (referencia usada en la model card para el calculo de VRAM; no se especifica el maximo oficial) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; MTP draft en Q4_K_M y Q8_0; proyector multimodal en F16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con ficheros auxiliares imatrix.gguf, mmproj-Smaug-Qwen4-35B-A3B-calibrated-F16.gguf y mtp-Smaug-Qwen4-35B-A3B-calibrated-{Q4_K_M,Q8_0}.gguf |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. La nomenclatura "35B-A3B" apunta a un modelo de mezcla de expertos con aproximadamente 35 000 millones de parametros totales y 3 000 millones activos, pero no se confirma en la model card. Los metadatos del Hub reportan 55,5 mil millones de parametros en los pesos completos, cifra que no coincide con la nomenclatura y que conviene tener en cuenta al dimensionar hardware.

Lo diferencial es el procedimiento de calibracion DIAL (Dynamic Inference-Time Activation Levels) de Abacus.AI: un fichero de niveles de activacion que se fusiona en los pesos del modelo base y altera su comportamiento sin necesidad de fine-tuning, adaptadores ni prompts de sistema. La model card indica que los resultados de cabecera (AA-Omniscience Index de 2,2 a 8,0 y tasa de alucinacion de 20,3 % a 15,0 % sobre 300 preguntas publicas) se midieron sobre los pesos bf16 del repositorio principal, no sobre estos GGUF. No se detallan datos de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta "conversational" en el Hub).
- Razonamiento configurable: la plantilla de chat admite `reasoning_effort` (se cita `xhigh` como ajuste usado para las cifras de cabecera) y soporte de modo thinking activado o desactivado.
- Tool calling / function calling, verificado en las pruebas de carga con llama-server.
- Capacidades multimodales: el repositorio incluye un proyector mmproj en F16 (0,90 GB) que habilita entrada de imagenes.
- Decodificacion especulativa mediante dos cabezas MTP (multi-token prediction) que se pasan como modelo borrador con `-md`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Idiomas soportados: no disponible.

## Casos de uso

- Atencion al cliente con control de alucinaciones: la calibracion DIAL reduce la tasa de alucinacion del 20,3 % al 15,0 % segun la model card, lo que resulta relevante en respuestas informativas donde una afirmacion incorrecta tiene coste reputacional o legal.
- Asistentes de documentacion RAG: el modelo puede integrarse en pipelines de recuperacion aumentada con contexto de hasta 32K tokens y, gracias a los ficheros MTP, acelerar la generacion en desplegamientos donde la latencia importa.
- Analisis de imagenes en local: usando el proyector mmproj-F16 junto a la cuantizacion Q4_K_M o Q5_K_M, el modelo puede describir imagenes o responder preguntas sobre ellas en infraestructura propia sin salida a la nube.
- Agentes con uso de herramientas: el soporte verificado de function calling permite integrar el modelo en flujos de automatizacion (consultas a APIs, extraccion de datos estructurados) con llama-server o Ollama.
- Despliegue en estacion de trabajo con GPU de consumo: con la cuantizacion IQ4_XS (31,02 GB de fichero, 19,5 GiB de VRAM a 32K) o Q4_K_M (36,01 GB, 21,8 GiB), el modelo puede ejecutarse en GPUs consumer de gama alta con memoria suficiente.
- Generacion asistida con decodificacion especulativa: usar una de las dos cabezas MTP como borrador reduce la latencia de decodificacion en despliegues locales con llama.cpp.
- Evaluacion comparativa de calibracion: el repositorio hermano abacusai/Qwen4-35B-A3B-GGUF permite ejecutar comparaciones lado a lado entre el modelo base sin cambios y la version calibrada a identicos niveles de cuantizacion.

## Benchmarks y rendimiento

| Metrica | Modelo sin calibrar | Smaug-Qwen4-35B-A3B-calibrated |
|---|---:|---:|
| AA-Omniscience Index (300 preguntas) | 2,2 | 8,0 |
| Tasa de alucinacion | 20,3 % | 15,0 % |

Las cifras proceden de la model card y fueron medidas sobre los pesos bf16 del repositorio principal. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar, ni mediciones directas sobre los ficheros GGUF.

## Requisitos de hardware

- Memoria de GPU estimada segun la model card (un slot, 32 768 tokens de contexto, todas las capas en GPU, sin proyector):
  - IQ4_XS: 31,02 GB de fichero, 19,5 GiB de VRAM. Cabe en RTX 4090 (24 GB) y GPUs equivalentes.
  - Q4_K_M: 36,01 GB, 21,8 GiB. Cabe en RTX 4090 y GPUs de 24 GB.
  - Q5_K_M: 40,84 GB, 25,0 GiB. Requiere GPU de 32 GB o superior.
  - Q6_K: 51,01 GB, 28,5 GiB. Requiere GPU de 32 GB o superior.
  - Q8_0: 59,40 GB, 36,2 GiB. Requiere GPU de 48 GB o superior.
- Ficheros auxiliares adicionales: proyector mmproj en F16 (0,90 GB) si se usa vision; cabeza MTP Q4_K_M (1,29 GB) o Q8_0 (2,02 GB) si se usa decodificacion especulativa.
- Despliegue: llama.cpp (`llama-server -hf ...` con `--jinja`), Ollama (`ollama run hf.co/...`) y LM Studio.
- Configuracion sugerida por la model card: `--temp 1.0 --top-p 0.95 --top-k 20 --chat-template-kwargs '{"reasoning_effort": "xhigh"}'`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-calibrated-GGUF | 55,5 mil millones (metadatos) | 32K (referencia) | AA-Omniscience 8,0; alucinacion 15,0 % | Apache 2.0 | Hugging Face (GGUF) |
| abacusai/Qwen4-35B-A3B-GGUF | mismo base | no especificado | base sin DIAL, referencia para comparacion | Apache 2.0 (heredada) | Hugging Face (GGUF) |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La model card identifica de forma explicita abacusai/Qwen4-35B-A3B-GGUF como la contraparte sin calibrar para comparar a los mismos niveles de cuantizacion. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las cifras de cabecera se midieron sobre pesos bf16 del repositorio principal; la propia model card advierte de que los ficheros GGUF pueden comportarse ligeramente distinto.
- El AA-Omniscience Index y la tasa de alucinacion se calculan sobre 300 preguntas publicas, muestra reducida que no garantiza el mismo comportamiento en dominios especificos.
- Persiste un 15,0 % de tasa de alucinacion, insuficiente por si solo para uso autonomo en contextos de alta exigencia factual sin verificacion.
- No se publican idiomas soportados en los metadatos del Hub; conviene validar el rendimiento en castellano antes de desplegar.
- No se detalla la arquitectura ni el procedimiento de entrenamiento del modelo base, lo que limita el analisis de riesgos y sesgos.
- Discrepancia entre la nomenclatura "35B-A3B" y los 55 518 065 792 parametros reportados en el Hub: verificar el consumo real de memoria antes de aprovisionar.
- Licencia Apache 2.0; revisar los ficheros `LICENSE` y `NOTICE` del repositorio principal para avisos adicionales.
- Los ficheros MTP solo sirven como borradores para decodificacion especulativa y no son modelos autonomos.

## Enlaces

- Hugging Face (repositorio GGUF): https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-calibrated-GGUF
- Modelo base calibrado: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-calibrated
- Repositorio sin calibrar para comparacion: https://huggingface.co/abacusai/Qwen4-35B-A3B-GGUF
- Modelo Qwen4 base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Abacus.AI: https://abacus.ai
