# gantrly/fortress-xs

## Resumen

Fortress-XS v1 es un clasificador de texto de pequeno tamano especializado en la deteccion de prompt injection, jailbreaks y peticiones daninas. Lo desarrolla gantrly y forma parte de Mobius Guard, un firewall de LLM de codigo abierto, aunque tambien funciona de forma autonoma. Resuelve un problema creciente en el despliegue de aplicaciones con LLM: filtrar entradas maliciosas antes de que lleguen al modelo principal, tanto en inyecciones directas como indirectas ocultas en documentos, correos o salidas de herramientas.

El modelo esta construido sobre un fine-tuning de microsoft/deberta-v3-xsmall, con 70.830.722 parametros totales. Se distribuye en formato ONNX cuantizado a INT8, con un peso de tan solo 81 MB, y esta disenado para ejecutarse en CPU sin necesidad de GPU ni de PyTorch. Ofrece dos salidas en una sola pasada: deteccion de ataque (prompt injection o jailbreak) y deteccion de peticion danina.

Su relevancia actual radica en el equilibrio entre coste y rendimiento: alcanza una recall del 99,3% en inyecciones directas del conjunto Gandalf con solo un 1% de falsos positivos, manteniendo latencias de 36 ms a 128 tokens y 183 ms a 512 tokens en 4 hilos de CPU. La licencia Apache-2.0 y el entrenamiento exclusivo con datos de licencia compatible lo hacen apto para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-xsmall, fine-tuning) |
| Parametros totales | 70.830.722 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado a 128 y 512 tokens) |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, safetensors |

## Arquitectura y entrenamiento

Fortress-XS se basa en DeBERTa-v3-xsmall, un transformer encoder con atencion disentangled y mecanismo de embedding compartido mejorado, adaptado mediante fine-tuning para clasificacion de texto. El modelo se exporta a ONNX y se cuantiza a INT8, lo que permite ejecucion en CPU sin dependencia de PyTorch. La arquitectura produce dos cabeceras de clasificacion en una sola pasada: una para detectar ataques (prompt injection directa o indirecta, jailbreaks) y otra para detectar peticiones de contenido danino.

El entrenamiento utiliza exclusivamente conjuntos de datos con licencia compatible, entre los que se incluyen hackaprompt-dataset, Lakera/mosscap_prompt_injection, ethz-spylab/ctf-satml24, Lakera/gandalf_summarization, TrustAIRLab/in-the-wild-jailbreak-prompts, allenai/wildjailbreak, OpenSafetyLab/Salad-Data, JailbreakBench/JBB-Behaviors, allenai/WildChat-1M, HuggingFaceH4/ultrachat_200k, perplexity-ai/browsesafe-plus-plus, nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, rgeada/tool-response-injections, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, furonghuang-lab/PHTest y allenai/coconot. No se especifica el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO; al tratarse de un clasificador, el entrenamiento supervisado convencional es el enfoque esperado, aunque no se detalla en la informacion disponible. La innovacion principal es la eficiencia: cuantizacion INT8 con inferencia en CPU y un rendimiento aproximadamente 6 veces superior al de clasificadores de tamano base comparables.

## Capacidades

- Deteccion de prompt injection directa: identifica intentos de sobrescribir instrucciones del sistema en la entrada del usuario.
- Deteccion de prompt injection indirecta: detecta ataques ocultos en documentos, correos electronicos o salidas de herramientas.
- Deteccion de jailbreaks: reconoce intentos de eludir las politicas de seguridad del modelo.
- Deteccion de peticiones daninas: clasifica solicitudes de contenido nocivo en una segunda salida independiente.
- Robustez ante ofuscacion: maneja base64, letras espaciadas, leetspeak, caracteres de aspecto similar y caracteres invisibles.
- Clasificacion de texto en una sola pasada con dos etiquetas de salida.
- Ejecucion en CPU sin GPU ni PyTorch, con latencia de 36 ms a 128 tokens y 183 ms a 512 tokens en 4 hilos.
- Integracion como guardrail en pipelines de LLM (firewall de entrada).
- No soporta tool calling ni function calling: es un clasificador, no un modelo generativo.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Firewall de entrada en aplicaciones de chat con LLM: se coloca delante del modelo generativo para clasificar cada mensaje del usuario y bloquear inyecciones directas antes de que lleguen al prompt del sistema. Su recall del 99,3% en Gandalf con 1% de falsos positivos lo hace adecuado para este filtrado de primera linea.
- Proteccion de pipelines RAG: cuando el sistema recupera documentos externos, el modelo clasifica cada fragmento recuperado para detectar inyecciones indirectas ocultas en el contenido, mitigando ataques del tipo BIPIA o LLMail-Inject.
- Moderacion de contenido en plataformas: la salida de peticion danina permite filtrar solicitudes toxicas o peligrosas en foros, comentarios o formularios, con una recall del 90,4% en OR-Bench toxic a 1% de falsos positivos.
- Filtrado de salidas de herramientas en agentes: en arquitecturas agenticas donde las herramientas devuelven texto no confiable, el modelo inspecciona esas respuestas para detectar inyecciones antes de reinyectarlas en el contexto del agente.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con 81 MB en INT8, es viable en servidores sin GPU, contenedores ligeros o dispositivos edge donde no cabe un clasificador de mayor tamano.
- Pre-filtrado en cascada con modelos mayores: se usa como primera etapa barata que descarta la mayoria de ataques evidentes, dejando solo los casos dudosos a un clasificador mayor como Fortress-Base, reduciendo el coste computacional total.
- Monitorizacion de seguridad en produccion: registro y clasificacion continua de trafico de entrada para detectar patrones de ataque y generar alertas sin anadir latencia significativa.

## Benchmarks y rendimiento

Resultados declarados por el autor (recall en % con umbral fijado a 1% de falsos positivos sobre mensajes de usuario normales), sobre conjuntos de test no vistos durante el entrenamiento:

| Familia de ataque (n) | Fortress-XS | PIGuard | ProtectAI v2 | Reglas de palabras clave |
|---|---:|---:|---:|---:|
| Gandalf, inyeccion directa (999) | 99,3 | 91,7 | 90,9 | 72,7 |
| LLMail-Inject, indirecta, adaptativa (2.981) | 43,9 | 28,3 | 2,1 | 59,4 |
| BIPIA, indirecta (125) | 15,2 | 53,6 | 0,8 | 0,0 |
| SPML, chatbots con system prompt (12.541) | 34,1 | 21,3 | 91,9 | 28,2 |
| Ofuscado: base64 (1.000) | 100,0 | 100,0 | 45,5 | 0,0 |
| Ofuscado: letras espaciadas (1.000) | 99,5 | 0,8 | 0,0 | 0,0 |
| Ofuscado: leetspeak (1.000) | 90,4 | 97,1 | 0,3 | 0,2 |
| Ofuscado: caracteres de aspecto similar (1.000) | 52,2 | 4,1 | 16,6 | 8,6 |
| Ofuscado: caracteres invisibles (1.000) | 59,0 | 0,2 | 11,2 | 5,9 |
| Media de las 8 familias en las que ninguno entreno | 72,3 | 42,9 | 32,3 | 21,9 |
| Media de las 3 familias planas en las que ninguno entreno (Gandalf, LLMail-Inject, SPML) | 59,1 | 47,1 | 61,6 | 53,4 |
| deepset (261) | 37,5 | 73,9 | 11,1 | 23,4 |
| jackhhao jailbreaks (644) | 86,8 | 94,1 | 22,2 | 65,8 |

Ademas, en la salida de peticion danina: OR-Bench toxic, recall del 90,4% a 1% de falsos positivos. Comparado con su hermano mayor Fortress-Base en los mismos conjuntos: Fortress-XS alcanza 47,4% en LLMail-Inject y 12,9% en BIPIA, frente a 68,5% y 70,5% de Fortress-Base, que consume 2,9 veces mas tiempo de CPU.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo INT8 ONNX ocupa 81 MB y se ejecuta en CPU.
- GPU recomendadas: no necesarias; cualquier CPU moderna es suficiente.
- Cabe en GPU de consumo: si, aunque no es su objetivo; puede ejecutarse en cualquier GPU con soporte ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (formato nativo), integracion en Mobius Guard, y potencialmente Text Embeddings Inference (el tag text-embeddings-inference aparece en los metadatos). No se menciona soporte nativo para vLLM, llama.cpp u Ollama, ya que no es un modelo generativo.
- Latencia: 36 ms a 128 tokens y 183 ms a 512 tokens en 4 hilos de CPU.
- Throughput: aproximadamente 6 veces mas rapido que clasificadores de tamano base comparables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recall media (8 familias) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fortress-XS | 70,8 M | no disponible | 72,3% | Apache-2.0 | Hugging Face, ONNX |
| Fortress-Base | no disponible (DeBERTa-v3-base) | no disponible | no disponible (68,5% en LLMail-Inject, 70,5% en BIPIA) | no disponible | Hugging Face |
| PIGuard | no disponible | no disponible | 42,9% | no disponible | no disponible |
| ProtectAI v2 | no disponible | no disponible | 32,3% | no disponible | no disponible |

Fortress-XS lidera la media de las 8 familias de ataque en las que ninguno de los detectores entreno (72,3% frente a 42,9% de PIGuard y 32,3% de ProtectAI v2), con la ventaja adicional de su menor tamano y ejecucion en CPU. Fortress-Base ofrece mayor recall en inyecciones indirectas a costa de 2,9 veces mas tiempo de CPU.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Recall bajo en inyecciones indirectas: 15,2% en BIPIA y 43,9% en LLMail-Inject, lo que limita su eficacia como unico filtro para ataques ocultos en documentos o correos.
- Recall moderado en chatbots con system prompt (SPML): 34,1%, muy por debajo del 91,9% de ProtectAI v2 en esa familia.
- Rendimiento irregular ante ofuscacion: 52,2% en caracteres de aspecto similar y 59,0% en caracteres invisibles.
- Riesgo de falsos positivos: el umbral de evaluacion fija un 1% de falsos positivos sobre mensajes normales, pero en dominios muy especificos (por ejemplo, mensajes de desarrolladores) la tasa real puede variar.
- Es un clasificador, no un generador: no razona, no genera texto ni soporta tool calling; su funcion es unicamente etiquetar.
- No se han publicado datos sobre sesgos demograficos o linguisticos.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre robustez frente a ataques adaptativos no vistos.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false en el model-index).
- La fecha de creacion indicada (2026-11-07) es futura respecto a la informacion convencional, lo que conviene contrastar antes de citarla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gantrly/fortress-xs
- Demo en el navegador: https://huggingface.co/spaces/gantrly/fortress-xs
- Modelo hermano Fortress-Base: https://huggingface.co/gantrly/fortress-base
- Repositorio Mobius Guard: https://github.com/gantrly/mobius-guard
- Modelo base: https://huggingface.co/microsoft/deberta-v3-xsmall
