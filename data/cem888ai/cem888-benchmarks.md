# CEM888AI/cem888-benchmarks

## Resumen

CEM888-benchmarks no es un modelo de lenguaje en sentido estricto, sino un repositorio de resultados de evaluación publicado por CEM888AI bajo el identificador `CEM888AI/cem888-benchmarks`. Contiene los datos crudos y los informes del sistema denominado CEM888 (o Vetta), un agente de memoria con enfoque *filesystem-native* evaluado sobre el benchmark académico MemoryAgentBench (arXiv:2502.13518, presentado en ICLR 2026). El autor declara puntuaciones de 99,9 % en la tarea AR Retrieval y 77,2 % en BEAM Memory, y afirma que el sistema subyacente utiliza DeepSeek V4 Pro como modelo generador.

El interés del artefacto es doble. Por un lado, documenta una arquitectura de recuperación que prescinde por completo de RAG, embeddings y bases de datos vectoriales, apoyándose en búsqueda determinista sobre un sistema de ficheros como fuente de verdad. Por otro, se posiciona explícitamente en la órbita de la IA local y la "IA soberana", con despliegue íntegramente on-premise y sin fuga de datos a la nube.

Conviene subrayar que el repositorio no incluye pesos, tokenizador ni configuración de inferencia: es un conjunto de resultados y metodología. La licencia declarada es propietaria-comercial (`proprietary-commercial`), lo que condiciona su reutilización. A fecha de la información disponible, el repositorio registra cero descargas y cero likes, y no se ha publicado validación independiente de las cifras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica al repositorio (conjunto de resultados). Sistema evaluado: agente de memoria filesystem-native sobre DeepSeek V4 Pro |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Propietaria-comercial (`proprietary-commercial`, `license: other`) |
| Formato de pesos | No aplica (no se distribuyen pesos). Contenido: Markdown y JSONL |

## Arquitectura y entrenamiento

El repositorio no describe el entrenamiento de un modelo, sino la arquitectura de un agente de recuperación de memoria. Según la model card, el sistema CEM888 (Vetta) emplea una estrategia de búsqueda determinista sobre el sistema de ficheros, sin recuperación aumentada por generación, sin embeddings y sin base de datos vectorial. El sistema de ficheros actúa como "fuente de verdad" y bóveda de memoria del agente. El modelo generador declarado es DeepSeek V4 Pro, del que no se aportan detalles de tamaño, contexto ni proceso de alineamiento.

La evaluación se realizó sobre MemoryAgentBench, un benchmark académico orientado a medir capacidades de memoria y recuperación en agentes. El repositorio incluye los artefactos de resultados: `AR-Results-99.9pct.md` (desglose completo de AR por categorías), `Vetta-BEAM-Honest-77.2pct.md` (metodología BEAM y puntuaciones por categoría), `vetta_beam_v9_results.jsonl` (200 preguntas BEAM con puntuaciones) y `vetta_live_results.jsonl` (2.000 preguntas AR con puntuaciones). No se especifican hiperparámetros, composición del dataset de entrenamiento ni técnicas de RLHF o DPO, porque el artefacto no entrena modelo alguno.

## Capacidades

- Recuperación de información determinista sobre un sistema de ficheros, sin dependencia de índices vectoriales.
- Memoria persistente de agente con el sistema de ficheros como almacén primario y fuente de verdad.
- Responder a preguntas de recuperación (AR) y a preguntas de memoria multicategoría (BEAM) según la metodología de MemoryAgentBench.
- Despliegue íntegramente local, sin llamadas a servicios en la nube.
- Trazabilidad de resultados: los JSONL permiten auditar pregunta a pregunta las puntuaciones declaradas.
- No se documentan capacidades de generación de código, matemáticas, visión, audio, tool calling ni modo de razonamiento explícito para el sistema evaluado.

## Casos de uso

- Auditoría de resultados de memoria de agentes: los ficheros JSONL permiten reproducir y verificar las puntuaciones declaradas sobre MemoryAgentBench, útil para equipos que evalúan sistemas de memoria antes de adoptarlos.
- Diseño de arquitecturas de memoria sin RAG: sirve como referencia metodológica para equipos que quieren sustituir pipelines de embeddings y bases vectoriales por recuperación determinista sobre ficheros.
- Despliegues de IA soberana: el enfoque local sin nube encaja en entornos con requisitos de residencia de datos, como administraciones públicas o sectores regulados.
- Asistentes de agente de larga duración: la memoria persistente basada en ficheros es aplicable a agentes que deben recordar estado entre sesiones sin infraestructura adicional.
- Investigación en benchmarks de memoria: el desglose por categorías de AR y BEAM facilita comparaciones metodológicas con otros sistemas evaluados en MemoryAgentBench.
- Evaluación de proveedores: las cifras y la metodología publicadas permiten contrastar afirmaciones comerciales de sistemas de memoria de agentes antes de una compra o integración.

## Benchmarks y rendimiento

| Benchmark | CEM888 (Vetta) | Mejor publicado citado |
|---|---|---|
| AR Retrieval | 99,9 % (2 fallos de 2.000) | 71,5 % (Hindsight) |
| BEAM Memory | 77,2 % (200 preguntas) | 64,1 % (Hindsight honest) |

Las cifras proceden exclusivamente de la model card del autor. No se ha localizado validación independiente ni réplica por terceros en la información disponible. El repositorio incluye los resultados pregunta a pregunta, lo que permite su verificación, pero dicha verificación no consta realizada.

## Requisitos de hardware

- No disponible: el repositorio no distribuye pesos ni especifica requisitos de inferencia.
- El sistema evaluado se apoya en DeepSeek V4 Pro, cuyos requisitos de VRAM no se detallan en la información proporcionada.
- El despliegue declarado es local, sin nube, pero no se indican GPU concretas, opciones de serving (vLLM, llama.cpp, Ollama, TGI) ni cifras de latencia o throughput.

## Comparativa con modelos similares

| Sistema | Tipo | Contexto | Rendimiento citado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CEM888 (Vetta) | Agente de memoria filesystem-native | No disponible | AR 99,9 % / BEAM 77,2 % | Propietaria-comercial | Resultados públicos, sistema no distribuido |
| Hindsight | Sistema de memoria de agente | No disponible | AR 71,5 % / BEAM 64,1 % | No disponible | Citado como referencia en la model card |
| DeepSeek V4 Pro | Modelo generador subyacente | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

La comparativa se limita a los datos citados por el propio autor; no se dispone de especificaciones independientes de los sistemas alternativos.

## Limitaciones y advertencias

- El repositorio no contiene un modelo: no puede descargarse ni ejecutarse como tal, solo consultarse como conjunto de resultados.
- Las puntuaciones proceden únicamente del autor y no consta replicación independiente; deben tratarse como no verificadas.
- La licencia es propietaria-comercial, lo que restringe la reutilización, redistribución y uso comercial de los contenidos sin autorización.
- No se especifican idiomas soportados, sesgos conocidos ni tasas de alucinación del sistema evaluado.
- No se detallan el tamaño, contexto ni proceso de alineamiento de DeepSeek V4 Pro, lo que impide evaluar su idoneidad para producción.
- El repositorio registra cero descargas y cero likes, y el proyecto se describe como esfuerzo individual en busca de patrocinadores; la madurez y continuidad del sistema no están garantizadas.
- La ausencia de pesos y de configuración de despliegue impide reproducir el sistema a partir de este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CEM888AI/cem888-benchmarks
- Paper de MemoryAgentBench: https://arxiv.org/abs/2502.13518
- GitHub del proyecto: https://github.com/CEM888AI/CEM888.AI-Site
- Discusión en r/LocalLLaMA: https://reddit.com/r/LocalLLaMA
- Contacto del autor: creator@cem888.ai
