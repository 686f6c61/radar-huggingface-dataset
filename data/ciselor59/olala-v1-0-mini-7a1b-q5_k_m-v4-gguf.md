# ciselor59/Olala-v1.0-mini-7A1B-Q5_K_M-v4-GGUF

## Resumen

Olala v1.0 mini 7A1B es un modelo de generacion de texto desarrollado por OVHai LLM (OVHcloud), distribuido bajo licencia Apache 2.0. Esta ficha concreta corresponde a una re-cuantizacion GGUF en Q5_K_M publicada por el usuario ciselor59, que mantiene los pesos oficiales de OVHcloud byte a byte y modifica unicamente la plantilla de chat almacenada en la cabecera del archivo GGUF. El modelo base cuenta con 6.775.272.608 parametros totales (aproximadamente 6,8 mil millones).

La relevancia de esta publicacion es fundamentalmente practica: introduce una plantilla de chat v4 con esfuerzo de razonamiento por defecto en nivel "low" (en lugar de "medium"), lo que segun las mediciones del autor reduce un 24 % los tokens generados y el tiempo de respuesta manteniendo la misma tasa de acierto en un benchmark de 40 preguntas. El archivo pesa 5,99 GB y esta pensado para ejecucion en CPU mediante el fork de llama.cpp de OVHcloud.

Es importante senalar que la arquitectura `olala` no es compatible con llama.cpp estandar, LM Studio ni Ollama en su version actual (diciembre de 2026); requiere el fork especifico de OVHcloud. El autor proporciona ademas un adaptador propietario ("Ciselor Adapter") para facilitar su uso en LM Studio y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | olala (requiere fork de llama.cpp de OVHcloud) |
| Parametros totales | 6.775.272.608 (~6,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (esta publicacion); el modelo base ofrece q5_k_m, q6_k, q8_0 y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su nombre de arquitectura (`olala`) y de la advertencia de que requiere un fork especifico de llama.cpp. No se especifican el tipo de transformer, el numero de capas, la dimension de atencion ni si emplea tecnicas como MoE, atencion lineal o decodificacion especulativa. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Lo que si se documenta es el proceso de cuantizacion: los pesos de esta publicacion son identicos byte a byte a los del archivo oficial `Olala-v1.0-mini-7A1B-q5_k_m.gguf` de OVHcloud, por lo que la cuantizacion es obra de OVHcloud. La unica modificacion de ciselor59 es la plantilla de chat en la cabecera GGUF, que introduce un esfuerzo de razonamiento por defecto "low" (configurable a "medium" o "high" mediante `--chat-template-kwargs`) y una linea de sistema que identifica al modelo como desarrollado por OVHai LLM. La plantilla admite etiquetas think para el modo de razonamiento.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Razonamiento con esfuerzo configurable: niveles "low", "medium" y "high" mediante la plantilla de chat; el nivel "none" provoco bucles en las pruebas del autor y se desaconseja.
- Modo de razonamiento visible mediante etiquetas think.
- Generacion de codigo basica (el benchmark incluye una pregunta sobre `len('bonjour')`, aunque el modelo fallo en ella).
- Razonamiento aritmetico y logico sencillo (el benchmark incluye trucos como "cuantos meses tienen 28 dias").
- Capacidades multilingues: el benchmark incluye preguntas en frances, aunque no se documenta la lista oficial de idiomas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente.

## Casos de uso

- Asistente conversacional local en CPU: el modelo esta optimizado para ejecutarse en CPU (probado en Intel i7-9750H a 6 hilos con 22,34 tokens/s), lo que lo hace adecuado para entornos sin GPU dedicada o para prototipado en portatiles.
- Razonamiento con presupuesto de tokens controlado: la plantilla v4 permite ajustar el esfuerzo de razonamiento ("low", "medium", "high"), util para aplicaciones donde la latencia importa y se prefiere respuestas concisas (17.513 tokens para 40 preguntas frente a 23.196 con la plantilla original).
- Despliegue en infraestructura OVHcloud: al ser un modelo de OVHai LLM, encaja en stacks que ya usan el fork de llama.cpp de OVHcloud y su ecosistema.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye `benchmark_v4_questions.json` con 40 preguntas y respuestas esperadas, util para reproducir mediciones de fidelidad (KLD 0,0218 frente a bf16, 92,2 % de coincidencia top-1) en otros entornos.
- Chat en frances e ingles: el benchmark incluye preguntas en frances y el modelo base parece entrenado para al menos esos idiomas, aunque no se documenta oficialmente la lista.
- Integracion en LM Studio u Ollama mediante el Ciselor Adapter: para usuarios que prefieren interfaces graficas o flujos tipo `ollama run`, el adaptador automatiza la descarga y ejecucion del modelo.
- Investigacion sobre plantillas de chat: la publicacion documenta el impacto medible de cambiar solo la plantilla (24 % menos tokens, mismo acierto), lo que sirve como caso de estudio sobre como el formato de prompt afecta al rendimiento sin tocar los pesos.

## Benchmarks y rendimiento

Benchmark del autor sobre 40 preguntas, temperatura 0, una ejecucion por pregunta, maximo 2.000 tokens, llama.cpp de OVHcloud (`llama-cli`, commit `55c22dc`), CPU Intel i7-9750H a 6 hilos, `-fa 1 -nr -ctk q8_0 -ctv q8_0`:

| Configuracion | Correctas | Incorrectas | Bucles de repeticion | Tokens generados |
|---|---|---|---|---|
| OVHcloud bf16, plantilla original | 34 | 0 | 6 | 27.901 |
| OVHcloud Q5_K_M, plantilla original | 35 | 2 | 3 | 23.196 |
| **Q5_K_M v4 (este archivo)** | **35** | 3 | **2** | **17.513** |
| Ciselor 3.7G v4 (comparacion) | 35 | 2 | 3 | 16.296 |

Metricas de fidelidad (perplejidad sobre wikitext-2 test, 16 fragmentos de 512 tokens, KLD frente a bf16):

| Archivo | Tamano | Perplejidad | KLD vs bf16 | Coincidencia top-1 |
|---|---|---|---|---|
| OVHcloud bf16 (referencia) | 13,59 GB | 13,79 ± 0,62 | — | — |
| **Q5_K_M v4 (este archivo)** | **5,99 GB** | 13,91 ± 0,63 | 0,0218 ± 0,0010 | 92,2 ± 0,4 % |
| Ciselor 3.7G v4 | 3,72 GB | 14,29 ± 0,65 | 0,0587 ± 0,0037 | 88,8 ± 0,5 % |

Velocidad (`llama-bench`, misma CPU, 6 hilos, 5 ejecuciones, 128 tokens): 22,34 ± 0,14 tokens/s. Tiempo total para las 40 preguntas: 18,4 min (frente a 24,2 min de la plantilla original, un 24 % menos). Tiempo de reloj incluyendo carga: 20,2 min frente a 26,0 min.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q5_K_M ocupa 5,99 GB; en GPU requeriria aproximadamente 6-7 GB de VRAM mas overhead de contexto. No obstante, OVHcloud advierte que las versiones cuantizadas de Olala pueden producir NaN en algunos backends de GPU.
- GPU recomendadas: no documentadas oficialmente; el autor solo probo en CPU. Por tamano, una RTX 3060 de 12 GB o superior podria alojarlo, pero la advertencia de NaN hace que la ejecucion en GPU no sea fiable sin validacion previa.
- Cabe en GPU consumer: tecnicamente si por tamano, pero con riesgo de NaN segun OVHcloud.
- Opciones de despliegue: exclusivamente el fork de llama.cpp de OVHcloud (`github.com/OVHai-LLM/llama.cpp`). llama.cpp estandar, LM Studio, Ollama y vLLM no pueden cargar la arquitectura `olala` directamente; el autor ofrece el Ciselor Adapter para LM Studio y Ollama.
- Latencia y throughput: 22,34 tokens/s en CPU Intel i7-9750H a 6 hilos; 18,4 min para 40 preguntas (prompt + generacion).
- Flags recomendados: `-fa 1 -nr` (fast attention y no-repack) en x86.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Olala v1.0 mini 7A1B Q5_K_M v4** | ~6,8 B | no disponible | Q5_K_M (5,99 GB) | Apache 2.0 | HF, requiere fork OVHcloud |
| Olala v1.0 mini 7A1B bf16 (OVHcloud) | ~6,8 B | no disponible | bf16 (13,59 GB) | Apache 2.0 | HF oficial |
| Ciselor 3.7G v4 (misma familia) | ~6,8 B (base) | no disponible | 3,72 GB | Apache 2.0 | HF |
| Modelos de ~7B tipo Llama/Mistral/Qwen | ~7 B | 4k-128k segun modelo | multiples | varian | amplia |

La comparacion con modelos de ~7B de proposito general no es directa porque no se han publicado benchmarks estandar (MMLU, HumanEval) para Olala en la informacion disponible. Las unicas metricas comparables son las internas del autor (perplejidad, KLD, benchmark de 40 preguntas) frente a las otras variantes de la misma familia.

## Limitaciones y advertencias

- Compatibilidad restringida: la arquitectura `olala` solo carga en el fork de llama.cpp de OVHcloud; los botones "Use this model" de Hugging Face (llama.cpp, Ollama, vLLM) no funcionan con este archivo.
- Riesgo de NaN en GPU: OVHcloud advierte que las versiones cuantizadas de Olala pueden producir NaN en algunos backends de GPU; el autor solo probo en CPU.
- Bucles de repeticion: incluso con la plantilla v4 se observaron 2 bucles en 40 preguntas a temperatura 0; el nivel de razonamiento "none" provoco bucles adicionales y se desaconseja.
- Errores conocidos en el benchmark: fallo en `len('bonjour')` (respondio 6 en lugar de 7), fallo en el truco de "cuantos meses tienen 28 dias" y una respuesta "je vais" en lugar de "j'irai" en frances.
- Sesgos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como modelo de ~7B, es esperable un riesgo no despreciable, pero no hay datos oficiales.
- Idiomas: la lista oficial no esta disponible; el benchmark sugiere soporte de frances e ingles, pero no hay garantia para otros idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero el uso del Ciselor Adapter y del fork de OVHcloud puede estar sujeto a sus propias condiciones; revisar `LICENSE` y `NOTICE`.
- Reproducibilidad: las mediciones del autor son de una sola ejecucion por pregunta ("indications, not statistics"), por lo que no constituyen evidencia estadistica solida.
- Fecha de creacion futura: el repositorio figura creado el 2026-12-02, lo que sugiere que la informacion disponible puede estar desactualizada o ser prospectiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-Q5_K_M-v4-GGUF
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Ciselor Adapter para LM Studio: https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio
- Descarga del adaptador (zip): https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio/resolve/main/Ciselor_Adapter.zip
- Version 3.7G v4 (comparacion): https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-3.7GB-LM-Studio-Ollama.GGUF
- Fork de llama.cpp de OVHcloud: https://github.com/OVHai-LLM/llama.cpp
