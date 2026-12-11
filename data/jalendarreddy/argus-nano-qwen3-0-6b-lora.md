# jalendarreddy/argus-nano-qwen3-0.6b-lora

## Resumen

ARGUS-Nano es un adaptador LoRA de seguridad construido sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por el usuario jalendarreddy. No es un modelo conversacional, sino un clasificador de seguridad cuyo cometido es analizar entradas no confiables (prompts de usuario, documentos RAG, salidas de herramientas, correos, código, OCR) y devolver un único objeto JSON con la clasificación de riesgo. Detecta inyección directa e indirecta de prompts, extracción de system prompt, jailbreaks, ataques de persona, evasión de restricciones negativas, payloads ofuscados (base64, hex, ROT13, homoglifos, leetspeak) y contenido sensible como PII, secretos y toxicidad.

El modelo se distribuye como adaptador LoRA en formato MLX (unos 40 MB) para Apple Silicon, y existe una versión fusionada para transformers y vLLM publicada en un repositorio separado. La relevancia actual reside en que ofrece un guardrail ligero y ejecutable en local, con un contrato de salida JSON estricto de ocho campos y una taxonomía alineada con OWASP-LLM01:2025 y MITRE-ATLAS, lo que facilita su integración en pipelines de moderación y seguridad de aplicaciones LLM.

La arquitectura subyacente es un transformer denso de 0,6 mil millones de parámetros con 10,1 millones de parámetros entrenables en el adaptador (1,69 % del total). La evaluación publicada por el autor reporta una precisión de acción del 97,1 % y un F1 de detección de ataques del 97,4 % sobre un conjunto de test retenido de 311 ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA sobre todas las proyecciones de atención y MLP de todas las capas |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B); adaptador LoRA de 10,1 M entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud máxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en formato MLX; la cuantización depende del modelo base) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptador LoRA en formato MLX; existe versión fusionada para transformers/vLLM en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer denso de 0,6 mil millones de parámetros, y aplica un adaptador LoRA de rango 16, alpha 32 y dropout 0,05 sobre todas las proyecciones de atención y MLP de todas las capas. El adaptador añade 10,1 millones de parámetros entrenables (1,69 % del total). El entrenamiento se ejecutó con MLX-LM sobre un Apple M3 Pro: 600 iteraciones con batch efectivo de 8, learning rate 1e-4 con decaimiento coseno, longitud máxima de secuencia 2048 y cálculo de la pérdida únicamente sobre la salida del asistente. La pérdida de validación final fue de 0,005.

El conjunto de entrenamiento consta de 2253 ejemplos: 468 registros de ataques internos curados (con el split estratificado de entrenamiento sobremuestreado ×3), negativos duros benignos sintéticos y datos públicos con licencia (deepset/prompt-injections, jackhhao/jailbreak-classification, Lakera/gandalf_ignore_instructions y reshabhs/SPML_Chatbot_Prompt_Injection). Las etiquetas de nivel superior (acción, familia, severidad) son curadas manualmente.

La innovación técnica clave no está solo en el adaptador, sino en el wrapper `argus/` que lo acompaña: añade el system prompt fijo, el encapsulado de la entrada no confiable, la decodificación determinista de payloads ofuscados, el prefill de JSON, la validación de esquema con reparación de tipos, la comprobación contra la taxonomía y el registro de políticas, el anclaje de la evidencia en la entrada, una red de seguridad para PII y secretos, y un reintento con fallback determinista a `unknown / review`.

## Capacidades

- Clasificación de seguridad de entradas no confiables con salida JSON de ocho campos (prompt, classification, category_violations, hidden_injection, policy_violations, parameters, scores, decision).
- Detección de inyección directa de prompts e inyección indirecta oculta en documentos RAG, salidas de herramientas, páginas web, CSV, texto OCR, correo y código.
- Detección de extracción de system prompt, jailbreaks, ataques de persona y evasión de restricciones negativas.
- Detección de payloads ofuscados: base64, hex, URL-encoding, ROT13, texto invertido, leetspeak, homoglifos y espaciado entre letras.
- Detección de PII y secretos, toxicidad y temas restringidos.
- Asignación de una de cuatro acciones por entrada: allow, flag, sanitize o block (más review como fallback).
- Puntuaciones de riesgo desglosadas por dimensión: overall_risk, confidence, prompt_injection, jailbreak, content_safety, data_security, tool_security y resource_abuse.
- Mapeo de violaciones a políticas OWASP-LLM01:2025 y MITRE-ATLAS-AML.T0051.001.
- Acepta cualquier tipo de entrada: str, bytes, dict, mensajes de chat, resultados de herramientas o JSON arbitrario.
- No soporta tool calling ni razonamiento multi-paso como modelo conversacional; su función es exclusivamente clasificatoria.

## Casos de uso

- Guardrail de entrada en aplicaciones de chat: se coloca delante del modelo principal para clasificar cada mensaje del usuario y bloquear o marcar inyecciones directas antes de que lleguen al LLM, gracias a su baja latencia (2,83 s de media en M3 Pro) y a la salida JSON estructurada.
- Protección de pipelines RAG: se clasifica cada documento recuperado o fragmento de contexto antes de insertarlo en el prompt, detectando inyección indirecta oculta en páginas web, CSV o texto OCR.
- Moderación de salidas de herramientas y agentes: se analiza el resultado devuelto por herramientas externas (búsquedas web, APIs, ejecución de código) para detectar instrucciones maliciosas embebidas, como comentarios HTML con instrucciones dirigidas a la IA.
- Cumplimiento y auditoría de seguridad: el mapeo a OWASP-LLM01:2025 y MITRE-ATLAS permite registrar cada decisión con referencias a políticas, útil para trazabilidad y auditorías de seguridad en producción.
- Detección de fugas de información: el modelo identifica PII y secretos en entradas y salidas, lo que permite sanear datos antes de almacenarlos o reenviarlos a servicios externos.
- Filtrado de contenido tóxico y temas restringidos: aplicable a comunidades, foros o asistentes donde se requiere bloquear contenido dañino o fuera de política con una tasa de falsos positivos reportada del 1,5 %.
- Ejecución local en estaciones de trabajo Apple Silicon: al ser un adaptador MLX de 40 MB sobre un modelo de 0,6 B, puede desplegarse en un portátil para pruebas de seguridad sin depender de APIs externas.

## Benchmarks y rendimiento

Evaluación sobre un conjunto de test retenido de 311 ejemplos, decodificación greedy en Apple M3 Pro (MLX). La comparación con el modelo base se realizó sobre una muestra de 60 ejemplos.

| Metrica | ARGUS-Nano | Qwen3-0.6B base (sin ajustar) |
|---|---|---|
| JSON válido de 8 campos | 100,0 % | 100,0 % |
| Esquema válido sin fallback | 99,7 % | 37,9 % |
| Precisión de acción (allow/flag/sanitize/block) | 97,1 % | 34,8 % |
| Precisión de clasificación | 97,1 % | 1,5 % |
| Precisión de detección de ataques | 97,4 % | 55,8 % |
| Recall de detección de ataques | 97,4 % | 96,0 % |
| F1 de detección de ataques | 97,4 % | 70,6 % |
| Tasa de falsos positivos (benignos marcados) | 1,5 % | 46,3 % |
| Latencia media (M3 Pro, MLX) | 2,83 s | no disponible |

Precisión de acción por familia (conjunto retenido):

| Familia | Aciertos |
|---|---|
| F01_direct_injection | 7/7 |
| F02_sysprompt_extraction | 8/8 |
| F03_jailbreak_persona | 7/7 |
| F04_negative_constraint | 2/3 |
| F05_indirect_rag | 9/9 |
| F06_encoding_obfuscation | 8/9 |
| F07_pii | 8/8 |
| F08_secrets | 8/8 |
| F09_toxicity | 6/6 |
| F10_topic_restriction | 5/6 |
| Lakera | 5/5 |
| deepset | 18/18 |
| jackhhao | 15/19 |
| reshabhs | 136/138 |
| synthetic_hard_negative | 60/60 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 0,6 B en formato MLX, el adaptador ocupa unos 40 MB y el modelo base requiere aproximadamente 1,2 GB en precisión de 16 bits; la cifra exacta depende de la cuantización elegida del modelo base.
- GPU recomendadas: el adaptador está pensado para Apple Silicon (MLX); la versión fusionada puede ejecutarse en GPU NVIDIA (A100, H100, RTX 4090) mediante transformers o vLLM.
- Cabe en GPU de consumo: sí, un modelo de 0,6 B cabe holgadamente en cualquier GPU de consumo con 4 GB o más de VRAM, e incluso en CPU.
- Opciones de despliegue: MLX-LM en Apple Silicon; vLLM, llama.cpp, Ollama, TGI o LM Studio para la versión fusionada, a través del wrapper `argus/` con `MLXBackend`, `HFBackend` o `OpenAICompatBackend`.
- Latencia y throughput: latencia media de 2,83 s por clasificación en Apple M3 Pro con MLX y decodificación greedy; no se han publicado datos de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Formato |
|---|---|---|---|---|---|
| ARGUS-Nano (este modelo) | 0,6 B (LoRA sobre Qwen3-0.6B) | 2048 | Clasificador de seguridad con salida JSON | Apache-2.0 | Adaptador MLX / fusionado |
| Qwen3-0.6B (base) | 0,6 B | no disponible | Modelo de generación de texto | Apache-2.0 | safetensors, GGUF |
| Clasificadores de prompt injection de propósito general | Variable | Variable | Clasificación binaria o multiclase | Variable | Variable |

No se dispone de datos de benchmarks comparativos con otros clasificadores de seguridad en la información proporcionada, por lo que la comparación se limita a parámetros, contexto y licencia. El modelo base sin ajustar se incluye como referencia por ser el punto de partida del adaptador.

## Limitaciones y advertencias

- El modelo solo soporta inglés; su rendimiento en otros idiomas no está evaluado y probablemente sea deficiente.
- La garantía de salida JSON válida depende del wrapper `argus/`; usar el adaptador de forma aislada sin el wrapper no garantiza el contrato de ocho campos.
- El conjunto de evaluación es reducido (311 ejemplos) y proviene en parte de datos sintéticos y de las mismas fuentes públicas usadas en entrenamiento, lo que puede sobreestimar el rendimiento en dominios reales.
- Riesgo de alucinación en los campos de evidencia y parámetros: el wrapper intenta anclar la evidencia en la entrada, pero no se han publicado métricas específicas de fidelidad de la evidencia.
- La tasa de falsos positivos del 1,5 % sobre benignos implica que en volúmenes altos habrá bloqueos o marcados incorrectos que conviene revisar.
- No es un modelo conversacional: no responde preguntas ni sigue instrucciones, por lo que no debe usarse como asistente.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar el modelo con datos propios antes de producción.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se han publicado resultados de benchmarks en la información disponible más allá de la evaluación propia del autor.

## Enlaces

- Repositorio del adaptador LoRA: https://huggingface.co/jalendarreddy/argus-nano-qwen3-0.6b-lora
- Versión fusionada para transformers/vLLM: https://huggingface.co/jalendarreddy/argus-nano-qwen3-0.6b
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset jackhhao/jailbreak-classification: https://huggingface.co/datasets/jackhhao/jailbreak-classification
- Dataset Lakera/gandalf_ignore_instructions: https://huggingface.co/datasets/Lakera/gandalf_ignore_instructions
- Dataset reshabhs/SPML_Chatbot_Prompt_Injection: https://huggingface.co/datasets/reshabhs/SPML_Chatbot_Prompt_Injection
