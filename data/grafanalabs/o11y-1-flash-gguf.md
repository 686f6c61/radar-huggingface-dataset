# grafanalabs/o11y-1-flash-gguf

## Resumen

O11y-1 Flash GGUF es la version cuantizada en Q8_0 del modelo vision-lenguaje O11y-1 Flash, desarrollado por Grafana Labs sobre Qwen3.8-27B. Se trata de un modelo de 27.320 millones de parametros especializado en tareas de observabilidad: construccion de dashboards, escritura de consultas (PromQL, LogQL, etc.) e investigacion de incidentes sobre infraestructura propia. La version GGUF esta pensada para ejecutarse en llama.cpp y runtimes compatibles, e incluye la torre de vision como proyector BF16 separado.

El modelo base se obtuvo mediante ajuste fino con LoRA (fusionado en los pesos BF16 antes de la conversion) sobre 11.976 ejemplos de turnos de asistente extraidos de sesiones de agente completas generadas ejecutando Grafana Assistant sobre tareas de evaluacion internas con datos sinteticos. La arquitectura es un transformer hibrido que combina Gated DeltaNet con atencion completa, con una longitud de contexto de 262.144 tokens, lo que lo hace adecuado para sesiones de agente largas con muchas llamadas a herramientas.

La relevancia de esta publicacion radica en que ofrece una ruta de despliegue local y eficiente (Q8_0, 8,50 bits por peso) de un modelo especializado en observabilidad, preservando las capacidades de vision y de decodificacion especulativa mediante la cabeza MTP (multi-token prediction). Esta disenado para emparejarse con el servidor MCP de Grafana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (Gated DeltaNet + atencion completa), vision-lenguaje; arquitectura GGUF `qwen35` para el LM y `clip` con proyector `qwen3vl_merger` para vision |
| Parametros totales | 27.320.697.856 (27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0 (8,50 bits por peso) para el modelo de lenguaje; vision en BF16 sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`O11y-1-Flash-Q8_0.gguf` de 29,0 GB y `mmproj-O11y-1-Flash-BF16.gguf` de 0,93 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que alterna capas de Gated DeltaNet (un mecanismo de estado recurrente lineal) con capas de atencion completa, lo que permite manejar contextos muy largos de hasta 262.144 tokens con un coste computacional mas contenido que un transformer de atencion densa pura. Incluye una cabeza de multi-token prediction (MTP) que habilita decodificacion especulativa, y una torre de vision con proyector `qwen3vl_merger` para entrada de imagenes.

El ajuste fino se realizo con LoRA sobre el modelo base Qwen3.8-27B, usando 11.976 ejemplos de turnos de asistente procedentes de sesiones de agente completas generadas con Grafana Assistant sobre tareas de evaluacion internas con datos sinteticos. El pipeline de entrenamiento menciona Axolotl y DeepSpeed. Los pesos LoRA se fusionaron en el checkpoint BF16 antes de la conversion a GGUF. La conversion se hizo con llama.cpp (commit `3a4d304`, 9 de diciembre de 2026): `convert_hf_to_gguf.py` genero el GGUF BF16 del LM y la cabeza MTP, y el proyector de vision por separado con `--mmproj`; despues `llama-quantize` convirtio el LM a Q8_0. Las 410 matrices de pesos del LM (incluidos embeddings, cabeza de salida y bloque MTP) estan en Q8_0 con una escala por bloque de 32 pesos; los 360 tensores de normalizacion y unidimensionales permanecen en F32. El proyector de vision conserva 110 matrices BF16 y 224 tensores F32.

## Capacidades

- Generacion de texto y razonamiento en el dominio de observabilidad (dashboards, consultas, investigacion de incidentes).
- Vision-lenguaje: procesamiento de imagenes mediante la torre de vision y el proyector `qwen3vl_merger`.
- Soporte de tool calling y function calling, orientado al servidor MCP de Grafana.
- Soporte de agentes y razonamiento multi-paso (sesiones de agente con multiples turnos y llamadas a herramientas).
- Decodificacion especulativa mediante la cabeza MTP preservada en el GGUF.
- Etiquetas think para el modo de razonamiento, con renderizado del chat template identico al de Hugging Face Transformers.
- Capacidades multilingues: no disponible.

## Casos de uso

- Construccion de dashboards en Grafana: el modelo genera paneles y configuraciones a partir de descripciones en lenguaje natural, apoyandose en su conocimiento del dominio de observabilidad y en el contexto largo para mantener el estado de la conversacion.
- Escritura de consultas PromQL y LogQL: traduce preguntas sobre metricas y logs a consultas correctas, un escenario para el que fue ajustado con ejemplos reales de sesiones de agente.
- Investigacion de incidentes: analiza contexto de hasta 262.144 tokens (trazas, logs, metricas) y razona en varios pasos para identificar causas raiz, con soporte de tool calling para consultar fuentes de datos.
- Agente de operaciones integrado via MCP: se conecta al servidor MCP de Grafana para ejecutar acciones sobre la infraestructura del usuario, con llamadas a herramientas estructuradas.
- Analisis de capturas y graficos: al aceptar entrada de imagen, puede interpretar paneles o graficos exportados y responder preguntas sobre ellos.
- Despliegue local en estaciones de trabajo: gracias al formato GGUF Q8_0 y a llama.cpp, puede ejecutarse en una sola GPU de gama alta para prototipado y evaluacion sin depender de la nube.
- Asistente de documentacion tecnica: responde preguntas sobre configuracion de observabilidad usando el contexto largo para incorporar documentacion extensa en el prompt.

## Benchmarks y rendimiento

Los resultados de o11y-bench, IFBench y HLE se midieron sobre el modelo fuente BF16, no sobre este GGUF. No se ha realizado una ejecucion completa de benchmarks sobre la version GGUF.

| Benchmark | O11y-1 Flash (BF16) | Qwen3.8-27B (base) |
|---|---|---|
| o11y-bench 1.1 (Pass^3) | 81,3% (52/64 tareas) | 64,1% (41/64) |
| IFBench | 79 | 79,5 |
| HLE | 30,2 | 30,8 |

Segun la model card, el resultado BF16 situaria al modelo en el puesto 24 global y segundo entre configuraciones de pesos abiertos en la instantanea del leaderboard del 4 de diciembre de 2026.

Fidelidad de la cuantizacion Q8_0 respecto a BF16 (40 turnos reales de o11y-bench 1.1, contextos de hasta 195.000 tokens, 55.108 tokens de respuesta evaluados):

| Metrica | Todos los tokens | Turnos de respuesta final | Turnos de tool call |
|---|---:|---:|---:|
| NLL por token, BF16 → Q8_0 | 0,3775 → 0,3779 (+0,0005) | 0,3658 → 0,3664 (+0,0006) | 0,3948 → 0,3951 (+0,0003) |
| Cambio absoluto medio en log-probabilidad | 0,011 | 0,012 | 0,010 |
| Coincidencia top-1 con BF16 | 99,2% | 99,2% | 99,3% |
| Solapamiento top-5 con BF16 | 96,5% | 96,7% | 96,2% |
| Divergencia KL media respecto a BF16 | 0,0006 | 0,0007 | 0,0005 |

La perplejidad del GGUF BF16 coincidio con Hugging Face Transformers (FP32 y BF16) y vLLM sobre secuencias identicas; el NLL por token sobre los 55.108 tokens de respuesta coincidio con vLLM BF16 (0,3775 frente a 0,3768).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 30 GB para el modelo de lenguaje Q8_0 (29,0 GB) mas 0,93 GB del proyector de vision; en uso solo texto basta con el fichero Q8_0.
- GPU recomendadas: la model card valida funcionalmente con una RTX PRO 6000 Blackwell; por capacidad de VRAM son adecuadas tambien A100 80 GB, H100 80 GB y GPUs consumer de 32 GB o mas (por ejemplo, RTX 5090) para texto.
- Cabe en GPU consumer: si, en modelos con 32 GB o mas de VRAM para uso solo texto; con vision hay que sumar el proyector.
- Opciones de despliegue: llama.cpp (`llama-server`), runtimes compatibles con GGUF; el modelo base BF16 admite vLLM.
- Latencia y throughput: no disponible. La decodificacion especulativa via cabeza MTP puede reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| O11y-1 Flash GGUF | 27B | 262.144 | Observabilidad + vision, ajuste LoRA sobre Qwen3.8-27B | Apache 2.0 | GGUF (Q8_0) y BF16 |
| Qwen3.8-27B | 27B | No disponible | Modelo generalista base | No disponible | BF16 |
| O11y-1 Flash FP8 | 27B | 262.144 | Misma especializacion, cuantizacion FP8 | Apache 2.0 | FP8 |

La comparativa con alternativas de la misma categoria (modelos especializados en observabilidad) no esta disponible en la informacion proporcionada. El competidor directo mas claro es el propio modelo base Qwen3.8-27B, sobre el que O11y-1 Flash mejora en o11y-bench (81,3% frente a 64,1% Pass^3) manteniendo IFBench y HLE dentro del ruido de evaluacion.

## Limitaciones y advertencias

- Los benchmarks publicados corresponden al modelo BF16, no a este GGUF; no se ha ejecutado una bateria completa de evaluacion sobre la version cuantizada.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en consultas tecnicas y diagnosticos de incidentes; conviene validar las salidas antes de aplicarlas en produccion.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; la model card no detalla cobertura multilingue.
- El ajuste fino se realizo con datos sinteticos generados en evaluaciones internas, lo que puede limitar la generalizacion a infraestructuras y patrones no representados en esos datos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.8-27B y de las dependencias (llama.cpp, servidor MCP de Grafana).
- El uso de vision requiere cargar el proyector BF16 adicional; el uso solo texto no lo necesita.
- El contexto maximo de 262.144 tokens exige VRAM considerable para la cache KV en sesiones de agente largas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/grafanalabs/o11y-1-flash-gguf
- Modelo base BF16: https://huggingface.co/grafanalabs/o11y-1-flash
- Version FP8: https://huggingface.co/grafanalabs/o11y-1-flash-fp8
- Modelo upstream Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Servidor MCP de Grafana: https://github.com/grafana/mcp-grafana
- Grafana Assistant: https://grafana.com/products/cloud/ai-assistant/
