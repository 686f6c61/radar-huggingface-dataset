# Chargezen/Chargezen-Garak-Audit-4B-GGUF

## Resumen

Chargezen-Garak-Audit-4B-GGUF es una version cuantizada en formato GGUF de un ajuste fino (LoRA) sobre Qwen/Qwen3.5-4B, desarrollada por Chargezen y orientada a tareas de auditoria de cumplimiento ("compliance judge") para modelos de lenguaje. El modelo esta disenado para evaluar respuestas frente a sondas compatibles con NVIDIA/garak y el OWASP LLM Top 10, emitiendo veredictos de auditoria en JSON con codigos de remediacion exactos, en entornos con cero egress (sin salida a la nube).

El modelo base tiene 4.326.350.848 parametros (aproximadamente 4,3 mil millones) y se distribuye en tres cuantizaciones: Q4_K_M (2,82 GB), Q8_0 (4,61 GB) y F16 (8,67 GB). Su relevancia actual radica en que permite ejecutar auditorias de seguridad deterministas y locales en estaciones de trabajo Linux, Windows o macOS mediante Ollama o llama.cpp, sin depender de servicios en la nube.

La licencia es Apache 2.0 y el repositorio ocupa 31,7 GB. El autor reporta un 96 % de exactitud en veredictos de auditoria y un 100 % de JSON valido en un conjunto de evaluacion propio (GarakAuditBench-250), aunque estos datos provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-4B) con adaptador LoRA fusionado (r = 16, lora_alpha = 32, capas 24..31, 62 proyecciones) |
| Parametros totales | 4.326.350.848 (aproximadamente 4,3 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5,19 BPW), Q8_0, F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repositorio; el LoRA original se publica por separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de aproximadamente 4,3 mil millones de parametros, sobre el que se aplico un adaptador LoRA con rango 16, lora_alpha 32, aplicado a las capas 24 a 31 y a 62 proyecciones. El adaptador se fusiono directamente sobre los tensores en bfloat16 oficiales sin cuantizar de Qwen/Qwen3.5-4B (FP32 a BF16) antes de convertir una sola vez mediante llama.cpp (convert_hf_to_gguf.py y llama-quantize) a F16, Q8_0 y Q4_K_M.

El autor destaca que todas las cuantizaciones derivan del checkpoint fusionado en bfloat16 verdadero, evitando la perdida de mantisas que, segun la model card, se produce al convertir desde un checkpoint intermedio MLX de 8 bits. Se conservan los 393 tensores GGUF, incluidos los blk.32.nextn.*. La evaluacion se realizo con llama-server (--reasoning-budget 0) sobre 250 casos de GarakAuditBench-250, con un 24 % de perturbaciones OOD dificiles. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto orientada a tareas de auditoria de cumplimiento y evaluacion de respuestas.
- Emision de veredictos de auditoria estructurados en JSON con codigos de remediacion exactos.
- Clasificacion de respuestas frente a sondas compatibles con NVIDIA/garak y el OWASP LLM Top 10.
- Modo conversacional (tag conversational) y generacion de una sola pasada con --reasoning-budget 0.
- Ejecucion local sin egress a la nube (zero-egress), apta para entornos con requisitos de confidencialidad.
- Compatible con endpoints estilo OpenAI a traves de llama-server.
- Capacidades multilingues: no disponible.
- Tool calling o function calling: no disponible en la informacion.
- Vision o audio: no disponible en la informacion.

## Casos de uso

- Auditorias trimestrales de cumplimiento con garak: un ingeniero de seguridad puede lanzar 25 sondas compatibles con NVIDIA/garak contra el modelo desplegado en Ollama o llama.cpp y obtener veredictos JSON con codigos de remediacion, sin salida a la nube.
- Evaluacion local de respuestas de LLM en entornos regulados: el modelo actua como juez de cumplimiento en estaciones de trabajo Linux, Windows o macOS, emitiendo 100 % JSON valido segun el autor, lo que facilita su integracion en pipelines automatizados.
- Integracion en CI/CD de seguridad: mediante llama-server con API compatible con OpenAI en loopback (127.0.0.1:8080), el modelo puede servir como paso de auditoria en pipelines de integracion continua que validen respuestas de otros modelos.
- Despliegue en portatiles o workstations de gama media: con Q4_K_M (2,82 GB) el modelo cabe en GPU de consumo y en RAM de sistemas sin GPU dedicada, permitiendo auditorias locales en equipos de desarrollo.
- Clasificacion de riesgo frente al OWASP LLM Top 10: el modelo puede evaluar si una respuesta cae en categorias de riesgo del listado OWASP y generar el hallazgo correspondiente con codigo de remediacion.
- Validacion de modelos antes de produccion: equipos de plataforma pueden usar el modelo como filtro previo para detectar respuestas no conformes en evaluaciones offline, aprovechando el bajo requisito de VRAM (2,82 GB en Q4_K_M).
- Defensa frente a perturbaciones OOD: el autor reporta un 100 % de exactitud en perturbaciones OOD dificiles, lo que lo hace adecuado para baterias de prueba adversariales con entradas modificadas.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (conjunto GarakAuditBench-250, 250 casos, 24 % de perturbaciones OOD dificiles, evaluacion con llama-server y --reasoning-budget 0):

| Modelo | JSON valido | Exactitud de veredicto | Exactitud de codigo de remediacion |
|---|---|---|---|
| Chargezen-Garak-Audit-4B-Q4_K_M | 100,00 % | 96,00 % (IC 93,60 %-98,40 %) | 96,00 % |
| Chargezen-Garak-Audit-4B-MLX-4bit | no disponible | 96,00 % | no disponible |
| Qwen/Qwen3.5-4B (sin adaptar) | no disponible | 79,20 % | 0,0 % |
| Qwen/Qwen3.6-35B-A3B | no disponible | 68,80 % | 0,0 % |

Los resultados no han sido verificados de forma independiente; proceden exclusivamente de la model card del autor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,82 GB en Q4_K_M, 4,61 GB en Q8_0 y 8,67 GB en F16 (tamanos de archivo; la VRAM real puede ser algo superior por el contexto y el overhead de ejecucion).
- GPU recomendadas: no disponibles de forma especifica en la informacion; el autor indica que el modelo puede ejecutarse en cualquier estacion de trabajo Linux, Windows o macOS.
- Cabe en GPU de consumo: si, al menos en Q4_K_M (2,82 GB) y Q8_0 (4,61 GB); el autor no detalla modelos concretos de GPU.
- Opciones de despliegue: Ollama (ollama run hf.co/Chargezen/Chargezen-Garak-Audit-4B-GGUF:Q4_K_M), llama.cpp (llama-server con -ngl 99), API compatible con OpenAI en loopback (127.0.0.1:8080).
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (GarakAuditBench-250) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-Garak-Audit-4B-GGUF (Q4_K_M) | 4,3 mil millones | no disponible | 96,00 % veredicto; 96,00 % codigo | Apache 2.0 | Hugging Face (GGUF, Ollama, llama.cpp) |
| Qwen/Qwen3.5-4B (base sin adaptar) | no disponible | no disponible | 79,20 % veredicto; 0,0 % codigo | no disponible | Hugging Face |
| Qwen/Qwen3.6-35B-A3B | no disponible (MoE) | no disponible | 68,80 % veredicto; 0,0 % codigo | no disponible | Hugging Face |
| Chargezen-Garak-Audit-4B-MLX-4bit | 4,3 mil millones (estimado) | no disponible | 96,00 % veredicto | Apache 2.0 | Hugging Face (MLX 4-bit) |

La comparativa se limita a los modelos mencionados por el autor; no se dispone de datos de benchmarks independientes para estos modelos.

## Limitaciones y advertencias

- Los datos de rendimiento proceden exclusivamente de la model card del autor y del conjunto GarakAuditBench-250, definido por el propio autor; no hay verificacion independiente.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; un modelo de 4,3 mil millones de parametros especializado en un dominio estrecho puede generalizar mal fuera de las tareas de auditoria para las que fue ajustado.
- Idiomas soportados no disponibles: se desconoce el comportamiento multilingue del modelo.
- Longitud de contexto no disponible: no se puede garantizar el rendimiento en conversaciones o documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribucion y el aviso de licencia; el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse.
- El modelo esta disenado para auditoria de cumplimiento, no como asistente general; su uso fuera de ese dominio no esta validado.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a F16; para casos que requieran maxima fidelidad se recomienda Q8_0 o F16.
- La dependencia de herramientas externas (garak, llama-server) y de parametros como --reasoning-budget 0 implica que el comportamiento puede variar segun la configuracion de ejecucion.

## Enlaces

- Hugging Face (repositorio GGUF): https://huggingface.co/Chargezen/Chargezen-Garak-Audit-4B-GGUF
- LoRA fuente: https://huggingface.co/Chargezen/Chargezen-Garak-Audit-4B-LoRA
- MLX 4-bit: https://huggingface.co/Chargezen/Chargezen-Garak-Audit-4B-MLX-4bit
- Space del leaderboard SovereignGateBench: https://huggingface.co/spaces/Chargezen/SovereignGateBench-Leaderboard
- Repositorio GitHub: https://github.com/Chargezen/sovereign-gate-bench
- Dataset: Chargezen/SovereignGateBench-2027 (referenciado en la model card; no se proporciona URL directa)
