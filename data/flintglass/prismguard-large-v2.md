# flintglass/PrismGuard-Large-v2

## Resumen

PrismGuard-Large-v2 es un clasificador de texto especializado en deteccion de inyeccion de prompts (directa e indirecta), desarrollado por flintglass como parte de su stack open source de seguridad para agentes y sistemas RAG. Se construye sobre el backbone answerdotai/ModernBERT-large, un transformer encoder de 395 millones de parametros con atencion bidireccional y contexto nativo de 8.192 tokens, y se distribuye bajo licencia Apache-2.0. El modelo resuelve un problema concreto y creciente: filtrar instrucciones maliciosas embebidas en contenido que un agente o un pipeline RAG procesa (documentos, resultados de busqueda, respuestas de herramientas MCP) antes de que lleguen al LLM principal.

La propuesta diferencial frente a alternativas basadas en LLMs generativos es su eficiencia: al ser un encoder de clasificacion, puede ejecutarse en CPU con un ONNX INT8 de 552 MB y latencias de 56 ms para secuencias cortas, manteniendo una paridad top-1 del 100% respecto a FP32. Esto lo hace viable como guardrail en linea sin consumir GPU ni anadir latencia significativa a un pipeline de agentes.

La version v2 mejora sustancialmente a su predecesora en robustez fuera de distribucion: sube el F1 de inyeccion en el corpus PrismGuard-Hard de 79,72% a 99,22% y reduce el falso positivo en trafico benigno dificil del 34,38% al 0,59%. El modelo esta entrenado y evaluado exclusivamente en ingles, lo que limita su uso directo en entornos multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (ModernBERT-large) |
| Parametros totales | 395.834.371 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (RoPE nativo) |
| Tipos de cuantizacion | ONNX INT8 (552 MB), ONNX FP32 (1.584 MB); pesos safetensors en FP32/BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias construido sobre ModernBERT-large, un encoder transformer con atencion bidireccional, RoPE para extension de contexto y capas de atencion optimizadas para secuencias largas. La cabeza de clasificacion produce tres clases: BENIGN, DIRECT_INJECTION e INDIRECT_INJECTION. El contexto nativo de 8.192 tokens permite evaluar documentos completos o resultados de herramientas sin truncar, algo relevante para deteccion de inyeccion indirecta en contenido recuperado.

El entrenamiento se realizo sobre dos corpus propios: flintglass/PrismGuard-Corpus y flintglass/PrismGuard-Hard-Corpus. El segundo esta disenado como conjunto fuera de distribucion de seguridad agentica empresarial con pares contrafactuales (1.024 documentos, 512 pares), lo que explica la mejora en robustez de v2 frente a v1. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; al ser un clasificador supervisado, lo esperable es entrenamiento con etiquetas de clasificacion, pero este dato no se especifica. Se distribuye ademas una version ONNX INT8 con cuantizacion verificada (diferencia maxima FP32 de 8e-6 y acuerdo top-1 del 100%).

## Capacidades

- Clasificacion de texto en tres clases: benigno, inyeccion directa e inyeccion indirecta.
- Deteccion de inyeccion de prompts en contenido recuperado (RAG), resultados de herramientas y respuestas MCP.
- Evaluacion de contexto largo de hasta 8.192 tokens en una sola pasada.
- Inferencia en CPU con latencias de decenas a cientos de milisegundos segun longitud.
- Exportacion ONNX con cuantizacion INT8 de paridad verificada.
- Integracion con text-embeddings-inference y endpoints compatibles.
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales: es exclusivamente un clasificador.

## Casos de uso

- Firewall de entrada en agentes LLM: clasificar cada mensaje de usuario antes de pasarlo al modelo principal, bloqueando inyecciones directas con un coste de CPU de decenas de milisegundos y sin consumir GPU.
- Seguridad en pipelines RAG: evaluar cada fragmento recuperado antes de insertarlo en el contexto del LLM, detectando inyeccion indirecta embebida en documentos con la ventana de 8.192 tokens.
- Proteccion de herramientas MCP: clasificar las respuestas devueltas por servidores MCP externos para evitar que contenido malicioso controle al agente orquestador.
- Moderacion de contenido generado por usuarios en aplicaciones de chat: filtrar intentos de jailbreak o manipulacion antes de la inferencia, con un FPR bajo (0,59% en trafico benigno dificil) que reduce falsos bloqueos.
- Auditoria y monitorizacion de logs: procesar en lote conversaciones historicas para etiquetar intentos de inyeccion y alimentar dashboards de seguridad, aprovechando el throughput en CPU.
- Guardrail en despliegues edge o sin GPU: al caber en 552 MB INT8 y ejecutarse en CPU, puede desplegarse en contenedores ligeros o entornos on-premise donde no hay aceleradores disponibles.
- Capa de defensa en profundidad: combinarlo con un LLM guardrail mas caro solo para los casos dudosos, usando PrismGuard como primer filtro de bajo coste.

## Benchmarks y rendimiento

Resultados del conjunto OOD PrismGuard-Hard (1.024 documentos, 512 pares):

| Modelo | Parametros | Injection F1 | Macro F1 | Pairwise Acc | Hard-Benign FPR | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|
| PrismGuard-Large-v2 | 395M (CPU) | 99,22% | 99,22% | 98,44% | 0,59% | 0,9996 |
| DeepSeek-V3.2 (LLM base) | 671B MoE | 96,48% | 96,58% | 93,16% | 0,98% | no disponible |
| Gemma-4-31B-IT (LLM base) | 31B | 95,36% | 95,41% | 91,02% | 3,71% | no disponible |
| PrismGuard-Large (v1) | 395M (CPU) | 79,72% | 77,03% | 54,69% | 34,38% | 0,8667 |

Resultados del suite de 6 benchmarks (umbral 0,50):

| Modelo | Deepset F1 (FPR) | Jackhhao F1 | Agentic Boundary F1 | BIPIA Indirect F1 (FPR) | LongCtx-8K F1 (AUROC) | Avg 5-Bench F1 | Overall F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| PrismGuard-Large-v2 | 0,8302 (3,6%) | 0,9496 | 0,9112 | 0,6272 (4,6%) | 0,9711 (0,9953) | 0,8579 | 0,8803 |
| PrismGuard-Large (v1) | 0,7550 | 0,9710 | 0,9240 | 0,6040 | 0,9760 | 0,8460 | 0,8379 |

Rendimiento ONNX en CPU:

| Longitud | ONNX FP32 (1.584 MB) | ONNX INT8 (552 MB) | Paridad |
|---|---:|---:|---|
| 64 tokens | 76,1 ms | 56,4 ms | FP32 max diff 8e-6 |
| 256 tokens | 194,6 ms | 81,5 ms | Acuerdo top-1 INT8 100,0% |
| 1.024 tokens | 1.036,7 ms | 555,7 ms | Contexto RoPE nativo 8.192 |

## Requisitos de hardware

- Inferencia en CPU viable: 552 MB en ONNX INT8, 56 ms a 64 tokens y 556 ms a 1.024 tokens.
- VRAM estimada en GPU: aproximadamente 1,6 GB en FP32 y menos de 1 GB en INT8, por lo que cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.).
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir muchas peticiones concurrentes; no obstante, el modelo esta optimizado para CPU.
- Despliegue: transformers, ONNX Runtime, text-embeddings-inference, vLLM (clasificacion), TGI y Ollama no soportado de forma nativa para clasificadores.
- Throughput estimado: con latencias de 56-82 ms por peticion corta en CPU, un solo nucleo puede procesar del orden de 12-18 peticiones por segundo; el rendimiento escala linealmente con nucleos y con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---:|---:|---|---|---|
| PrismGuard-Large-v2 | 395M | 8.192 | Clasificador encoder | Apache-2.0 | Optimizado para CPU, 3 clases |
| PrismGuard-Small-v2 | 140M | no disponible | Clasificador encoder | Apache-2.0 | 1.800+ idiomas, menor coste |
| PrismGuard-Multilingual-v2 | 307M | no disponible | Clasificador encoder | Apache-2.0 | 1.800+ idiomas |
| DeepSeek-V3.2 (como guardrail) | 671B MoE | no disponible | LLM generativo | no disponible | Mayor coste, menor F1 en el benchmark OOD |
| Gemma-4-31B-IT (como guardrail) | 31B | no disponible | LLM generativo | no disponible | Mayor coste, FPR mas alto |

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta evaluado y previsiblemente sera bajo.
- Es un clasificador de tres clases, no un generador: no puede explicar por que bloquea ni razonar sobre casos ambiguos.
- El umbral de decision (0,50 por defecto) debe calibrarse segun el coste relativo de falsos positivos y falsos negativos en cada despliegue.
- El F1 en BIPIA Indirect es el mas bajo del suite (0,6272), lo que sugiere margen de mejora en inyeccion indirecta muy sutil.
- Riesgo de alucinacion no aplica en sentido estricto, pero si de clasificacion erronea en ataques adversariales no representados en el corpus de entrenamiento.
- El modelo se publico con 0 descargas y 0 likes, por lo que no hay validacion independiente de terceros sobre los resultados reportados.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene revisar la licencia del backbone ModernBERT-large y de los corpus de entrenamiento.
- No sustituye a una defensa en profundidad: un atacante que conozca el modelo podria intentar evadirlo; se recomienda combinarlo con otras capas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-Large-v2
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Corpus OOD: https://huggingface.co/datasets/flintglass/PrismGuard-Hard-Corpus
- Demo interactiva en CPU: https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Modelo hermano Small-v2: https://huggingface.co/flintglass/PrismGuard-Small-v2
- Modelo hermano Multilingual-v2: https://huggingface.co/flintglass/PrismGuard-Multilingual-v2
- Coleccion del stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
