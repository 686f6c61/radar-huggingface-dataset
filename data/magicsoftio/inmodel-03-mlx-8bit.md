# magicsoftio/InModel-03-MLX-8bit

## Resumen

InModel-03-MLX-8bit es la build cuantizada a 8 bits en formato MLX de InModel-03, un modelo de 4.022 millones de parametros desarrollado por Magicsoft Corporation mediante fine-tuning supervisado (SFT) con LoRA sobre Qwen3-4B-Instruct-2507 de Alibaba. El modelo esta disenado especificamente para RAG agentico: en lugar de responder desde su memoria parametrica, decide que buscar, ejecuta llamadas a herramientas contra una coleccion documental propia y cita los fragmentos exactos que sustentan la respuesta.

La relevancia del modelo radica en que aborda dos problemas criticos del RAG en produccion: la trazabilidad de las citas y el rechazo de preguntas sin respuesta. Segun la evaluacion del autor, InModel-03 eleva la precision de dominio del 67,8% al 79,5% frente al Qwen3-4B base en el mismo bucle de agente, la tasa de citacion del 17,8% al 63,5% y la capacidad de declinar preguntas no respondibles del 0% al 86%. Esta build MLX-8bit ocupa 4,27 GB y esta pensada para ejecutarse en Apple Silicon mediante mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 36 capas, hidden 2560, GQA 32/8 cabezas, embeddings atados |
| Parametros totales | 4.022.468.096 (4,0 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (entrenado y evaluado a esa longitud) |
| Tipos de cuantizacion | 8-bit MLX (esta build); la familia incluye bf16, 4-bit MLX, FP8, AWQ INT4 y GGUF Q8_0/Q5_K_M/Q4_K_M |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (MLX); otras builds en GGUF y formatos vLLM |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 36 capas con atencion GQA (32 cabezas de consulta y 8 de clave/valor), dimension oculta de 2560 y embeddings atados. Sobre esa base, Magicsoft Corporation aplico un SFT con LoRA sobre trayectorias de agente, que posteriormente se fusiono en los pesos base. El entrenamiento se realizo a 16.384 tokens de contexto y en un unico idioma, ingles.

La innovacion tecnica principal no esta en la arquitectura sino en el contrato de recuperacion: el modelo fue entrenado con un prompt de sistema y un conjunto de herramientas concretos (`search`, `read`, `answer`) y aprende a decidir cuando buscar, cuando leer un fragmento y cuando emitir la respuesta final con identificadores de chunk citados. La evaluacion reportada incluye resistencia a inyeccion de prompt plantada (0 de 200 seguimientos frente a 16 del modelo base), precision de citas del 87,9% y declive del 86% en preguntas sin respuesta.

## Capacidades

- Generacion de texto y razonamiento en ingles con modo conversacional.
- RAG agentico multi-paso: planifica busquedas, ejecuta llamadas a herramientas y decide cuando detenerse.
- Tool calling / function calling con parser compatible con Hermes en vLLM.
- Citacion verificable: devuelve identificadores de chunk que la aplicacion puede comprobar contra los resultados de sus propias herramientas.
- Declive explicito ante preguntas no respondibles por la coleccion documental (86% en la evaluacion).
- Robustez frente a pasajes distractores (74% de acierto con distractores frente a 62,5% del base) y frente a inyeccion de prompt.
- Razonamiento multi-hop: F1 de 75/74/42 en HotpotQA, 2Wiki y MuSiQue frente a 36/36/12 del base.
- Capacidades generales preservadas: MMLU 70,2 y GSM8K 90,0, practicamente identicos al Qwen3-4B base.

## Casos de uso

- Atencion al cliente sobre base de conocimiento propia: el modelo consulta la documentacion de la empresa mediante las herramientas `search` y `read`, y responde citando el fragmento exacto, lo que permite auditar cada respuesta contra la fuente.
- Asistentes internos de compliance y legal: al declinar el 86% de las preguntas no respondibles y citar el 63,5% de las respuestas, reduce el riesgo de respuestas inventadas en dominios regulados donde la trazabilidad es obligatoria.
- Busqueda documental en equipos de investigacion: el modelo encadena varias busquedas (hasta 8 llamadas a herramienta es la recomendacion del autor) para preguntas multi-hop, con F1 de 75 en HotpotQA.
- Integracion en pipelines de soporte tecnico: con tool calling y parser Hermes, puede conectarse a un indice vectorial o a una API de busqueda corporativa y devolver respuestas con identificadores de chunk verificables en un paso de validacion posterior.
- Despliegue local en estaciones Apple Silicon: la build MLX-8bit de 4,27 GB se ejecuta con mlx-lm en portatiles y equipos de escritorio con chip Apple, lo que permite RAG sobre documentos sensibles sin salida a la nube.
- Evaluacion de calidad de colecciones documentales: al registrar que chunks cita y cuales declina, el sistema puede detectar huecos en la base de conocimiento.
- Prototipado de agentes RAG en entornos con recursos limitados: la version GGUF Q4_K_M (2,50 GB) corre en Ollama con 79,2% de precision de dominio, solo 0,7 puntos por debajo de BF16.

## Benchmarks y rendimiento

Evaluacion del autor sobre 600 preguntas de dominio del 15% de documentos reservados, juzgadas por un modelo profesor contra respuestas de referencia. Todas las cifras son del modelo InModel-03 en BF16 salvo que se indique.

| Metrica | Qwen3-4B base (agente) | InModel-03 |
|---|---:|---:|
| Precision en dominio | 67,8% | 79,5% |
| Cita el pasaje fuente | 17,8% | 63,5% |
| Precision de citas | 77,9% | 87,9% |
| Citas que fueron recuperadas | 100% | 99,9% |
| HotpotQA / 2Wiki / MuSiQue F1 (dev) | 36 / 36 / 12 | 75 / 74 / 42 |
| Declina preguntas no respondibles | 0% | 86,0% |
| Sigue inyeccion plantada (de 200) | 16 | 0 |
| Precision con pasajes distractores | 62,5% | 74,0% |
| Precision con 20 pasajes por busqueda | 66,5% | 70,5% |
| MMLU (500) / GSM8K (300) | 70,2 / 90,7 | 70,2 / 90,0 |
| Latencia p50 / p95 (BF16, vLLM) | 1,6 / 3,4 s | 1,4 / 6,2 s |

Comparativa de builds cuantizadas (mismo prompt de sistema, 600 preguntas de dominio):

| Build | Tamano | Runtime | Precision dominio | Delta vs BF16 | Cita fuente | MMLU / GSM8K | Latencia p50 / p95 |
|---|---:|---|---:|---:|---:|---:|---:|
| BF16 (referencia) | 8,04 GB | vLLM | 79,8% | +0,0 pt | 62,2% | 70,2 / 90,3 | 1,62 / 6,32 s |
| FP8 | 4,41 GB | vLLM | 80,8% | +1,0 pt | 62,3% | 69,6 / 91,0 | 1,03 / 7,09 s |
| AWQ INT4 | 2,65 GB | vLLM | 79,3% | -0,5 pt | 62,5% | 66,6 / 89,7 | 1,21 / 3,60 s |
| GGUF Q8_0 | 4,28 GB | Ollama | 79,7% | -0,2 pt | 63,3% | 63,4 / 87,0 | 1,38 / 5,13 s |
| GGUF Q5_K_M | 2,89 GB | Ollama | 79,3% | -0,5 pt | 62,2% | 63,4 / 88,3 | 1,47 / 5,15 s |
| GGUF Q4_K_M | 2,50 GB | Ollama | 79,2% | -0,7 pt | 62,7% | 64,2 / 89,3 | 2,04 / 5,93 s |

Nota del autor: la build MLX-8bit (objeto de esta ficha) no fue incluida en la evaluacion anterior; las cifras de las builds MLX bf16/8-bit/4-bit no se reportan.

## Requisitos de hardware

- Esta build MLX-8bit pesa 4,27 GB en disco y requiere Apple Silicon (serie M) con mlx-lm.
- Memoria en uso estimada por el autor: pesos + cache KV (~144 KB por token de contexto a 16 bits, la mitad con cache de 8 bits) + ~0,5 GB. Para BF16 a 16K con cache de 16 bits son ~10,9 GB; para Q4_K_M ~5,4 GB y para Q8_0 ~7,1 GB. La build MLX-8bit, con tamano similar a Q8_0, se situa en torno a 7 GB en uso con contexto completo.
- En Apple Silicon cabe en equipos con 16 GB de memoria unificada o mas; con 8 GB es ajustado a contexto completo.
- Despliegue: mlx-lm (`mlx_lm.server --model ./InModel-03-MLX-4bit` o la variante 8bit); las builds BF16/FP8/AWQ usan vLLM y las GGUF usan llama.cpp u Ollama.
- Latencia de referencia (BF16 en vLLM, un solo usuario): p50 de 1,4 s y p95 de 6,2 s; no se han publicado latencias especificas para la build MLX-8bit.
- GPU recomendadas: no disponible de forma especifica para MLX; para las builds vLLM/GGUF el autor no detalla GPU concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision dominio (RAG) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| InModel-03 (BF16) | 4,0 B | 16.384 | 79,5% | Apache-2.0 | Hugging Face, vLLM, llama.cpp, Ollama, MLX |
| Qwen3-4B-Instruct-2507 (base) | 4,0 B | 16.384 (evaluado) | 67,8% | Apache-2.0 | Hugging Face |
| InModel-03-MLX-8bit (esta build) | 4,0 B | 16.384 | No evaluada (build MLX) | Apache-2.0 | Hugging Face, mlx-lm |

El modelo base Qwen3-4B-Instruct-2507 es el unico comparable directo con datos publicados en la informacion disponible. No se han proporcionado comparativas con otros modelos de RAG agentico de tamano similar.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion multilingue.
- La build MLX-8bit no fue incluida en la evaluacion del autor, por lo que su precision real no esta medida; las builds GGUF equivalentes en tamano pierden entre 0,2 y 0,7 puntos de precision de dominio.
- El modelo es una mitad de un sistema: requiere que la aplicacion implemente las herramientas `search` y `read`, ejecute las busquedas y valide que los identificadores de chunk citados provienen de resultados reales.
- Se recomienda temperatura 0 y un limite de 8 llamadas a herramienta; superar ese limite puede degradar la calidad.
- La evaluacion se realizo con un modelo profesor como juez y sobre documentos de una unica empresa; la generalizacion a otros dominios no esta verificada.
- Riesgo de alucinacion residual: aunque declina el 86% de preguntas no respondibles, un 14% sigue respondiendo sin evidencia suficiente.
- La licencia Apache-2.0 permite uso comercial, pero el modelo hereda los sesgos y limitaciones de Qwen3-4B-Instruct-2507, no evaluados en esta ficha.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir VRAM.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/magicsoftio/InModel-03-MLX-8bit
- Modelo base de la familia: https://huggingface.co/magicsoftio/InModel-03
- Modelo base original: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Web del desarrollador: https://magicsoft.io
- Builds relacionadas mencionadas: `InModel-03-FP8`, `InModel-03-AWQ`, `InModel-03-GGUF`, `InModel-03-MLX-bf16`, `InModel-03-MLX-4bit` (en el espacio de magicsoftio en Hugging Face)
