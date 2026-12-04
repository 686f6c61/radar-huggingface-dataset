# FinaPolat/Qwen3-8B-GO-KGC-joint-gguf

## Resumen

GO-KGC (Grounded Ontology-based Knowledge Graph Construction) es un modelo de lenguaje especializado en la extracción de grafos de conocimiento a partir de texto libre, con anclaje explícito a la ontología que se le proporciona. Lo desarrolla FinaPolat y parte de la base Qwen3-8B, sobre la que se ha realizado un ajuste fino supervisado con prompts propios del pipeline GO-KGC. La variante que nos ocupa, `Qwen3-8B-GO-KGC-joint`, realiza en una sola pasada tanto la extracción de tripletas como el enlazado de entidades (entity linking) contra una base de conocimiento.

El modelo resuelve un problema clásico en pipelines de IE: garantizar que cada entidad, relación y literal del grafo quede anclado a un fragmento literal del texto fuente (anchor), tipado con la clase más específica de la ontología y enlazado a una entidad canónica de una KB. Frente a soluciones basadas en reglas o en modelos genéricos con prompts largos, GO-KGC ofrece un modelo ya instruido para tareas de coreference resolution, canonicalización de relaciones y predicción jerárquica de tipos.

Esta ficha cubre la versión GGUF publicada para Ollama y llama.cpp, con tres cuantizaciones (Q8_0, Q6_K y Q4_K_M) generadas con importance matrix calculada sobre los propios prompts de entrenamiento. El modelo base tiene 8.190.735.360 parámetros, licencia CC BY-NC-SA 4.0 y está pensado para ejecutarse en local con contexto de 10.240 tokens y decodificación greedy con el modo thinking desactivado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base Qwen3-8B), ajustado para extracción de grafos de conocimiento |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 10.240 tokens (configurada en el repo GGUF) |
| Tipos de cuantización | Q8_0, Q6_K, Q4_K_M (K-quants con importance matrix) |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | GGUF (también existe el modelo base en safetensors en el repo original) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-8B, un transformer decoder-only denso con atención causal estándar. Sobre esa base, FinaPolat ha realizado un ajuste fino supervisado específico para la tarea GO-KGC, entrenando con los prompts exactos que genera `go_kgc/prompts.py`: un mensaje de sistema fijo de rol (asistente experto en extracción ontológica) y un mensaje de usuario que contiene instrucciones detalladas de anclaje, coreferencia, canonicalización de relaciones, tipado jerárquico y grounding, seguido del texto de entrada, la ontología y la marca `Output:`.

El entrenamiento cubre dos tareas en un único modelo "joint": extracción de tripletas con anclaje y enlazado de entidades contra una lista de candidatos. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La innovación técnica más destacable no está en la arquitectura, sino en el pipeline de cuantización: los K-quants se han generado con una importance matrix calculada sobre los propios prompts y respuestas de entrenamiento, de modo que los pesos implicados en esas rutas conservan mayor precisión que en una cuantización estándar.

## Capacidades

- Extracción de grafos de conocimiento a partir de texto libre, con tripletas (sujeto, relación, objeto) ancladas a fragmentos literales del texto fuente.
- Anclaje explícito (grounding): cada entidad, relación y literal se vincula a un `anchor_text` que reproduce exactamente la superficie original.
- Resolución de coreferencia y aliasing: resuelve pronombres, alias y abreviaturas contra su antecedente cuando el texto lo soporta.
- Canonicalización de relaciones: mapea expresiones verbales, nominales, adjetivales o preposicionales a relaciones canónicas de la ontología, respetando la dirección fijada por la ontología.
- Predicción jerárquica de tipos: asigna a sujeto y objeto la clase más específica de la ontología que el texto soporte, sin sobreespecializar.
- Enlazado de entidades (entity linking) contra una base de conocimiento, en la misma pasada que la extracción.
- Extracción de literales: fechas, números y otros valores literales con normalización canónica.
- Conversacional y compatible con endpoints (tags `conversational` y `endpoints_compatible`).
- No soporta tool calling, agentes multi-paso, visión ni audio según la información disponible.

## Casos de uso

- Construcción de grafos de conocimiento a partir de corpus documentales: el modelo recibe un texto y una ontología y devuelve tripletas ancladas y tipadas, listas para cargarse en una base de datos de grafos. Adecuado por su entrenamiento específico en anclaje y tipado jerárquico.
- Enriquecimiento de bases de conocimiento existentes: la variante joint enlaza cada entidad extraída con candidatos de una KB, lo que permite poblar o actualizar KBs sin un paso separado de linking.
- Extracción de información estructurada en dominios regulados (legal, financiero, sanitario): al exigir anclaje literal y tipos válidos de la ontología, facilita la trazabilidad y la auditoría de cada tripleta.
- Populate de ontologías corporativas: dado un esquema OWL/RDF propio, el modelo mapea los textos internos a las clases y relaciones de ese esquema sin necesidad de reentrenar.
- Despliegue local en máquinas con poca memoria: la cuantización Q4_K_M ocupa 5,0 GB y es la opción por defecto de las apps del proyecto, lo que permite ejecutarlo en portátiles con GPU consumer.
- Investigación en IE y KGC: sirve como baseline reproducible para comparar pipelines de extracción ontológica, con prompts públicos y cuantizaciones documentadas.
- Procesamiento por lotes en pipelines de CI/CD de datos: con decodificación greedy (temperature 0) y contexto de 10.240 tokens, la salida es determinista y adecuada para procesos automatizados de ingesta documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,0 GB para Q4_K_M, 6,7 GB para Q6_K y 8,7 GB para Q8_0, más el espacio de contexto (hasta 10.240 tokens).
- GPU recomendadas: RTX 4090, RTX 3090, A100, H100 para mayor throughput; cualquier GPU con al menos 8 GB de VRAM puede ejecutar Q4_K_M.
- Cabe en GPU consumer: sí, con Q4_K_M en tarjetas de 8 GB o más; Q6_K y Q8_0 requieren 10-12 GB.
- Opciones de despliegue: Ollama (`ollama pull hf.co/FinaPolat/Qwen3-8B-GO-KGC-joint-gguf:Q4_K_M`), llama.cpp (`llama-server -hf ... -c 10240 --jinja --reasoning-format none`) y las apps del repositorio GO-KGC (CLI, web UI y demo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinaPolat/Qwen3-8B-GO-KGC-joint | 8,19 B | 10.240 | Extracción KGC + entity linking | CC BY-NC-SA 4.0 | GGUF en HF, Ollama |
| FinaPolat/Qwen3-8B-GO-KGC (modelo base) | 8,19 B | no disponible | Extracción KGC (sin linking) | CC BY-NC-SA 4.0 | Safetensors en HF |
| Qwen3-8B (modelo original) | 8,19 B | no disponible en esta ficha | Generación de texto general | Apache 2.0 | HF, Ollama, vLLM |
| Modelos KGC genéricos basados en LLM | variable | variable | Extracción KGC con prompts | variable | variable |

La comparativa con modelos genéricos de extracción de grafos no está disponible en la información proporcionada; los dos primeros son las referencias directas más cercanas.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y obliga a compartir las obras derivadas bajo la misma licencia. No apta para productos comerciales sin licencia adicional.
- El modelo espera los prompts exactos del pipeline GO-KGC (sistema fijo + instrucciones de extracción o linking). Usarlo con otros prompts degrada la calidad de forma notable.
- Requiere el chat template de Qwen3 con thinking desactivado (`enable_thinking: false`) y decodificación greedy; el modo thinking puede romper el formato de salida esperado.
- Riesgo de alucinación en entidades o relaciones no presentes en el texto: aunque el entrenamiento exige anclaje literal, el modelo puede generar tripletas no soportadas, por lo que se recomienda validación posterior.
- Idiomas soportados no especificados: el ajuste fino se ha realizado sobre prompts en inglés y no hay garantía de calidad en castellano u otros idiomas.
- Contexto limitado a 10.240 tokens; textos más largos deben trocearse, lo que puede fragmentar coreferencias entre segmentos.
- No dispone de tool calling, agentes multi-paso ni capacidades multimodales.
- El tamaño del repo (40,9 GB) incluye todas las cuantizaciones e importance matrix; conviene descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/FinaPolat/Qwen3-8B-GO-KGC-joint-gguf
- Modelo base (safetensors): https://huggingface.co/FinaPolat/Qwen3-8B-GO-KGC
- Repositorio GitHub del proyecto: https://github.com/FinaPolat/GO-KGC
- Documentación de apps: https://github.com/FinaPolat/GO-KGC/blob/main/docs/apps.md
- Documentación de llama.cpp: https://github.com/FinaPolat/GO-KGC/blob/main/docs/llamacpp.md
- Ollama: https://ollama.com
