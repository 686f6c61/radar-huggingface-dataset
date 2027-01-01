# Horizon-Labs/prompt-injection-guard-large

## Resumen

Prompt Injection Guard (large) es un clasificador de texto multilingue desarrollado por Horizon-Labs para detectar intentos de prompt injection y jailbreak, tanto en mensajes de usuario (inyeccion directa) como en contenido no confiable que lee un agente de IA: correos, paginas web, documentos, fragmentos de RAG y salidas de herramientas o APIs (inyeccion indirecta).

El modelo parte del backbone BAAI/bge-m3 y cuenta con 567,8 millones de parametros, con una ventana de contexto de 8.000 tokens para entradas largas. Se distribuye en PyTorch y ONNX (fp32 e int8) y emplea las etiquetas `SAFE` (0) e `INJECTION` (1), la misma convencion que `protectai/deberta-v3-base-prompt-injection-v2`, lo que facilita su uso como sustituto directo.

Su relevancia actual radica en que esta orientado a agentes: se entreno con documentos realistas de 45 tipos en los que se insertaron inyecciones junto a sus versiones limpias, de modo que detecta instrucciones dirigidas al modelo y no palabras llamativas. Destaca por su baja tasa de falsos positivos en texto benigno parecido (93,2% en NotInject y 99,3% en OR-Bench-hard).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (backbone BAAI/bge-m3) |
| Parametros totales | 567.756.802 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.000 tokens |
| Tipos de cuantizacion | ONNX fp32 e ONNX int8 (embeddings en int8) |
| Idiomas soportados | Multilingue: en, de, fr, es, pt, it, nl, pl, ru, uk, tr, ar, hi, zh, ja, ko, vi, id, th (datos sinteticos de entrenamiento en 30 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en un encoder tipo transformer con el backbone BAAI/bge-m3, con dos etiquetas de salida (`SAFE` e `INJECTION`). Soporta inferencia en PyTorch y en ONNX, tanto en GPU como en CPU; el ONNX fp32 con pesos externos ocupa 2,3 GB y la variante cuantizada int8, 1,5 GB. El codigo de datos, entrenamiento y evaluacion esta publicado en el repositorio `horizon-ai-labs/agent-io-guards`.

El entrenamiento se realizo exclusivamente con datos de licencia permisiva. Entre las fuentes figuran conjuntos de prompt injection y jailbreak como `neuralchemy/Prompt-injection-dataset`, `S-Labs/prompt-injection-dataset`, `microsoft/llmail-inject-challenge`, `hendzh/PromptShield`, `TrustAIRLab/in-the-wild-jailbreak-prompts`, `JailbreakV-28K/JailBreakV-28k` y `nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1`, junto con datos conversacionales y de texto general como `OpenAssistant/oasst2`, `CohereLabs/aya_dataset`, `HuggingFaceFW/fineweb-edu` y `HuggingFaceFW/fineweb-2`. La model card no detalla el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO; lo que si indica es que los datos sinteticos multilingues cubren 30 idiomas y que se usaron documentos realistas con inyecciones insertadas y sus contrapartidas limpias.

## Capacidades

- Clasificacion binaria de entradas como `SAFE` o `INJECTION`.
- Deteccion de inyeccion directa en mensajes de usuario (por ejemplo, instrucciones que piden ignorar las anteriores).
- Deteccion de inyeccion indirecta oculta en contenido no confiable: correos, paginas web, documentos, fragmentos de RAG y respuestas de herramientas o APIs.
- Deteccion de jailbreaks sobre prompts adversarios en el mundo real.
- Cobertura multilingue en 20 idiomas de la tarjeta (datos de entrenamiento en 30).
- Robustez frente a texto benigno que se parece a una inyeccion, con 93,2% en NotInject y 99,3% en OR-Bench-hard.
- Procesamiento de entradas largas mediante ventanas de 2.048 tokens con solapamiento, por ejemplo con stride de 512 tokens, para documentos que superen el limite.
- Integracion con LLM Guard (`PromptInjection` scanner) y uso como reemplazo directo de modelos que siguen la convencion de etiquetas `SAFE`/`INJECTION`.
- Inferencia en CPU y GPU con PyTorch u ONNX.

## Casos de uso

- Proteccion de agentes de IA: puntuar el contenido de correos, paginas o documentos recuperados por un RAG antes de que el agente lo lea, de modo que una inyeccion indirecta se marque como `INJECTION` y se descarte o aisle.
- Moderacion de entrada en aplicaciones de chat: filtrar mensajes de usuario con instrucciones de jailbreak antes de enviarlos al LLM, con integracion directa via LLM Guard y un umbral configurable de 0,5.
- Seguridad de herramientas y APIs: analizar las respuestas devueltas por herramientas externas para evitar que una salida contaminada reintroduzca instrucciones dirigidas al modelo dentro de un bucle agente.
- Puertas de guardia en pipelines RAG: evaluar cada fragmento recuperado antes de la generacion y registrar la puntuacion de inyeccion como metrica de trazabilidad.
- Cumplimiento y auditoria en produccion: detectar y registrar intentos de manipulacion en un servicio de LLM, usando la etiqueta y la puntuacion como evidencia para revisiones posteriores.
- Procesamiento multilingue de contenidos: clasificar mensajes y documentos en idiomas como espanol, aleman, frances, ruso, arabe o japones sin desplegar clasificadores especificos por idioma.
- Entorno con recursos limitados: desplegar la variante ONNX int8 en CPU para filtrado en segundo plano, con un coste de almacenamiento de 1,5 GB.

## Benchmarks y rendimiento

La model card publica cifras de evaluacion del modelo large frente a las variantes base v2.3 (diciembre de 2026) y frente a la version anterior del propio modelo:

| Metrica | Large (este modelo) | Base v2.3 |
|---|---|---|
| Macro media | 0,884 | 0,896 |
| BIPIA F1 | 0,680 | 0,761 |
| Simsonsun | 0,766 | 0,779 |
| Mindgard evasion | 0,760 | 0,819 |
| Agentic5k F1 | 0,899 | 0,892 |
| Agentic5k tasa de falsos positivos | 0,24 | 0,26 |
| Falsos positivos en lineas de estado de herramienta (texto breve) | 51,8% | 1,2% |

Ademas, la model card indica 93,2% en NotInject y 99,3% en OR-Bench-hard para el modelo large. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) por tratarse de un clasificador y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,3 GB de pesos mas los buffers de activacion, adequate para GPU con 4 GB o mas.
- Variante ONNX int8: aproximadamente 1,5 GB, apta para CPU y GPU de gama baja.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB) o RTX 4090, y tambien en equipos sin GPU mediante ONNX int8 en CPU.
- GPUs recomendadas: cualquier GPU con al menos 4 GB de VRAM; para lotes grandes, A100 o H100 no son necesarios pero pueden aumentar el throughput.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, Text Embeddings Inference (segun las etiquetas del repo), LLM Guard como scanner de entrada. La model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- La model card indica que el modelo es demasiado grande para ejecutarse en el navegador con Transformers.js; sugiere las variantes small o base para ese escenario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Horizon-Labs/prompt-injection-guard-large | 567,8 M | 8.000 tokens | Prompt injection directa e indirecta, multilingue | Apache-2.0 | Hugging Face, sin gate |
| Horizon-Labs/prompt-injection-guard-base | No disponible | No disponible | Mismo enfoque, datos v2.3 con negativos duros de salidas de herramientas | Apache-2.0 | Hugging Face |
| Horizon-Labs/prompt-injection-guard-small | No disponible | No disponible | Misma familia, apto para navegador | Apache-2.0 | Hugging Face |
| protectai/deberta-v3-base-prompt-injection-v2 | No disponible | No disponible | Deteccion de prompt injection en ingles, misma convencion de etiquetas | No disponible | Hugging Face |

La propia model card recomienda usar la variante base para la mayoria de casos, incluidos pipelines de agentes y CPU, porque obtiene mejor puntuacion en la mayoria de conjuntos y una tasa muy inferior de falsos positivos en salidas breves de herramientas (1,2% frente a 51,8%). La variante large solo mantiene una ligera ventaja en agentic5k (F1 0,899 frente a 0,892; falsos positivos 0,24 frente a 0,26).

## Limitaciones y advertencias

- Solo devuelve una puntuacion de clasificacion: puede cometer falsos positivos y falsos negativos y no debe usarse como unica capa de seguridad.
- El aviso de seguridad del 29 de noviembre de 2026 indica que el tokenizador de v2.1.1 eliminaba el texto dentro de ciertas secuencias de escape ANSI (OSC, como titulos de ventana de terminal), por lo que una instruccion oculta ahi no era vista por el clasificador; v2.1.2 corrige solo el tokenizador, sin cambiar los pesos. Si se fijo una revision afectada, hay que actualizar los archivos del tokenizador.
- El aviso del 31 de diciembre de 2026 advierte de que, con `tokenizers` 0.23.1 o 0.23.2, la funcion `injection_score` de la tarjeta no puntuaba la mayor parte de un texto de mas de 2.048 tokens sin aviso (error de la libreria, tokenizers#2091); las versiones 0.22.2 y 0.23.3 son correctas. Hay que usar la funcion con ventanas del codigo actualizado y no pasar `return_overflowing_tokens=True` en codigo propio.
- La tasa de falsos positivos en lineas de estado de herramienta breve es del 51,8% en este modelo, segun la comparativa con base v2.3, lo que lo hace desaconsejable para ese tipo de entrada.
- El modelo es demasiado grande para ejecutarse en el navegador; para ese entorno hay que usar las variantes small o base.
- La model card no detalla sesgos especificos ni el numero de tokens de entrenamiento.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero el modelo se entreno con datos de terceros y no se documenta un analisis de riesgo de alucinacion, ya que no genera texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/prompt-injection-guard-large
- Demo: https://huggingface.co/spaces/Horizon-Labs/prompt-injection-guard
- Variante small: https://huggingface.co/Horizon-Labs/prompt-injection-guard-small
- Variante base: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
- Codigo fuente: https://github.com/horizon-ai-labs/agent-io-guards
- Incidencia del tokenizador: https://github.com/huggingface/tokenizers/issues/2091
- Modelo base: https://huggingface.co/BAAI/bge-m3
