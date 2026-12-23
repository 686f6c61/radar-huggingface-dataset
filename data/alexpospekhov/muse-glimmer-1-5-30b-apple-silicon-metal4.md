# alexpospekhov/Muse-Glimmer-1.5-30B-Apple-Silicon-Metal4

## Resumen

Muse-Glimmer-1.5-30B-Apple-Silicon-Metal4 es un repositorio de pesos preempaquetados y shaders compilados para ejecutar el modelo denso de 30.000 millones de parámetros Muse Glimmer 1.5 de forma nativa en Apple Silicon mediante Swift 6.4 y Metal 4.1. Lo publica el usuario alexpospekhov y deriva de la cuantización OsaurusAI/Muse-Glimmer-1.5-30B-JANGH2, que a su vez parte del modelo base meta-models/Muse-Glimmer-1.5-30B. No es un modelo nuevo: es un reempaquetado de las matrices cuantizadas en orden de carriles SIMD de Apple9 (grupos 8x8) para permitir carga directa por `mmap`, sin recuantizar.

El paquete incluye 52 capas MLP en 2 bits JANGH2 (4,8 GB en formato Muse-MMA-v1) y 52 bancos de atención más la cabeza de salida en Q8 (5,7 GB en `q8-bank`), con un total de repositorio de 11,3 GB. Incorpora además tokenizador BPE, ficheros de layout y draft, librerías Metal compiladas y decodificación especulativa con dflash2. Su relevancia radica en que permite inferencia local en Mac con memoria unificada a velocidades de decodificación de entre 45 y 106 tokens/s según el prompt, medidos en un M3 Max de 48 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (según la model card: "dense 30B Transformer") |
| Parametros totales | 30B (según el nombre del modelo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 posiciones (KV global inicial de 0,81 GiB a esa longitud) |
| Tipos de cuantizacion | 2-bit JANGH2 en capas MLP; Q8 en atención y cabeza de salida; KV cache persistente en SSD (.m4apc) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE, `LicenseRef-MITNC-1.0`); atribuciones Apache-2.0 de Meta y OsaurusAI en NOTICE |
| Formato de pesos | Bancos SIMD empaquetados (Muse-MMA-v1 y q8-bank) para `mmap`; requiere además `dflash2/model.safetensors` del modelo JANGH2 |

## Arquitectura y entrenamiento

La model card describe el modelo subyacente como un transformer denso de 30B parámetros. El repositorio no aporta información sobre el entrenamiento original (número de tokens, composición del dataset, RLHF o DPO): esos datos corresponderían a `meta-models/Muse-Glimmer-1.5-30B` y no aparecen en la información disponible.

La innovación técnica del repositorio es el reempaquetado de pesos: las matrices MLP cuantizadas a 2 bits JANGH2 y las matrices de atención y cabeza de salida en Q8 se permutan al orden de carriles SIMD de Apple9 (grupos 8x8) sin recuantizar, de modo que el runtime en Swift y Metal 4 puede cargarlas directamente desde disco con `mmap`. Se acompaña de shaders Metal 4.1 compilados, decodificación especulativa con dflash2 y persistencia de KV cache en SSD (`.m4apc`) para reanudar conversaciones con reutilización de contexto (1.379 de 1.402 posiciones reutilizadas en la prueba de reinicio en frío).

## Capacidades

- Generación de texto en inglés con modo de razonamiento oculto (etiquetas think) y marcadores de fin.
- Agente de código conversacional (tags `coding-agent`, `conversational`): resumen de bugs, generación de tablas y tareas de agente multi-paso.
- Tool calling y function calling: la suite de agente de 20 tareas reporta 16/20 superadas y una media BFCL de 128,3 tokens/s.
- Decodificación especulativa con draft dflash2 para acelerar la generación.
- Persistencia de KV cache en SSD entre turnos y reinicios en frío.
- Inferencia exclusivamente de texto: el tower de visión no está incluido.
- Ejecución on-device en Apple Silicon con memoria unificada; no hay soporte multilingüe más allá del inglés.

## Casos de uso

- Agente de código local en Mac: el modelo puede ejecutarse dentro de un agente Swift nativo con HUD de GPU y persistencia de KV en SSD, resumiendo bugs o generando código sin salir del portátil; los 32.768 tokens de contexto permiten mantener el historial de la sesión.
- Asistente conversacional on-device con privacidad: al correr íntegramente en memoria unificada del Mac, no envía prompts a la nube; la KV cache persistente en SSD permite reanudar conversaciones largas con reutilización de contexto (1.379/1.402 posiciones en la prueba reportada).
- Automatización de tareas de agente con tool calling: la suite de 20 tareas con 16/20 superadas y BFCL medio de 128,3 tokens/s lo hace apto para flujos de agente de un solo paso con herramientas locales.
- Generación de tablas y resúmenes estructurados: el prompt de resumen de bugs alcanzó 106,75 IDs/s y el turno de generación de tablas promedió 109,66 tokens/s en el vídeo de demostración, adecuado para tareas de extracción estructurada interactivas.
- Prototipado de inferencia en Apple Silicon: los bancos SIMD preempaquetados y los shaders Metal 4.1 compilados permiten a desarrolladores de Swift integrar el modelo en aplicaciones macOS 26+ sin escribir kernels Metal propios.
- Evaluación de decodificación especulativa: el paquete incluye los ficheros de draft dflash2 y layout JSON, útil para investigar el equilibrio entre tokens especulados y tokens visibles (2,97 IDs por ronda en el prompt más lento).

## Benchmarks y rendimiento

Mediciones publicadas en la model card, todas en un M3 Max de 48 GB con macOS 27.3 y Swift 6.4:

| Prueba | Tasa de decodificación | Métrica visible o de tarea | Notas |
|---|---|---|---|
| EN14 sostenido (14 x 18, 21 min) | 78,16 IDs/s post-primer token | 11,81 tokens visibles/s | 252/252 exactos |
| Prompt más rápido (resumen de bugs) | 106,75 IDs/s | 15,63 tokens visibles/s | 16/18 ejecuciones > 100 |
| Prompt más lento (historia de grúa) | 45,65 IDs/s | 15,94 tokens visibles/s | 2,97 IDs/ronda |
| Reinicio en frío con KV en SSD (2 turnos) | 101,53 / 97,33 tokens/s | 88,3 ms tras carga (288 MB) | 1.379/1.402 reutilizados |
| Suite de agente de 20 tareas | 82,8 tokens/s mediana | 16/20 superadas | BFCL medio 128,3 tokens/s |

La model card advierte de que estas cifras no son directamente comparables con el benchmark de 55,6 tokens/s de Meta en M5 Max, que usó entrada de 128 tokens, batch 1, verificación fija de 8 posiciones y pesos y trazas distintos.

## Requisitos de hardware

- VRAM/memoria unificada: 11,32 GB de matrices de pesos principales más 0,81 GiB de KV global inicial a 32.768 posiciones; el repositorio ocupa 11,3 GB en disco.
- Hardware probado: un único MacBook Pro M3 Max de 48 GB con macOS 27.3 y Swift 6.4; los Mac con menos memoria unificada no han sido probados.
- Requisitos de sistema: Apple Silicon con macOS 26+ y Swift 6.4; los shaders están compilados para Metal 4.1.
- Despliegue: no usa vLLM, llama.cpp, Ollama ni TGI; se ejecuta con el runtime propio `muse-cli` del repositorio GitHub `alexpospekhov/muse-glimmer-apple-silicon`, cargando los bancos SIMD por `mmap`.
- Dependencia obligatoria: el modelo JANGH2 en la revisión `e937ba1ff7043485ab9b244a96e372ce455aa6f3`, incluido `dflash2/model.safetensors`, debe descargarse aparte.
- Rendimiento estimado: 45,65 a 106,75 IDs/s de decodificación y 11,81 a 15,94 tokens visibles/s según el prompt, con 82,8 tokens/s de mediana en la suite de agente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Apple-Silicon-Metal4 | 30B denso | 32.768 | 45,65–106,75 IDs/s en M3 Max 48 GB | MITNC-1.0 | Hugging Face (0 descargas, 0 likes) |
| OsaurusAI/Muse-Glimmer-1.5-30B-JANGH2 | 30B denso | No disponible | No disponible | Apache-2.0 (según atribuciones) | Hugging Face, dependencia obligatoria |
| meta-models/Muse-Glimmer-1.5-30B | 30B denso | No disponible | 55,6 tokens/s en M5 Max (benchmark de Meta, no comparable) | No disponible | Modelo base original |
| meta-models/Muse-Glimmer-1.5-30B (versión oficial Apple Silicon) | 30B denso | No disponible | 55,6 tokens/s en M5 Max | No disponible | Benchmark citado en la model card |

No se dispone de datos de benchmarks de MMLU, HumanEval o GSM8K en la información proporcionada, por lo que la comparativa se limita a métricas de decodificación y metadatos de licencia y disponibilidad.

## Limitaciones y advertencias

- Solo texto: el tower de visión no está incluido; no hay capacidades multimodales.
- Solo inglés: el campo `language` declara únicamente `en`.
- Dependencia estricta de revisión: requiere `OsaurusAI/Muse-Glimmer-1.5-30B-JANGH2` en la revisión `e937ba1ff7043485ab9b244a96e372ce455aa6f3` y el fichero `dflash2/model.safetensors`; otra revisión puede romper la carga.
- Hardware no validado: solo se ha probado en un M3 Max de 48 GB; los Mac con menos memoria unificada quedan sin verificar y la memoria cableada del sistema difiere del footprint del proceso.
- Licencia restrictiva: MIT + NO CLAUDE (MITNC-1.0) prohíbe el uso con Claude; las atribuciones Apache-2.0 de Meta y OsaurusAI se conservan en NOTICE, por lo que el uso comercial debe revisarse contra ambas licencias.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones de sesgo ni de fiabilidad factual en la información disponible.
- Cifras no comparables: las tasas de decodificación publicadas no son directamente comparables con el benchmark de Meta en M5 Max por diferencias en entrada, batch, verificación y trazas.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta; el runtime es un proyecto personal en Swift con librería `custom`, no un formato estándar (safetensors/GGUF).

## Enlaces

- Hugging Face: https://huggingface.co/alexpospekhov/Muse-Glimmer-1.5-30B-Apple-Silicon-Metal4
- Modelo base cuantizado: https://huggingface.co/OsaurusAI/Muse-Glimmer-1.5-30B-JANGH2
- Repositorio de código: https://github.com/alexpospekhov/muse-glimmer-apple-silicon
- Artículo técnico: https://huggingface.co/blog/alexpospekhov/muse-glimmer-30b-apple-silicon
- Miniatura: https://huggingface.co/alexpospekhov/Muse-Glimmer-1.5-30B-Apple-Silicon-Metal4/resolve/main/visuals/00-thumbnail-1200x648.png
- Vídeo de demostración: https://huggingface.co/alexpospekhov/Muse-Glimmer-1.5-30B-Apple-Silicon-Metal4/resolve/main/visuals/muse-ghostty.mp4
