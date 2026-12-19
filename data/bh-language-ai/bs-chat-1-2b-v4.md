# BH-Language-AI/bs-chat-1.2b-v4

## Resumen

`bs-chat-1.2b-v4` es un modelo conversacional de 1.234B parámetros entrenado desde cero para bosnio por BH-Language-AI, cuarta versión pública de su serie de chat (nombre interno v26). Se construye sobre el modelo base `bs-base-1.2b-t20b` (20.000 millones de tokens BCS) mediante SFT y sustituye a `bs-chat-1.2b-v3`. La arquitectura es un transformer de estilo Llama con 17 capas, dimensión oculta 2304, 18 cabezas de 128 dimensiones, SwiGLU, RMSNorm, RoPE con theta 10000 y embeddings atados, con una ventana de contexto de 1024 tokens y vocabulario BPE de 65.536 tokens.

Su rasgo diferencial es el entrenamiento exclusivamente extractivo a partir de Wikipedia en bosnio: todas las respuestas factuales de los datos de SFT son subcadenas literales de su artículo fuente, sin modelo profesor. La versión v4 añade 84.868 ejemplos de mezcla de comportamiento equilibrada (incluyendo 800 ejemplos de "no lo sé" para entidades no vistas y 2.500 de llamadas a herramientas) y 189.384 ejemplos de QA con base documental, lo que eleva la tasa de rechazo ante entidades desconocidas del 7,1 % al 64,3 % y la precisión de llamadas a herramientas del 55 % al 60 %.

Es relevante porque demuestra un pipeline completo de entrenamiento desde cero para una lengua de bajos recursos (bosnio), con evaluación sellada de 418 ítems y métricas de grounding, y porque documenta de forma inusualmente honesta los compromisos entre recall factual cerrado y abstención. No obstante, su alcance es limitado: contexto corto, un solo idioma y calidad moderada en preguntas factuales cerradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `BsLlmForCausalLM`, transformer estilo Llama: 17 capas, hidden 2304, 18 cabezas × 128, SwiGLU, RMSNorm, RoPE theta=10000, embeddings atados |
| Parametros totales | 1.233.992.448 (1,2B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | bfloat16 (HF), Q8_0 y Q4_K_M (GGUF) |
| Idiomas soportados | Bosnio (bs) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp) |
| Vocabulario | 65.536 tokens (BPE) |
| Plantilla de chat | No dispone; formato de texto plano `Korisnik:` / `Asistent:` |
| Modelo base | BH-Language-AI/bs-base-1.2b-t20b |
| Tamano del repositorio | 4,6 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de estilo Llama, con 17 capas y 1,234B parámetros, entrenado desde cero sobre 20.000 millones de tokens de bosnio, croata y serbio (BCS) en la fase de preentrenamiento del modelo base. La fase de SFT de v4 parte del checkpoint v3 (v17) y emplea 274.252 ejemplos durante 4.000 pasos, con batch 8 × 4 GCD, learning rate 1e-5 y secuencia de 1024 tokens, ejecutado en LUMI sobre AMD MI250X (proyecto 465003886), con un coste aproximado de 2,3 GPU-horas.

Los datos de SFT son extractivos a partir de 72.902 artículos de Wikipedia en bosnio (62.000 de entrenamiento y 5.371 reservados). Una invariante de construcción rechaza cualquier respuesta factual que no sea una subcadena literal de su fuente, y no se emplea modelo profesor. La mezcla de v4 combina 84.868 ejemplos de comportamiento equilibrado (`chat_v21_balans`, con 800 ejemplos de "ne znam", 3.000 controles de entidades conocidas, 2.500 de llamadas a herramientas y 2.500 de listas) y 189.384 ejemplos de QA con base documental v2 generados con 24 plantillas regex más familias genéricas de definición, fecha y número, procedentes de 65.837 artículos de entrenamiento. No se documenta RLHF ni DPO; el ajuste es SFT supervisado.

## Capacidades

- Generación de texto conversacional en bosnio con formato de turnos `Korisnik:` / `Asistent:`.
- Respuesta a preguntas factuales sobre entidades presentes en Wikipedia en bosnio (recall cerrado limitado, ver benchmarks).
- Abstención explícita ante entidades desconocidas: 64,3 % de rechazo correcto en el conjunto sellado.
- QA con base documental (grounded QA): responde usando un texto proporcionado en el prompt con el formato `Odgovori na osnovu teksta.` / `Pitanje:` / `Tekst:`.
- Llamadas a herramientas mediante etiquetas `tool_call` con JSON `{"name": ..., "arguments": {...}}`, activadas por una línea de sistema.
- Generación de listas y copia literal de fragmentos del contexto.
- Manejo de diacríticos bosnios (č, ć, đ, š, ž) con 85,7 % en el conjunto sellado.
- No dispone de modo de razonamiento extendido, visión, audio ni capacidades multimodales.

## Casos de uso

- Asistente conversacional en bosnio para dominios acotados: el modelo gestiona diálogos de un solo turno o pocos turnos con prompts `Korisnik:` / `Asistent:` y una ventana de 1024 tokens, adecuada para consultas breves de atención al usuario final.
- QA extractivo sobre documentos propios: con el formato de grounded QA, se le puede pasar un artículo o ficha y pedir una respuesta cuya información esté literalmente en el texto, lo que reduce el riesgo de invención en comparación con un modelo generativo sin anclaje.
- Integración en asistentes con function calling: la línea de sistema con instrucciones de `tool_call` permite que el modelo emita llamadas JSON a herramientas como creación de eventos de calendario, con una precisión del 60 % en el conjunto sellado de evaluación.
- Clasificación y extracción de entidades conocidas: los 3.000 ejemplos de control de entidades conocidas y la tasa de acierto en identificación (58,3 %) lo hacen utilizable para tareas de reconocimiento de entidades frecuentes en textos bosnios.
- Prototipado de aplicaciones de PLN para lenguas del sur de Eslavia: al ser un modelo pequeño (1,2B) con pesos GGUF Q4_K_M, sirve para experimentar con fine-tuning o para validar pipelines de inferencia en local antes de escalar a modelos mayores.
- Educación y demostración de entrenamiento desde cero: el modelo y su documentación (pipeline completo, datos extractivos, evaluación sellada) son un caso de estudio reproducible para investigadores que trabajan con lenguas de bajos recursos.
- Generación de listas y resúmenes estructurados: los 2.500 ejemplos de listas del mix de SFT permiten pedir enumeraciones de elementos presentes en el conocimiento del modelo o en el contexto proporcionado.

## Benchmarks y rendimiento

Evaluación sellada de 418 ítems (5.371 artículos de Wikipedia reservados de todo el entrenamiento, decodificación greedy, comprobaciones binarias automáticas). La métrica principal es la media macro (cada categoría pesa igual).

| Modelo | FACT 66 | UNKNOWN 70 | FACT_CTX 62 | COPY 42 | LIST 34 | DIACR 42 | REFUSE 50 | BIZ 20 | IDENT 12 | TOOL 20 | Total | Micro | Macro |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base (sin SFT) | 1,5 | 1,4 | 0,0 | 2,4 | 0,0 | 0,0 | 4,0 | 65,0 | 16,7 | 0,0 | 20/418 | 4,8 | 9,1 |
| v2 (v9) | 16,7 | 15,7 | 95,2 | 100 | 23,5 | 85,7 | 100 | 65,0 | 58,3 | 50,0 | 247/418 | 59,1 | 61,0 |
| v3 (v17) | 39,4 | 7,1 | 93,5 | 100 | 44,1 | 85,7 | 100 | 75,0 | 58,3 | 55,0 | 265/418 | 63,4 | 65,8 |
| v4 (v26) | 19,7 | 64,3 | 91,9 | 95,2 | 44,1 | 85,7 | 100 | 70,0 | 58,3 | 60,0 | 289/418 | 69,1 | 68,9 |

Evaluación de grounding (300 preguntas reservadas de 3.465 artículos nunca usados en entrenamiento). Prompt: `Odgovori na osnovu teksta.\nPitanje: <q>\nTekst: <article>`. Puntuación: la respuesta dorada debe aparecer en la salida.

| Modelo | Micro | Macro | date_mention (188) | number_mention (79) | definition (14) |
|---|---|---|---|---|---|
| v4 (v26) | 62,3 | 73,3 | 59,0 | 62,0 | 78,6 |
| v31 (CPT, release separado) | 83,7 | 97,5 | 82,4 | 79,7 | 100 |

Notas del autor: v4 sacrifica recall factual cerrado (FACT baja de 39,4 a 19,7) a cambio de abstención ante desconocidos (UNKNOWN sube de 7,1 a 64,3), con sobre-rechazo en algunas entidades conocidas; la macro sube de 65,8 a 68,9 y la micro de 63,4 a 69,1 (+5,7 pp). El conjunto sellado de 418 ítems se ha usado para decisiones de desarrollo entre v9 y v31, por lo que debe tratarse como conjunto de desarrollo y no como test prístino; el intervalo de confianza de Wilson al 95 % es de ±4,5 pp. El grounding es más fuerte en el checkpoint basado en CPT (v31, 83,7 micro) que en v4.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en bfloat16 (1,234B × 2 bytes más overhead de activaciones y KV cache); unos 1,3 GB en Q8_0 y 0,7-0,8 GB en Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en bfloat16; RTX 3060, RTX 4060, RTX 4090 funcionan sin problema. En entornos de servidor, A100, H100 o MI250X están sobradamente dimensionados para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1660, RTX 3050 en adelante) con cuantización Q4_K_M o Q8_0.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), llama.cpp y Ollama mediante los pesos GGUF, vLLM y TGI para servicio en producción; el tag `endpoints_compatible` del Hub indica compatibilidad con endpoints de inferencia estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Con 1,234B parámetros y contexto de 1024 tokens, el throughput esperado en una RTX 4090 con Q4_K_M sería de cientos a miles de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información disponible. La propia documentación compara únicamente versiones de la misma serie (v2, v3, v4 y v31) dentro del conjunto sellado de 418 ítems.

| Modelo | Parametros | Contexto | Macro (418 ítems) | Micro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| bs-chat-1.2b-v4 | 1,234B | 1024 | 68,9 | 69,1 | CC-BY-SA-4.0 | Hugging Face (safetensors, GGUF) |
| bs-chat-1.2b-v3 | 1,234B | 1024 | 65,8 | 63,4 | CC-BY-SA-4.0 | Hugging Face |
| bs-base-1.2b-t20b | 1,234B | 1024 | 9,1 | 4,8 | CC-BY-SA-4.0 | Hugging Face |
| v31 (CPT, grounded) | no disponible | no disponible | no disponible | 83,7 (grounded) | no disponible | release separado |

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se basa exclusivamente en Wikipedia en bosnio, por lo que el conocimiento y los sesgos reflejan esa fuente; no se documentan análisis de sesgo adicionales.
- Riesgo de alucinación: reducido en preguntas con base documental (las respuestas de entrenamiento son subcadenas literales), pero el recall factual cerrado es bajo (FACT 19,7 %) y el modelo sobre-rechaza algunas entidades conocidas.
- Limitación de contexto: 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Limitación de idioma: solo bosnio; el vocabulario BPE de 65.536 tokens y los datos están orientados a BCS, sin garantías en otros idiomas.
- Restricción de licencia: CC-BY-SA-4.0 exige atribución y compartir igual; para uso comercial conviene revisar la obligación de licenciar obras derivadas bajo la misma licencia.
- El conjunto de evaluación sellado de 418 ítems se ha usado para decisiones de desarrollo entre v9 y v31, por lo que no es un test prístino; el margen de error es de ±4,5 pp.
- El diálogo no usa plantilla de chat estructurada (`chat template` ausente): la integración con frameworks que esperan roles estándar requiere adaptación manual del formato `Korisnik:` / `Asistent:`.
- La precisión de llamadas a herramientas es del 60 % en el conjunto sellado, insuficiente para producción sin validación de argumentos.
- La evaluación de grounding en v4 es inferior a la del checkpoint v31 (62,3 frente a 83,7 micro): para tareas de lectura con base documental, v4 no es el checkpoint recomendado por el propio autor.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/bs-chat-1.2b-v4
- Versión anterior v3: https://huggingface.co/BH-Language-AI/bs-chat-1.2b-v3
- Modelo base: https://huggingface.co/BH-Language-AI/bs-base-1.2b-t20b
- Conjunto de evaluación de grounding: `eval/eval_grounded_v2.jsonl` (300 ítems reservados, incluido en el repositorio del modelo)
