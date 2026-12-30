# goodmai/Qwen3.5-4B-LAMQ-LM4-MLX

## Resumen
`goodmai/Qwen3.5-4B-LAMQ-LM4-MLX` es una cuantizacion en formato LAMQ-LM4 (4 bits, group_size=64, 200 modulos empaquetados) del modelo Qwen3.5-4B, obtenida a partir de la variante MLX de 4 bits de `mlx-community`. El autor, `goodmai`, la ha generado con la herramienta propia `basalt` (commit `692556b8124c`) y la distribuye bajo Apache-2.0 para inferencia en Apple Silicon mediante MLX.

El modelo resuelve el problema de compactar un LLM de 4B (2.812.391.936 parametros en pesos) en un artefacto de 3,87 GB que pueda ejecutarse con kernels Metal estandar y un pico de 10,97 GB de memoria GPU en un Apple M4 Pro de 24 GB. Segun la telemetria del autor, alcanza 27,22 tok/s en decodificacion y 193,99 tok/s en prefill, con un TTFT p50 de 0,176 s y perplexity 2,52 en la prueba ModelProbe.

Su relevancia ahora es acotada: se trata de una conversion experimental con 0 descargas y 0 likes, con solo dos prompts de validacion ejecutados y con un fallo de truncado en la prueba de generacion de codigo. Es util como referencia tecnica del formato LAMQ-LM4 y del ecosistema `basalt`, no como sustituto listo para produccion del modelo base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con 24 capas recurrentes (estado recurrente reportado por el autor); no se detalla si es hibrida |
| Parametros totales | 2.812.391.936 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits LAMQ-LM4 (group_size=64, 200 modulos empaquetados `.lamq_codes`/`.lamq_scales`); el tag tambien menciona 8-bit sin detalle |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (923 tensores totales) con empaquetado LAMQ-LM4, formato propio consumido por `basalt` sobre MLX |
| Libreria | mlx |
| Pipeline | text-generation |
| Tamano del repositorio | 3,9 GB (artefacto reportado: 3,87 GB) |
| Modelo base | mlx-community/Qwen3.5-4B-4bit |

## Arquitectura y entrenamiento
No se han publicado detalles de entrenamiento en la informacion disponible: no hay numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones de atencion documentadas por el autor. La unica informacion arquitectonica es la presencia de 24 capas recurrentes verificadas como sanas (0 no finitas, 0 saturadas) en la telemetria del autor, lo que apunta a una arquitectura Qwen3.5 con componentes recurrentes ademas de atencion.

El proceso seguido es una reconversion de precision: se parte de `mlx-community/Qwen3.5-4B-4bit` y se ejecuta `basalt models convert --to lamq:lm4`, que empaqueta 200 modulos en codigos y escalas LAMQ con group_size=64. La carga actual de `basalt` descomprime los pesos en memoria al cargar (10,97 GB de pico y 0 hits de kernels Metal personalizados), por lo que el ahorro de disco no se traduce todavia en un kernel fusionado nativo; la optimizacion de un kernel LAMQ-LM4 fusionado esta pendiente segun el autor.

## Capacidades
- Generacion de texto conversacional en ingles (pipeline `text-generation`, con etiqueta `conversational`).
- Respuesta factual verificada en la prueba de humo: a "What is the capital of France?" devuelve exactamente "The capital of France is Paris.".
- Generacion de codigo: no acreditada. En el prompt `is_prime` consumio 39 tokens de razonamiento y alcanzo el limite de 160 tokens sin cerrar el bloque de codigo (`budget_truncation_rate=1.0`), por lo que no se reclama ninguna prueba AST completa.
- Modo de razonamiento: el autor menciona tokens de razonamiento en la prueba de humo, sin especificar un modo thinking configurable.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (los idiomas no estan declarados en el Hub).
- Vision y audio: no disponibles.

## Casos de uso
- Prototipado de inferencia local en Apple Silicon: servir el modelo con `basalt serve --rest --model goodmai/Qwen3.5-4B-LAMQ-LM4-MLX` en un M4 Pro de 24 GB para validar latencias reales (27,22 tok/s de decodificacion, 0,176 s de TTFT p50) antes de adoptar el formato en un pipeline propio.
- Evaluacion del formato LAMQ-LM4: usar este repositorio como caso de prueba para medir la perdida de calidad de la cuantizacion frente al base `mlx-community/Qwen3.5-4B-4bit`, comparando perplexity (2,52 en ModelProbe) y entropia media (1,43 nats).
- Benchmarking de kernels Metal: el modelo permite comprobar el comportamiento actual del loader de `basalt` (pesos descomprimidos en carga, 10,97 GB de pico, 216,62 GB/s de ancho de banda alcanzado, 79,3% del maximo de 273 GB/s) y medir la mejora cuando llegue el kernel fusionado.
- Chat ligero de preguntas y respuestas factuales en ingles: el unico caso respaldado por una salida verificada es la respuesta directa a preguntas de conocimiento general; es adecuado solo con prompts cortos y sin requisitos de razonamiento largo.
- Monitorizacion de salud de modelos recurrentes: la telemetria de estado recurrente (24 capas, 0 no finitas, 0 saturadas) sirve como utilidad de diagnostico en pipelines de conversion, no como caso de uso de producto.
- Integracion en pruebas de regresion de cuantizacion: incorporar el script de conversion (`basalt models convert --to lamq:lm4`) y las metricas de Gate C a un CI que verifique que futuras versiones del loader mantienen el pico de memoria y el throughput.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La telemetria propia del autor en Apple M4 Pro de 24 GB es la siguiente:

| Metrica | Valor medido |
|---|---|
| Formato | lamq:lm4 |
| Tamano del artefacto | 3,87 GB |
| Decodificacion | 27,22 tok/s |
| Prefill | 193,99 tok/s |
| TTFT (p50) | 0,176 s |
| Ancho de banda de memoria alcanzado | 216,62 GB/s (79,3% de 273 GB/s) |
| Memoria GPU pico | 10,97 GB |
| Perplexity (ModelProbe) | 2,52 |
| Entropia media | 1,43 nats |
| Tiempo total de ModelProbe | 1,516 s |
| Truncado por presupuesto en prueba de codigo | 1,0 (39 tokens de razonamiento, limite de 160 tokens) |

## Requisitos de hardware
- Memoria: pico medido de 10,97 GB de GPU/VRAM en Apple M4 Pro de 24 GB, porque el loader actual descomprime los pesos en memoria. En un dispositivo Apple Silicon se recomienda al menos 16 GB unificados por el margen operativo; 24 GB es la configuracion verificada.
- Acelerador: disenado para Apple Silicon (M4 Pro verificado). GPU NVIDIA o AMD no estan soportadas por MLX de forma nativa.
- GPUs consumer: no es un caso de GPU discreta; en Apple, cualquier chip con 16 GB o mas unificados es la referencia practica, sin mediciones publicadas fuera del M4 Pro.
- Despliegue: `basalt serve --rest --model goodmai/Qwen3.5-4B-LAMQ-LM4-MLX` segun el autor. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato LAMQ-LM4 es propio de `basalt` y los pesos no son GGUF ni safetensors estandar.
- Latencia y throughput: 0,176 s de TTFT p50, 27,22 tok/s de decodificacion y 193,99 tok/s de prefill con build Release en M4 Pro de 24 GB.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Qwen3.5-4B-LAMQ-LM4-MLX | 2.812.391.936 | No disponible | LAMQ-LM4 4 bits (group_size=64) | Apache-2.0 | Hub, MLX/basalt, 0 descargas |
| mlx-community/Qwen3.5-4B-4bit (base) | No disponible | No disponible | 4 bits MLX estandar | Apache-2.0 (lineage) | Hub, MLX |
| Qwen3.5-4B original | No disponible | No disponible | 16 bits normalmente | No disponible en la informacion | Hub |

Nota: no hay datos de rendimiento de benchmarks comparativos entre estas variantes en la informacion proporcionada, y no se dispone de mediciones del base `mlx-community/Qwen3.5-4B-4bit` en el mismo hardware.

## Limitaciones y advertencias
- Rendimiento de codigo no acreditado: el unico prompt de codigo ejecutado (`is_prime`) se truncó a 160 tokens (`budget_truncation_rate=1.0`), por lo que no hay evidencia de generacion de codigo correcta.
- Telemetria de calidad minima: la evaluacion se reduce a dos prompts de humo y a un ModelProbe con perplexity 2,52 y entropia media 1,43 nats, sin conjunto de validacion publicado.
- Riesgo de alucinacion: no hay mediciones de alucinacion; con solo una respuesta factual verificada, no puede descartarse.
- Sesgos: no se describen analisis de sesgos en la informacion disponible.
- Idiomas: el Hub no declara idiomas soportados; las pruebas estan en ingles y no hay evidencia para castellano u otros idiomas.
- Contexto: la longitud de contexto no esta publicada, lo que impide garantizar conversaciones largas.
- Licencia y linaje: Apache-2.0 en este repositorio, pero es una reconversion de un modelo de terceros (`mlx-community/Qwen3.5-4B-4bit`); conviene revisar los terminos del linaje del modelo original antes de uso comercial.
- Dependencia de herramienta: el formato LAMQ-LM4 solo se consume con `basalt` (commit `692556b8124c`, binario Release con SHA-256 `01ef236e5dde9f2e...`), una version muy concreta; no es portable a otros runtimes.
- Sin kernel fusionado: los pesos se descomprimen al cargar (10,97 GB de pico, 0 hits de kernels Metal personalizados), de modo que la ventaja de un artefacto de 3,87 GB desaparece en memoria durante la inferencia.
- Madurez: 0 descargas y 0 likes, publicado el 2026-12-29; no hay evidencia de uso en produccion.
- Posible inconsistencia de metadatos: la tarjeta indica cuantizacion de 4 bits pero los tags incluyen "8-bit", sin explicacion del autor.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/goodmai/Qwen3.5-4B-LAMQ-LM4-MLX
- Modelo base: https://huggingface.co/mlx-community/Qwen3.5-4B-4bit
- Repositorio de la herramienta basalt: https://github.com/goodmai/basalt
- Paper, blog o demo asociados: no disponibles en la informacion proporcionada.
