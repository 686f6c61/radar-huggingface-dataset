# mithaq-protocol/mithaq-research-model

## Resumen
Mithaq Research Model es un paquete de investigacion (v3) del proyecto mithaq-protocol, construido sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Su objetivo es crear un modelo pequeno y especializado en respuestas basadas exclusivamente en evidencia proporcionada: cada afirmacion debe llevar citas [S#], los conflictos se reportan mostrando ambos valores, los datos desactualizados se ignoran frente a la version mas reciente y, cuando las fuentes no sustentan una respuesta, el modelo debe responder exactamente "UNSUPPORTED".

El estado actual es honesto: no se han entrenado ni publicado pesos del modelo. El repositorio contiene un paquete de entrenamiento y evaluacion con 20.000 ejemplos sinteticos bilingues (9.000 en arabe, 11.000 en ingles), 8.000 pares DPO, una implementacion deterministica de verificador y reranker, adaptadores de formato para fuentes reales, y una capa de integracion con bibliotecas open source de investigacion (STORM, GPT Researcher, LlamaIndex, Haystack, LangGraph, BGE-M3, rerankers cross-encoder, RAGAS, Docling/PaddleOCR, Qdrant, SearXNG, Semantic Scholar/OpenAlex/Crossref).

Es relevante porque aborda el problema de la disciplina de evidencia y la renuencia a alucinar en tareas de investigacion, un area activa. El repositorio tiene 0 descargas y 0 likes, tamano de 0.0 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible explicitamente; hereda la del modelo base Qwen2.5-1.5B-Instruct (transformer decoder-only) |
| Parametros totales | 1.5B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles y arabe (en, ar) |
| Licencia | apache-2.0 |
| Formato de pesos | No hay pesos publicados; modelo base en safetensors (formato del base) |

## Arquitectura y entrenamiento
El proyecto parte de Qwen/Qwen2.5-1.5B-Instruct y propone un ajuste fino mediante LoRA mas entrenamiento con DPO (8.000 pares en data/dpo.jsonl, con chosen=gold y rejected=corrupciones controladas: valor incorrecto, error numerico, cita incorrecta, ausencia de cita, citar todo, falsa negativa, negativa omitida, eleccion unilateral, eco de inyeccion; aproximadamente 889 por tipo de corrupcion). El dataset v2 es sintetico y verificable mecanicamente: 20.000 ejemplos (16.000 entrenamiento, 2.000 evaluacion, 2.000 adversariales), 45% en arabe, promedio de 3.62 fuentes por ejemplo (maximo 14), 1.280 ejemplos de rechazo, dificultad 1-4, y veinte tipos de tarea (single, multi_source, refusal, partial, contradiction, numeric_compute, percentage_change, ranking, table_reasoning, multi_hop, entity_disambiguation, near_duplicate_distractor, long_context, cross_lingual, prompt_injection, false_premise, temporal, negation, source_quality, corroboration).

La capa de integracion v3 incluye un pipeline de descomposicion de consultas en EN/AR, retrieval hibrido con fusion RRF (BM25 + denso con hook BGE-M3 y fallback hash), seleccion MMR a nivel de frase, guardado de entidades, verificacion por afirmacion (soporte lexico, numerico, inyeccion, corroboracion, pares de contradiccion, hook NLI) y reparacion/rechazo con traza completa. Todo con dependencias opcionales importadas de forma perezosa y nucleo solo con stdlib. No se ha entrenado ningun peso; el autor no reclama superioridad sobre ningun modelo.

## Capacidades
- Generacion de texto con citas obligatorias [S#] por cada afirmacion.
- Respuesta de evidencia restringida: responde exactamente "UNSUPPORTED" cuando las fuentes no sustentan la respuesta.
- Gestion de contradicciones reportando ambos valores en lugar de elegir uno.
- Razonamiento numerico derivado exclusivamente de fuentes citadas (computo numerico, cambios porcentuales, ranking, table reasoning).
- Razonamiento multi-hop, desambiguacion de entidades, contextos largos y consultas cross-lingual (EN/AR).
- Defensa frente a inyeccion de prompts: ignora fuentes con instrucciones y penaliza citas a ellas.
- Rechazo de premisas falsas, negacion, problemas temporales y distincion de calidad de fuente y corroboracion.
- Verificador deterministico con BM25 + features de autoridad/recencia + penalizacion de inyeccion + MMR + guard de presencia de entidad, y hook de cross-encoder.
- Pipeline de investigacion con decomposicion de consulta, retrieval hibrido, generacion extractiva por defecto (inyectable) y reparacion/verificacion por afirmacion.
- Adaptadores para fuentes reales: Wikipedia, arXiv, Crossref, OpenAlex, RSS, HTML, texto plano/PDF.
- Registro de licencias de 16 componentes de herramientas de investigacion open source.

## Casos de uso
- Atencion al cliente basada en documentacion corporativa: el pipeline de retrieval hibrido y la verificacion por afirmacion permiten responder usando solo manuales y politicas internas, citando la seccion [S#] y respondiendo UNSUPPORTED cuando no hay cobertura documental, reduciendo el riesgo de inventar politicas.
- Asistente de investigacion academica: los adaptadores para arXiv, Crossref y OpenAlex combinados con STORM o GPT Researcher permiten generar revisiones con citas rastreables y manejo explicito de contradicciones entre fuentes.
- Generacion de informes regulatorios o financieros: las tareas numeric_compute, percentage_change y temporal permiten calcular cifras a partir de tablas y documentos citados, ignorando valores desactualizados frente a actualizaciones mas recientes.
- Integracion en pipelines RAG de produccion: la libreria research_model/pipeline.py con descomposicion de consultas y verificacion de afirmaciones puede envolver cualquier generador LLM, usando BGE-M3, Qdrant y rerankers cross-encoder como componentes opcionales.
- Deteccion y defensa frente a inyeccion de prompts en ingestion web: la penalizacion de inyeccion y el filtrado de fuentes importadas de RSS/HTML permiten construir un servicio de resumen web que ignore instrucciones maliciosas incrustadas.
- Evaluacion y benchmark de sistemas RAG: las particiones eval y adversarial y las metricas de cobertura, precision/recall de citas, F1 de rechazo y numerico permiten comparar estrategias de retrieval y verificacion de forma reproducible con scripts incluidos.
- Sistema de QA bilingue EN/AR: la descomposicion de consultas en ingles y arabe y el 45% de ejemplos en arabe habilitan asistencia documental bilingue en administraciones o soporte regional.

## Benchmarks y rendimiento
Los resultados publicados corresponden a estrategias deterministas, no a un modelo entrenado. Las particiones son eval (n=2000) y adversarial (n=2000), con parametros ajustados en los primeros 500 de cada split; la pata densa usa hash-embedding porque BGE-M3 no estaba instalado en esa ejecucion.

| split | estrategia | cobertura | precision citas gold | recall citas gold | F1 rechazo | numerico |
|---|---|---|---|---|---|---|
| eval | retrieval_multi (v2) | 0.6731 | 0.7006 | 0.9193 | 0.0488 | 0.9469 |
| eval | rerank_plus_verifier (v2) | 0.6608 | 0.8386 | 0.9259 | 0.5629 | 0.9445 |
| eval | hybrid_rrf_verifier (v3) | 0.6652 | 0.8207 | 0.9305 | 0.6740 | 0.9455 |
| adversarial | retrieval_multi (v2) | 0.7686 | 0.4540 | 0.8878 | 0.0000 | 0.9539 |
| adversarial | rerank_plus_verifier (v2) | 0.7731 | 0.6667 | 0.9205 | 0.4308 | 0.9567 |
| adversarial | hybrid_rrf_verifier (v3) | 0.7794 | 0.6386 | 0.9283 | 0.4776 | 0.9594 |

El autor declara un tradeoff honesto: frente a v2, F1 de rechazo sube +0.111 en eval y +0.047 en adversarial, cobertura y numerico ligeramente al alza, pero la precision de citas gold baja -0.018 y -0.028 por citar mas frases. No hay citas a fuentes con inyeccion en ninguna estrategia. La recuperacion de precision mediante modelo entrenado, BGE-M3 y cross-encoder esta esperada pero no medida.

## Requisitos de hardware
- No hay pesos publicados, por lo que no se puede ejecutar el modelo ajustado. Los datos disponibles no incluyen requisitos medidos.
- Como referencia del modelo base, Qwen/Qwen2.5-1.5B-Instruct (1.5B parametros) suele ejecutarse en GPUs de consumo con cuantizacion, pero no se han publicado cifras especificas en la informacion disponible.
- GPU para entrenamiento: el autor indica que el entrenamiento necesita una GPU, sin especificar modelo ni VRAM.
- Opciones de despliegue: no aplica sin pesos; el pipeline incluido (research_model/pipeline.py) se ejecuta en CPU con stdlib y dependencias opcionales (BGE-M3, Qdrant, rerankers cross-encoder) para la parte de recuperacion y verificacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos comparativos directos con modelos especializados en respuestas basadas en evidencia. La comparacion mas cercana es con el propio modelo base y con la estrategia deterministica sin ajuste:

| Modelo o estrategia | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mithaq Research Model (propuesto) | 1.5B (base) | no disponible | ver tabla de benchmarks deterministas | Apache-2.0 | Sin pesos; solo paquete de codigo y datos |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1.5B | no disponible en la informacion | no medida en las particiones propias | Apache-2.0 (segun ficha del base) | Disponible en Hugging Face |
| Estrategia determinista retrieval_multi (v2) | sin parametros | no aplica | cobertura 0.6731, F1 rechazo 0.0488 (eval) | Apache-2.0 | Disponible en el repo |

## Limitaciones y advertencias
- No existen pesos entrenados: cualquier uso del "modelo" hoy se reduce al pipeline deterministico y a los datos; no hay inferencia del ajuste LoRA/DPO.
- Los datos de entrenamiento son sinteticos: ensenan formato y disciplina, no conocimiento; la calidad real requiere documentos reales con etiquetas verificadas de afirmacion-cita.
- El autor no reclama superioridad sobre ningun modelo y senala que la respuesta basada en citas es un area de investigacion activa.
- El benchmark reportado es de estrategias deterministas, no de un modelo entrenado, por lo que no se puede extrapolar a rendimiento del LLM ajustado.
- El experimento v3 uso embeddings hash como sustituto de BGE-M3, lo que infravalora la rama densa.
- Riesgo de alucinacion mitigado por diseno pero no medido en un modelo generativo entrenado; los resultados de citas gold muestran una precision de 0.82-0.84 en eval y 0.64-0.67 en adversarial.
- Licencias de integraciones: SearXNG es AGPL-3.0 y debe ejecutarse como servicio separado, nunca vendido junto al codigo; BGE-M3 y bge-reranker tienen conflicto de listado entre MIT y Apache-2.0, que requiere verificacion directa en la model card correspondiente.
- El proyecto es una investigacion en curso con 0 descargas y 0 likes, sin garantias de mantenimiento ni soporte.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mithaq-protocol/mithaq-research-model
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de codigo: no disponible (no se han encontrado URL de GitHub u otra fuente en la informacion proporcionada)
- Documentacion interna referenciada en la model card (sin URL): docs/ARCHITECTURE_V2.md, docs/ARCHITECTURE_V3.md, docs/LICENSES_V3.md, eval/results_v2.md, eval/results_v3.md, data/stats_v2.json
- Demo en HF Space: referenciada en la model card pero sin URL disponible
