# Lopution/Fovea

## Resumen

Fovea-3B-v0.2 es un modelo de atencion y compilacion de contexto desarrollado por Lopution, pensado para colocarse delante de LLM de codigo y razonamiento de mayor tamano. En lugar de generar texto, ejecuta una unica pasada sobre el documento completo (codigo fuente, diffs, logs, especificaciones Markdown, volcados estructurados) y devuelve logits de relevancia calibrados por linea, junto con una decision de enrutamiento de riesgo en tres vias: SAFE_FOLD, FOCUS_MAP o ABSTAIN.

Deriva de Nanbeige/Nanbeige4.3-3B y se distribuye bajo licencia Apache-2.0. Su proposito es reducir el coste de contexto en agentes de programacion y tareas de contexto largo: comprime ventanas de hasta 524.288 posiciones a un presupuesto mucho menor sin descartar silenciosamente codigo critico, gracias a una politica conservadora de expectiles calibrada (tau = 0.88).

Es relevante ahora porque el cuello de botella de los agentes de codigo es el consumo de tokens de contexto en tareas de localizacion sobre repositorios y logs extensos. Fovea ofrece una alternativa determinista y de coste casi nulo (cero tokens de salida) frente a estrategias como BM25 o resumen generativo, con resultados publicados en LongBench-v2 y pruebas de estres tipo RULER.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaModel (transformer denso) con cabezas duales Matryoshka «SpotlightHeads» |
| Parametros totales | 2,97 mil millones (lm_head eliminado) |
| Parametros activos | No aplica (no es MoE). Salida temprana en capa 16: ~2,15 mil millones |
| Longitud de contexto | 524.288 posiciones (max_position_embeddings) |
| Tipos de cuantizacion | NF4 (variante Fovea-3B-v0.2-NF4-Packed citada en evaluaciones); otras no disponibles |
| Idiomas soportados | Ingles, chino y codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repo de 2,2 GB, compatible con transformers sin trust_remote_code) |

## Arquitectura y entrenamiento

El backbone es un LlamaModel de 22 capas, hidden_size 3072, intermediate_size 10752, 48 cabezas de atencion y 8 cabezas KV, sin lm_head. Sobre el se anaden dos cabezas de salida dual («SpotlightHeads»): heads_l16 (salida temprana en la capa 16, ~2,15B parametros activos) para cribado rapido de documentos grandes y ranking de rutas, y heads_l22 (capa 22 completa, 2,97B parametros activos) para puntuacion fina de lineas y estimacion calibrada de riesgo. Cada cabeza incorpora Conv1d(k=5), un transformer cruzado de lineas de 2 capas y 4 cabezas, un scorer bilineal query-linea y una cabeza de riesgo de abandono/pliegue seguro. No usa enganches sobre la matriz de atencion, por lo que es compatible con SDPA, FlashAttention, Triton W4A8, MPS y CPU. Existe un modo multihop opcional (max_hops=4) que expande anclas no vistas a traves de fronteras de ventana de 8K.

El entrenamiento se realizo exclusivamente con datasets publicos de Hugging Face (~6.400 muestras de entrenamiento y ~600 de validacion OOD en 13 dominios balanceados; 52% codigo/agente y 48% contexto largo general, QA multihop, tablas financieras, QA en chino e historiales de dialogo). Las fuentes incluyen commitpackft (Python, Go, Rust, TypeScript, Dart, C++, Java, Shell), codesearchnet, hotpot_qa, MuSiQue, qasper, squad_v2, cmrc2018, TAT-QA y dialogsum. El contrato de cero fuga excluye repositorios locales, muestras de LongBench-v2 y plantillas sinteticas de RULER.

## Capacidades

- Puntuacion de relevancia calibrada por linea sobre documentos largos en una sola pasada, sin generar tokens de salida.
- Enrutamiento de riesgo en tres vias (SAFE_FOLD, FOCUS_MAP, ABSTAIN) con politica de expectiles conservadora.
- Localizacion de codigo y ranking de rutas de arbol de ficheros en repositorios multiarchivo.
- Compresion de diffs unificados, logs, especificaciones Markdown y volcados estructurados.
- Cribado rapido de documentos extensos mediante salida temprana (capa 16).
- Razonamiento multihop opcional (hasta 4 saltos) que cruza fronteras de ventanas de 8K.
- Soporte de QA sobre tablas Markdown, historiales de dialogo y preguntas sin respuesta (abandono).
- Idiomas: ingles, chino y codigo.
- No dispone de generacion de texto, tool calling ni capacidades multimodales: su salida es exclusivamente de ranking y enrutamiento.

## Casos de uso

- Agentes de programacion con presupuesto de contexto limitado: Fovea se situa delante del LLM principal para seleccionar las lineas y secciones relevantes de un repositorio o log antes de la llamada al modelo generador, reduciendo el coste por token y la latencia.
- Localizacion de defectos en diffs: dada una descripcion de tarea y un unificado diff, puntua las lineas afectadas para que el agente generador reciba solo el fragmento critico, lo que resulta util en pipelines de revision de PR automatizada.
- Analisis de logs de produccion: comprime ventanas de decenas de miles de tokens a un presupuesto de 4K-16K sin descartar silenciosamente lineas criticas, gracias al umbral ABSTAIN.
- QA multihop sobre documentacion tecnica: el modo max_hops=4 permite encadenar evidencia que cae en ventanas de 8K distintas, util para bases de conocimiento extensas.
- Analisis de tablas financieras y especificaciones Markdown: el ranking por lineas funciona sobre TAT-QA y documentos estructurados, aplicable a informes extensos que exceden la ventana del modelo lector.
- Cribado previo en pipelines RAG: puede puntuar documentos candidatos antes de aplicar un reranker generativo, reduciendo el coste computacional del reranking en produccion.

## Benchmarks y rendimiento

Tabla 1: THUDM/LongBench-v2 (muestra estratificada n=40, 40K-310K caracteres, 0-shot MCQ, lector DeepSeek V4.1 Flash a temperatura 0).

| Metodo | Exactitud global | No dialogo | Code Repo (n=8) | Structured Data (n=5) | Single-Doc (n=10) | Multi-Doc (n=10) | Dialogo (n=7) | Compresion media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| RAW (sin compresion) | 67,5% | 63,6% | 87,5% | 60,0% | 30,0% | 80,0% | 85,7% | 1,00x |
| Fovea-3B-v0.2 AUTO | 65,0% | 60,6% | 75,0% | 60,0% | 40,0% | 70,0% | 85,7% | 2,11x |
| Fovea-3B-v0.2 16K | 65,0% | 63,6% | 87,5% | 60,0% | 40,0% | 70,0% | 71,4% | 2,38x |
| Fovea-3B-v0.2 4K | 60,0% | 57,6% | 87,5% | 40,0% | 40,0% | 60,0% | 71,4% | 8,83x |
| BM25 (16K) | 50,0% | 54,5% | 87,5% | 20,0% | 30,0% | 70,0% | 28,6% | 2,29x |
| BM25 (8K) | 50,0% | 51,5% | 75,0% | 20,0% | 20,0% | 80,0% | 42,9% | 4,29x |

Tabla 2: prueba de estres tipo RULER (32K-64K tokens a presupuesto de 4K, 8x-16x de compresion, Fovea-NF4-Packed, salida L22, ventanas deslizantes de 8K).

| Familia de tarea (n=8 cada una, 32K y 64K) | BM25 @ 4K (exacto) | Fovea 1-Pass @ 4K (exacto / recall de enlace) | Fovea 4-Hop @ 4K (exacto / recall de enlace) |
|---|---:|---:|---:|
| NIAH-MK3 (1 UUID objetivo entre 40+ distractores) | 100,0% | 100,0% / 100,0% | No disponible |
| NIAH-MV (4 valores dispersos en 32K-64K) | 100,0% | 100,0% / 100,0% | No disponible |
| VT-4hop (cadena variable de 4 saltos entre ventanas de 8K) | 0,0% | 0,0% / 28,1% | 50,0% / 75,0% (media 3,75 saltos) |

Los datos de convergencia con LongBench-v2 muestran que a compresiones practicamente identicas (2,38x frente a 2,29x), Fovea 16K supera a BM25 16K en +15,0 puntos porcentuales y empata con RAW en tareas sin dialogo. Incluso a 8,83x de compresion (4K) mantiene 87,5% en Code Repo. Tambien se publico un estudio A/B de extremo a extremo con agente de codigo y paridad de oro ciega 52/52 en dos harness, aunque los resultados numericos completos no aparecen en la informacion disponible.

## Requisitos de hardware

- Inferencia en BF16/FP16: ~6 GB de VRAM para los pesos (2,97B parametros). Con NF4 el peso cae a ~1,8-2 GB.
- Compatible con GPU de consumo: RTX 4090, RTX 3090, RTX A6000 y similares para ejecucion a maxima velocidad; tambien funciona en CPU y Apple MPS por la ausencia de enganches sobre matriz de atencion.
- Para contextos plenos de 524.288 posiciones el gasto de activaciones y KV-cache es elevado y puede requerir A100/H100 con 80 GB, aunque el modo por ventanas de 8K empleado en las evaluaciones mitiga ese coste.
- Despliegue: transformers estandar (sin trust_remote_code), Triton W4A8 para NF4, compatibilidad con SDPA y FlashAttention. No hay soporte documentado para vLLM, Ollama ni TGI en la informacion disponible.
- Rendimiento: al ser de una sola pasada sin salida generada, la latencia equivale aproximadamente a un prefill del backbone de 3B sobre el contexto, por lo que el throughput depende linealmente con la longitud de entrada. Cifras concretas no publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Rendimiento citado |
|---|---|---|---|---|---|
| Fovea-3B-v0.2 | 2,97B | 524.288 | Ranking y compresion de contexto | Apache-2.0 | 65,0% LongBench-v2 a 2,38x; 60,0% a 8,83x |
| BM25 (baseline clasico no neuronal) | No aplica | Ilimitado | Recuperacion lexica | Sin licencia de modelo | 50,0% LongBench-v2 a 16K; 0% en VT-4hop |
| Nanbeige/Nanbeige4.3-3B | ~3B | No disponible en la informacion | LLM generativo base | Apache-2.0 | No disponible |

No se dispone de comparativas directas con otros compiladores de contexto neuronales de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: no aplica en la acepcion clasica, ya que no genera texto, pero si puede asignar relevancia erronea a lineas relevantes (falso negativo) en documentos fuera de distribucion; por diseno el enrutador ABSTAIN esta pensado para mitigar ese riesgo.
- Idiomas: solo ingles, chino y codigo. El espanol y la mayoria de lenguas no estan cubiertos de forma explicita.
- Cumplimiento de licencia: Apache-2.0 permite uso comercial con atribucion; el modelo base Nanbeige4.3-3B tambien es Apache-2.0.
- Depende de un lector posterior: el rendimiento final en QA depende del modelo generador empleado; los datos publicados usan DeepSeek V4.1 Flash como lector.
- Contexto efectivo real: aunque el modelo declara 524.288 de longitud de contexto, las evaluaciones publicadas utilizan ventanas deslizantes de 8K, por lo que el comportamiento a ventana completa larga no esta validado en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta (creado el 29 de diciembre de 2026), lo que sugiere una publicacion muy reciente y con poco respaldo de comunidad.
- Casos como VT-4hop en modo 1-Pass muestran 0% de exactitud: el modo multihop es obligatorio para cadenas que cruzan fronteras de ventana.
- El umbral tau=0.88 es una politica conservadora calibrada; si se reduzca el umbral manualmente aumenta la agresividad del pliegue con mayor riesgo de perder codigo critico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lopution/Fovea
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Benchmark LongBench-v2 (dataset): https://huggingface.co/datasets/THUDM/LongBench-v2
- Datasets de entrenamiento citados: bigcode/commitpackft, sentence-transformers/codesearchnet, hotpotqa/hotpot_qa, dgslibisey/MuSiQue, allenai/qasper, rajpurkar/squad_v2, hfl/cmrc2018, next-tat/TAT-QA, knkarthick/dialogsum (todos en Hugging Face)
- Scripts de evaluacion citados en la model card: scripts/eval_longbench_v2.py y scripts/eval_ruler_stress.py (dentro del repositorio del modelo)
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada
