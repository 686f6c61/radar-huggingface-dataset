# chen9z/Tally-0.8B

## Resumen

Tally-0.8B es un modelo compacto de pesos abiertos (aproximadamente 850 millones de parametros) desarrollado por el usuario chen9z, construido a partir de Qwen/Qwen3.5-0.8B bajo licencia Apache-2.0. No es un modelo generativo al uso: en lugar de producir texto de forma autorregresiva, lee un estado (`state`) y una o varias preguntas tipadas (`choice` con hasta 255 opciones, binaria `noul` de si/no, u ordinal `score`) y devuelve distribuciones de probabilidad calibradas por cubos sobre todas las opciones en una unica pasada de prefill, con cero tokens generados. El mismo mecanismo de lectura binaria en una sola pasada funciona como reranker cross-encoder bilingue (ingles y chino) con soporte nativo de instrucciones.

La arquitectura parte del backbone hibrido de Qwen3.5-0.8B, compuesto por 18 capas de atencion lineal GatedDeltaNet y 6 capas de atencion completa, al que se anade una cabeza de lectura lineal de 255 ranuras. Incorpora atencion `block_bidirectional`, cacheo de estado recurrente y de KV con coste O(T), y una calibracion de temperatura en 6 cubos ajustada por primitiva y cardinalidad para obtener probabilidades bien calibradas (ECE10 fuera de distribucion del 4,05%). Su relevancia actual radica en ofrecer una alternativa de muy bajo coste computacional para tareas de decision, clasificacion y reranking, donde la generacion de texto es innecesaria y el coste por consulta importa.

El modelo se publico a finales de 2026 y esta pensado para integrarse en pipelines de recuperacion, enrutado de herramientas y clasificacion, con un consumo de VRAM de aproximadamente 3,8 GiB a 32K tokens de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5-0.8B: 18 capas GatedDeltaNet (atencion lineal) + 6 capas de atencion completa, con cabeza de lectura lineal de 255 ranuras |
| Parametros totales | ~0,85B (aproximadamente 850 millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; tamano del repo 3,0 GB) |

## Arquitectura y entrenamiento

El modelo emplea el backbone hibrido de Qwen3.5-0.8B, que combina 18 capas de atencion lineal GatedDeltaNet con 6 capas de atencion completa. Sobre esa base se anade una cabeza de lectura lineal de 255 ranuras que devuelve distribuciones de probabilidad sobre las opciones suministradas sin generar tokens. Las capas de atencion completa usan atencion `block_bidirectional`: bidireccional dentro del prefijo compartido del estado y bidireccional desde cada sufijo de pregunta sobre prefijo mas sufijo. Esto habilita cacheo real de KV de prefijo compartido y de estado recurrente GatedDeltaNet con coste O(T) mediante SDPA eficiente en memoria, lo que se traduce en una evaluacion multi-pregunta entre 4,5 y 6,5 veces mas rapida sobre documentos largos. Para prompts de hasta 1024 tokens se aplica un segundo pase de lectura (`body + "---" + body`), consistente entre entrenamiento e inferencia, de modo que las 18 capas causales GatedDeltaNet reciben contexto bidireccional condicionado por la consulta. La calibracion se realiza con temperaturas independientes ajustadas por primitiva y cardinalidad en 6 cubos (`boolean`, `score`, `choice_small`, `choice_medium`, `choice_large`, `global`).

El entrenamiento parte de cero desde el Qwen3.5-0.8B original (linaje limpio desde la base) y utiliza destilacion estratificada de etiquetas suaves de profesor sobre 25.745 filas verificadas, una funcion de perdida de ranking por margen pairwise sobre pools bilingues emparejados de recuperacion, duplicados y parafrasis (con auditoria por muestreo de 0/160 falsos negativos en negativos recien minados de ambito medico, duplicados de preguntas y titulos cientificos), y un pulido equilibrado multidominio con compensacion exacta de cuotas por fila y topes duros de exposicion por fila. Todo el material candidato de entrenamiento, seleccion y calibracion se filtro contra los 45 objetivos de evaluacion del Decision Index y contra un corpus de 582.163 documentos de MTEB/C-MTEB/NanoBEIR para prevenir fugas de datos.

## Capacidades

- Decision tipada con salida de distribuciones de probabilidad calibradas: preguntas de eleccion multiple (hasta 255 opciones), binarias si/no y ordinales de puntuacion, en una sola pasada de prefill.
- Reranking cross-encoder bilingue ingles-chino con soporte nativo de instrucciones (evaluado en el protocolo CrossEncoder de mteb v2 con puntuacion `logit(true) - logit(false)`).
- Clasificacion de texto y de intenciones (etiquetas de dominio como BANKING77 o CLINC150 con fuera de dominio).
- Enrutado de herramientas y seleccion de funciones (evaluado en BFCL, API-Bank, ToolRet, RouterBench, When2Call).
- Verificacion de consistencia y entailment en documentos (ContractNLI, HoVer).
- Recuperacion y ordenacion de candidatos en pipelines de busqueda (NanoBEIR, BRIGHT, Amazon ESCI).
- Manejo de negacion en consultas y documentos (NevIR).
- Capacidad de seguir instrucciones en el reranking (FollowIR).
- Sin generacion de texto: no produce respuestas libres, solo lecturas de decision.
- Multilingue limitado a ingles y chino.

## Casos de uso

- Reranking en pipelines de busqueda bilingues: el modelo reordena los 100 mejores candidatos de un recuperador de primera etapa; en NanoBEIR alcanza 63,34 de nDCG@10 en solitario y 68,94 en hibrido 50-50, con mejora positiva en 11 de 13 dominios, lo que lo hace adecuado como segunda etapa de bajo coste.
- Clasificacion de intenciones en atencion al cliente: con 87,20 de skill en BANKING77 y 85,37 en CLINC150 con fuera de dominio, puede etiquetar consultas entrantes en una sola pasada sin generar texto, reduciendo latencia y coste por peticion.
- Enrutado de herramientas en agentes: con 82,71 en BFCL y 65,69 en API-Bank, el modelo puede decidir que funcion invocar y con que argumentos entre un conjunto acotado de opciones, actuando como cabeza de decision de un agente.
- Verificacion de contratos y documentos: con 62,21 en ContractNLI y 63,86 en HoVer, sirve para comprobar si un documento respalda una afirmacion o si una clausula cumple una condicion, devolviendo probabilidad calibrada en lugar de texto.
- Filtrado de duplicados y parafrasis en ingestion de datos: el entrenamiento incluye pools de duplicados y parafrasis, y el modelo puede puntuar pares de textos como pregunta binaria para deduplicar corpus a gran escala.
- Recuperacion medica y cientifica en chino: con 75,74 y 76,06 de MAP en CMedQAv1 y CMedQAv2, es utilizable para reordenar respuestas medicas en un asistente de dominio sanitario en chino.
- Evaluacion multi-pregunta sobre documentos largos: gracias al cacheo de prefijo compartido y a la atencion O(T), permite lanzar decenas de preguntas tipadas sobre un mismo documento de hasta 32K tokens con un coste de ~3,8 GiB de VRAM y una aceleracion de 4,5 a 6,5 veces frente a la evaluacion sin cache.

## Benchmarks y rendimiento

Suite estandar de reranking bilingue (27 tareas: MTEB / C-MTEB / NanoBEIR / FollowIR), protocolo CrossEncoder de mteb v2, cero tokens generados:

| Benchmark | Metrica | Tally-0.8B |
|---|---|---|
| C-MTEB chino (4 tareas) | MAP medio | 63,28 |
| MTEB ingles (3 tareas clasicas) | MAP medio | 64,82 |
| FollowIR (3 tareas) | p-MRR / nDCG@10 | +9,81 / 45,43 |
| NanoBEIR Top-100 (13 tareas) | nDCG@10 solo / hibrido 50-50 | 63,34 / 68,94 |
| NevIR (negacion) | Precision pairwise (nDCG@10) | 60,45 (92,01) |

Desglose C-MTEB: T2 69,23; CMedQAv1 75,74; CMedQAv2 76,06; MMarco 32,09. Desglose MTEB: SciDocsRR 84,49; AskUbuntuDup 62,97; StackOverflowDup 46,99.

Decision Index 0.3 publico (140.178 de 140.178 respondidas, 0 errores):

| Area / Metrica | Peso | Skill Score | Raw Score | Benchmarks |
|---|---:|---:|---:|---:|
| Decision Index (Public 0.3) | 100,0% | 41,84 | 56,91% | 37 |
| Retrieval & Classification | 20,0% | 59,94 | 69,84% | 6 |
| Tools & Automation | 18,3% | 58,96 | 62,91% | 5 |
| Language Understanding | 25,8% | 44,78 | 61,82% | 9 |
| Arts & Human Taste | 10,0% | 27,50 | 55,05% | 6 |
| Knowledge & Reasoning | 25,8% | 18,32 | 38,45% | 11 |

Destacados publicos (skill corregido por azar): BANKING77 87,20; CLINC150+OOS 85,37; BFCL 82,71; FinEntity 67,29; API-Bank 65,69; HoVer 63,86; When2Call 62,97; ContractNLI 62,21; POP909-CL 59,83; ToolRet 55,75; RouterBench 47,50; Amazon ESCI 37,15; BRIGHT 30,44.

Aceptacion interna y fuera de distribucion (`acceptance-v1`):

| Split | Filas | Precision por fila | Precision por familia | NLL calibrado | ECE10 calibrado |
|---|---:|---:|---:|---:|---:|
| `open_jev_test` (holdout en distribucion) | 9.750 | 62,68% | 63,11% | 0,7913 | 7,58% |
| `open_jev_ood` (familias no vistas) | 15.101 | 60,17% | 55,95% | 0,8851 | 4,05% |

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,8 GiB a 32K tokens con cacheo de prefijo y estado recurrente; el repo ocupa 3,0 GB en safetensors, por lo que la inferencia en precision nativa ronda los 2-4 GB segun longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para contexto completo; A100 y H100 para despliegues de alto throughput con lotes grandes; RTX 4090 para servicio de baja latencia.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas (RTX 3060/4060 en adelante) para contexto moderado; para 32K tokens conviene 12-16 GB.
- Opciones de despliegue: transformers (libreria declarada); el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al no ser un modelo generativo el soporte en esos motores no esta garantizado.
- Latencia y throughput: la evaluacion multi-pregunta sobre documentos largos es entre 4,5 y 6,5 veces mas rapida que sin cacheo de prefijo; no se publican cifras absolutas de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Idiomas |
|---|---|---|---|---|---|
| Tally-0.8B | ~0,85B | 32.768 | Decision tipada y reranking cross-encoder, cero generacion | Apache-2.0 | en, zh |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | Generacion autoregresiva | no disponible | no disponible |
| jina-v5-text-small (etapa 1 citada) | no disponible | no disponible | Recuperador de primera etapa | no disponible | no disponible |

En NanoBEIR, Tally-0.8B supera en +4,67 puntos de nDCG@10 a la etapa 1 `jina-v5-text-small` (64,26) cuando se usa en solitario. No se dispone de datos de benchmarks del modelo base Qwen3.5-0.8B en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa directa con el. No se han identificado otros modelos de decision tipada comparables en la informacion disponible.

## Limitaciones y advertencias

- No genera texto: no puede usarse para respuestas libres, resumenes, traduccion ni chat generativo; solo devuelve lecturas de decision sobre opciones predefinidas.
- Cobertura linguistica limitada a ingles y chino; el rendimiento en castellano u otros idiomas no esta evaluado ni garantizado.
- El rendimiento en conocimiento y razonamiento es debil: skill de 18,32 en Knowledge & Reasoning y 27,50 en Arts & Human Taste, muy por debajo de las areas de recuperacion y herramientas.
- Riesgo de calibracion degradada fuera de las familias de tareas vistas: la precision por familia cae de 63,11% en distribucion a 55,95% fuera de distribucion.
- Sensibilidad a la negacion: aunque se evalua en NevIR, la propia model card advierte de esta sensibilidad en consultas y documentos.
- Resultados dependientes del protocolo: las cifras de reranking usan la puntuacion `logit(true) - logit(false)` de mteb v2; otros protocolos pueden arrojar valores distintos.
- El modelo tiene 0 descargas y 4 likes en el momento de la consulta, lo que indica una adopcion muy temprana y escasa validacion externa independiente.
- No se documentan tipos de cuantizacion ni soporte en motores de inferencia distintos de transformers, lo que limita opciones de despliegue optimizado.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B debe verificarse por separado para confirmar compatibilidad de condiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chen9z/Tally-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Resultados del Decision Index: https://huggingface.co/datasets/chen9z/Tally-0.8B-decision-index-results
- Revision del snapshot inicial del leaderboard: https://huggingface.co/chen9z/Tally-0.8B/tree/2cf55fdf01a95ed1b529e9aef917df039502d795
