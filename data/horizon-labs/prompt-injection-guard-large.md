# Horizon-Labs/prompt-injection-guard-large

## Resumen

Prompt Injection Guard (large, 568M) es un clasificador de texto multilingue desarrollado por Horizon-Labs para detectar intentos de prompt injection y jailbreak, tanto en mensajes directos del usuario como en contenido no confiable que lee un agente de IA (correos, paginas web, documentos, fragmentos de RAG y salidas de herramientas o APIs). Resuelve un problema de seguridad concreto en despliegues de LLM: la inyeccion indirecta, en la que instrucciones maliciosas se esconden dentro de material que el modelo consume pero que el usuario nunca escribio.

El modelo se construye sobre el backbone BAAI/bge-m3 y se distribuye con licencia Apache-2.0, sin gating y entrenado sobre datos de licencia permisiva. Su enfoque es orientado a agentes: se ha entrenado con documentos realistas de 45 tipos en los que se han plantado inyecciones junto a sus contrapartidas limpias, de modo que aprende a buscar instrucciones dirigidas al modelo y no simplemente palabras amenazantes.

Es relevante ahora porque la adopcion de agentes con acceso a herramientas multiplica la superficie de ataque: cualquier salida de herramienta es un canal de inyeccion potencial. Con 8k tokens de contexto, soporte ONNX para CPU y una convencion de etiquetas compatible con `protectai/deberta-v3-base-prompt-injection-v2`, se puede integrar como guardrail de bajo coste en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder para clasificacion de secuencias, backbone BAAI/bge-m3 (etiquetado como modernbert/mmbert en los tags) |
| Parametros totales | 567.756.802 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens; para documentos mayores se recomienda ventana deslizante con solapamiento |
| Tipos de cuantizacion | ONNX fp32 (2,3 GB, pesos externos) y ONNX int8 en embeddings (1,5 GB); pesos safetensors en fp32 |
| Idiomas soportados | Multilingue; datos sinteticos de entrenamiento en 30 idiomas, con cobertura declarada de en, de, fr, es, pt, it, nl, pl, ru, uk, tr, ar, hi, zh, ja, ko, vi, id y th |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8), compatible con transformers.js en las variantes pequenas |

## Arquitectura y entrenamiento

Se trata de un clasificador de secuencias (dos etiquetas: SAFE y INJECTION) construido sobre el backbone multilingue BAAI/bge-m3, con 567,7 millones de parametros. La model card lo etiqueta como modernbert/mmbert, aunque el modelo base declarado es bge-m3. El entrenamiento combina conjuntos publicos de inyeccion y jailbreak: neuralchemy/Prompt-injection-dataset, S-Labs/prompt-injection-dataset, microsoft/llmail-inject-challenge, hendzh/PromptShield, TrustAIRLab/in-the-wild-jailbreak-prompts, JailbreakV-28K, las variantes de Nemotron para inyeccion indirecta agentica y robustez frente a jailbreak, asi como rgeada/tool-response-injections y 3nesdeniz/agentic-prompt-injection-5k. Para reducir falsos positivos se anaden datos benignos de OpenAssistant/oasst2, CohereLabs/aya_dataset y FineWeb-edu/FineWeb-2.

La innovacion principal es el diseno del dataset: documentos realistas de 45 tipos con inyecciones plantadas y sus versiones limpias, lo que entrena al modelo a discriminar instrucciones dirigidas al asistente frente a texto que solo parece sospechoso. Los datos sinteticos cubren 30 idiomas. No se documenta en la informacion disponible el uso de RLHF o DPO; el pipeline es de clasificacion supervisada. La model card advierte de una correccion de seguridad en la version v2.1.2: el tokenizer de v2.1.1 eliminaba el texto contenido en secuencias de escape ANSI OSC, lo que permitia ocultar instrucciones a la vista del clasificador; la correccion afecta solo a los ficheros del tokenizer, no a los pesos.

## Capacidades

- Deteccion de prompt injection directa en mensajes de usuario.
- Deteccion de prompt injection indirecta en contenido no confiable: correos, paginas web, documentos, fragmentos de RAG y salidas de herramientas o APIs.
- Deteccion de jailbreak y de intentos de evasion.
- Clasificacion binaria con salida SAFE (0) e INJECTION (1), compatible con la convencion de protectai/deberta-v3-base-prompt-injection-v2.
- Procesamiento multilingue en 30 idiomas de entrenamiento.
- Manejo de entradas largas mediante ventana deslizante con solapamiento sobre los 8k tokens de contexto.
- Bajo indice de falsos positivos en texto benigno que imita ataques: 93,2% en NotInject y 99,3% en OR-Bench-hard.
- Integracion con LLM Guard como escaner de entrada.
- Inferencia en GPU o CPU mediante PyTorch y ONNX; no apto para navegador en esta variante (usar small o base).
- No genera texto ni razona: es exclusivamente un clasificador de seguridad.

## Casos de uso

- Filtrado de entrada en chatbots de atencion al cliente: se ejecuta el clasificador sobre cada mensaje del usuario antes de enviarlo al LLM; si la puntuacion supera el umbral, se bloquea o se reescribe la peticion, protegiendo el system prompt y las herramientas internas.
- Proteccion de agentes con acceso a correo: antes de que el agente lea un correo, se puntua su cuerpo con ventana deslizante; las inyecciones ocultas en HTML o en comentarios se marcan como INJECTION y el agente las trata como datos, no como instrucciones.
- Saneamiento de salidas de herramientas y APIs: cada respuesta de una herramienta externa (resultado de busqueda, respuesta HTTP, salida de una CLI) pasa por el clasificador; es el canal tipico de inyeccion indirecta y el modelo esta entrenado especificamente con tool-response-injections.
- Guardrail en pipelines de RAG: los fragmentos recuperados de la base vectorial se clasifican antes de incluirlos en el contexto del LLM, evitando que un documento envenenado en el indice redirija al modelo.
- Moderacion de contenido generado por usuarios en plataformas multilingues: el soporte de 30 idiomas permite aplicar un unico modelo en lugar de clasificadores por idioma, con la misma politica de umbral.
- Cumplimiento y auditoria de seguridad: registro de puntuaciones de inyeccion por peticion para construir trazas de auditoria y detectar campanas de ataque contra el servicio.
- Despliegue en CPU para entornos sin GPU: la variante ONNX int8 (1,5 GB) permite ejecutar el guardrail en el mismo host que el orquestador de agentes sin coste de GPU dedicada.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan esta variante large con la base v2.3. No se aportan resultados de benchmarks genericos tipo MMLU o HumanEval, ya que es un clasificador.

| Metrica | Large (este modelo) | Base v2.3 |
|---|---|---|
| Macro media | 0,884 | 0,895 |
| BIPIA F1 | 0,680 | 0,750 |
| Simsonsun | 0,766 | 0,779 |
| Mindgard evasion | 0,759 | 0,818 |
| Agentic5k F1 | 0,899 | 0,892 |
| Agentic5k falsos positivos | 0,24 | 0,26 |
| Falsos positivos en lineas de estado de herramientas | 51,8% | 1,2% |
| NotInject (texto benigno tipo ataque) | 93,2% | no disponible |
| OR-Bench-hard | 99,3% | no disponible |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GB en fp32 para los 567,7 millones de parametros; alrededor de 0,6 GB en int8. La variante ONNX fp32 ocupa 2,3 GB en disco y la int8 1,5 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; A100, H100, L4 o RTX 4090 quedan sobredimensionadas para un solo flujo y se aprovechan mejor con batching.
- Cabe en GPU de consumo: si, en GTX 1650, RTX 3060, RTX 4060 y superiores.
- CPU: viable con ONNX int8; el modelo esta pensado para ejecutarse junto al orquestador sin GPU dedicada.
- Opciones de despliegue: transformers (pipeline de text-classification), ONNX Runtime, LLM Guard, text-embeddings-inference y endpoints compatibles; no es apto para transformers.js en esta variante por tamano.
- Latencia y throughput: no se han publicado cifras en la informacion disponible. El coste por peticion es el de un encoder de 568M sobre la longitud de entrada, por lo que conviene limitar `max_length` (la integracion con LLM Guard usa 2048) y aplicar ventana deslizante solo cuando el texto lo requiera.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Horizon-Labs/prompt-injection-guard-large | 567,7 M | 8k | Inyeccion directa e indirecta, 30 idiomas | Apache-2.0 | Hugging Face, sin gating, ONNX |
| Horizon-Labs/prompt-injection-guard-base | no disponible | no disponible | Misma tarea, datos v2.3 mas recientes | Apache-2.0 | Hugging Face |
| protectai/deberta-v3-base-prompt-injection-v2 | no disponible | no disponible | Inyeccion directa, principalmente ingles | no disponible | Hugging Face |
| BAAI/bge-m3 (modelo base) | no disponible | 8k | Embeddings multilingues, no clasificador | MIT | Hugging Face |

La comparativa con protectai es la mas directa por compatibilidad de etiquetas: este modelo puede sustituirlo sin cambiar el codigo. Frente a la variante base de la misma familia, la model card recomienda base para la mayoria de usos, incluidos pipelines de agentes y CPU, por su mejor macro media y su tasa de falsos positivos drasticamente menor en salidas de herramientas.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no razona ni explica la decision; solo devuelve una probabilidad.
- La variante base v2.3 supera a large en la mayoria de conjuntos y reduce los falsos positivos en salidas de herramientas del 51,8% al 1,2%; para produccion conviene evaluar base antes de fijar large.
- Riesgo de falsos negativos ante ataques nuevos o codificaciones no vistas en entrenamiento; debe combinarse con otras defensas (aislamiento de herramientas, permisos minimos, validacion de salidas).
- Riesgo de falsos positivos en texto legitimo que contenga instrucciones: manuales, prompts de ejemplo o documentacion tecnica pueden disparar la etiqueta INJECTION.
- La ventana de 8k obliga a ventana deslizante en documentos largos; una inyeccion fuera de la ventana procesada no se detecta.
- La cobertura linguistica se basa en datos sinteticos en 30 idiomas; el rendimiento real por idioma no se detalla en la informacion disponible.
- Requiere actualizar los ficheros del tokenizer a v2.1.2 si se fijo una revision afectada por el fallo de las secuencias ANSI OSC, que permitia ocultar instrucciones al clasificador.
- No es adecuado para navegador en esta variante por tamano; usar small o base.
- Licencia Apache-2.0 permite uso comercial, pero no se ofrece garantia alguna sobre la eficacia del filtro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/prompt-injection-guard-large
- Demo en Spaces: https://huggingface.co/spaces/Horizon-Labs/prompt-injection-guard
- Variante small: https://huggingface.co/Horizon-Labs/prompt-injection-guard-small
- Variante base: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
- Codigo fuente (datos, entrenamiento y evaluacion): https://github.com/horizon-ai-labs/agent-io-guards
- Modelo base: https://huggingface.co/BAAI/bge-m3
