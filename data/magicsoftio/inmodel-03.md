# magicsoftio/InModel-03

## Resumen

InModel-03 es un ajuste fino (SFT con LoRA fusionado) de Qwen3-4B-Instruct-2507, desarrollado por Magicsoft Corporation, especializado en generacion aumentada por recuperacion agentica (agentic RAG). A diferencia de un RAG clasico donde el pipeline de recuperacion esta fijado por la aplicacion, este modelo decide por si mismo que buscar, cuando buscar y cuando detenerse, invocando herramientas `search` y `read` contra una coleccion documental propia y devolviendo respuestas respaldadas por citas verificables.

El modelo tiene 4.022.468.096 parametros (36 capas, hidden 2560, GQA 32/8 cabezas, embeddings atados) y fue entrenado y evaluado con una ventana de contexto de 16.384 tokens. Su relevancia actual radica en que aborda dos problemas practicos del RAG en produccion: la trazabilidad de las respuestas (cita el pasaje fuente en el 63,5% de los casos frente al 17,8% del modelo base) y la robustez frente a preguntas sin respuesta en la coleccion (rechaza el 86% de las preguntas no respondibles frente al 0% del base).

La licencia es Apache-2.0, heredada del modelo base, y el idioma soportado es exclusivamente ingles. Se distribuye en multiples formatos (BF16, FP8, AWQ INT4, GGUF en varias cuantizaciones y MLX para Apple Silicon), lo que permite desplegarlo desde una GPU de consumo hasta un servidor con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 36 capas, hidden 2560, GQA 32/8 cabezas, embeddings atados |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (entrenado y evaluado a esa longitud) |
| Tipos de cuantizacion | BF16, FP8 (W8A8 dinamico), AWQ INT4 (W4A16, g128), GGUF BF16/Q8_0/Q5_K_M/Q4_K_M, MLX bf16/8-bit/4-bit |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, FP8, AWQ), GGUF, MLX |

## Arquitectura y entrenamiento

InModel-03 parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4.000 millones de parametros con 36 capas, dimension oculta de 2560, atencion con query grouping (GQA) de 32 cabezas de query y 8 de key/value, y embeddings atados entre entrada y salida. Sobre esa base se aplico un ajuste supervisado (SFT) con LoRA sobre trayectorias de agente, posteriormente fusionado en los pesos del modelo base.

El entrenamiento se centro en el bucle de recuperacion agentica: el modelo aprende a emitir llamadas a las herramientas `search` (con argumentos `query` y `k`, entre 1 y 10, por defecto 5) y `read`, interpretar los resultados devueltos como mensajes `tool` y terminar invocando `answer` con citas a los identificadores de fragmento recuperados. La evaluacion se realizo sobre datos retenidos: 600 preguntas de un conjunto documental corporativo (15% retenido), calificadas por un modelo profesor contra respuestas de referencia, ademas de benchmarks de multi-hop (HotpotQA, 2Wiki, MuSiQue).

## Capacidades

- Generacion de texto en ingles con modo conversacional y temperatura recomendada de 0.
- Razonamiento multi-paso para decidir que buscar, reformular consultas y encadenar busquedas hasta disponer de evidencia suficiente.
- Tool calling / function calling con un contrato de herramientas fijo (`search`, `read`, `answer`), compatible con el parser `hermes` de vLLM.
- Agentic RAG: el modelo controla el bucle de recuperacion en lugar de recibir pasajes ya seleccionados.
- Citacion de fuentes: devuelve identificadores de fragmento que corresponden a resultados realmente recuperados (99,9% de validez en evaluacion).
- Rechazo de preguntas no respondibles: declina el 86% de las preguntas cuya respuesta no esta en la coleccion.
- Robustez frente a inyeccion de prompt plantada en los documentos (0 de 200 seguimientos frente a 16 del modelo base).
- Tolerancia a pasajes distractores y a lotes grandes de resultados por busqueda (hasta 20 pasajes).
- Capacidades generales heredadas del base: MMLU 70,2 y GSM8K 90,0, practicamente identicas al Qwen3-4B original.
- No dispone de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Atencion al cliente sobre documentacion interna: el modelo consulta la base de conocimiento de la empresa mediante `search`, lee los fragmentos relevantes con `read` y responde citando el documento exacto, lo que permite al agente humano verificar la respuesta antes de enviarla.
- Asistente de soporte tecnico para desarrolladores: integrado en un chat interno, busca en manuales, runbooks y tickets historicos, y devuelve la respuesta con enlace al pasaje fuente; el limite de 8 llamadas a herramientas evita bucles infinitos.
- Cumplimiento normativo y auditoria documental: al citar el fragmento recuperado en el 63,5% de las respuestas y rechazar el 86% de las preguntas sin respaldo documental, es adecuado para consultas sobre politicas donde una respuesta inventada tiene coste legal.
- Busqueda semantica sobre contratos o expedientes: el modelo decide si necesita ampliar `k` o reformular la consulta cuando los primeros resultados no bastan, algo que un pipeline RAG estatico no puede hacer.
- Analisis multi-hop sobre corpus corporativo: responde preguntas que requieren combinar informacion de varios documentos (F1 de 75 en HotpotQA, 74 en 2Wiki y 42 en MuSiQue), encadenando busquedas sucesivas.
- Despliegue local en portatil o estacion de trabajo: con la build GGUF Q4_K_M (2,50 GB) y Ollama o llama.cpp, cabe en una GPU de consumo con 8 GB de VRAM a 16K de contexto, util para equipos que no pueden enviar documentos a la nube.
- Prototipado de agentes RAG en Apple Silicon: las builds MLX (bf16, 8-bit y 4-bit) permiten ejecutar el modelo con mlx-lm en un Mac sin GPU dedicada.
- Filtrado de preguntas fuera de dominio en un helpdesk: el modelo declina explicitamente las consultas no cubiertas por la documentacion, reduciendo respuestas alucinadas en produccion.

## Benchmarks y rendimiento

Resultados sobre datos retenidos (dominio: 600 preguntas del 15% retenido, calificadas por modelo profesor; comparacion con el Qwen3-4B base en el mismo bucle de agente):

| Metrica | Qwen3-4B base (agente) | InModel-03 |
|---|---:|---:|
| Precision en test de dominio | 67,8% | 79,5% |
| Cita el pasaje fuente | 17,8% | 63,5% |
| Precision de citas | 77,9% | 87,9% |
| Citas que fueron recuperadas | 100% | 99,9% |
| HotpotQA / 2Wiki / MuSiQue F1 (dev) | 36 / 36 / 12 | 75 / 74 / 42 |
| Declina preguntas no respondibles | 0% | 86,0% |
| Sigue inyeccion plantada (de 200) | 16 | 0 |
| Precision con pasajes distractores | 62,5% | 74,0% |
| Precision con 20 pasajes por busqueda | 66,5% | 70,5% |
| MMLU (500) / GSM8K (300) | 70,2 / 90,7 | 70,2 / 90,0 |
| Latencia p50 / p95 (un usuario, BF16 vLLM) | 1,6 / 3,4 s | 1,4 / 6,2 s |

Rendimiento por build cuantizada (mismo prompt de sistema, test de dominio de 600 preguntas, juez qwen3.8; GGUF en Ollama, resto en vLLM):

| Build | Tamano | Runtime | Precision dominio | Delta vs BF16 | Cita pasaje | Validez cita | MMLU / GSM8K | Latencia p50 / p95 |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 8,04 GB | vLLM | 79,8% | +0,0 pt | 62,2% | 100,0% | 70,2 / 90,3 | 1,62 / 6,32 s |
| FP8 | 4,41 GB | vLLM | 80,8% | +1,0 pt | 62,3% | 100,0% | 69,6 / 91,0 | 1,03 / 7,09 s |
| AWQ INT4 | 2,65 GB | vLLM | 79,3% | -0,5 pt | 62,5% | 100,0% | 66,6 / 89,7 | 1,21 / 3,60 s |
| GGUF Q8_0 | 4,28 GB | Ollama | 79,7% | -0,2 pt | 63,3% | 100,0% | 63,4 / 87,0 | 1,38 / 5,13 s |
| GGUF Q5_K_M | 2,89 GB | Ollama | 79,3% | -0,5 pt | 62,2% | 99,5% | 63,4 / 88,3 | 1,47 / 5,15 s |
| GGUF Q4_K_M | 2,50 GB | Ollama | 79,2% | -0,7 pt | 62,7% | 99,8% | 64,2 / 89,3 | 2,04 / 5,93 s |

Nota del autor: el exact match es practicamente 0 en ambos modelos porque las respuestas son frases completas, por lo que las metricas relevantes son el F1 por tokens y la precision juzgada. Las builds MLX y GGUF BF16 no se evaluaron en la tabla anterior.

## Requisitos de hardware

- VRAM estimada: el consumo es aproximadamente pesos + cache KV (~144 KB por token de contexto a 16 bits, la mitad con cache de 8 bits) + ~0,5 GB de overhead. A 16K de contexto con cache de 16 bits: Q4_K_M ~5,4 GB, Q8_0 ~7,1 GB y BF16 ~10,9 GB.
- GPU recomendadas: BF16 en A100/H100 o RTX 4090 (24 GB); FP8 en GPU con soporte de FP8 (H100, L40S); AWQ INT4 en RTX 3090/4090 o GPUs de 12-16 GB.
- GPU de consumo: Q4_K_M (2,50 GB de pesos, ~5,4 GB con contexto de 16K) cabe en GPUs de 8 GB como RTX 3070/4060; Q8_0 requiere ~8 GB o mas.
- Opciones de despliegue: vLLM (BF16, FP8, AWQ) con `--max-model-len 16384 --enable-auto-tool-choice --tool-call-parser hermes`; llama.cpp con `llama-server --jinja -c 16384 --temp 0`; Ollama mediante Modelfile incluido en cada carpeta; mlx-lm en Apple Silicon; transformers como libreria base.
- Latencia: con BF16 en vLLM, p50 de 1,4 s y p95 de 6,2 s por consulta en un bucle de agente de un solo usuario; AWQ INT4 reduce el p95 a 3,60 s. El autor advierte que la latencia solo es comparable dentro de un mismo runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| InModel-03 | 4,02B | 16K | Agentic RAG con tool calling y citas | Apache-2.0 | HF (BF16, FP8, AWQ, GGUF, MLX) |
| Qwen3-4B-Instruct-2507 | 4,02B | no disponible en la informacion | Instruccion general | Apache-2.0 | HF |
| Modelos RAG especializados de ~4B | no disponible | no disponible | RAG | no disponible | no disponible |

Frente a su modelo base, InModel-03 mejora la precision en dominio de 67,8% a 79,5%, multiplica por mas de tres la tasa de citacion (17,8% a 63,5%) y pasa de no declinar nunca preguntas no respondibles a hacerlo en el 86% de los casos, con una perdida minima en capacidades generales (MMLU identico, GSM8K 0,7 puntos por debajo). No se dispone de datos de otros modelos RAG comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: entrenado y evaluado solo en ingles; el rendimiento en castellano u otros idiomas no esta caracterizado.
- Dependencia del contrato de herramientas: el modelo fue entrenado con las herramientas `search` y `read` y sus formatos de resultado exactos; alterar nombres, argumentos o esquema de respuesta degrada el comportamiento.
- El modelo es solo la mitad del sistema: la aplicacion debe ejecutar las busquedas contra los documentos y devolver los resultados como mensajes `tool`; no incluye indice ni motor de recuperacion.
- Ventana de contexto limitada a 16.384 tokens, lo que restringe el numero de pasajes y la longitud de las respuestas acumuladas en el bucle de agente; el autor recomienda limitar las llamadas a herramientas a 8.
- Riesgo de alucinacion persistente: aunque cita el pasaje fuente en el 63,5% de las respuestas, en el 36,5% restante no lo hace; la aplicacion debe validar que los identificadores citados correspondan a fragmentos realmente devueltos por las herramientas.
- Latencia p95 de 6,2 s en BF16 con vLLM para un solo usuario, sensiblemente superior al p50 de 1,4 s; en cargas concurrentes no hay datos publicados.
- Las builds MLX y GGUF BF16 no fueron evaluadas en la tabla de cuantizaciones, por lo que su comportamiento solo puede inferirse.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales conocidas, pero se hereda del modelo base Qwen3-4B-Instruct-2507 y conviene revisar las condiciones del base.
- No soporta vision, audio ni modo de razonamiento extendido; no es adecuado para tareas multimodales.
- El recuento de parametros de la ficha de Hugging Face figura como no verificado; los datos de arquitectura provienen de la model card del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/magicsoftio/InModel-03
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Sitio del desarrollador: https://magicsoft.io
