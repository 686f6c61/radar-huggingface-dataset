# minimodels-ai/minimodels-fusion

## Resumen

minimodels-fusion es un checkpoint de decisión de 31B parámetros publicado por minimodels-ai, diseñado para tareas de clasificación de texto y selección de opciones (pipeline `text-classification`) bajo un esquema propietario denominado "Decision Index". El modelo se construye fusionando el backbone `google/gemma-4-31B-it` (a través de `MachinePulseAI/karpo-decision-31B`) con un delta LoRA de `PelaAI/KnowLine-31B-Gen2` aplicado con factor α = 0.40 sobre las 410 capas, conservando el `readout.safetensors` original y aplicando una calibración de temperatura fija (T = 1.5 para choice, noul y score).

Su relevancia radica en que se distribuye junto a un binario AOT precompilado ("Skyfall 1.1.34") específico para GPU Blackwell (`sm_120a`) que expone un servidor HTTP con el endpoint `POST /v1/systemone`, con una ventana máxima declarada de 49.152 tokens. El autor reporta resultados sobre el suite público "Official Decision Index 0.3" de 140.620 filas, con métricas de precisión y latencia medidas en RTX PRO 6000.

El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, se publicó el 23 de diciembre de 2026 y el repositorio ocupa 63,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone `google/gemma-4-31B-it`), con cabeza de decisión `readout.safetensors` y fusión de delta LoRA |
| Parametros totales | 31.273.088.876 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 49.152 tokens (`MAX_LEN = 49152`); atención global con online-softmax en tiles para `nk > 12.288` |
| Tipos de cuantizacion | No disponible (ejecución en BF16 en el binario de referencia) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 31B parámetros derivado de `google/gemma-4-31B-it`. La receta de construcción es explícita: se parte de `MachinePulseAI/karpo-decision-31B` y se fusiona el delta de un adaptador LoRA obtenido de `PelaAI/KnowLine-31B-Gen2` con la fórmula `W = W_karpo + 0.40 * (B @ A)`, aplicando la fusión en las 410 capas del backbone, saltando `knowline.final_norm` y manteniendo el fichero `readout.safetensors` del modelo base. La calibración posterior fija tres temperaturas: `choice: 1.5`, `noul: 1.5`, `score: 1.5` (almacenadas en `configs/calibration.json`).

No se documenta el número de tokens de entrenamiento ni la composición del dataset, ni si hubo RLHF o DPO; el único proceso de ajuste descrito es la fusión de pesos y la calibración de temperaturas. La innovación técnica destacable es operativa: el checkpoint se sirve mediante un binario AOT "Skyfall 1.1.34" compilado para `sm_120a` (compute capability 12.0, Blackwell) con `--decision-head-readout` y una implementación de atención global por tiles con online-softmax (bloques de 128×1024 cuando `nk > 24.576`) para sostener contextos de hasta 49.152 tokens en BF16 dentro de la memoria de una RTX PRO 6000.

## Capacidades

- Decisión y clasificación de texto con salida estructurada en tres campos (`choice`, `noul`, `score`) y probabilidades calibradas con temperatura.
- Evaluación de opciones de respuesta tipo pregunta de elección múltiple, con rechazo explícito mediante el campo `noul`.
- Razonamiento y conocimiento general: el suite reportado cubre áreas de language, knowledge, arts, retrieval y tools.
- Recuperación sobre contextos largos: soporta hasta 49.152 tokens, con las áreas de retrieval evaluadas hasta ese límite.
- Uso de herramientas y selección de herramientas: el área `tools` del suite obtiene la puntuación más alta (skill 88,39%).
- Servicio de inferencia vía API HTTP local en el puerto 8000 (`POST /v1/systemone`) con comprobación de salud (`GET /health`).
- Idiomas: no disponible.

## Casos de uso

- Enrutado y selección de herramientas en agentes: el modelo puede decidir qué herramienta invocar entre un conjunto de opciones aprovechando el área `tools` (skill 88,39% y raw 89,91% sobre 5 benchmarks), porque su cabeza de decisión está calibrada para escoger entre alternativas discretas con temperatura fija.
- Recuperación sobre documentos largos (RAG de alta ventana): con 49.152 tokens de contexto, puede ingerir contratos, expedientes o informes completos y emitir una decisión con probabilidad calibrada (NLL 0,1406 y Brier 0,0626 en la muestra interna), útil cuando el chunking degrada la calidad.
- Moderación y filtrado clasificatorio: la salida `{choice, noul, score}` permite umbralizar por probabilidad; si `noul` domina, el modelo está indicando que ninguna opción encaja, lo que sirve para derivar a revisión humana.
- Evaluación automática de respuestas (juez LLM): el modelo puede puntuar respuestas candidatas con el campo `score`, usándose como evaluador en pipelines de evaluación de otros modelos o de datos sintéticos.
- Clasificación masiva por lotes: con latencias de p50 = 125,72 ms y p95 = 999,88 ms sobre 140.620 filas en RTX PRO 6000, es adecuado para procesar colas de clasificación de cientos de miles de elementos sin intervención manual.
- Enrutado de consultas en sistemas multiagente: asignar una consulta entrante a uno de los agentes o flujos disponibles, usando el campo `noul` para detectar consultas fuera de dominio y escalarlas.
- Integración en backend con GPU Blackwell: el despliegue mediante el binario Skyfall y contenedor Docker (puerto 127.0.0.1:8000) permite exponer el modelo como microservicio HTTP en infraestructura con RTX PRO 6000 u otra GPU `sm_120a`.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el "Official Decision Index 0.3 Public Suite" (140.620 filas, 141/141 chunks):

| Metrica | Valor |
|---|---|
| Decision Index 0.3 Public (`balanced_skill`) | 74,34 |
| Balanced Raw | 80,30 |
| Breadth Skill | 73,97 |
| Filas puntuables completadas | 140.178 (`complete: true`, 0 duplicados, 0 no soportadas) |
| Tasa de éxito | 140.150 / 140.620 (99,666%); 470 errores (0,334%) |

| Area | Benchmarks (n) | Skill | Raw | Cobertura |
|---|---:|---:|---:|---:|
| tools | 5 | 88,39% | 89,91% | 99,59% |
| language | 9 | 77,06% | 84,05% | 100,00% |
| retrieval | 6 | 73,35% | 78,21% | 94,05% |
| arts | 6 | 67,79% | 80,43% | 100,00% |
| knowledge | 11 | 64,98% | 71,34% | 100,00% |

Ante los 470 errores, el autor desglosa: 311 filas / 15 peticiones en `ToolRet` y 159 filas / 72 peticiones en `BRIGHT`, procedentes de contextos de recuperación ultra largos (161 OOM de CUDA a 30K–49K tokens en BF16 y 309 `HTTP 422` por encima de 49.152 tokens). No hubo errores en los otros 41 benchmarks.

Muestra serial uniforme de 1.000 llamadas (1× RTX PRO 6000, ficheros del repo de HF):

| Metrica | Valor |
|---|---|
| Latencia p50 | 166,3 ms |
| Latencia p80 | 888,3 ms |
| Latencia media | 737,8 ms |
| Latencia p95 | 3.548,1 ms |
| Precisión y calibración (7.476 preguntas) | 6.320 / 7.476 (84,54%), NLL 0,1406, Brier 0,0626 |
| Fiabilidad | 999/1.000 (99,9%) con atención global por tiles (nk > 12.288; 128×1024 para nk > 24.576) |
| VRAM | 57,18 GiB activa / 68,60 GiB pico (prompts estándar) |

Latencia sobre las 140.620 filas (mezcla de GCP, Vast y HF con RTX PRO 6000): p50 = 125,72 ms, p80 = 396,02 ms, p95 = 999,88 ms, p99 = 3.694,64 ms, media = 386,25 ms.

Comparativa declarada por el autor (36 benchmarks comunes, media no ponderada): 79,90% frente a 79,86% de `karpo-decision-31B` (+0,04 pp, 18–18) y 79,90% frente a 78,28% de `KnowLine 31B Gen2` (+1,61 pp, 26–10).

## Requisitos de hardware

- VRAM: 57,18 GiB en uso activo y 68,60 GiB de pico con prompts estándar en BF16, medido en una RTX PRO 6000. En contextos de 30K–49K tokens en BF16 se produjeron 161 OOM de CUDA en la suite reportada, por lo que el techo real de memoria se alcanza en esa franja.
- GPU recomendadas: RTX PRO 6000 (Blackwell, compute capability 12.0). El binario Skyfall 1.1.34 está compilado específicamente para `sm_120a`, de modo que en GPUs anteriores (Ampere, Ada, Hopper) no ejecutaría el binario AOT sin recompilación.
- ¿Cabe en GPU de consumo? No con los datos disponibles: 68,60 GiB de pico en BF16 excede la VRAM de cualquier tarjeta de consumo actual (24 GiB en RTX 4090); no se documentan cuantizaciones que reduzcan el requisito.
- Opciones de despliegue: binario AOT Skyfall 1.1.34 incluido en el repo, arrancable con Docker (`docker build --platform linux/amd64 -t minimodels-fusion .` y `docker run --rm --gpus all -p 127.0.0.1:8000:8000 minimodels-fusion`), esperando `GET /health` con `"ready": true` y enviando peticiones a `POST /v1/systemone`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; la naturaleza de cabeza de decisión propietaria (`readout.safetensors`, `--decision-head-readout`) hace dudosa la compatibilidad directa con esos motores.
- Latencia y throughput: p50 = 125,72 ms, p80 = 396,02 ms, p95 = 999,88 ms, p99 = 3.694,64 ms y media de 386,25 ms sobre 140.620 filas; en la muestra serial de 1.000 llamadas, p50 = 166,3 ms y p95 = 3.548,1 ms. No se publica throughput agregado en peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minimodels-fusion | 31.273.088.876 | 49.152 tokens | 79,90% (36 benchmarks comunes, media no ponderada); Decision Index 0.3 Public 74,34 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| MachinePulseAI/karpo-decision-31B | No disponible en la informacion | No disponible | 79,86% (mismos 36 benchmarks) | Apache 2.0 (declarada en la receta de minimodels-fusion) | Hugging Face (referenciado como base) |
| PelaAI/KnowLine-31B-Gen2 | No disponible en la informacion | No disponible | 78,28% (mismos 36 benchmarks) | No disponible | Hugging Face (referenciado como fuente del LoRA) |
| google/gemma-4-31B-it | 31B (backbone) | No disponible | No disponible | Apache 2.0 (declarada) | Hugging Face (referenciado como backbone) |

La triple comparación procede íntegramente del autor del modelo; no hay resultados independientes ni benchmarks estándar (MMLU, HumanEval, GSM8K) publicados para estos checkpoints.

## Limitaciones y advertencias

- Sesgos conocidos: no se documenta ningún análisis de sesgos, toxicidad ni comportamiento en dominios sensibles.
- Riesgo de alucinación: el modelo es un clasificador de decisión con salida restringida (`choice`, `noul`, `score`), por lo que el riesgo se traslada a la elección incorrecta y a probabilidades mal calibradas; la calibración solo se verificó con temperaturas fijas y en el suite del autor (NLL 0,1406, Brier 0,0626).
- Idiomas: la ficha del Hub no declara idiomas soportados; el suite evaluado parece centrado en inglés, pero no se confirma.
- Límite de contexto: `MAX_LEN = 49.152`; por encima de ese límite el servidor devolvió `HTTP 422` en 309 casos del benchmark. En la franja 30K–49K en BF16 se produjeron 161 OOM de CUDA.
- Restricciones de licencia: Apache 2.0, sin cláusula de uso comercial restrictiva, pero con atribuciones de componentes en `NOTICES.md` que conviene revisar antes de redistribuir.
- Dependencia de hardware: el binario AOT solo está compilado para `sm_120a` (Blackwell); en otra arquitectura de GPU no es ejecutable sin recompilación.
- Herramientas propietarias: el despliegue depende de "Skyfall 1.1.34", un runtime no estándar, no verificable en los metadatos y no integrable directamente en vLLM, llama.cpp, Ollama ni TGI.
- Métricas autoinformadas: todas las cifras de rendimiento proceden del autor del modelo y no han sido reproducidas de forma independiente; el modelo no registra descargas ni likes en el Hub en el momento de la ficha.
- Cobertura incompleta en recuperación: el área `retrieval` tiene una cobertura del 94,05%, la más baja del suite, afectada por los OOM y los errores 422 citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minimodels-ai/minimodels-fusion
- Modelo base citado: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Modelo fuente del delta LoRA: https://huggingface.co/PelaAI/KnowLine-31B-Gen2
- Backbone citado: https://huggingface.co/google/gemma-4-31B-it
- Licencia Apache 2.0 y atribuciones: `LICENSE` y `NOTICES.md` dentro del repositorio del modelo
