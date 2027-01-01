# lavendercomputing/Agent-Venus-35BA3B-GSQ-RCO-GGUF

## Resumen
Agent Venus 35BA3B GSQ-RCO GGUF es una cuantizacion independiente en formato GGUF del modelo Agent Venus 35BA3B de inclusionAI, publicada por lavendercomputing. Se trata de un modelo de mezcla de expertos (MoE) multimodal con capacidades de uso de herramientas (tool use), orientado a tareas de agente. La version cuantizada emplea una estrategia de precision mixta en el nivel IQ3_XXS (3,25 bits por peso) que reduce el peso en disco a 15,54 GB frente a los pesos BF16 originales.

El lanzamiento sigue la convencion de nomenclatura de la serie GSQ-RCO de ISTA-DASLab y aplica un proceso de reconstruccion de pesos GSQ en diez pasos seguido de una busqueda de formatos por tensor con 256 iteraciones RCO sobre la divergencia KL contra el profesor BF16 de Venus. La relevancia practica radica en que permite ejecutar un modelo de 35.896 millones de parametros totales en equipos con recursos moderados gracias a la arquitectura MoE (que activa solo una parte de los expertos por token) y a la cuantizacion agresiva.

El repositorio incluye el modelo principal, un proyector de vision separado en BF16 y requiere una tabla n-gram externa para el modo PLE, lo que implica un despliegue con multiples ficheros y un runtime de llama.cpp compatible con la arquitectura `qwen4exp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) `qwen4exp`, multimodal; block MTP fijo |
| Parametros totales | 35.896.231.808 (segun metadatos del Hub) |
| Parametros activos | A3B (aproximadamente 3.000 millones activos, segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF IQ3_XXS de precision mixta (3,24999114 bpw contados sobre 34.529.047.680 pesos); proyector de vision en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision en GGUF BF16; tabla n-gram externa GGUF BF16 |

## Arquitectura y entrenamiento
El modelo base, Agent Venus 35BA3B de inclusionAI, es un transformer de mezcla de expertos de 35.896 millones de parametros totales con aproximadamente 3.000 millones activos (sufijo A3B) y capacidades multimodales mediante un proyector de vision separado. Incluye un bloque MTP (multi-token prediction) fijo que permite decodificacion especulativa con `--spec-type draft-mtp`, y un mecanismo PLE (probablemente embeddings posicionales/lexicos) que necesita una tabla n-gram externa.

El proceso de cuantizacion de esta publicacion parte de los pesos BF16 del modelo original (revision `f9604f1`) y ejecuta: (1) construccion de candidatos GGML nativos con una etapa de reconstruccion de pesos GSQ de diez pasos, reajustando escalas de bloque sobre activaciones del profesor BF16; (2) busqueda presupuestada de formatos partiendo del mapa publicado por ISTA para el nivel IQ3_XXS, con 256 iteraciones RCO sobre KL del profesor y una fila de estilo agente de 1.024 tokens por iteracion, tomando 161 decisiones sobre 201 tensores buscables (35 decisiones cambiadas, cubriendo 47 tensores); (3) verificacion de despliegue con 911 tensores verificados y comprobacion de paridad bit a bit de los 40.960.917.504 bytes de la tabla n-gram frente al original. Los episodios de calibracion fueron tareas simuladas basadas en ocho estilos de benchmark de agente. La procedencia del entrenamiento del modelo base (datos, RLHF/DPO, numero de tokens) no esta disponible en la informacion proporcionada.

## Capacidades
- Generacion de texto conversacional en un solo turno y multi-turno (pipeline conversacional).
- Mezcla de expertos con activacion dispersa, pensada para reducir coste de inferencia por token.
- Capacidades multimodales (vision) mediante el proyector `mmproj-Agent-Venus-35BA3B-BF16.gguf`, que se pasa con `--mmproj`.
- Uso de herramientas (tool use) y function calling, indicado en las etiquetas del repositorio.
- Ejecucion de tareas de estilo agente con razonamiento multi-paso (calibrado con ocho estilos de benchmark de agente).
- Decodificacion especulativa mediante MTP (`--spec-type draft-mtp`): en pruebas, acepto 19 de 31 tokens borrador propuestos en dos prompts cortos.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Soporte de modo PLE con tabla n-gram externa (`--ple`).

## Casos de uso
- Atencion al cliente automatizada: el modelo mantiene conversaciones conversacionales multi-turno y puede emplear tool calling para consultar bases de datos o sistemas de tickets; su arquitectura MoE reduce el coste por token en despliegues con muchos usuarios concurrentes.
- Generacion de codigo asistida con herramientas: integrado en entornos de desarrollo o pipelines CI/CD para invocar funciones de compilacion y pruebas mediante function calling.
- Agentes autonomos de automatizacion: tareas multi-paso con llamadas a APIs encadenadas, aprovechando capacidades de agente y de razonamiento para descomponer objetivos.
- Analisis de imagenes con razonamiento textual: uso del proyector de vision para responder preguntas sobre capturas, documentos escaneados o diagramas y sobre ellos generar acciones o resumenes.
- Despliegue en hardware modesto: al cuantizar a IQ3_XXS (15,54 GB) con ~3.000 millones de parametros activos, permite servir el modelo en una sola GPU de gama alta para consumo o en CPU con llama.cpp para prototipos.
- Evaluacion comparativa de tecnicas de cuantizacion: este repositorio sirve como referencia reproducible de cuantizacion GSQ-RCO frente a la asignacion publicado por ISTA, con informes de KL y paridad de tablas n-gram.
- Investigacion en decodificacion especulativa: la integracion del bloque MTP permite medir tasas de aceptacion de tokens y latencia en entornos controlados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks sobre tareas oficiales (MMLU, HumanEval, GSM8K ni los benchmarks oficiales de Venus o Qwen4) en la informacion disponible. Los unicos datos cuantitativos son metricas de fidelidad de cuantizacion sobre un conjunto de validacion interno de 32 filas:

| Candidato Venus (mismo holdout) | KL (nats) |
|---|---:|
| Asignacion de formatos publicada por ISTA, aplicada al banco de candidatos de Venus | 0,90170 |
| Exportacion final IQ3_XXS-tier de Venus con RCO | 0,78522 |

La exportacion final reduce la KL un 12,9 % y mejora 30 de las 32 filas. La metrica se mide contra el profesor BF16 de Venus sobre los 64 tokens principales mas un bucket para el resto de masa, no es KL sobre el vocabulario completo y no mide exito en tareas. La concordancia top-1 sobre todo el holdout no fue medida. El runtime CPU nativo paso pruebas de humo de generacion de texto y de una pregunta sobre una imagen de color sintetica. Con MTP activo, una continuacion greedy difirio respecto del modo sin MTP.

## Requisitos de hardware
- VRAM estimada para inferencia: ~16 GB solo para el fichero principal IQ3_XXS; si se usa vision, sumar ~0,9 GB del proyector BF16; si se usa PLE, la tabla n-gram externa ocupa 40,96 GB (en disco, puede residir parcialmente en CPU/RAM).
- GPU recomendadas: para el fichero principal solo, una GPU con >=16 GB de VRAM (p. ej., RTX 4090, RTX 4080, L4/RTX A4000 con versiones de mayor cuantizacion). Para despliegues con PLE completo, se recomienda A100 o H100 con memoria o分流 a RAM.
- ¿Cabe en GPU de consumo? Si: el fichero principal cabe en RTX 4090 (24 GB) y, con margen, en RTX 4080 (16 GB); el uso completo con PLE y vision es mas exigente.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) con soporte de arquitectura `qwen4exp` y tablas PLE separadas; compatible con endpoints. No se indica soporte de vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles; solo se conoce que MTP acepto 19 de 31 tokens borrador en dos prompts cortos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent Venus 35BA3B GSQ-RCO GGUF (esta release) | 35,9 B totales / ~3 B activos | no disponible | KL 0,78522 en holdout interno | Apache 2.0 | Hugging Face, GGUF IQ3_XXS |
| Agent Venus 35BA3B BF16 (inclusionAI) | 35,9 B totales / ~3 B activos | no disponible | Profesor de referencia; KL de comparacion | Apache 2.0 | Hugging Face, BF16 |
| Qwen4-35B-A3B-GSQ-RCO-GGUF (ISTA-DASLab) | 35,9 B totales / ~3 B activos | no disponible | Asignacion de formatos de referencia (aplicada a Venus: KL 0,90170) | no disponible en la informacion | Hugging Face, GGUF |

No hay mas modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias
- Es una cuantizacion independiente, no una release de inclusionAI ni un checkpoint oficial de ISTA-DASLab; no cuenta con su respaldo.
- La cuantizacion IQ3_XXS de 3,25 bpw introduce perdida de fidelidad frente al BF16; la metrica KL reportada no mide exito en tareas reales de agente.
- La KL se calcula sobre los 64 tokens principales mas un bucket agregado, no sobre el vocabulario completo; la concordancia top-1 sobre todo el holdout no fue medida.
- Los datos de calibracion son tareas simuladas basadas en estilos de benchmark; pueden no representar el dominio real de uso.
- El despliegue requiere un runtime de llama.cpp especifico con soporte de `qwen4exp` y tablas PLE separadas; sin ello el modelo puede no cargar.
- La tabla n-gram externa ocupa 40,96 GB, lo que puede impedir despliegues en memoria limitada.
- La version con revision de metodo bajo evaluacion no ha cualificado un GGUF de reemplazo; el estado del proceso esta incompleto en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero los datos y condiciones del modelo base no se detallan en la informacion proporcionada.
- Idiomas soportados y longitud de contexto no disponibles; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada; aplica a cualquier modelo generativo.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/lavendercomputing/Agent-Venus-35BA3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Revision BF16 origen: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/tree/f9604f120965577fa23fd3197cc1bd4ceaa011bd
- Repositorio de referencia ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Tabla n-gram externa: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/blob/5b8788d17dd22efd7ba0b78c05ac2d02ce35a121/ngram/Qwen4-35B-A3B-ngram-BF16.gguf
- Paper de referencia 1: https://arxiv.org/abs/2604.18556
- Paper de referencia 2: https://arxiv.org/abs/2605.00649
