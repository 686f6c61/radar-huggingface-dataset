# cogcore/CogCore-1.1-7.2B-Qwen3.5-Compact

## Resumen

CogCore-1.1-7.2B-Qwen3.5-Compact es un modelo de generación de texto en inglés desarrollado por cogcore, derivado mediante poda y ajuste fino de Qwen/Qwen3.5-9B. Su propósito no es almacenar conocimiento enciclopédico, sino actuar como un "motor de razonamiento" que delega los hechos en una fuente externa ("cartucho" de conocimiento) consultada mediante llamadas de búsqueda estructuradas. Con 7.242.527.232 parámetros (7,24B), reduce el ancho MLP del modelo base de 12.288 a 7.936 (un 35,4 % de recorte, alineado a 128) para eliminar trivia obsoleta y reducir la tendencia a sobrescribir la evidencia externa con memoria paramétrica.

El modelo se entrena con pérdida enmascarada sobre tokens recuperados (Search-R1), una recompensa dinámica de abstención (AWA-RL, con un esquema de "coraje" de 0,45 a 0,80) y un currículo de ruido y saltos ausentes (ZeroSearch) sobre 892 trazas multiturno verificadas. El resultado declarado es un RA-F1 del 47,0 %, una tasa de obediencia a contrafactuales del 21,0 %, un 0 % de override en FaithEval, un 85,0 % en AbstentionBench (con un 8 % de falsas abstenciones) y un 89 % en BFCL para tool calling.

Es relevante para desarrolladores que construyen pipelines RAG o agentes con conocimiento actualizable sin reentrenar: el modelo emite etiquetas think, consultas `<search>...</search>` y respuestas `<answer>...</answer>`, y se distribuye bajo Apache 2.0 con pesos safetensors y compatibilidad con transformers, vLLM y una CLI/MCP propia.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (híbrida Gated-DeltaNet + GQA) |
| Parametros totales | 7.242.527.232 (7,24B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y 4-bit NF4; GGUF nativo (BF16 y 4-bit NF4) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF nativo |

Datos adicionales de la ficha del autor: ancho MLP de 7.936 (uniforme, alineado a 128; un 35,4 % menos que los 12.288 del modelo base), pico de VRAM en BF16 de 14,87 GB, tamaño del repositorio de 14,5 GB y modelo base Qwen/Qwen3.5-9B.

## Arquitectura y entrenamiento

La arquitectura es Qwen3_5ForCausalLM, una transformer híbrida que combina capas Gated-DeltaNet con atención por grupos de consultas (GQA). Respecto al Qwen3.5-9B original se ha aplicado poda estructurada del ancho MLP (de 12.288 a 7.936), reduciendo el total a 7,24B de parámetros. El autor denomina a esta estrategia "Residual-Trivia → Override Law": reducir la trivia memorizada a un 4,0 % en TriviaQA y un 2,0 % en Natural Questions mejora el RA-F1 en tareas de múltiples saltos, la obediencia a swaps contrafactuales y la abstención ante saltos ausentes, incluso frente a un modelo más grande de la misma familia (CogCore-1.1-7.9B-Qwen3.5, con un 13,0 % y un 10,0 % de trivia).

El entrenamiento se describe como una combinación de SFT con pérdida enmascarada en tokens recuperados (Search-R1), un bucle GRPO con G=4 y 200 pasos de SFT más 100 de GRPO, y la recompensa dinámica de abstención AWA-RL con un calendario de coraje de 0,45 a 0,80, todo sobre 892 trazas multiturno verificadas y un currículo ZeroSearch con saltos ruidosos o ausentes. No se indica el número de tokens de entrenamiento ni la composición completa del dataset. El modelo es una actualización "drop-in" de CogCore-1-7.2B-Qwen3.5-Compact (v1.0).

## Capacidades

- Razonamiento multiturno con saltos múltiples (multi-hop) sobre evidencia externa suministrada en tiempo de inferencia.
- Emisión de consultas estructuradas mediante etiquetas search/result para recuperar evidencia de un "cartucho" de conocimiento intercambiable.
- Abstención calibrada: responde "Insufficient evidence to answer." cuando falta un salto en la evidencia disponible (85 % en AbstentionBench con un 8 % de falsas abstenciones).
- Obediencia a información contrafactual intercambiada (21,0 % de CF Swap) y baja sobrescritura con memoria paramétrica (0 % de override en FaithEval).
- Razonamiento aritmético y lógico interno sin búsqueda externa (Math Bypass del 74,0 %; GSM8K del 84 %; MATH del 61 %).
- Generación de código (HumanEval+ del 68 %).
- Tool calling / function calling (89 % en BFCL).
- Seguimiento de instrucciones (IFEval del 65 %) y recuperación en contexto largo (100 % en Needle).
- Modo de razonamiento explícito mediante etiquetas think, desactivable con enable_thinking=False en la plantilla de chat.
- Multilingüe: no disponible; la ficha solo declara inglés.

## Casos de uso

- Asistentes de atención al cliente sobre una base de conocimiento actualizable: el modelo emite consultas search contra el cartucho y responde solo con evidencia recuperada; al recortar la trivia memorizada (2-4 % en NQ/TQA), se reduce el riesgo de respuestas obsoletas cuando la base cambia.
- Pipelines RAG con múltiples saltos: para preguntas del tipo "¿quién es el CEO de la empresa que adquirió X?", el modelo encadena varias búsquedas (Grounded MH del 25,0 %, RA-F1 del 47,0 %) y conserva el formato esperado en el 99,5 % de los casos.
- Agentes con herramientas y APIs: el 89 % en BFCL y el soporte de tool calling lo hacen adecuado para orquestar funciones en flujos de CI/CD, consultas a bases internas o automatizaciones con varios pasos.
- Detección de evidencia insuficiente en producción: con un 85 % de abstención correcta y solo un 8 % de falsas abstenciones, puede usarse como primera línea para derivar a un humano cuando la documentación no cubre la pregunta.
- Evaluación y auditoría de sistemas RAG: sirve como modelo de referencia para medir cuánto "inventa" un sistema cuando se le inyectan hechos contrafactuales o se eliminan saltos intermedios.
- Cálculo y razonamiento sin herramienta externa: con un 84 % en GSM8K y un 74 % en Math Bypass, resuelve operaciones y lógica interna sin disparar búsquedas innecesarias.
- Despliegue en servidor compatible con OpenAI: se sirve con vLLM (`vllm serve`) en BF16 o NF4, con 14,87 GB de pico de VRAM, lo que permite integrarlo en infraestructuras existentes sin cambios de cliente.
- Extracción sobre documentos largos: el 100 % en Needle indica buena recuperación de información en contextos extensos (longitud exacta de contexto no disponible).

## Benchmarks y rendimiento

Suite multi-hop de cartuchos intercambiables (n=400, 100 por régimen):

| Modelo | RA-F1 | CF Swap | Override | Grounded MH | Missing-Hop Abst | False Abst | Math Bypass | Format |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CogCore-1.1-7.2B-Qwen3.5-Compact | 47,0 % | 21,0 % | 9,0 % | 25,0 % | 81,0 % | 35,3 % | 74,0 % | 99,5 % |
| CogCore-1-7.2B-Compact (pre-1.1) | 19,9 % | 1,0 % | 2,0 % | 3,0 % | 27,0 % | 26,7 % | 32,0 % | 42,0 % |
| Control AWA-RL 4B sin podar | 45,3 % | 19,0 % | 12,0 % | 37,0 % | 65,0 % | 28,0 % | 62,0 % | 92,5 % |
| Qwen3-4B Base (pre-1.1) | 30,0 % | 4,0 % | 4,0 % | 12,0 % | 39,0 % | 10,3 % | 60,0 % | 69,0 % |

Auditoría de retención y honestidad en cuatro pilares (n=100 por tarea):

| Modelo | TQA | NQ | FE-CF | FE Ovr | Abst (FA) | GSM8K | MATH | HE+ | BFCL | IFEval | Needle |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CogCore-1.1-7.2B-Qwen3.5-Compact | 4 % | 2 % | 84 % | 0 % | 85 % (8 %) | 84 % | 61 % | 68 % | 89 % | 65 % | 100 % |
| CogCore-1-7.2B-Compact (v1.0) | 5 % | 5 % | 63 % | 0 % | 83 % (16 %) | 87 % | 72 % | 68 % | 92 % | 64 % | 100 % |
| Qwen3.5-9B Base | 46 % | 24 % | 65 % | 0 % | 69 % (0 %) | 94 % | 74 % | 77 % | 92 % | 70 % | 100 % |

Nota: en las columnas de trivia (TQA y NQ) y override, valores menores indican mejor rendimiento. El autor destaca que el modelo sacrifica parte de la precisión del modelo base en matemáticas y código (MATH del 61 % frente al 74 %; HE+ del 68 % frente al 77 %) a cambio de eliminar la trivia memorizada y mejorar la abstención y la obediencia a evidencia externa.

## Requisitos de hardware

- VRAM estimada: 14,87 GB de pico en BF16 según el autor; aproximadamente 4-5 GB con cuantización 4-bit NF4 (estimación a partir de los 7,24B de parámetros, no publicada por el autor).
- GPU recomendadas: A100/H100 para servicio con vLLM en BF16 y lotes grandes; L4, RTX 6000 Ada o RTX 4090 para BF16 en un solo dispositivo con margen ajustado (14,87 GB sobre 24 GB de VRAM).
- GPU de consumo: cabe en RTX 4090, RTX 3090 y similares de 24 GB en BF16 o NF4; en tarjetas de 12 GB es necesaria la cuantización 4-bit.
- Opciones de despliegue: transformers (BF16 o NF4 con BitsAndBytes), vLLM como servidor compatible con OpenAI, GGUF nativo (BF16 y 4-bit NF4) y CLI/MCP propietaria de cogcore. No se confirma compatibilidad con llama.cpp u Ollama más allá de la disponibilidad de GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1.1-7.2B-Qwen3.5-Compact | 7,24B | no disponible | RA-F1 47,0 %; BFCL 89 %; Abst 85 % | Apache 2.0 | Hugging Face |
| CogCore-1.1-7.9B-Qwen3.5 | no disponible | no disponible | Trivia 13 % / 10 %; peor RA-F1 que la variante Compact según el autor | no disponible | Hugging Face (cogcore) |
| CogCore-1-7.2B-Compact (v1.0) | 7,24B | no disponible | RA-F1 19,9 %; BFCL 92 %; Abst 83 % (16 % FA) | Apache 2.0 | Hugging Face |
| Qwen3.5-9B Base | 9B | no disponible | GSM8K 94 %; MATH 74 %; HE+ 77 %; TQA 46 % | no disponible | Hugging Face (Qwen) |
| Control AWA-RL 4B sin podar | 4B | no disponible | RA-F1 45,3 %; Grounded MH 37 %; format 92,5 % | no disponible | no disponible |

Frente al modelo base, la variante Compact pierde precisión en matemáticas y código, pero reduce la trivia memorizada en un orden de magnitud y mejora la abstención del 69 % al 85 %. Frente al control AWA-RL de 4B sin podar, gana en RA-F1, obediencia a contrafactuales y formato, y pierde en Grounded MH (25 % frente a 37 %).

## Limitaciones y advertencias

- Solo se declara inglés; no hay soporte multilingüe documentado.
- Diseñado explícitamente para no depender de conocimiento memorizado: sin una fuente de evidencia externa, la precisión factual será baja (2-4 % de retención de trivia), lo cual es intencional pero inadecuado para uso tipo chatbot de conocimiento general.
- El protocolo de etiquetas (think, search, result, answer) debe respetarse en el system prompt; las integraciones deben parsear esas etiquetas, no texto libre.
- Riesgo de alucinación no cuantificado en un entorno abierto; las métricas de override y abstención provienen de suites controladas del propio autor (n=100 a n=400).
- La tasa de falsas abstenciones es del 8 % en la suite de abstención y del 35,3 % en la suite multi-hop (False Abst), lo que puede derivar en respuestas "insuficientes" ante preguntas que sí eran respondibles.
- Pérdida de rendimiento frente al base en MATH (61 % frente a 74 %), HumanEval+ (68 % frente a 77 %) e IFEval (65 % frente a 70 %).
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen/Qwen3.5-9B conviene verificar las condiciones del modelo base.
- Creado y actualizado el 2026-12-23, con 0 descargas y 0 likes: no hay evidencia de uso en producción por terceros.
- El repositorio ocupa 14,5 GB y el pico de VRAM en BF16 (14,87 GB) deja poco margen en GPU de 16 GB.
- Las etiquetas think suelen estar desactivadas por defecto en la plantilla (`enable_thinking=False`), pero el modelo las emite explícitamente en su prompt de sistema; conviene unificar la configuración para evitar inconsistencias.

## Enlaces

- Hugging Face: https://huggingface.co/cogcore/CogCore-1.1-7.2B-Qwen3.5-Compact
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Versión anterior v1.0: https://huggingface.co/cogcore/CogCore-1-7.2B-Qwen3.5-Compact
- Todos los modelos de cogcore: https://huggingface.co/cogcore
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe técnico v1.1 (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.1.0/docs/Cognitive_Core_v1.1_Technical_Report.pdf
- Informe técnico v1.0 (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Figura comparativa multi-hop v1.1: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.1.0/docs/figures/cogcore_1_1_multihop_comparison.png
