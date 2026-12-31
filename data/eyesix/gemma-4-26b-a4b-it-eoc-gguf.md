# Eyesix/gemma-4-26B-A4B-it-eoc-GGUF

## Resumen

`Eyesix/gemma-4-26B-A4B-it-eoc-GGUF` es una cuantización GGUF de precisión mixta del modelo `google/gemma-4-26B-A4B-it`, publicada por el usuario Eyesix el 28 de diciembre de 2026. El objetivo de la serie "EoC" es reducir el peso en memoria de un modelo de 26.000 millones de parámetros hasta unos 10,6 GB para que pueda ejecutarse en hardware de consumo, como un equipo con 16 GB de memoria unificada. El archivo pesa 10,60 GB y se distribuye con 3,362 bits por peso de media (3.362 bpw), un 79 % menos que en BF16.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con aproximadamente 25.233.142.046 parámetros totales según los metadatos del Hub; el tag "A4B" indica 4.000 millones de parámetros activos por token. El modelo está orientado a conversación y generación de texto en inglés con capacidades de instrucciones, código y matemáticas. Es relevante ahora porque demuestra que una cuantización agresiva de precisión mixta mantiene buenas puntuaciones en MMLU (79,65 %), HumanEval (91,46 %) y GSM8K (94,67 %) ejecutándose en un Apple M4 con 16 GiB de memoria unificada a unos 29,97 tok/s en decodificación de un solo flujo.

La ficha evalúa el artefacto cuantizado, no los pesos originales de Google; cualquier diferencia de calidad respecto al modelo base es atribuible a la cuantización y al protocolo de evaluación descrito por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), según denominación A4B del modelo base |
| Parametros totales | 25.233.142.046 (metadatos del Hub) |
| Parametros activos | 4.000 millones (indicado en el nombre "A4B") |
| Longitud de contexto | Hasta 32K en las pruebas del autor (Needle-in-a-Haystack 2K–32K); longitud máxima oficial no disponible |
| Tipos de cuantizacion | GGUF de precisión mixta, 3,362 bits por peso de media (3.362 bpw) |
| Idiomas soportados | No disponibles (el modelo base es de Google y el artefacto se presenta en inglés) |
| Licencia | Apache-2.0 en los metadatos; el autor indica que se redistribuye bajo la Gemma 4 License original |
| Formato de pesos | GGUF (`gemma-4-26B-A4B-it-eoc.gguf`, 10,60 GB) |

## Arquitectura y entrenamiento

El artefacto es una conversión directa a GGUF desde los pesos oficiales en BF16 de Google mediante `llama.cpp`, realizada por el autor con una asignación personalizada de precisión mixta para lograr 3,362 bpw. La arquitectura subyacente es la del modelo base: un transformer de mezcla de expertos con 25.233 millones de parámetros totales y 4.000 millones activos por token. Los detalles finos de la arquitectura (número de capas, número de expertos, mecanismo de enrutamiento, atención) no están documentados en la información proporcionada.

No hay información sobre el dataset de entrenamiento, número de tokens, composición, ni sobre si el modelo base usó RLHF, DPO o algún método equivalente. El sufijo "it" del nombre del modelo base indica que es una versión ajustada a instrucciones, pero no se detallan los procedimientos de ajuste. La innovación destacable de este artefacto es exclusivamente la cuantización: asignar más bits a las capas sensibles y menos al resto, manteniendo una huella de 10,60 GB y un pico de 11,04 GB de RSS en 4K de contexto.

## Capacidades

- Generación de texto conversacional en inglés con formato de chat (pipeline `text-generation`, `conversational`).
- Resolución de tareas de conocimiento general: MMLU 79,65 %, ARC-Challenge 95,99 %.
- Razonamiento matemático: GSM8K 94,67 %.
- Generación y finalización de código: HumanEval pass@1 del 91,46 %.
- Razonamiento de nivel superior con cadena de pensamiento: MMLU-Pro CoT 59,52 % frente a 50,36 % en modo directo.
- Seguimiento de instrucciones de formato y restricciones: IFEval 85,00 % estricto en prompts y 89,27 % estricto en restricciones.
- Gestión de contexto largo: recuperación de una aguja al 100 % entre 2K y 32K tokens; recuperación de múltiples agujas al 80 % en el mismo rango.
- Veracidad factual: TruthfulQA MC1 del 81,15 %.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multimodales (visión, audio): no documentadas; el pipeline es solo de texto.
- Modo de pensamiento: no documentado en la model card.

## Casos de uso

- Asistente local sin conexión en portátiles de 16 GB: con 10,60 GB de peso y 11,04 GB de RSS en 4K de contexto, el modelo cabe en un Mac con memoria unificada y ofrece 29,97 tok/s de decodificación. Adecuado para asistentes privados que no pueden depender de API en la nube.
- Generación de código en entornos locales: HumanEval del 91,46 % permite usarlo como copiloto en editores o scripts de revisión de código sin enviar fragmentos de código a terceros.
- Razonamiento matemático asistido con cadena de pensamiento: la mejora de MMLU-Pro en CoT (59,52 % frente a 50,36 %) indica que el modelo se beneficia de pasos intermedios; útil para tutores y verificadores de cálculos con tolerancia a latencia.
- Atención al cliente automatizada en francés, inglés y otros idiomas: la ventana de 32K y la recuperación de aguja del 100 % permiten mantener conversaciones multi-turno con historial largo y búsqueda dentro de documentos de referencia, siempre que el idioma esté dentro de los soportados por el modelo base.
- Procesamiento de documentos largos con preguntas y respuestas: la ventana de 32K y el 80 % de multi-aguja indican capacidad razonable para extraer varios datos de contratos o informes; menos fiable cuando hay muchas agujas simultáneas.
- Chat integrado en aplicaciones de escritorio vía Ollama: `ollama run hf.co/Eyesix/gemma-4-26B-A4B-it-eoc-GGUF` permite levantar un endpoint compatible con la API de OpenAI (según el tag `endpoints_compatible`) sin GPU dedicada.
- Servicio multiusuario ligero en hardware de consumo: 4 flujos concurrentes en 4K suman 35,51 tok/s, suficiente para un equipo pequeño con varios usuarios internos y carga moderada.

## Benchmarks y rendimiento

Evaluados por el autor de forma determinista (`temperature = 0`, `llama-server`, `-fa on`, KV cache `q8_0`) en un Apple M4 Mac mini de 16 GiB de memoria unificada:

| Benchmark | Protocolo | Puntuación | IC 95 % Wilson |
|---|---|---|---|
| MMLU | 570 ítems estratificados (10/asignatura) | 79,65 % (454/570) | 76,2 % – 82,8 % |
| ARC-Challenge | Test completo (1.172 ítems) | 95,99 % (1.125/1.172) | 94,7 % – 97,0 % |
| TruthfulQA MC1 | Test completo (817 ítems) | 81,15 % (663/817) | 78,3 % – 83,7 % |
| MMLU-Pro (directo) | 280 ítems estratificados (20/categoría) | 50,36 % (141/280) | 44,5 % – 56,2 % |
| MMLU-Pro (CoT) | 84 ítems estratificados (6/categoría) | 59,52 % (50/84) | 48,8 % – 69,4 % |
| GSM8K | 150 ítems | 94,67 % (142/150) | 89,8 % – 97,3 % |
| HumanEval | Test completo (164 ítems, pass@1) | 91,46 % (150/164) | 86,2 % – 94,8 % |
| IFEval | 120 ítems (strict / loose) | 85,00 % / 86,67 % | 77,5 % – 90,3 % (strict) |
| IFEval (restricciones) | 177 restricciones (strict / loose) | 89,27 % / 90,40 % | — |
| Needle-in-a-Haystack | Aguja única, 2K–32K, KV `q8_0` | 100,0 % (25/25) | — |
| Needle-in-a-Haystack multi | Multi-aguja, 2K–32K, KV `q8_0` | 80,0 % (4/5) | — |

Rendimiento medido en Apple M4 de 16 GiB:

| Métrica | Valor |
|---|---|
| Bits efectivos por peso | 3,362 bpw (79,0 % menor que BF16) |
| Decodificación de un flujo (4K de contexto) | 29,97 tok/s |
| Prefill de prompt (4K de contexto) | 82,29 tok/s |
| Decodificación agregada con 4 flujos (4K) | 35,51 tok/s |
| Pico de RSS (4K / 32K NIAH con KV `q8_0`) | 11,04 GB / 11,01 GB |
| Tiempo de carga del modelo | 1,63 s |

No se han publicado resultados de benchmarks de comparación directa frente al modelo base BF16 ni frente a otras cuantizaciones en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada mínima estimada: unos 11 GB para contexto de 4K a 32K con KV cache `q8_0` (pico medido de 11,04 GB).
- GPU recomendadas: el autor solo documenta ejecución en Apple M4 de 16 GiB; para GPU dedicadas no hay medidas en la información proporcionada. Por tamaño, encaja en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) siempre que la GPU soporte offload completo de las capas; en A100, H100 u otros aceleradores de centro de datos es viable pero no está medido.
- Cabe en GPU de consumo: sí, en cualquier GPU con 12 GB o más de VRAM, y en equipos Apple con 16 GB de memoria unificada. No cabe en GPUs de 8 GB.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`) y Ollama (`ollama run hf.co/Eyesix/gemma-4-26B-A4B-it-eoc-GGUF`). Es compatible con endpoints según el tag `endpoints_compatible`, pero no se documenta compatibilidad con vLLM ni con TGI.
- Latencia y throughput conocidos: 29,97 tok/s de decodificación de un flujo y 82,29 tok/s de prefill en Apple M4 de 16 GiB con contexto de 4K; 35,51 tok/s agregados con 4 flujos. Tiempo de carga de 1,63 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `Eyesix/gemma-4-26B-A4B-it-eoc-GGUF` | 25,2B totales / 4B activos | 32K probado | Apache-2.0 en metadatos; Gemma 4 License según el autor | GGUF 3,362 bpw (10,60 GB) | Hugging Face, llama.cpp y Ollama |
| `google/gemma-4-26B-A4B-it` (modelo base) | 25,2B totales / 4B activos | No disponible | Gemma 4 License | BF16 original en safetensors (según referencia del autor) | Hugging Face |
| `Eyesix/gemma-4-26B-A4B-it-eoc-min-GGUF` | Mismo modelo base | No disponible | Apache-2.0 en metadatos | GGUF de huella mínima | Hugging Face |

No hay datos de benchmarks del modelo base en la información proporcionada, por lo que no se puede cuantificar la pérdida de calidad de la cuantización. Tampoco se han encontrado alternativas comparables de otros autores para este mismo modelo base.

## Limitaciones y advertencias

- La cuantización a 3,362 bpw puede degradar tareas sensibles a precisión numérica o de razonamiento profundo; el propio autor mide MMLU-Pro directo en 50,36 %, lo que indica margen amplio de mejora.
- Algunos benchmarks usan subconjuntos reducidos: MMLU con 570 ítems, MMLU-Pro directo con 280, MMLU-Pro CoT con 84 y GSM8K con 150. Los intervalos de confianza son amplios en varios casos (por ejemplo, 48,8 % – 69,4 % en MMLU-Pro CoT), por lo que las puntuaciones deben tomarse como orientativas.
- La recuperación multi-aguja baja al 80 % (4 de 5), lo que limita los casos de uso con muchas referencias simultáneas en 32K.
- Los idiomas soportados no están documentados; el modelo base es de Google y la model card no declara una lista explícita. No se recomienda asumir cobertura multilingüe amplia sin verificación.
- La licencia presenta ambigüedad: los metadatos del Hub declaran Apache-2.0, pero el autor indica que se redistribuye bajo la Gemma 4 License original. Antes de uso comercial hay que verificar cuál prevalece en el modelo base.
- No hay documentación de tool calling, function calling ni comportamiento como agente; cualquier integración de ese tipo requiere pruebas propias.
- Riesgo de alucinación estándar en modelos de lenguaje; TruthfulQA MC1 de 81,15 % deja un 18,85 % de respuestas no veraces, lo que exige verificación humana en aplicaciones críticas.
- El modelo está orientado a texto según el pipeline declarado; no hay evidencias de capacidades multimodales.
- Los datos de rendimiento proceden de un único equipo (Apple M4 de 16 GiB); en GPU dedicada el throughput esperado no está medido.

## Enlaces

- Repositorio Hugging Face del artefacto: https://huggingface.co/Eyesix/gemma-4-26B-A4B-it-eoc-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio companion de huella mínima: https://huggingface.co/Eyesix/gemma-4-26B-A4B-it-eoc-min-GGUF
- Llama.cpp (upstream): https://github.com/ggml-org/llama.cpp
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Ollama (ejecución): `ollama run hf.co/Eyesix/gemma-4-26B-A4B-it-eoc-GGUF`
