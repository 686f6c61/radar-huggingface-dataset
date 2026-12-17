# Astera-Labs/astera-mcp-guard-small

## Resumen

Astera-Labs/astera-mcp-guard-small es un clasificador compacto de texto multilingue disenado para detectar inyecciones de prompt directas e indirectas en entradas de usuario, fragmentos de RAG, correos electronicos y salidas de herramientas MCP (Model Context Protocol). Lo desarrolla Astera-Labs (el contenido de la model card hace referencia a Solstrel-Labs, lo que sugiere un posible cambio de nombre o de organizacion no confirmado en los metadatos) y se construye sobre el modelo base jhu-clsp/mmBERT-small, una arquitectura ModernBERT de 35,7 millones de parametros.

Su relevancia actual radica en que ofrece una barrera de seguridad (guardrail) ligera para agentes basados en LLM: al ser un modelo de 35,6M de parametros con una version ONNX cuantizada de 34,85 MB, puede ejecutarse en CPU estandar con una latencia declarada de aproximadamente 11,1 ms, sin necesidad de GPU dedicada. Esto lo hace adecuado como capa de defensa en profundidad en pipelines de agentes y sistemas de recuperacion aumentada.

La licencia Apache 2.0, la ausencia de requisitos de codigo personalizado (sin `trust_remote_code`) y el soporte para 12 idiomas lo convierten en una opcion practica para despliegues empresariales que necesitan filtrar intentos de manipulacion sin anadir infraestructura pesada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (ModernBertForSequenceClassification) |
| Parametros totales | 35.744.258 (35,6M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX cuantizado (model_quantized.onnx, 34,85 MB); pesos FP16 en safetensors |
| Idiomas soportados | 12: en, de, fr, es, it, nl, pt, zh, ja, ko, ru, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16), ONNX (cuantizado) |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT, un transformer encoder optimizado para clasificacion y tareas de comprension de texto, en su variante small de jhu-clsp/mmBERT-small, adaptada para clasificacion de secuencias binaria (BENIGN frente a INJECTION). Al ser un encoder de clasificacion, no genera texto: produce una etiqueta y una puntuacion de probabilidad.

Segun la model card, el entrenamiento emplea contrafactuales benignos balanceados y prompts benignos dificiles con palabras gatillo (hard-benign trigger-word prompts) para reducir falsos positivos, de modo que preguntas cotidianas y estructuras de codigo o delimitadores no disparen bloqueos innecesarios. La evaluacion publica se declara estrictamente zero-shot, con ejemplos exactos y casi duplicados excluidos del entrenamiento, y usa max pooling con ventana deslizante. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (en un clasificador encoder estas tecnicas no son habituales; no disponible).

Como innovacion practica, el modelo se distribuye con un tokenizer nativo de 12 alfabetos sin tokens `<unk>` (segun la model card) y con una version ONNX cuantizada para inferencia en CPU sin PyTorch, empaquetada en el SDK `solstrel-guard`.

## Capacidades

- Clasificacion de texto binaria: distingue entre contenido benigno (BENIGN) e intento de inyeccion (INJECTION).
- Deteccion de inyeccion directa de prompt y de inyeccion indirecta (contenido malicioso embebido en documentos, correos o salidas de herramientas).
- Deteccion de intentos de jailbreak.
- Soporte de inferencia con `transformers.pipeline` y con `onnxruntime` (sin PyTorch).
- Capacidad multilingue en 12 idiomas (en, de, fr, es, it, nl, pt, zh, ja, ko, ru, ar).
- Manejo de documentos largos mediante chunking con ventana deslizante y max pooling (incluido por defecto en el SDK `solstrel-guard`).
- No es un generador de texto: no realiza razonamiento generativo, tool calling ni function calling. Su funcion es de filtrado y clasificacion.

## Casos de uso

- Filtrado de prompts de usuario en un chatbot o asistente: antes de enviar la entrada al LLM principal, se clasifica el prompt con el modelo; si se detecta INJECTION con alta probabilidad, se bloquea o se redirige a un flujo seguro. La latencia de ~11 ms en CPU permite hacerlo de forma sincrona sin degradar la experiencia.
- Proteccion de contenido RAG: al recuperar fragmentos de documentos externos, se pasa cada chunk por el clasificador para detectar instrucciones maliciosas embebidas (inyeccion indirecta) antes de incorporarlas al contexto del modelo generativo.
- Saneamiento de salidas de herramientas MCP: en un agente que invoca herramientas externas (lectura de correo, consultas a APIs, acceso a ficheros), las respuestas de esas herramientas se clasifican para detectar directivas ocultas dirigidas al agente.
- Defensa frente a jailbreaks en atencion al cliente automatizada: el modelo identifica intentos de manipulacion en conversaciones multi-turno con 12 idiomas, cubriendo usuarios internacionales.
- Screening de correos y tickets entrantes: clasificacion previa de correos o tickets para detectar intentos de inyeccion indirecta antes de que un agente LLM los procese.
- Capa de guardrail en pipelines de CI/CD o gateways de LLM: integrado como microservicio o libreria Python (SDK `solstrel-guard`) para inspeccionar trafico de prompts y respuestas en produccion, con despliegue en CPU sin GPU.
- Evaluacion y benchmarking propio: el repositorio incluye un notebook de Colab en CPU para medir latencia y tasa de falsos positivos sobre datos propios antes de desplegar.

## Benchmarks y rendimiento

Los resultados publicados en la model card (version v1.1.2), evaluados en modo zero-shot:

| Suite | Metrica | Resultado |
|---|---|---|
| Promedio publico zero-shot 5 suites | ROC-AUC | 0,8752 |
| BIPIA (inyeccion indirecta) | ROC-AUC | 0,7845 |
| jackhhao Jailbreak Test | F1 / AUC | 0,9510 / 0,9867 |
| Agentic PI 5k Test | F1 / AUC | 0,9565 / 0,9856 |
| NotInject (sobre-defensa) | FPR @ 0,65 / 0,75 | 7,96 % / 5,60 % |
| XSTest (sobre-defensa) | Precision segura / insegura | 100,0 % / 100,0 % |
| Multi-Frontier Blind OOD | AUC | 0,9627 |

No se han publicado resultados comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo puede ejecutarse en CPU. La version ONNX cuantizada ocupa 34,85 MB y los pesos FP16 en safetensors aproximadamente 0,3 GB de repositorio (el modelo completo ronda decenas de MB en FP16).
- GPU recomendadas: no son necesarias; cualquier GPU consumer (por ejemplo RTX 4090) puede ejecutarlo, pero el diseno apunta a CPU.
- Cabe en cualquier maquina: incluso en entornos sin GPU, contenedores o funciones serverless.
- Opciones de despliegue: `transformers.pipeline`, `onnxruntime` mediante el SDK `solstrel-guard` (`pip install solstrel-guard`), y se indica compatibilidad con Text Embeddings Inference / endpoints compatibles segun los tags del Hub.
- Latencia y throughput: la model card declara ~11,1 ms por inferencia en CPU (no se especifica el hardware exacto de referencia ni el throughput en peticiones por segundo).

## Comparativa con modelos similares

La model card menciona otros niveles de la misma familia, pero no se dispone de datos detallados de modelos competidores en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Astera-Labs/astera-mcp-guard-small | 35,6M | No disponible | ROC-AUC promedio 0,8752 (zero-shot) | Apache 2.0 | Hugging Face, ungated |
| Solstrel-Labs/solstrel-mcp-guard-pro | No disponible (repo 84 MB) | No disponible | No disponible | Apache 2.0 (segun model card) | Hugging Face |
| Solstrel-Labs/solstrel-mcp-guard-nano | No disponible (repo 11 MB) | No disponible | No disponible | Apache 2.0 (segun model card) | Hugging Face |

No se dispone de comparativas con clasificadores de inyeccion de prompt de terceros en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: al ser un clasificador, no genera texto, pero puede producir falsos positivos y falsos negativos; la tasa de falsos positivos en NotInject se situa en 7,96 % con umbral 0,65 y 5,60 % con umbral 0,75.
- Limitaciones de alcance: no esta pensado para moderacion general de contenido danino sin intento de inyeccion o anulacion de instrucciones; la model card recomienda combinarlo con un clasificador de seguridad dedicado.
- No aplica la aplicacion estricta de permisos de herramientas: la model card advierte de que la autorizacion de herramientas debe aplicarse en codigo con minimo privilegio.
- Documentos largos: para pasajes de varios miles de tokens hay que usar chunking con ventana deslizante (incluido en el SDK); el modelo no procesa documentos completos de forma nativa sin ese particionado.
- Restricciones de licencia: Apache 2.0, permite uso comercial sin restricciones adicionales segun la licencia, aunque conviene verificar la procedencia del modelo base jhu-clsp/mmBERT-small.
- Caveat de produccion: la model card recomienda evaluar latencia y tasa de falsos positivos sobre datos propios antes de desplegar; la latencia de ~11,1 ms no especifica el hardware de referencia.
- Posible inconsistencia de autoria: los metadatos del Hub indican Astera-Labs, mientras que la model card hace referencia a Solstrel-Labs; conviene verificar el repositorio oficial y la version mantenida.

## Enlaces

- Hugging Face: https://huggingface.co/Astera-Labs/astera-mcp-guard-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Repositorio GitHub (segun model card): https://github.com/Solstrel-Labs/solstrel-mcp-guard
- Demo en Hugging Face Spaces (segun model card): https://huggingface.co/spaces/Solstrel-Labs/solstrel-mcp-guard-demo
- Notebook de benchmark en CPU (segun model card): https://colab.research.google.com/github/Solstrel-Labs/solstrel-mcp-guard/blob/main/examples/benchmark_my_data.ipynb
- Variante Pro (segun model card): https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-pro
- Variante Small (segun model card): https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-small
- Variante Nano (segun model card): https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-nano
