# Multiqueue/scuttle-1.7b

## Resumen

Scuttle-1.7B es un modelo de decisión de una sola pasada desarrollado por Multiqueue, derivado del backbone híbrido LFM3-1.7B de Liquid AI. No es un modelo generativo al uso: no produce texto autorregresivamente, sino que evalúa páginas y enlaces de un grafo documental para decidir qué nodos explorar a continuación. Se compone de los pesos del backbone (18 capas lineales convolucionales y de atención deslizante de coste O(N) más 6 capas de atención completa, con ventana de 262K tokens) y de unas cabezas de decisión entrenadas de 15 KB en fp32 que calculan probabilidades calibradas.

El problema que resuelve es la búsqueda de información sobre grafos de documentos enlazados (citas académicas, hipervínculos wiki, referencias cruzadas legales). En lugar de encadenar turnos de un LLM generativo, Scuttle puntúa hasta 100 enlaces por forward pass y prioriza la frontera de exploración, lo que reduce la latencia de búsqueda en uno o dos órdenes de magnitud frente a agentes generativos del mismo tamaño.

Es relevante ahora porque ofrece una alternativa de bajo coste (menos de 1 GiB de VRAM en su cuantización empaquetada por defecto) a los modelos frontera en la nube para tareas de retrieval agéntico, con licencia abierta y un servidor MCP incluido en el repositorio de código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (18 capas conv/sliding lineales O(N) + 6 capas de atención completa) sobre backbone LFM3-1.7B, con cabezas de decisión lineales acopladas |
| Parámetros totales | 1.728.801.536 (1,7B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantización | BF16, 8-bit (bitsandbytes LLM.int8), 4-bit NF4, 4-bit empaquetado propio (g64, incluye embeddings), 3-bit HQQ, 2-bit HQQ, 1.58-bit ternario, 1-bit binario |
| Idiomas soportados | Inglés (en) |
| Licencia | lfm-open-1.0 (license_name: lfm-open-1.0; el código, CLI y servidor MCP del repositorio están bajo MIT) |
| Formato de pesos | safetensors (model.safetensors BF16 de 3,46 GB; scuttle_int4.safetensors de 973 MB) y scuttle_heads.pt (cabezas fp32) |

## Arquitectura y entrenamiento

El modelo reutiliza el backbone híbrido de LFM3-1.7B: 18 capas lineales convolucionales y de atención deslizante con complejidad O(N) combinadas con 6 capas de atención completa, lo que permite procesar contextos de hasta 262K tokens con coste contenido. Sobre la representación de 2048 dimensiones del backbone se acoplan dos cabezas lineales entrenadas: `page_head` (2048 → 1), que estima P(página contribuye | consulta, página), y `link_head` (2048 → 6), que produce seis cabezas ordinales acumulativas P(d ≤ k | consulta, enlace) para k ∈ {0, 1, 2, 3, 4, 6}, combinadas con pesos de Abel exactos (0,50; 0,22; 0,12; 0,07; 0,05; 0,04) para generar prioridades de frontera calibradas sobre hasta 100 enlaces por forward pass.

El entrenamiento cubrió 4 topologías de grafo distintas (255.575 documentos, 543.516 aristas y 4,05 millones de etiquetas verificadas de 100 enlaces): citas de LitSearch, citas de unarXive, hipervínculos de Wikispeedia y referencias cruzadas de sección (§) del eCFR de derecho federal estadounidense. Se usó una pérdida de frontera multi-menú agrupada por petición y dos rondas de DAgger on-policy balanceado multi-dominio de 100 enlaces. La innovación clave es la ausencia total de decodificación autorregresiva: toda la decisión se resuelve en un único prefill.

## Capacidades

- Puntuación de relevancia de páginas: probabilidad calibrada de que un documento contribuya a responder una consulta.
- Priorización de enlaces: estimación de distancia ordinal a la respuesta para hasta 100 enlaces por forward pass.
- Búsqueda en grafo tipo enjambre (swarm search): exploración paralela de múltiples frentes sobre grafos de documentos enlazados.
- Recuperación de información (information retrieval) sobre citas académicas, hipervínculos wiki y referencias legales.
- Extracción de características (feature-extraction): pipeline declarado en Hugging Face.
- Integración con agentes mediante servidor MCP incluido en el repositorio de código.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Sin generación de texto: no soporta tool calling conversacional ni razonamiento multi-paso en lenguaje natural; su «razonamiento» es la puntuación de frontera.
- Multilingüe: no disponible (solo inglés).

## Casos de uso

- Búsqueda legal sobre el eCFR: dado un corpus de derecho federal estadounidense con referencias cruzadas entre secciones, el modelo prioriza qué secciones visitar a continuación para localizar la norma relevante, con una recuperación Recall@16 que sube del 55,2% al 63,4% frente a BM25.
- Navegación de literatura científica: sobre grafos de citas de LitSearch y unarXive, permite recorrer citas de forma dirigida para localizar papers relevantes, recuperando el 32,5% de los fallos de BM25 en el presupuesto de 16 documentos.
- Exploración de wikis internas o bases de conocimiento tipo Wikispeedia: con Recall@16 que pasa del 37,5% al 61,2%, es adecuado para asistentes que navegan documentación enlazada (vaults de Markdown, wikis corporativas).
- Agentes de investigación con servidor MCP: al exponerse vía MCP, un agente orquestador puede delegar en Scuttle la decisión de qué enlace abrir en cada paso, reservando el LLM grande para la síntesis final.
- Despliegue en hardware de consumo: con 0,93 GiB de VRAM estáticos en su cuantización 4-bit empaquetada, cabe en GPUs de gama media y permite búsqueda local sin coste de API.
- Evaluación comparativa de recuperadores: sirve como baseline de retrieval neuronal de bajo coste frente a rerankers (Qwen3-Reranker-0.6B) y BM25 en pipelines de evaluación.
- Búsqueda de bajo presupuesto de lecturas: en escenarios con límite estricto de documentos leídos (por ejemplo, 16 lecturas), su calibración de frontera maximiza la probabilidad de encontrar la respuesta dentro del presupuesto.

## Benchmarks y rendimiento

Search CTF Speed Run (60 flags sin índice, ≤16 lecturas, RTX 4090 en caliente):

| Competidor | Tamaño / VRAM | Flags capturadas | Tasa de resolución | Latencia / ejecución | Segundos / flag |
| --- | --- | ---: | ---: | ---: | ---: |
| Modelo frontera (LLM en nube multi-turno ciego) | Nube | 58 / 60 | 96,7% | 64,2 s (mediana 36,5 s) | 66,5 s |
| Scuttle-1.7B 4-bit empaquetado (por defecto) | 1,7B / 0,93 GiB | 46 / 60 | 76,7% | 1,42 s | 1,86 s |
| Scuttle-1.7B BF16 | 1,7B / 3,22 GiB | 45 / 60 | 75,0% | 1,19 s | 1,59 s |
| Qwen3-Reranker-0.6B (24 enlaces) | 0,6B / ~1,2 GiB | 22 / 60 | 36,7% | 0,65 s | 1,78 s |
| LFM3-1.7B agente generativo (mismos pesos) | 1,7B / 3,22 GiB | 10 / 60 | 16,7% | 8,43 s | 50,56 s |
| BM25 sobre grafo (CPU léxico) | 0B / CPU | 25 / 60 | 41,7% | 0,02 s | 0,04 s |

Comparación controlada con y sin Scuttle (1.049 consultas, presupuesto idéntico de 16 documentos):

| Dominio | Consultas | Recall@16 BM25 → Scuttle | Top-3 BM25 → Scuttle | Recuperación de fallos BM25 |
| --- | ---: | :---: | :---: | ---: |
| LitSearch (CS/NLP) | 199 | 59,8% → 64,3% (+4,5) | 37,2% → 53,3% (+16,1) | 26 / 80 (32,5%) |
| eCFR (derecho federal EE. UU.) | 402 | 55,2% → 63,4% (+8,2; p=0,0008) | 35,3% → 38,8% (+3,5) | 63 / 180 (35,0%) |
| Wikispeedia (temas enmascarados) | 448 | 37,5% → 61,2% (+23,7; p<10⁻²⁰) | 24,6% → 52,2% (+27,7) | 121 / 280 (43,2%) |
| Combinado | 1.049 | 48,5% → 62,6% (+14,1 pts) | 31,1% → 47,3% (+16,2 pts) | 210 / 540 (38,9%) |

Cuantización y Pareto de VRAM (BF16 hasta PTQ de 1 bit):

| Precisión | VRAM estática | VRAM pico (100 enlaces) | CTF 60 flags | Retención | Latencia / ejecución | AUC / F1 de página |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| BF16 | 3,22 GiB | 3,99 GiB | 45 / 60 (75,0%) | 100,0% | 1.491 ms | 0,9546 / 0,7379 |
| 8-bit (LLM.int8) | 2,40 GiB | 3,89 GiB | 44 / 60 (73,3%) | 97,8% | 1.905 ms | 0,9565 / 0,7475 |
| 4-bit NF4 | 1,70 GiB | 3,02 GiB | 45 / 60 (75,0%) | 100,0% | 1.564 ms | 0,9534 / 0,7523 |
| 4-bit empaquetado + emb 4-bit | 0,93 GiB | 1,70 GiB | 46 / 60 (76,7%) | ~100% (102,2%) | 1.423 ms | 0,9545 / 0,7475 |
| 3-bit HQQ (g64) + emb 4-bit | 0,76 GiB | 1,53 GiB | 36 / 60 (60,0%) | 80,0% | 2.508 ms | 0,9439 / 0,7071 |
| Mixto 2-bit MLP + 4-bit attn/conv | 0,67 GiB | 1,48 GiB | 17 / 60 (28,3%) | 37,8% | 2.684 ms | 0,8421 / 0,0000 |
| 2-bit HQQ (g32/g64) + emb 4-bit | 0,68 / 0,60 GiB | 1,43 / 1,34 GiB | 7 / 6 de 60 | 15,6 / 13,3% | 2.866 / 2.225 ms | 0,59 / 0,31 / 0,00 |
| 1.58-bit ternario / 1-bit binario | 0,49 / 0,41 GiB | 1,25 / 1,14 GiB | 6 / 5 de 60 | 13,3 / 11,1% | 3.342 / 2.800 ms | 0,50 / 0,55 / 0,00 |

Frente al modelo frontera en nube, recupera aproximadamente el 80% de la tasa de resolución (85% vs. 95% en derecho federal, 80% vs. 95% en LitSearch, AUC Page100 de 0,9575 vs. 0,9894) con 45× menos latencia media y 26× menos mediana, a 0,93 GiB de VRAM y coste de API nulo. Frente a los mismos pesos usados como agente generativo, es 7,1× más rápido por ejecución, captura 4,5× más flags y es 31,8× más rápido por flag capturado.

## Requisitos de hardware

- VRAM de inferencia: 0,93 GiB estáticos (1,70 GiB de pico con 100 enlaces) en 4-bit empaquetado por defecto; 3,22 GiB estáticos (3,99 GiB de pico) en BF16.
- GPU recomendadas: RTX 4090 para las cifras de latencia publicadas; cualquier GPU con al menos 2 GiB libres sirve para la versión 4-bit.
- Cabe en GPU de consumo: sí, en todas las GPU modernas con 2-4 GiB de VRAM libre; también en iGPU o CPU para la variante 4-bit, aunque sin cifras de latencia publicadas.
- Opciones de despliegue: transformers (librería declarada), con la variante 4-bit empaquetada en PyTorch puro sin dependencia de bitsandbytes ni kernels CUDA personalizados; compatible con endpoints. No se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,19 s por ejecución en BF16 y 1,42 s en 4-bit empaquetado sobre RTX 4090 en caliente; carga de la variante 4-bit en 1,66 s. El throughput concreto (enlaces/s) no está publicado de forma explícita, pero se derivan hasta 100 enlaces por forward pass.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Rendimiento CTF (60 flags) | Licencia | Disponibilidad |
| --- | ---: | ---: | --- | ---: | --- | --- |
| Scuttle-1.7B | 1,7B | 262K | Decisión de frontera en grafo, una pasada | 46 / 60 (4-bit) | lfm-open-1.0 | Hugging Face + GitHub |
| LFM3-1.7B (agente generativo) | 1,7B | 262K (backbone) | Generación autorregresiva multi-turno | 10 / 60 | lfm-open-1.0 (backbone) | Hugging Face |
| Qwen3-Reranker-0.6B | 0,6B | no disponible | Reranking neuronal de 24 enlaces | 22 / 60 | no disponible en la información | Hugging Face |
| BM25 sobre grafo | 0B (léxico) | no aplica | Recuperación léxica en CPU | 25 / 60 | no aplica | Cualquier implementación |

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y etiquetado únicamente para inglés; su uso en otros idiomas no está validado.
- No es un modelo generativo: no produce texto, no soporta tool calling conversacional ni razonamiento en lenguaje natural; usarlo como LLM daría resultados degenerados.
- Especialización de dominio: entrenado sobre cuatro topologías concretas (citas académicas, hipervínculos wiki, referencias legales); su generalización a grafos con estructura muy distinta no está demostrada.
- Degradación severa con cuantización agresiva: por debajo de 4 bits la retención cae al 80% (3-bit) y al 15% o menos (2-bit y 1-bit), con AUC de página que se desploma hasta 0,31-0,59; el umbral práctico es 4-bit.
- Licencia lfm-open-1.0: es una licencia «other» con nombre propio; conviene revisar el archivo LICENSE antes de uso comercial, ya que puede imponer restricciones adicionales no detalladas en la información disponible.
- Riesgo de calibración: las probabilidades de las cabezas están calibradas sobre los dominios de entrenamiento; en corpus fuera de distribución la calibración puede no mantenerse.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al entrenarse sobre derecho federal estadounidense y literatura CS/NLP, puede heredar sesgos de esas fuentes.
- Adopción muy baja: 107 descargas y 1 like en el momento de la consulta, lo que limita la validación independiente.
- Dependencia de código externo: el pipeline requiere las cabezas `scuttle_heads.pt` y el código del repositorio GitHub (bajo MIT) para funcionar; el modelo por sí solo no es autosuficiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Multiqueue/scuttle-1.7b
- Código, CLI y servidor MCP (MIT): https://github.com/MLTQ/scuttle
- Grafos de demostración listos para ejecutar (derecho federal EE. UU., Wikispeedia, vault Markdown): https://github.com/MLTQ/scuttle-demos
- White paper técnico completo: https://github.com/MLTQ/scuttle/blob/main/WHITEPAPER.md
