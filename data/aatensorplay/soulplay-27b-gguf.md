# AATensorPlay/SoulPlay-27B-GGUF

## Resumen

SoulPlay-27B-GGUF es el repositorio de cuantizaciones oficiales en formato GGUF del modelo SoulPlay-27B, desarrollado por AATensorPlay (TensorPlay) a partir de Qwen/Qwen3.8-27B. Incluye cuatro niveles de cuantizacion (Q4_K_M, Q5_K_M, Q6_K y Q8_0) generados con imatrix, ademas de un proyector de vision F16 (`mmproj`) que habilita capacidades multimodales cuando se empareja con cualquiera de las cuantizaciones. Los ficheros estan pensados para ejecutarse en Ollama, llama.cpp, LM Studio, PocketPal AI y ChatterUI.

Con 27.320.697.856 parametros en los pesos completos y un tamano de repositorio de 89,1 GB, el modelo es un transformer conversacional de gran tamano orientado a generacion de texto y razonamiento multimodal. Su relevancia inmediata radica en que combina licencia Apache-2.0 con soporte nativo para herramientas de inferencia local de amplia adopcion, lo que facilita el despliegue en entornos de produccion y en estaciones de trabajo con 24 GB de VRAM o en sistemas unificados de 32 GB.

El repositorio fue creado el 26 de diciembre de 2026 y actualizado el 28 de diciembre de 2026, con 6.997 descargas y 2 likes en el Hub. La model card documenta una evaluacion propia en EQ-Bench (50 items) donde SoulPlay-27B en BF16 obtiene 76,80 puntos frente a los 73,60 de OmniDimen-e en BF16 y los 72,80 de OmniDimen-e en Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer conversacional multimodal (base Qwen3.8-27B); no se detalla si es MoE o densa |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (configuracion recomendada en la model card; no se indica el maximo nativo) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector de vision F16 (mmproj); edicion adicional W4A16 (`.mega`) en repo separado |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con fichero mmproj GGUF F16 para vision); BF16 y W4A16 en repos separados |

Detalle de ficheros GGUF:

| Fichero | Cuantizacion | Tamano | BPW | Memoria recomendada |
|---|---|---|---|---|
| `SoulPlay-27B-Q4_K_M.gguf` | Q4_K_M | 15,84 GiB | 4,98 | 24 GB VRAM / 32 GB unificada |
| `SoulPlay-27B-Q5_K_M.gguf` | Q5_K_M | 18,29 GiB | 5,75 | 24 GB VRAM / 32 GB unificada |
| `SoulPlay-27B-Q6_K.gguf` | Q6_K | 20,89 GiB | 6,57 | 32 GB VRAM / 48 GB unificada |
| `SoulPlay-27B-Q8_0.gguf` | Q8_0 | 27,05 GiB | 8,50 | 32-48 GB VRAM / 64 GB unificada |
| `mmproj-SoulPlay-27B-F16.gguf` | F16 (mmproj) | 884,6 MiB | no disponible | Soporte de vision (emparejar con cualquier cuantizacion) |

## Arquitectura y entrenamiento

SoulPlay-27B es un fine-tune de Qwen/Qwen3.8-27B, segun indica la model card, realizada por el equipo de Qwen y ajustada posteriormente por TensorPlay con su infraestructura TensorPlay Mega sobre GPU domesticas MetaX C550. El repositorio no detalla la arquitectura interna (densa o MoE), el numero de capas, la dimension de los embeddings ni el mecanismo de atencion; la etiqueta `qwen3_5` aparece en los tags del Hub, aunque la model card cita como base Qwen3.8-27B, por lo que la correspondencia exacta entre nomenclaturas no queda documentada.

No se publican datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otros metodos de alineacion. La model card indica que el modelo usa un modo de razonamiento con `reasoning_effort="medium"` por defecto y documenta etiquetas think en la configuracion de Ollama (Modelfile incluido en el repositorio). Las cuantizaciones GGUF se generaron con imatrix, y la edicion W4A16 en formato `.mega` se distribuye como fichero separado de 18,12 GiB.

## Capacidades

- Generacion de texto conversacional multi-turno en chino e ingles.
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort`), con `medium` como valor por defecto documentado.
- Capacidades de vision mediante el proyector `mmproj-SoulPlay-27B-F16.gguf` emparejado con cualquiera de las cuantizaciones.
- Soporte de `tool calling` / function calling mediante API compatible con OpenAI (`endpoints_compatible`) expuesta por `llama-server` y `megainfer-server`.
- Integracion con flujos de agentes a traves de la API compatible con OpenAI y la configuracion de contexto de 8192 tokens.
- Ejecucion local en clientes de escritorio y moviles: Ollama, llama.cpp, LM Studio, PocketPal AI y ChatterUI.
- Evaluacion documentada en EQ-Bench (50 items), suite orientada a inteligencia emocional y conversacional.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un contexto de 8192 tokens y un modo de razonamiento configurable, lo que permite mantener el hilo de una consulta y aplicar esfuerzo de razonamiento medio para respuestas equilibradas en latencia y calidad.
- Asistente local de escritorio con interfaz grafica: se puede cargar en LM Studio o llama.cpp con la cuantizacion Q4_K_M (15,84 GiB) en una GPU de 24 GB, ofreciendo respuestas privadas sin salida a la nube mediante la API compatible con OpenAI.
- Analisis de imagenes en local: emparejando `mmproj-SoulPlay-27B-F16.gguf` con Q5_K_M o Q6_K se habilita vision para tareas como descripcion de capturas, extraccion de texto de imagenes o soporte a usuarios que adjuntan capturas de pantalla.
- Integracion en pipelines de agentes: la API compatible con OpenAI de `llama-server` o `megainfer-server` permite exponer el modelo a frameworks de agentes que requieran tool calling y multiple razonamiento por pasos, con control de temperatura (0,7), `top_p` (0,9) y `top_k` (20) para respuestas deterministas o creativas segun el caso.
- Generacion de codigo asistida en editor o CI: el modelo puede servir como backend de autocompletado o revision de codigo a traves de la API compatible, siempre que el contexto de 8192 tokens sea suficiente para el fichero o fragmento analizado.
- Despliegue movil con PocketPal AI o ChatterUI: con Q4_K_M (4,98 BPW) el modelo cabe en dispositivos con 24 GB de memoria o en sistemas unificados de 32 GB, permitiendo asistentes conversacionales sin conexion en iOS y Android.
- Evaluacion comparativa de calidad conversacional: la model card incluye resultados en EQ-Bench que permiten usar el modelo como referencia en pruebas de empatia y consistencia conversacional dentro de un banco de pruebas interno.

## Benchmarks y rendimiento

La model card solo publica resultados de EQ-Bench (50 items), evaluados con `temperature=0.0` y `max_tokens=2048`:

| Modelo | Precision | EQ-Bench (50) | Parse Rate | MAE (menor es mejor) |
|---|---|---|---|---|
| SoulPlay-27B | BF16 | 76,80 | 100% (50/50) | 1,160 |
| OmniDimen/OmniDimen-e | BF16 | 73,60 | 100% (50/50) | 1,320 |
| OmniDimen/OmniDimen-e | Q4_K_M | 72,80 | 98% (49/50) | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras suites estandar.

## Requisitos de hardware

- Q4_K_M (15,84 GiB): 24 GB de VRAM o 32 GB de memoria unificada. Cabe en GPU de consumo con 24 GB como la RTX 4090, y en sistemas Apple Silicon con 32 GB unificados.
- Q5_K_M (18,29 GiB): 24 GB de VRAM o 32 GB unificados.
- Q6_K (20,89 GiB): 32 GB de VRAM o 48 GB unificados.
- Q8_0 (27,05 GiB): 32-48 GB de VRAM o 64 GB unificados; no cabe en GPU de consumo de 24 GB.
- Proyector de vision F16: 884,6 MiB adicionales al cargar cualquier cuantizacion con multimodalidad.
- Edicion W4A16 (`.mega`, 18,12 GiB) y BF16 (51,75 GiB) disponibles en repositorios separados.
- Opciones de despliegue: Ollama (`ollama run hf.co/AATensorPlay/SoulPlay-27B-GGUF:Q4_K_M`), llama.cpp (`llama-server`), LM Studio, PocketPal AI, ChatterUI y MegaInfer (`megainfer-server`).
- Configuracion recomendada por el autor: `temperature=0.7`, `top_p=0.9`, `top_k=20`, `repeat_penalty=1.05`, `num_ctx=8192`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark EQ-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoulPlay-27B (BF16) | 27,32 B | 8192 tokens recomendados | 76,80 (BF16) | Apache-2.0 | HF, ModelScope, GGUF, W4A16 |
| OmniDimen/OmniDimen-e | no disponible | no disponible | 73,60 (BF16) / 72,80 (Q4_K_M) | no disponible | referencia en la model card |
| Qwen/Qwen3.8-27B (base) | no disponible | no disponible | no disponible | no disponible en esta fuente | HF como modelo base citado |

No se dispone de otros modelos comparable de 27 B con datos verificables en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Idiomas: la model card solo declara soporte de chino e ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto limitado: la configuracion recomendada es de 8192 tokens, por debajo de otros modelos modernos de rango similar.
- No hay documentacion sobre sesgos, toxicidad o seguridad; el autor no publica evaluaciones al respecto.
- Riesgo de alucinacion inherente a los modelos generativos de este tamano; no se aportan metricas de fidelidad ni de calibracion.
- La evaluacion publicada se limita a EQ-Bench con 50 items, insuficiente para caracterizar rendimiento general (razonamiento, codigo, matematicas).
- El repositorio GGUF pesa 89,1 GB; la descarga completa requiere espacio y ancho de banda considerables. Los ficheros individuales van de 15,84 GiB a 27,05 GiB.
- La licencia Apache-2.0 permite uso comercial, pero el modelo es un fine-tune de Qwen/Qwen3.8-27B: deben revisarse las condiciones de la licencia del modelo base antes de redistribuir derivados.
- Las cuantizaciones por debajo de Q4_K_M no se distribuyen oficialmente; el autor desaconseja cuantizaciones menores por perdida de calidad conversacional segun la model card.
- La model card menciona GPU MetaX C550 para el desarrollo, pero no aporta datos de rendimiento en GPU NVIDIA o AMD; el throughput real depende del backend y del hardware no validado por el autor.
- El estado del repositorio lleva pocos dias activo (creado el 26 de diciembre de 2026) y la model card puede cambiar sin aviso.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/AATensorPlay/SoulPlay-27B-GGUF
- Modelo base BF16: https://huggingface.co/AATensorPlay/SoulPlay-27B
- Edicion W4A16: https://huggingface.co/AATensorPlay/SoulPlay-27B-W4A16
- ModelScope (GGUF): https://modelscope.cn/models/TensorPlay/SoulPlay-27B-GGUF
- ModelScope (BF16): https://modelscope.cn/models/TensorPlay/SoulPlay-27B
- ModelScope (W4A16): https://modelscope.cn/models/TensorPlay/SoulPlay-27B-W4A16
- Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio de SoulPlay: https://soul.tensorplay.cn/
- Guia de despliegue: https://soul.tensorplay.cn/deploy/
- Blog de lanzamiento (EN): https://blog.tensorplay.cn/en/posts/soulplay-27b-tensorplay-mega/
- Blog de lanzamiento (ZH): https://blog.tensorplay.cn/zh/posts/soulplay-27b-tensorplay-mega/
- TensorPlay: https://www.tensorplay.cn/
- MegaInfer (GitHub): https://github.com/ohtensorplay/megainfer
- GitHub de TensorPlay: https://github.com/ohtensorplay
- Blog de ingenieria: https://blog.tensorplay.cn/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
