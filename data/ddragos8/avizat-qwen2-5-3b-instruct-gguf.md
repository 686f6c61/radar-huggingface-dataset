# ddragos8/avizat-qwen2.5-3b-instruct-GGUF

## Resumen

Avizat Qwen2.5-3B-Instruct (GGUF Q4_K_M) es una adaptación de Qwen2.5-3B-Instruct mediante QLoRA, desarrollada por el usuario ddragos8, orientada a tareas administrativas en rumano. El modelo se ha entrenado exclusivamente con datos sintéticos de procedimientos administrativos rumanos, sin PII real de ciudadanos y sin solapamiento con el catálogo real de RoAdmin-Bench. Resuelve dos problemas concretos: extracción estricta de JSON a partir de OCR con rechazo mediante guardrail ante documentos ruidosos o corruptos, y asesoramiento cívico con recuperación aumentada (RAG) y autocorrección Edge-CRAG.

El modelo se distribuye únicamente en formato GGUF con cuantización Q4_K_M, lo que lo hace desplegable en entornos con recursos limitados. El repositorio ocupa 1,9 GB y no presenta descargas ni likes en el momento de la consulta, lo que indica un proyecto reciente y de nicho. Su relevancia radica en el enfoque vertical: un ajuste pequeño y especializado para un dominio administrativo concreto, con salvaguardas explícitas frente a documentos corruptos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3B (según el modelo base; no verificado en el repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Rumano (entrenamiento); no disponible para el resto |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer denso de 3.000 millones de parámetros, y se ajusta mediante QLoRA. El entrenamiento se realizó exclusivamente sobre datos sintéticos de procedimientos administrativos rumanos, sin PII real de ciudadanos y sin solapamiento con el catálogo real de RoAdmin-Bench. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable es el doble objetivo de entrenamiento: por un lado, extracción estricta de JSON a partir de OCR con un guardrail universal que rechaza documentos ruidosos o corruptos; por otro, asesoramiento cívico en rumano con RAG fundamentado y autocorrección Edge-CRAG. No se dispone de detalles sobre la implementación interna de estos mecanismos.

## Capacidades

- Extracción estricta de JSON a partir de texto OCR.
- Rechazo mediante guardrail universal ante documentos ruidosos o corruptos.
- Asesoramiento cívico en rumano con RAG fundamentado.
- Autocorrección Edge-CRAG.
- Generación de texto conversacional en rumano.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (entrenamiento declarado en rumano).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Extracción de datos estructurados de documentos administrativos: el modelo convierte texto OCR de formularios y trámites rumanos en JSON estricto, lo que facilita su integración en pipelines de digitalización documental.
- Validación y rechazo de documentos corruptos: el guardrail universal permite descartar entradas ruidosas antes de procesarlas, evitando extracciones erróneas en producción.
- Asistente cívico con RAG: el modelo responde consultas sobre procedimientos administrativos rumanos fundamentando la respuesta en fuentes recuperadas, adecuado para portales de atención ciudadana.
- Autocorrección de respuestas en flujos RAG: el mecanismo Edge-CRAG permite revisar y corregir respuestas generadas antes de entregarlas al usuario.
- Clasificación y normalización de trámites: el ajuste sobre procedimientos administrativos permite categorizar solicitudes y normalizar campos en sistemas de gestión documental.
- Despliegue en entornos con recursos limitados: al distribuirse en GGUF Q4_K_M, puede ejecutarse en equipos sin GPU dedicada mediante llama.cpp u Ollama, útil para prototipos y entornos de borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,9 GB en Q4_K_M.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible (el tamaño del archivo Q4_K_M sugiere viabilidad en GPUs de gama media, pero no se confirma).
- Opciones de despliegue: llama.cpp y Ollama son compatibles con el formato GGUF; vLLM y TGI no están confirmados para este artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Avizat Qwen2.5-3B-Instruct GGUF | 3B (base) | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| Qwen2.5-3B-Instruct | 3B | no disponible | no disponible | no disponible | Hugging Face |
| Otros ajustes QLoRA de 3B para dominios verticales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de licencia para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; el mecanismo Edge-CRAG y el guardrail están diseñados para mitigarlo, pero no hay evaluación publicada.
- Limitaciones de contexto o idioma: el entrenamiento se declara exclusivamente en rumano; el comportamiento en otros idiomas no está documentado.
- Restricciones de licencia para uso comercial: no disponible; la licencia no está declarada en el repositorio.
- Caveats para producción: el modelo se ha entrenado solo con datos sintéticos, por lo que su generalización a documentos reales no está verificada; no hay descargas ni likes que permitan inferir validación comunitaria; el alcance del recuento de parámetros no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/ddragos8/avizat-qwen2.5-3B-instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
