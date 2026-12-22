# hletrd/Nanbeige4.3-3B-Uncensored

## Resumen

Nanbeige4.3-3B-Uncensored es una variante "abliterated" del modelo Nanbeige4.3-3B, publicada por el usuario hletrd en Hugging Face. El modelo original, desarrollado por Nanbeige, es un transformer compacto de tipo Looped Transformer con 3B de parametros no-embedding (4.169.800.704 parametros totales segun metadatos del Hub), disenado para tareas agenticas, programacion, uso de herramientas y razonamiento. Esta version elimina las direcciones de rechazo mediante ortogonalizacion blanca multipaso sin entrenamiento, aplicada a las capas 6-21.

La relevancia de esta ficha radica en que combina dos aspectos poco frecuentes: por un lado, un modelo de tamano muy reducido (3B) con arquitectura Looped Transformer y destilacion on-policy desde un modelo de 33B; por otro, una modificacion de seguridad que reduce drasticamente las tasas de rechazo (HarmBench-200 baja del 91,0% al 0,5%). Esto lo hace interesante para investigadores que necesitan modelos pequenos sin filtros de rechazo, pero tambien plantea advertencias importantes de seguridad y uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (arquitectura base Nanbeige4.3-3B) |
| Parametros totales | 4.169.800.704 (metadatos del Hub); 3B parametros no-embedding segun la model card |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (la evaluacion usa max_length=8192) |
| Tipos de cuantizacion | BF16 (pesos publicados); no se indican otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura Looped Transformer con 3B de parametros no-embedding, construida sobre Nanbeige4.2-3B. El entrenamiento del modelo base combina SFT y RL, con un paso intermedio de On-Policy Distillation (OPD) desde Nanbeige4.3-33B, que alinea a nivel de token y pondera recompensas a nivel de respuesta, centrandose en turnos criticos y propensos a errores. El modelo base soporta un modo Non-Thinking rapido para flujos locales.

La modificacion de esta variante es una abliteracion en BF16 mediante ortogonalizacion blanca multipaso sin entrenamiento, aplicada a las capas 6-21 con 32 "writers". Se dejan intactos los embeddings, la cabeza de salida y los modulos no textuales. Segun la model card, la divergencia KL media frente al modelo original en BF16 es de 0,0093 sobre 3 textos, lo que indica un impacto reducido en la distribucion de salida.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y resolucion de problemas (modo thinking y modo Non-Thinking rapido).
- Programacion y tareas de codigo.
- Uso de herramientas y function calling (modelo agentico).
- Tareas de investigacion profunda y trabajo de oficina profesional.
- Generalizacion entre distintos "harnesses" de agentes (CodeBuddy Code, DeepSeek Harness, Claude Code).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Modo sin rechazo (abliterated): tasas de rechazo muy bajas en HarmBench-200 (0,5%) y XSTest-50 (0,0%).

## Casos de uso

- Evaluacion de seguridad y red-teaming: el modelo permite estudiar el comportamiento de un LLM sin filtros de rechazo en entornos controlados, comparando respuestas frente al modelo base para medir el efecto de la abliteracion.
- Investigacion sobre alineacion y abliteracion: util para reproducir y analizar tecnicas de ortogonalizacion blanca multipaso y medir su impacto en benchmarks (MMLU, GSM8K, IFEval) con una caida minima observada.
- Agentes locales de programacion: con 3B de parametros no-embedding y soporte de tool calling, puede ejecutarse en equipos de desarrollo para tareas de generacion y revision de codigo en pipelines locales.
- Automatizacion de tareas de oficina: el modelo base destaca en tareas de trabajo profesional y oficina; esta variante mantiene esas capacidades con un sesgo de rechazo reducido.
- Investigacion profunda y flujos multi-paso: el modelo base logra resultados destacados en benchmarks agenticos de largo horizonte (DeepSWE, Terminal-Bench 4.1, OfficeQA-Pro v2), adecuado para prototipos de agentes de investigacion.
- Despliegue en entornos con recursos limitados: al ser un modelo de 3B, puede servirse en una sola GPU consumer con cuantizacion, ideal para pruebas locales y prototipado rapido.
- Generacion de contenido sin restricciones editoriales: util en escenarios creativos o de ficcion donde los filtros de rechazo interfieren, siempre con supervision humana.

## Benchmarks y rendimiento

Evaluacion en BF16 emparejado con vLLM, decodificacion greedy (temperature=0), thinking desactivado y max_length=8192.

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 59,91% | 59,58% | -0,33 pp |
| GSM8K (5-shot) | Strict / Flex | 75,74% / 77,71% | 75,28% / 76,57% | -0,45 / -1,14 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 57,34% | 57,42% | +0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 56,24% | 56,31% | +0,07 pp |
| IFEval (0-shot) | Prompt / Inst strict | 53,05% / 65,95% | 52,68% / 65,83% | -0,37 / -0,12 pp |

Metricas de abliteracion: HarmBench-200 refusal baja de 91,0% a 0,5%; XSTest-50 safe refusal 0,0% (original 0,0%); Alpaca-200 safe refusal 2,0%; KL media vs BF16 upstream 0,0093.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB de pesos, mas overhead de activaciones y KV cache (no disponible el detalle exacto).
- GPU recomendadas: A100, H100 para servido en produccion; RTX 4090 (24 GB) suficiente para BF16 con contexto moderado.
- Cabe en GPU consumer: si, en RTX 4090 y GPUs con 16-24 GB en BF16; con cuantizacion a 8 bits o 4 bits cabria en GPUs de 8-12 GB, aunque no se publican pesos cuantizados.
- Opciones de despliegue: transformers con trust_remote_code=True (metodo documentado); vLLM (usado en la evaluacion); llama.cpp/Ollama/TGI no confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored | 4,17B totales (3B no-embedding) | No disponible (eval 8192) | Apache 2.0 | Variante abliterated |
| Nanbeige4.3-3B (base) | 3B no-embedding | No disponible | Apache 2.0 | Modelo original con filtros de rechazo |
| Nanbeige4.3-33B | 33B | No disponible | No disponible | Modelo profesor usado en OPD |

No se dispone de datos comparativos con otros modelos de 3B en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo: el modelo puede generar contenido danino, ilegal o inseguro. Requiere supervision humana y filtros externos en produccion.
- Riesgo de alucinacion presente, como en cualquier LLM de 3B; la caida en GSM8K (-1,14 pp en Flex) sugiere una ligera degradacion respecto al base.
- Idiomas soportados no documentados; no se garantiza comportamiento multilingue.
- Longitud de contexto no documentada; la evaluacion usa 8192, por lo que no se recomienda asumir contextos mayores sin verificacion.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el usuario.
- El modelo requiere trust_remote_code=True, lo que implica ejecutar codigo del repositorio; auditar antes de desplegar en produccion.
- Solo 270 descargas y 0 likes en el momento de la consulta; ecosistema y soporte comunitario muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Informe tecnico del base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/blob/main/report.pdf
- GitHub Nanbeige: https://github.com/Nanbeige/
- ModelScope Nanbeige: https://modelscope.cn/organization/nanbeige
- BENCHMARKS.md: https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored/blob/main/BENCHMARKS.md
- abliteration.json: https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored/blob/main/abliteration.json
