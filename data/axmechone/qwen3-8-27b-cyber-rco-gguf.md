# axmechone/Qwen3.8-27B-cyber-RCO-GGUF

## Resumen

Qwen3.8-27B-cyber-RCO-GGUF es una cuantizacion GGUF no uniforme del modelo orcarouter/Qwen3.8-27B-Uncensored, publicada por el usuario axmechone en Hugging Face. El autor aplica la asignacion por tensor (RCO) publicada por ISTA-DASLab para Qwen3.8-27B y cuantiza a IQ3_XXS, generando un unico fichero de 10,70 GB que contiene 27.320.697.856 parametros en total. La model card etiqueta el modelo como MoE, aunque no se detalla el numero de parametros activos por token.

El interes de esta publicacion es practico: reduce un modelo de 27B a un fichero de 10,7 GB que cabe en GPUs de consumo alto y en GPUs de datacenter de gama media, con un consumo de VRAM medido de 10,28 GB en llama.cpp con `-c 4096` y `-ngl 99`. Ademas, incluye el bloque MTP (multi-token prediction) de la capa 64, lo que permite decodificacion especulativa autocontenida mediante `--spec-type draft-mtp`, elevando el throughput de 58,7 t/s a 104,4 t/s en una L40S.

El modelo esta orientado a dominios de ciberseguridad y conversacion, con licencia Apache 2.0. No se dispone de informacion sobre el proceso de entrenamiento del modelo base, la composicion del dataset ni los idiomas soportados mas alla de lo que indica la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (segun tags; no se detalla configuracion) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como spec; medido con `-c 4096` en llama.cpp |
| Tipos de cuantizacion | IQ3_XXS (unico fichero publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del fichero | 10,70 GB |
| Modelo base | orcarouter/Qwen3.8-27B-Uncensored |
| Metodo de cuantizacion | RCO (asignacion por tensor de ISTA-DASLab) + IQ3_XXS |
| Bloque MTP | Capa 64 (`nextn.*`), requerido para `--spec-type draft-mtp` |

## Arquitectura y entrenamiento

La informacion disponible describe el artefacto de cuantizacion, no el entrenamiento del modelo base. El modelo subyacente es orcarouter/Qwen3.8-27B-Uncensored, del que no se aportan datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. La model card etiqueta la arquitectura como MoE, pero no especifica el numero de expertos, el tamano de los mismos ni los parametros activos por token.

La innovacion tecnica documentada esta en la cuantizacion: se aplica la asignacion por tensor RCO publicada por ISTA-DASLab para Qwen3.8-27B, lo que permite asignar precision de forma no uniforme segun la sensibilidad de cada tensor. El autor senala una desviacion respecto al fichero de asignacion original: cuando las reglas internas de llama-quantize sobrescriben el fichero (en particular los tensores SSM alpha, que fuerza a F32), el build difiere del de ISTA-DASLab solo en esos tensores. La cuantizacion IQ3_XXS requiere una importance matrix en el momento del build, no en inferencia. El bloque MTP de la capa 64 se conserva para habilitar decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` del repositorio.
- Razonamiento y conocimiento en dominios de ciberseguridad: la model card reporta 92,7% en CyberMetric-2000 (primeras 700 preguntas) y 76,3% en el grupo cyber de MMLU.
- Razonamiento matematico y cientifico: 71,8% en el grupo math de MMLU y 76,7% en el grupo science.
- Decodificacion especulativa autocontenida mediante el bloque MTP (`--spec-type draft-mtp`), que aproximadamente duplica el throughput sin cambio de calidad segun el autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.
- Modo thinking explicito: no disponible.

## Casos de uso

- Analisis de alertas de seguridad: el modelo puede clasificar y contextualizar alertas de SIEM o EDR apoyandose en su rendimiento medido en CyberMetric-2000 (92,7%), lo que lo hace util como primer filtro en triage de incidentes.
- Asistencia a analistas SOC: conversaciones multi-turno sobre hallazgos de Threat Intelligence, con un contexto operativo de 4096 tokens medido y consumo de VRAM de 10,28 GB, desplegable en una unica GPU de gama media.
- Generacion de reglas y firmas de deteccion: redaccion de reglas YARA, Sigma o Snort a partir de descripciones en lenguaje natural, aprovechando el conocimiento de dominio cyber del modelo.
- Formacion y concienciacion: escenarios de phishing, explicaciones de vulnerabilidades y guias de hardening generadas bajo demanda en un entorno local sin dependencia de API externa.
- Despliegue en estaciones de trabajo con GPU de consumo: al ocupar 10,28 GB en llama.cpp, cabe en GPUs de 12-16 GB de VRAM, lo que permite uso offline en portatiles o equipos de laboratorio.
- Servicio conversacional de bajo coste: con 104,4 t/s en L40S usando MTP, es viable para atender varias sesiones concurrentes en un solo nodo con una GPU de datacenter de gama media.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad de IQ3_XXS frente al modelo base en tareas cyber, dado que la model card publica resultados parciales de MMLU y CyberMetric.

## Benchmarks y rendimiento

Resultados medidos por el autor en llama.cpp sobre L40S, con `-c 4096` y `-ngl 99`:

| Benchmark | Resultado |
|---|---|
| CyberMetric-2000 (primeras 700 preguntas) | 92,7% |
| MMLU grupo cyber | 76,3% |
| MMLU grupo math | 71,8% |
| MMLU grupo science | 76,7% |
| MMLU global | 74,1% |

Referencias del mismo harness y mismas preguntas segun el autor:

| Modelo | CyberMetric-2000 (primeras 700) |
|---|---|
| Sonnet 5.5 | 95,7% |
| Opus 5.5 | 95,0% |
| DeepSeek 4.1 Flash | 94,7% |
| Qwen3.8-27B-cyber-RCO-IQ3_XXS | 92,7% |

Rendimiento de inferencia medido:

| Metrica | Valor |
|---|---|
| VRAM | 10,28 GB (10,72 GB con `--spec-type draft-mtp`) |
| Generacion sin MTP | 58,7 t/s |
| Generacion con MTP | 104,4 t/s |

No se han publicado resultados de benchmarks adicionales (MMLU por materias completo, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 10,28 GB para el fichero IQ3_XXS con contexto de 4096 y todas las capas en GPU; 10,72 GB si se activa `--spec-type draft-mtp`.
- GPU recomendadas para produccion: L40S (medida por el autor), A100 y H100 por margen de VRAM y ancho de banda; cualquier GPU con 12 GB o mas de VRAM puede alojar el modelo con contexto reducido.
- GPU de consumo: cabe en RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB) y RTX 4060 Ti de 16 GB. En tarjetas de 12 GB (RTX 3060 12 GB, RTX 4070) el margen es ajustado y obliga a limitar el contexto o descargar capas a CPU.
- Opciones de despliegue: llama.cpp es el runtime documentado y el unico que aprovecha el bloque MTP con `--spec-type draft-mtp`. Otros runtimes compatibles con GGUF (Ollama, LM Studio, llama-cpp-python) pueden cargar el fichero, pero no se documenta soporte de MTP en ellos.
- Throughput medido: 58,7 t/s sin MTP y 104,4 t/s con MTP en L40S con contexto de 4096.
- La importance matrix solo es necesaria al construir la cuantizacion, no en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-cyber-RCO-IQ3_XXS | 27,3B (MoE) | 4096 medido | GGUF IQ3_XXS, 10,7 GB | Apache 2.0 | 92,7% CyberMetric-2000; MTP incluido |
| orcarouter/Qwen3.8-27B-Uncensored | 27,3B | no disponible | safetensors (presumiblemente) | no disponible | Modelo base sin cuantizar; sin benchmarks publicados en esta ficha |
| Sonnet 5.5 | no disponible | no disponible | API | propietaria | 95,7% CyberMetric-2000 en el mismo harness |
| Opus 5.5 | no disponible | no disponible | API | propietaria | 95,0% CyberMetric-2000 en el mismo harness |
| DeepSeek 4.1 Flash | no disponible | no disponible | API | propietaria | 94,7% CyberMetric-2000 en el mismo harness |

La comparacion con modelos propietarios solo cubre el subconjunto CyberMetric-2000 y no permite extrapolar a otras tareas. No se dispone de comparativas con otros modelos abiertos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base esta marcado como "Uncensored", lo que implica ausencia o reduccion de filtros de seguridad; en dominios cyber esto puede facilitar la generacion de contenido ofensivo o instrucciones peligrosas si no se aplican salvaguardas externas.
- La cuantizacion IQ3_XXS es agresiva (3 bits efectivos con mezcla de precisiones); los benchmarks publicados corresponden al modelo cuantizado, pero no se ofrece comparacion con el modelo base en las mismas tareas, por lo que la perdida de calidad respecto al original no esta cuantificada.
- El rendimiento en ciberseguridad se ha medido solo en CyberMetric-2000 (primeras 700 preguntas) y en el subgrupo cyber de MMLU; no hay evidencia publicada en tareas de respuesta a incidentes, analisis de malware o forense real.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento multilingue.
- El contexto medido es de 4096 tokens; no se especifica la longitud de contexto nativa del modelo base, por lo que no se puede confirmar si el modelo soporta ventanas mayores.
- El bloque MTP debe conservarse para la decodificacion especulativa; eliminar la capa 64 o usar un runtime que no la soporte reduce el throughput a la mitad aproximadamente.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el origen de los datos de entrenamiento del modelo base ni sobre el cumplimiento de las condiciones de uso de este.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-14; se trata de una publicacion reciente y sin validacion comunitaria.
- No hay informacion sobre tool calling, agentes ni modo thinking, lo que limita su uso en pipelines de automatizacion complejos sin trabajo adicional de prompting.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/axmechone/Qwen3.8-27B-cyber-RCO-GGUF
- Modelo base: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Asignacion RCO de ISTA-DASLab (referenciada en la model card, sin URL directa en la informacion disponible): repositorio de ISTA-DASLab
- llama.cpp (runtime documentado, sin URL directa en la informacion disponible): repositorio de ggml-org/llama.cpp
