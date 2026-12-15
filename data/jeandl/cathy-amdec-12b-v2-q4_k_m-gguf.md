# Jeandl/Cathy-AMDEC-12B-v2-Q4_K_M-GGUF

## Resumen

Cathy-AMDEC-12B-v2-Q4_K_M-GGUF es la version cuantizada en formato GGUF (Q4_K_M) del modelo Jeandl/Cathy-AMDEC-12B-v2, un modelo de lenguaje de 12.247.782.400 parametros derivado de Mistral-Nemo y especializado en analisis de modos de fallo, efectos y criticidad (AMDEC/FMECA). Lo publica el usuario Jeandl bajo licencia Apache 2.0 y esta orientado a generacion de texto conversacional en frances.

El modelo resuelve tareas de ingenieria de fiabilidad: identificacion de modos de fallo, evaluacion de efectos, criticidad y documentacion asociada a analisis FMECA. Al estar cuantizado en Q4_K_M y distribuido en GGUF, puede ejecutarse con llama.cpp en hardware de consumo, lo que reduce la barrera de entrada frente al checkpoint original en precision completa.

La relevancia actual radica en que combina un modelo base de 12B con un dominio tecnico muy especifico (AMDEC/FMECA) y un formato de despliegue ligero (GGUF via llama.cpp), lo que permite integrarlo en flujos de trabajo industriales o de calidad sin infraestructura de GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral-Nemo, segun tags) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa -c 2048) |
| Tipos de cuantizacion | Q4_K_M (este repositorio) |
| Idiomas soportados | frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo deriva de Mistral-Nemo, segun los tags del repositorio (`mistral-nemo`), lo que implica una arquitectura transformer decoder-only de aproximadamente 12.000 millones de parametros. No se dispone de informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o fine-tuning supervisado especifico para el dominio AMDEC/FMECA.

La innovacion tecnica destacable de este repositorio concreto es la conversion a GGUF mediante la herramienta GGUF-my-repo de ggml.ai y llama.cpp, que permite la ejecucion en CPU y GPU de consumo con cuantizacion Q4_K_M. No se documentan otras innovaciones tecnicas (decodificacion especulativa, attention linear, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en frances.
- Analisis de modos de fallo, efectos y criticidad (AMDEC/FMECA), segun los tags del repositorio.
- Ejecucion local mediante llama.cpp (CLI y servidor).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Capacidades multilingues: solo frances declarado.

## Casos de uso

- Analisis FMECA asistido: el modelo puede generar borradores de analisis de modos de fallo y efectos para componentes industriales, partiendo de descripciones tecnicas en frances, gracias a su especializacion declarada en AMDEC/FMECA.
- Documentacion de ingenieria de fiabilidad: redaccion de informes de criticidad y fichas de fallo en frances, integrable en flujos documentales donde se requiera coherencia terminologica del dominio.
- Revision de planes de mantenimiento: generacion de listas de comprobacion y recomendaciones de mantenimiento preventivo a partir de historicos de fallos descritos en lenguaje natural.
- Despliegue en entornos con recursos limitados: al estar en GGUF Q4_K_M, puede ejecutarse en estaciones de trabajo sin GPU de datacenter mediante llama.cpp, lo que facilita su uso en plantas industriales o entornos air-gapped.
- Asistencia conversacional tecnica en frances: atencion de consultas sobre procedimientos de analisis de fallos, con el modelo servido via `llama-server` y una ventana de contexto configurable (el ejemplo usa 2048 tokens).
- Prototipado de pipelines de calidad: integracion via API compatible con endpoints para generar borradores de analisis que luego revisa un ingeniero humano, reduciendo el tiempo de redaccion inicial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 15,0 GB en total, y el archivo Q4_K_M de un modelo de 12B suele rondar los 7-8 GB, aunque este dato no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado en la informacion; el formato GGUF con llama.cpp permite ejecucion en CPU y GPU, pero no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp (CLI y servidor), segun la model card; compatible con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|
| Cathy-AMDEC-12B-v2-Q4_K_M-GGUF | 12.247.782.400 | no disponible | Apache 2.0 | GGUF | Especializado en AMDEC/FMECA, frances |
| Jeandl/Cathy-AMDEC-12B-v2 | 12.247.782.400 | no disponible | Apache 2.0 | safetensors (presumible) | Checkpoint original sin cuantizar |
| Mistral-Nemo | no disponible en la informacion | no disponible | no disponible | no disponible | Modelo base segun tags |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no documentado; como modelo de generacion de texto, puede producir contenido tecnico plausible pero incorrecto en analisis de fallos, por lo que requiere revision humana en contextos de ingenieria.
- Limitaciones de contexto o idioma: solo frances declarado; la longitud de contexto no se especifica y el ejemplo de servidor usa 2048 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y aviso de cambios; no se documentan restricciones adicionales.
- Caveats para produccion: es una cuantizacion Q4_K_M, lo que implica perdida de precision frente al checkpoint original; no hay benchmarks publicados que validen el rendimiento tras la cuantizacion; el modelo tiene 0 likes y 438 descargas, lo que indica adopcion limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Jeandl/Cathy-AMDEC-12B-v2-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Jeandl/Cathy-AMDEC-12B-v2
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
