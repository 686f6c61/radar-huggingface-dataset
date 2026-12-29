# lagmator22/sarvam-30b-int4-ov

## Resumen

Sarvam-30B INT4 OpenVINO es una conversión no oficial del modelo Sarvam-30B de Sarvam AI a formato OpenVINO IR con pesos cuantizados a 4 bits, publicada por el usuario lagmator22. El objetivo es reducir el peso del modelo de 128,6 GB a 17,8 GB para que pueda ejecutarse en equipos con 32 GB de memoria, como un Intel Core Ultra 7 258V con GPU Arc 140V integrada. Es la primera versión OpenVINO de un modelo de Sarvam disponible en Hugging Face según el autor (comprobado el 26 de diciembre de 2026).

El modelo base es un transformer de tipo Mixture of Experts (MoE) orientado a generación de texto y conversación, con soporte para once idiomas indios además del inglés. La conversión se realizó con NNCF en cuantización INT4 asimétrica con grupo de 128, manteniendo embeddings y capa de salida en INT8. No se utilizó datos de calibración.

Su relevancia radica en que permite desplegar un modelo de 30.000 millones de parámetros en hardware de consumo con aceleración OpenVINO, algo inviable con los pesos originales en 16 bits. El autor la creó para su proyecto Sasayaku, un agente de voz para lenguas indias, y la libera bajo licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (sarvam_moe, según tags y código de conversión) |
| Parametros totales | 30.000 millones (denominación del modelo base); número exacto no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 asimétrico (grupo 128) en pesos; embeddings y capa de salida en INT8 |
| Idiomas soportados | en, hi, bn, ta, te, mr, gu, kn, ml, pa, or |
| Licencia | apache-2.0 |
| Formato de pesos | OpenVINO IR (17,8 GB); versión GGUF Q4_K_M oficial también existente según la model card |

## Arquitectura y entrenamiento

El modelo base Sarvam-30B emplea una arquitectura transformer de tipo Mixture of Experts (MoE), según los tags `sarvam_moe` y `moe` de la ficha y el hecho de que `optimum-intel` 2.4.1 no incluyera soporte de exportación para esa arquitectura. El número de parámetros activos, la longitud de contexto y los detalles del entrenamiento (tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La conversión se realizó sobre la revisión `c4565384b0c451d85d6edc1ec799d960210f97b7` del modelo original. Se aplicó NNCF `INT4_ASYM` con grupo de 128 y sin datos de calibración. Dado que `optimum-intel` no soportaba la arquitectura, el autor escribió un exportador personalizado que, sobre un modelo aleatorio pequeño, coincide con el código de Sarvam con un error aproximado de 1e-6. La plantilla de chat se modificó en tres puntos para que OpenVINO GenAI 2026.5.1 pudiera parsearla, incluyendo la emisión de etiquetas think vacías cuando `enable_thinking=False`.

## Capacidades

- Generación de texto y conversación multi-turno en once idiomas: inglés, hindi, bengalí, tamil, telugu, maratí, guyaratí, canarés, malabar, panyabí y oriya.
- Llamada a herramientas (tool calling) verificado en peticiones en hindi e inglés sobre el hardware de referencia del autor.
- Modo de razonamiento configurable mediante `enable_thinking`, con etiquetas think en la respuesta cuando se activa.
- Ejecución en CPU y GPU a través de OpenVINO GenAI.
- Capacidad de agentes multi-paso mediante encadenamiento de llamadas a herramientas, con la limitación conocida de que OpenVINO GenAI escribe las llamadas previas en JSON en lugar del formato de Sarvam, por lo que conviene renderizar los prompts multi-turno con Jinja2.
- No se documentan capacidades de visión, audio ni matemáticas avanzadas en la información disponible.

## Casos de uso

- Agentes de voz para lenguas indias: el modelo se creó específicamente para Sasayaku, un agente de voz, y permite ejecutar un modelo de 30.000 millones en un portátil con 32 GB, cubriendo hindi, tamil, bengalí y otras lenguas del subcontinente.
- Asistentes conversacionales en hindi y inglés con llamada a herramientas: el autor verificó que el modelo invoca herramientas a partir de peticiones en ambos idiomas, lo que permite integrarlo en flujos de reserva, consulta de bases de datos o control de dispositivos.
- Despliegue en portátiles con Intel Core Ultra: la conversión OpenVINO con INT4 reduce el peso a 17,8 GB y permite ejecución en CPU y GPU integrada con un primer token de 0,22 s en GPU en el benchmark del autor.
- Prototipado de aplicaciones multilingües para India: con once idiomas cubiertos, sirve para validar interfaces de texto en bengalí, tamil, telugu, maratí, guyaratí, canarés, malabar, panyabí y oriya antes de pasar a producción.
- Evaluación de modelos MoE cuantizados en hardware de consumo: investigadores pueden comparar el rendimiento de la cuantización INT4 OpenVINO frente al GGUF Q4_K_M oficial con las mismas peticiones, usando los scripts de benchmark publicados por el autor.
- Inferencia local en entornos sin GPU dedicada: el modelo arranca en CPU con 5,2 s hasta el primer token y 20,5 tokens/s de salida, lo que permite procesar lotes pequeños o asistentes de uso personal sin servicios en la nube.
- Integración en pipelines con OpenVINO GenAI: para aplicaciones que ya usan `openvino-genai`, el modelo se carga con una llamada a `LLMPipeline` y genera texto con `max_new_tokens` configurable, sin requerir conversión adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar en la información disponible. El autor incluye una comprobación de calidad y medidas de velocidad en su hardware de referencia:

| Metrica | Valor |
|---|---|
| Coincidencia de siguiente token frente al original 16 bits (96 tokens, 3 prompts) | 92 de 96 |
| El top 5 del original contiene la elección del 4 bits | 96 de 96 |
| Primera respuesta en GPU | 0,22 s |
| Tokens de salida por segundo en GPU | 14,7 |
| Tokens de salida por segundo en CPU | 20,5 |
| Pico de memoria del proceso en GPU | 18,5 GiB |
| Pico de memoria del proceso en CPU | 26,8 GiB |

Comparativa de velocidad en Intel Core Ultra 7 258V con Arc 140V (prompt de 256 tokens, 64 de salida, media de 3 ejecuciones, sin caché de prompt):

| Configuración | Prompt tok/s | Salida tok/s | Primer token | Memoria pico |
|---|---:|---:|---:|---:|
| Este modelo, GPU | 1.157 | 14,7 | 0,22 s | 18,5 GiB |
| Este modelo, CPU | 49 | 20,5 | 5,2 s | 26,8 GiB |
| GGUF llama.cpp, OpenVINO GPU | 1.000 | 12,3 | 0,26 s | 20,5 GiB |
| GGUF llama.cpp, SYCL + CPU | 105 | 30,0 | 2,5 s | 19,1 GiB |
| GGUF llama.cpp, CPU | 113 | 26,9 | 2,3 s | 26,7 GiB |

El autor señala que la versión OpenVINO es más rápida para empezar a responder pero más lenta que llama.cpp en respuestas largas.

## Requisitos de hardware

- Memoria: la ficha indica que requiere una máquina con 32 GB de memoria; el pico medido es de 18,5 GiB en GPU y 26,8 GiB en CPU.
- GPU integrada verificada: Intel Arc 140V en un Core Ultra 7 258V. No hay datos de rendimiento en GPUs dedicadas.
- CPU verificada: Intel Core Ultra 7 258V, con 49 tokens/s de prompt y 20,5 tokens/s de salida.
- Compatibilidad con GPU de consumo: el tamaño de 17,8 GB permitiría cargarlo en GPUs con 24 GB o más, pero no hay medidas publicadas para RTX 4090, A100, H100 ni otras.
- Motor de despliegue: OpenVINO GenAI 2026.5.1, con `openvino_genai.LLMPipeline`. No se mencionan soporte de vLLM, TGI, Ollama ni llama.cpp para este formato.
- Latencia y throughput estimados: primera respuesta de 0,22 s en GPU y 5,2 s en CPU en el benchmark del autor; rendimiento de salida de 14,7 tokens/s en GPU y 20,5 tokens/s en CPU.
- Alternativa GGUF oficial Q4_K_M para comparar: llama.cpp ofrece hasta 30,0 tokens/s en SYCL+CPU con memoria pico de 19,1 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sarvam-30B INT4 OpenVINO (este) | 30.000 M (activos no disponibles) | no disponible | 14,7 tok/s en Arc 140V; 20,5 tok/s en CPU; calidad 92/96 frente al original | apache-2.0 | Hugging Face, conversión no oficial, 46 descargas |
| Sarvam-30B GGUF Q4_K_M oficial | 30.000 M | no disponible | 30,0 tok/s en SYCL+CPU; 26,9 tok/s en CPU; mismo comportamiento de repetición | apache-2.0 (heredada) | Hugging Face, distribución oficial de Sarvam |
| Sarvam-30B original 16 bits | 30.000 M | no disponible | no benchmarkeado; sirve de referencia de calidad | apache-2.0 | Hugging Face, pesos de 128,6 GB |

Otros modelos MoE de tamaño comparable o convertidos a OpenVINO no aparecen en la información proporcionada.

## Limitaciones y advertencias

- Estado temprano: el autor marca la conversión como "early", sin evaluaciones estándar publicadas; la comprobación de calidad se limita a tres prompts y 96 tokens.
- Repetición en conversaciones largas: el modelo puede repetir respuestas previas en diálogos extensos; el autor indica que también ocurre con el GGUF Q4_K_M oficial y lo mitiga excluyendo turnos antiguos del prompt tras llamadas a herramientas.
- Formato de herramientas: el motor de plantillas de OpenVINO GenAI escribe llamadas previas en JSON en lugar del formato de Sarvam; para prompts multi-turno con herramientas hay que renderizar con Jinja2.
- Modo de pensamiento: OpenVINO GenAI 2026.5.1 no puede parsear partes de la plantilla original; la adaptación emite etiquetas think vacías con `enable_thinking=False` porque la etiqueta `<|nothink|>` no funcionaba en las pruebas del autor.
- Cuantización sin calibración: los pesos INT4 se generaron sin datos de calibración, lo que puede degradar la precisión en tareas delicadas.
- Memoria: requiere 32 GB de memoria en la máquina de referencia; por debajo de ese umbral no está verificado.
- Idiomas: cubre once idiomas indios e inglés; no hay datos de soporte para español ni para otras lenguas europeas.
- Licencia: Apache 2.0 heredada del modelo base; no hay restricciones adicionales indicadas, pero conviene conservar las atribuciones a Sarvam AI por ser una conversión no oficial.
- Sin datos de contexto: la longitud máxima de contexto no está publicada, lo que limita el diseño de aplicaciones con ventanas grandes.
- Riesgo de alucinación: no cuantificado; al tratarse de un modelo de 30.000 millones cuantizado a 4 bits, la atención debe centrarse en tareas con verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lagmator22/sarvam-30b-int4-ov
- Modelo base: https://huggingface.co/sarvamai/sarvam-30b
- Proyecto Sasayaku: https://github.com/Lagmator22/sasayaku
- Código de conversión: https://github.com/Lagmator22/sasayaku/tree/main/convert
- Benchmarks: https://github.com/Lagmator22/sasayaku/tree/main/benchmarks
