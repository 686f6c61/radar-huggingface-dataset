# flintglass/Gemma-4-E4B-PrismAgent-v2

## Resumen

Gemma-4-E4B-PrismAgent-v2 es un ajuste fino (fine-tuning) del modelo multimodal google/gemma-4-e4b-it, desarrollado por Flintglass Labs. Se trata de un modelo orientado específicamente a agentes: llamada de herramientas (tool calling), uso del protocolo MCP (Model Context Protocol), generación de SQL y síntesis de JSON estricto. El modelo parte de la familia Gemma 4 en su variante "Edge" (E4B), con aproximadamente 7.940 millones de parámetros totales según los pesos en safetensors, y mantiene la licencia Apache-2.0 del modelo base.

El problema que aborda es el de la fiabilidad de los agentes pequeños en entornos de producción: el modelo base tiende a la sobreabstención en llamadas reales y comete errores en tareas multi-turno con herramientas. PrismAgent-v2 incorpora una mezcla de entrenamiento ("Anti-Over-Abstention Multi-Turn Tool & MCP Mix") que, según la model card, eleva la media macro de cuatro suites de agentes del 66,26% al 74,77% sobre 5.377 tareas, con una reducción del 41% en tiempo de evaluación.

Es relevante ahora porque demuestra que un modelo de tamaño "edge" (desplegable en hardware modesto) puede competir en tareas de tool calling con modelos mayores, manteniendo una licencia permisiva y un formato nativo de llamada de herramientas compatible con el ecosistema transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma4ForConditionalGeneration, familia Gemma 4 Edge) |
| Parametros totales | 7.941.100.832 (~7,94 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (5,0 GB), Q5_K_M (5,4 GB), Q8_0 (7,5 GB); BF16 nativo |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 15,9 GB), GGUF (repo verificado aparte) |

## Arquitectura y entrenamiento

El modelo se construye sobre google/gemma-4-e4b-it, un transformer multimodal de la familia Gemma 4 en su variante Edge. El ajuste se realizó mediante LoRA SFT en precisión completa BF16 con DDP (r=32, alpha=64, lr=6e-5, sin omisiones por NaN), fusionado limpiamente en el modelo nativo Gemma4ForConditionalGeneration. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset.

La innovación principal está en la mezcla de datos: "Anti-Over-Abstention v2 Mix", que combina ejemplos positivos de tool calling escalados, abstención equilibrada, trayectorias multi-turno de MCP, SQLite en vivo y esquemas JSON. El objetivo es corregir la sobreabstención del modelo base (tendencia a no invocar herramientas cuando debería) sin sacrificar la capacidad de pedir aclaraciones. El modelo mantiene la plantilla nativa de tool calling de Gemma 4 con etiquetas de llamada de herramienta del estilo `call:...` propias del formato de Google.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Llamada de herramientas (function calling) nativa con plantilla de Gemma 4.
- Uso de MCP (Model Context Protocol) en escenarios multi-paso.
- Generación y ejecución de SQL sobre SQLite en vivo.
- Síntesis de JSON estricto conforme a esquemas.
- Recuperación de errores y reintentos (error recovery / retry).
- Despacho paralelo de herramientas (parallel tool dispatch).
- Capacidades de imagen a texto (modalidad image-text-to-text del modelo base).
- Soporte multilingüe (etiquetado como en y multilingual).
- Modo de abstención y aclaración controlado.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno e invoca funciones como consulta de estado de pedidos, apoyándose en su plantilla nativa de tool calling y en la mejora de despacho paralelo para resolver varias consultas en una sola interacción.
- Agentes de operaciones con MCP: integración en orquestadores que exponen herramientas mediante el Model Context Protocol, aprovechando la mejora de +12,24 puntos en la suite OOD PrismMCP-Test para tareas de encadenamiento de herramientas.
- Automatización de consultas a bases de datos: generación y ejecución de SQL sobre SQLite (81,90% en Live-SQLite Execution frente al 55,40% del base), útil para asistentes de analítica interna que traducen preguntas en lenguaje natural a consultas ejecutables.
- Extracción y validación de JSON en pipelines: síntesis de JSON conforme a esquema para APIs y sistemas de integración, con la advertencia de que en esquemas estrictos sin declaración de herramientas conviene combinarlo con PrismExtract.
- Agentes de recuperación de errores: escenarios donde una llamada falla y el modelo debe reintentar o reformular (53,18% en error_recovery_retry frente al 30,71% del base), por ejemplo en integraciones con APIs inestables.
- Despliegue en el borde (edge): con cuantizaciones GGUF de 5,0 a 7,5 GB, puede ejecutarse en estaciones de trabajo o servidores modestos para asistentes locales con acceso a herramientas, reduciendo coste de inferencia.
- Asistentes de desarrollo con acceso a herramientas: integración en IDE o CLI para invocar funciones de build, test o consulta de repositorios mediante function calling.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación en BF16, temperature=0, verificadores programáticos, sin LLM-as-a-judge):

| Suite | Tareas | Base (e4b-it) | v1 | PrismAgent-v2 | Delta vs Base |
|---|---:|---:|---:|---:|---:|
| Media macro 4 suites | 5.377 | 66,26% | 72,94% | 74,77% | +8,51 pts |
| OOD PrismMCP-Test | 1.144 | 43,27% | 55,77% | 55,51% | +12,24 pts |
| BFCL Live | 2.233 | 75,06% | 67,49% | 75,19% | +0,13 pts |
| Live-SQLite Execution | 1.000 | 55,40% | 82,20% | 81,90% | +26,50 pts |
| Strict JSON-Schema Synthesis | 1.000 | 91,30% | 86,30% | 86,50% | -4,80 pts |

Desglose por habilidad en PrismMCP-Test (1.144 tareas):

| Habilidad MCP | Base | v2 | Delta |
|---|---:|---:|---:|
| error_recovery_retry | 30,71% | 53,18% | +22,47 pts |
| structured_json_synthesis | 24,52% | 41,00% | +16,48 pts |
| multi_step_tool_chain | 51,35% | 60,06% | +8,71 pts |
| parallel_tool_dispatch | 32,24% | 38,16% | +5,92 pts |
| abstention_clarification | 98,47% | 97,71% | -0,76 pts |

El tiempo total de evaluación pasó de 4.952 s (base) a 2.933 s (v2), una mejora de 1,69×. El consumo de tokens en BFCL Live bajó de 64,2 a 40,9 tokens de media (-36%).

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 16 GB para los pesos (~7,94 mil millones de parámetros), más overhead de activaciones y contexto.
- Cuantizaciones GGUF: Q4_K_M ~5,0 GB, Q5_K_M ~5,4 GB, Q8_0 ~7,5 GB.
- GPU recomendadas: A100 o H100 para BF16 con contexto largo; RTX 4090 (24 GB) para BF16 ajustado o Q8_0; RTX 3090/4080 para Q5_K_M.
- Cabe en GPU de consumo: sí, con cuantización Q4_K_M o Q5_K_M en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), llama.cpp, Ollama y vLLM (compatibilidad con endpoints indicada en las etiquetas).
- Latencia y throughput: no disponibles de forma directa; la model card reporta una reducción del 41% en tiempo de evaluación y un 1,69× de velocidad frente al base en la suite de agentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento agente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismAgent-v2 | ~7,94 mil millones | no disponible | 74,77% macro 4 suites | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| google/gemma-4-e4b-it (base) | ~7,94 mil millones | no disponible | 66,26% macro 4 suites | Apache-2.0 | Hugging Face |
| Gemma-4-E4B-PrismAgent (v1) | ~7,94 mil millones | no disponible | 72,94% macro 4 suites | Apache-2.0 | Hugging Face |
| Gemma-4-E4B-PrismExtract | no disponible | no disponible | no disponible (orientado a extracción de esquema) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- En síntesis de JSON estricto sin declaración de herramientas, el modelo base supera a v2 (91,30% frente a 86,50%); para extracción de esquema conviene usar PrismExtract.
- La abstención y aclaración baja ligeramente respecto al base (97,71% frente a 98,47%), aunque la model card la describe como equilibrada.
- Los benchmarks son autoinformados por el autor y se centran en tareas de agentes; no hay resultados publicados de MMLU, HumanEval o GSM8K.
- No se especifican sesgos conocidos ni composición del dataset de entrenamiento, lo que dificulta auditar riesgos de alucinación o sesgo.
- El contexto máximo no está documentado; no se debe asumir una ventana larga sin verificación.
- El soporte de idiomas se etiqueta como inglés y multilingüe, pero los benchmarks están en inglés; el rendimiento en castellano no está medido.
- Aunque la licencia es Apache-2.0, conviene revisar los términos del modelo base de Google para uso comercial.
- El modelo está orientado a tool calling; su uso como generador de texto general puede no igualar al base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismAgent-v2
- Versión GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismAgent-v2-GGUF
- Versión anterior (v1): https://huggingface.co/flintglass/Gemma-4-E4B-PrismAgent
- Modelo de extracción de esquema: https://huggingface.co/flintglass/Gemma-4-E4B-PrismExtract
- Colección Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
