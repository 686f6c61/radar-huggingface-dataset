# kingjones777/DaisyRose-27B-SuperRoc-GGUF

## Resumen

DaisyRose-27B-SuperRoc-GGUF es una cuantización en formato GGUF del modelo RadixArk/DaisyRose-27B, publicada por el usuario kingjones777 y optimizada específicamente para el motor de inferencia local Super Roc sobre hardware Strix Halo (AMD Ryzen AI Max+ 395, arquitectura gfx1151). El repositorio distribuye un único archivo de pesos cuantizado en ROCm-FP4 con un tamaño de 15,31 GB, pensado para ejecutarse en equipos con memoria unificada de 128 GB.

El valor diferencial de esta ficha no reside en un modelo nuevo, sino en el proceso de cuantización y en las métricas de rendimiento publicadas: 574,8 tok/s de procesamiento de prompt y 24,81 tok/s de generación en un contexto de 1K tokens, con 131.072 tokens de contexto cargados. Conserva el bloque MTP (Multi-Token Prediction) del modelo base para habilitar decodificación especulativa, lo que explica parte de las cifras de velocidad.

Es relevante ahora porque demuestra que es viable ejecutar un modelo de 27B con contexto de 128K en hardware de consumo de gama alta (APU con memoria unificada) mediante cuantizaciones agresivas de 4 bits y decodificación especulativa, un patrón que está ganando tracción en el ecosistema de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base RadixArk/DaisyRose-27B; el GGUF conserva el bloque MTP) |
| Parametros totales | 27B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (contexto cargado en las mediciones) |
| Tipos de cuantizacion | ROCm-FP4 (archivo Q4_0-ROCmFP4-FAST-imatrix) |
| Idiomas soportados | no disponibles (la evaluación de perplejidad se hizo sobre un documento técnico en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base RadixArk/DaisyRose-27B en la documentación proporcionada. El GGUF conserva el bloque MTP del modelo original, lo que permite usar decodificación especulativa con un drafter MTP (parámetro `--speculative mtp -d 4 --min-draft-tokens 1` en Super Roc). La cuantización se realizó con el método imatrix de llama.cpp y el formato ROCm-FP4 desarrollado por el equipo ROCmFPX, orientado a acelerar la inferencia en GPUs AMD.

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card menciona que el modelo soporta un modo de razonamiento ("thinking") activable por petición mediante `chat_template_kwargs.enable_thinking`, lo que sugiere que el modelo base fue entrenado con alguna forma de razonamiento extendido, pero no se detalla el proceso.

## Capacidades

- Generación de texto conversacional en inglés (la perplejidad se midió sobre texto técnico en inglés).
- Razonamiento con modo "thinking" activable por petición mediante `chat_template_kwargs.enable_thinking` (desactivado por defecto en el comando de ejemplo).
- Generación de código: se publican métricas específicas de generación de código (40,5 tok/s de media en dos prompts de código).
- Tool calling / function calling: la model card reporta 7/8 en tool calls requeridos y 7/8 en automáticos.
- Decodificación especulativa mediante el bloque MTP conservado.
- Caché de prompt: en el segundo turno se reutilizaron 6.961 de 6.986 tokens de prompt.
- Capacidades multilingües: no disponibles.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente de código local en estación de trabajo: el modelo genera código a 40,5 tok/s y soporta tool calling, por lo que puede integrarse en flujos de edición asistida con acceso a herramientas (ejecución de tests, lectura de archivos) sin salir del equipo.
- Procesamiento de documentos técnicos largos: con 131.072 tokens de contexto cargados y una perplejidad de 5,31 sobre un documento técnico de 11K tokens, es adecuado para resumir, extraer y responder preguntas sobre manuales o codebases completos en una sola pasada.
- Agentes multi-paso con herramientas: la tasa de acierto en tool calling (7/8) permite construir agentes que encadenan llamadas a funciones, aunque conviene validar el esquema de herramientas en producción por el 12,5% de fallos observado.
- Chat conversacional multi-turno con caché de prompt: la reutilización de 6.961 de 6.986 tokens en el segundo turno reduce drásticamente el coste de prompts largos repetidos, útil en sesiones de soporte técnico o análisis iterativo.
- Prototipado de inferencia en hardware AMD de consumo: sirve como banco de pruebas para medir el rendimiento de ROCm-FP4 y la decodificación especulativa MTP en APUs Strix Halo antes de desplegar en producción.
- Evaluación comparativa de cuantizaciones: al publicarse la perplejidad (5,31 frente a 5,24 del Q4_K_M estándar), es un punto de referencia para decidir si la ganancia de velocidad de ROCm-FP4 compensa la pérdida de calidad.

## Benchmarks y rendimiento

Métricas publicadas por el autor en Ryzen AI Max+ 395 (128 GB), Super Roc 0.20.0, una petición a la vez, medidas el 2026-11-23:

| Métrica | Valor |
|---|---|
| Tiempo de carga (s) | 18 |
| Prompt tok/s (p1k) | 574,8 |
| Prompt tok/s (p8k) | 607,1 |
| Generación tok/s (p1k) | 24,81 |
| Generación tok/s (p8k) | 48,15 |
| Generación de código tok/s | 40,5 (media de 2 prompts) |
| Tool calls (requeridos / automáticos) | 7/8 / 7/8 |
| Caché de prompt turno 2 (cacheado / total) | 6.961 / 6.986 |
| Contexto cargado | 131.072 tokens |
| Drafter | mtp |
| Perplejidad (documento técnico en inglés de 11K tokens, contexto 4096) | 5,31 |
| Perplejidad del Q4_K_M estándar del mismo modelo | 5,24 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo GGUF ocupa 15,31 GB; con 131.072 tokens de contexto cargados y caché KV, el consumo total en memoria unificada es mayor, pero no se publica la cifra exacta.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada, que es el hardware de referencia del autor. No se han probado otras GPUs según la documentación.
- GPU de consumo: cabe en APUs Strix Halo con 128 GB; no hay datos sobre RTX 4090 u otras GPU de consumo con 24 GB, donde el contexto completo de 128K no cabría junto con los pesos.
- Opciones de despliegue: Super Roc (motor de inferencia local para Strix Halo, `superroc serve`), Lemonade (configurando `llamacpp.rocm_bin=/opt/superroc/lemonade` y `lemonade pull DaisyRose-27B`), y en general llama.cpp/ggml con soporte ROCm-FP4. vLLM, TGI y Ollama no se mencionan en la documentación.
- Latencia y throughput: 574,8 tok/s de prompt y 24,81 tok/s de generación a 1K de contexto; 607,1 tok/s de prompt y 48,15 tok/s de generación a 8K; 40,5 tok/s en generación de código; carga en 18 s.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La única referencia interna es la comparación de perplejidad con la cuantización Q4_K_M estándar del mismo modelo base (5,31 frente a 5,24), que muestra una pérdida de calidad marginal a cambio de la aceleración de ROCm-FP4.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DaisyRose-27B-SuperRoc-GGUF (este) | 27B | 131.072 tokens | apache-2.0 | GGUF, Hugging Face |
| RadixArk/DaisyRose-27B (base) | 27B | no disponible | apache-2.0 | Hugging Face |
| Q4_K_M estándar del mismo modelo | 27B | no disponible | apache-2.0 | GGUF |

## Limitaciones y advertencias

- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base RadixArk/DaisyRose-27B, ya que la cuantización hereda sus obligaciones.
- La cuantización ROCm-FP4 degrada ligeramente la calidad: la perplejidad sube de 5,24 (Q4_K_M) a 5,31, un incremento de aproximadamente el 1,3%.
- Tool calling con un 12,5% de fallos (7/8): no es fiable para agentes críticos sin validación o reintentos.
- Las métricas de rendimiento se midieron con una sola petición a la vez; no hay datos de throughput concurrente ni de latencia bajo carga.
- El modelo está optimizado y probado únicamente para Strix Halo (gfx1151) con Super Roc; el rendimiento en otras GPUs o motores no está documentado.
- Idiomas soportados no disponibles: la evaluación se limitó a inglés, por lo que el comportamiento en castellano u otros idiomas no está verificado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; como modelo generativo de 27B cuantizado a 4 bits, es esperable alucinación en tareas factuales sin herramientas de verificación.
- El formato ROCm-FP4 requiere builds específicos de llama.cpp (ROCmFPX); no funcionará en motores estándar sin ese soporte.
- El bloque MTP y la decodificación especulativa añaden complejidad operativa: si el drafter falla o se desactiva, el rendimiento de generación caerá respecto a las cifras publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/DaisyRose-27B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX (formatos ROCm-FP4): https://github.com/charlie12345/ROCmFPX
