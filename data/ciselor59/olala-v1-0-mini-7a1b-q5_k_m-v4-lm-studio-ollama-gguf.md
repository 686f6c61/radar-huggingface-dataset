# ciselor59/Olala-v1.0-mini-7A1B-Q5_K_M-v4-LM-Studio-Ollama.GGUF

## Resumen

Olala v1.0 mini 7A1B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por OVHai LLM (OVH LLM SAS), la división de inteligencia artificial de OVHcloud. El modelo cuenta con 6.775.272.608 parámetros totales (aproximadamente 6,8 mil millones) y una arquitectura denominada `olala` que requiere un fork específico de llama.cpp mantenido por OVHai-LLM. Está diseñado para generación de texto conversacional con soporte de razonamiento configurable mediante niveles de esfuerzo (*reasoning effort*).

La ficha que nos ocupa no es el modelo original, sino una re-cuantización comunitaria publicada por el usuario ciselor59 bajo licencia Apache 2.0. Concretamente, se trata del archivo GGUF Q5_K_M oficial de OVHcloud con la plantilla de chat modificada por Ciselor (denominada v4), que según el autor reduce un 24 % la longitud de las respuestas y el tiempo de generación manteniendo los pesos byte a byte idénticos a los originales.

La relevancia de esta publicación radica en que ofrece un empaquetado listo para LM Studio y Ollama mediante un adaptador propietario (Ciselor Adapter), además de mediciones reproducibles de fidelidad (92,2 % de coincidencia top-1 con bf16, KLD de 0,0218) y de rendimiento en CPU. Es importante señalar que el modelo no es cargable por llama.cpp estándar, LM Studio ni Ollama sin dicho adaptador o sin el fork de OVHcloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `olala` (requiere fork de llama.cpp de OVHai-LLM) |
| Parametros totales | 6.775.272.608 (~6,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (esta publicacion); existe tambien una variante 3.7G del mismo autor |
| Idiomas soportados | no disponible (la model card incluye ejemplos en frances e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (5,99 GB); bf16 de referencia: 13,59 GB |

## Arquitectura y entrenamiento

La arquitectura es de tipo Mixture of Experts según la nomenclatura "7A1B" del nombre (7 mil millones totales, 1 mil millones activos, aunque el recuento real en safetensors es de 6,78 B totales). El modelo requiere un fork específico de llama.cpp (`github.com/OVHai-LLM/llama.cpp`) porque la arquitectura `olala` no está soportada por llama.cpp estándar, LM Studio ni Ollama. La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable de esta publicación concreta no está en los pesos (idénticos a los oficiales de OVHcloud) sino en la plantilla de chat v4 de Ciselor, que introduce un nivel de razonamiento por defecto `low` en lugar de `medium` (configurable a `medium` o `high` mediante `--chat-template-kwargs`, desaconsejándose `none` por generar bucles) y una línea de sistema que identifica al modelo como desarrollado por OVHai LLM. Según las mediciones del autor, esta plantilla reduce un 24 % los tokens generados (17.513 frente a 23.196) y el tiempo total (18,4 min frente a 24,2 min) en un benchmark de 40 preguntas a temperatura 0.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat específica y línea de sistema configurable.
- Razonamiento con esfuerzo configurable (niveles `low`, `medium`, `high`) mediante parámetros de plantilla de chat.
- Respuestas en francés e inglés (según los ejemplos del benchmark; el resto de idiomas no está documentado).
- Ejecución en CPU con cuantización Q5_K_M (probado con `llama-cli` y `llama-server` del fork de OVHcloud).
- Integración con LM Studio y Ollama a través del Ciselor Adapter (descarga y ejecución automatizadas).
- Soporte de decodificación con cuantización de caché KV (`-ctk q8_0 -ctv q8_0`) y flash attention (`-fa 1`).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking explícito más allá del nivel de esfuerzo de razonamiento.

## Casos de uso

- Asistente conversacional local en CPU: el modelo puede ejecutarse en un portátil convencional (probado en un Intel i7-9750H de 6 hilos) a 22,34 tokens/s, lo que lo hace adecuado para prototipos de chatbot sin GPU.
- Despliegue en LM Studio para pruebas de razonamiento: mediante el Ciselor Adapter se descarga y ejecuta el modelo con la plantilla v4, permitiendo comparar niveles de esfuerzo (`low`, `medium`, `high`) en tareas de lógica y matemáticas.
- Evaluación de cuantizaciones en pipelines de investigación: las métricas de perplejidad (13,91 ± 0,63 en wikitext-2) y KLD (0,0218) frente a bf16 permiten usar este archivo como referencia reproducible en estudios de compresión de modelos.
- Generación de texto en francés para aplicaciones de nicho: los ejemplos del benchmark (conjugaciones como "j'irai", trampas lingüísticas) indican utilidad para tareas de corrección o generación en francés, aunque con limitaciones documentadas.
- Servidor de inferencia ligero con `llama-server`: el comando documentado (`-fa 1 -nr`) permite levantar una API compatible con endpoints en CPU, útil para entornos sin acelerador hardware.
- Benchmarking comparativo de plantillas de chat: la publicación incluye 40 preguntas con respuestas esperadas (`benchmark_v4_questions.json`), lo que facilita reproducir la comparación entre plantillas y cuantizaciones en condiciones controladas.

## Benchmarks y rendimiento

Datos publicados por el autor de la re-cuantización (40 preguntas, temperatura 0, máximo 2.000 tokens, CPU Intel i7-9750H, 6 hilos, fork de OVHcloud, commit `55c22dc`):

| Configuracion | Correctas | Incorrectas | Bucles de repeticion | Tokens generados | Tiempo (40 preguntas) |
|---|---|---|---|---|---|
| OVHcloud bf16, plantilla original | 34 | 0 | 6 | 27.901 | no disponible |
| OVHcloud Q5_K_M, plantilla original | 35 | 2 | 3 | 23.196 | 24,2 min |
| Q5_K_M v4 (este archivo) | 35 | 3 | 2 | 17.513 | 18,4 min |
| Ciselor 3.7G v4 (comparacion) | 35 | 2 | 3 | 16.296 | 17,3 min |

Metricas de fidelidad (wikitext-2 test, 16 chunks × 512 tokens, KLD frente a bf16):

| Archivo | Tamano | Perplejidad | KLD vs bf16 | Coincidencia top-1 |
|---|---|---|---|---|
| OVHcloud bf16 (referencia) | 13,59 GB | 13,79 ± 0,62 | — | — |
| Q5_K_M v4 (este archivo) | 5,99 GB | 13,91 ± 0,63 | 0,0218 ± 0,0010 | 92,2 ± 0,4 % |
| Ciselor 3.7G v4 | 3,72 GB | 14,29 ± 0,65 | 0,0587 ± 0,0037 | 88,8 ± 0,5 % |

Velocidad (`llama-bench`, misma CPU, 6 hilos, 5 ejecuciones, 128 tokens): 22,34 ± 0,14 tokens/s (Ciselor 3.7G: 23,26 ± 0,06 tokens/s). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo GGUF ocupa 5,99 GB, por lo que en GPU requeriría al menos ese espacio más overhead de contexto y caché KV. OVHcloud advierte que los archivos cuantizados de Olala pueden producir NaN en algunos backends de GPU.
- GPU recomendadas: no disponible (el autor solo ha probado en CPU).
- Cabe en GPU de consumo: probablemente en GPUs con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 3070), pero no verificado y con riesgo de NaN según la advertencia de OVHcloud.
- Opciones de despliegue: exclusivamente el fork de OVHai-LLM de llama.cpp (`llama-cli`, `llama-server`); LM Studio y Ollama solo mediante el Ciselor Adapter; llama.cpp estándar, vLLM y TGI no son compatibles.
- Latencia y throughput medidos: 22,34 tokens/s en CPU Intel i7-9750H (6 hilos); 18,4 min para 40 preguntas (prompt + generación) con la plantilla v4.
- Flags recomendados: `-fa 1 -nr -ctk q8_0 -ctv q8_0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / compatibilidad | Notas |
|---|---|---|---|---|---|
| Olala v1.0 mini 7A1B Q5_K_M v4 (este archivo) | 6,78 B | no disponible | Apache 2.0 | GGUF, solo fork OVHcloud o Ciselor Adapter | 35/40 correctas, 22,34 tok/s CPU |
| Olala v1.0 mini 7A1B (bf16 original) | 6,78 B | no disponible | Apache 2.0 | GGUF bf16, 13,59 GB | 34/40 correctas, 6 bucles |
| Ciselor 3.7G v4 (misma familia) | no disponible | no disponible | Apache 2.0 | GGUF, 3,72 GB | 35/40 correctas, 23,26 tok/s, 4 % mas rapido |
| Otros MoE de ~7B | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas con modelos de otros desarrolladores en la informacion proporcionada |

## Limitaciones y advertencias

- Incompatibilidad con toolchain estándar: llama.cpp oficial, LM Studio, Ollama (sin adaptador), vLLM y TGI no pueden cargar la arquitectura `olala`; los botones "Use this model" de Hugging Face no funcionan.
- Riesgo de NaN en GPU: OVHcloud advierte que los archivos cuantizados de Olala pueden producir NaN en algunos backends de GPU; el autor solo ha validado en CPU.
- Bucles de repetición: incluso en bf16 se observan bucles a temperatura 0 (6 en bf16, 2 en esta versión); el nivel de esfuerzo `none` provoca bucles según las pruebas del autor.
- Errores documentados en el benchmark: "je vais" en lugar de "j'irai", fallo en la trampa de "cuántos meses tienen 28 días" y `len('bonjour')` respondido como 6 en lugar de 7 (atribuido al razonamiento más corto de la plantilla v4).
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas: solo se evidencian francés e inglés; el resto no está soportado de forma documentada.
- Estadística limitada: el benchmark son 40 preguntas con una sola ejecución por pregunta; el propio autor lo califica de indicativo, no estadístico.
- Dependencia de un adaptador de terceros: el flujo en LM Studio y Ollama requiere descargar y ejecutar el Ciselor Adapter (ZIP de un tercero), lo que añade una dependencia externa no auditada en la información disponible.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar el NOTICE original de OVHcloud y citar el modelo original según su model card.
- Fecha de creación futura en los metadatos (2026-12-02), coherente con las fechas del benchmark (diciembre de 2026).

## Enlaces

- Hugging Face (esta publicacion): https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-Q5_K_M-v4-LM-Studio-Ollama.GGUF
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Variante 3.7G del mismo autor: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-3.7GB-LM-Studio-Ollama.GGUF
- Ciselor Adapter para LM Studio: https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio
- Descarga del adaptador (ZIP): https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio/resolve/main/Ciselor_Adapter.zip
- Fork de llama.cpp de OVHai-LLM: https://github.com/OVHai-LLM/llama.cpp
