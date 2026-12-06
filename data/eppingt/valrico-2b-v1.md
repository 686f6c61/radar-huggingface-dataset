# eppingt/Valrico-2B-v1

## Resumen

Valrico-2B-v1 es un modelo de decisión calibrada publicado por Timothy Epping (usuario `eppingt` en Hugging Face) y derivado del modelo multimodal `google/gemma-4-E2B-it`. No es un modelo conversacional de propósito general: está especializado en puntuar opciones discretas (etiquetas A-Z, a-z, 0-9, hasta 62 por pasada) en un único forward de prefill y devolver una distribución de probabilidad calibrada sobre ellas. Resuelve el problema de tomar decisiones estructuradas de alta velocidad (enrutado de herramientas, clasificación de intenciones, cumplimiento de políticas, abstención calibrada) con latencias de decenas de milisegundos.

Técnicamente es un fine-tune parcial: solo se actualizaron los bloques del transformer de texto (1.877.105.920 parámetros), mientras que los pesos de visión (168,5 M), audio (307,2 M), embeddings/PLE (2,75 B) y el `lm_head` atado (402,7 M) permanecen bit-idénticos al modelo base. El resultado conserva la multimodalidad de Gemma 4 E2B con un total de 5.104.297.539 parámetros declarados en safetensors y unos 2,3 B de parámetros de texto efectivos, con contexto de hasta 16.384 tokens.

Su relevancia actual radica en el enfoque: en lugar de generar texto y parsearlo, expone directamente logprobs sobre etiquetas de opción, lo que reduce latencia, elimina errores de formato y permite calibración explícita (ECE15 de 0,0408 en el panel interno). La licencia Apache-2.0 facilita su uso comercial, aunque el modelo base Gemma arrastra sus propias condiciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma 4 E2B (texto + visión + audio), con fine-tune parcial de bloques de texto |
| Parámetros totales | 5.104.297.539 |
| Parámetros activos | ~2,3 B efectivos en texto (modelo base tipo E2B); 1.877.105.920 parámetros de transformer de texto actualizados |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantización | no disponible (la model card solo documenta inferencia en bfloat16) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, una arquitectura multimodal que combina un transformer de texto con torres de visión y audio y embeddings PLE. El fine-tune de Valrico-2B-v1 congela todo excepto los bloques del transformer de texto, que se actualizan mediante un pipeline de destilación multi-etapa, simetrización del orden de opciones, *margin ranking* y *model souping* WiSE-FT a tres bandas con pesos 0,35 (v5) + 0,55 (v6) + 0,10 (base). Los pesos multimodales y los embeddings se preservan bit-idénticos (SHA256 `1f9a6627366dcc2a...`), de modo que el modelo mantiene la capacidad de procesar imagen y audio del base.

La innovación principal es el modo de inferencia: las etiquetas de opción se puntúan en una sola pasada de prefill sobre el turno del asistente, leyendo los logits de los tokens de etiqueta y aplicando softmax. El harness de evaluación Track-3 incorpora técnicas específicas según el número de opciones: simetrización para K≤2, promediado de reversión completa para K=6..9, *fanout* binario comparativo para pares y *tournament zoom-in* para K>10, además de flags deterministas de enrutado de operaciones. La evaluación se realizó con splits estrictamente disjuntos (cero filas de evaluación en entrenamiento), aunque varios benchmarks públicos tuvieron sus propios splits de entrenamiento incluidos, según el manifiesto de licencias.

## Capacidades

- Puntuación calibrada de opciones discretas: hasta 62 etiquetas por pasada única de prefill, con distribución de probabilidad sobre cada opción.
- Clasificación de intenciones y enrutado de herramientas: resultados destacados en BFCL (90,44), CLINC150+OOS (85,89) y BANKING77 (82,11).
- Abstención calibrada: capacidad de declarar "información insuficiente" con tasas de falsa abstención nulas en el panel `v9_beam_panel` (false_abstain = 0,0).
- Verificación de cumplimiento de políticas y guardas deterministas: métricas de falsa ruta entre 0,9287 y 0,9732 en `gates4_v3`, con 0/900 en la variante `g4oj`.
- Razonamiento de tipo NLI y grounding: precisión de 0,8333 en NLI y 0,6441 en grounding sobre el conjunto `v6long_dev` a 16.384 tokens de contexto.
- Extracción y verificación de entidades financieras: FinEntity con 83,7 de skill.
- Detección de phishing y seguridad: PhishNChips 66,8 y BPoMP 66,58.
- Capacidades multimodales heredadas del base (visión y audio), aunque el fine-tune no las entrena específicamente.
- Soporte de tool calling y decisiones estructuradas en formato JSON dentro de los conjuntos de evaluación.
- Multilingüe: limitado a inglés según la model card.

## Casos de uso

- Enrutado de herramientas en agentes: el modelo puntúa en una sola pasada qué herramienta de un catálogo (hasta 62 opciones) debe invocarse, con BFCL de 90,44 y latencia mediana de 23,6 ms, lo que permite encadenar decisiones rápidas dentro de un bucle de agente sin coste de generación.
- Clasificación de tickets de soporte: asignación de categoría entre un conjunto cerrado de intenciones (CLINC150+OOS 85,89, BANKING77 82,11) con distribución calibrada que permite derivar umbrales de confianza y escalar a humano cuando la probabilidad máxima es baja.
- Cumplimiento de políticas en aprobaciones: evaluar solicitudes contra reglas (importe, aprobador asignado) y devolver Aprobar/Denegar/Información insuficiente con abstención calibrada, como muestra el ejemplo de la model card con REQ-42.
- Guardas deterministas en pipelines: usar las puertas `g4oj` (0/900 falsas rutas) como filtro previo a acciones sensibles, por ejemplo para bloquear peticiones que no cumplen una política antes de ejecutar una operación.
- Verificación de respuestas (RAG grounding): comprobar si una respuesta generada está respaldada por el contexto recuperado (RAGTruth 42,17, NLI4CT 42,14) y decidir si se muestra, se reescribe o se rechaza.
- Detección de phishing y riesgo documental: clasificar correos o URLs sospechosas (PhishNChips 66,8) y verificar cláusulas contractuales (ContractNLI 49,9) como paso de triaje en pipelines de seguridad.
- Extracción de entidades en documentos financieros: identificar y validar entidades (FinEntity 83,7) antes de pasarlas a un sistema contable o de cumplimiento.
- Decisión multimodal: al conservar las torres de visión y audio del base, puede puntuar opciones sobre entradas de imagen o audio, aunque el fine-tune no está optimizado para ello y no hay métricas publicadas de esta capacidad.

## Benchmarks y rendimiento

Resultados del *Decision Index 0.3* completo (140.178 filas, motor Track-3 sobre 1× RTX PRO 6000, 14,57 GB de VRAM pico, 2,64 h de reloj):

| Métrica | Valor |
|---|---|
| Decision Index | 39,43 |
| Raw Index / Breadth Skill | 54,39 / 37,18 |
| Latencia mediana / p80 / media / p95 | 23,6 ms / 50,5 ms / 66,7 ms / 274,3 ms |
| Desglose por área (K / L / R / T / A) | 18,64 / 43,18 / 52,39 / 54,36 / 30,26 |

Puntuaciones por conjunto (suite 0.3):

| Conjunto | Skill |
|---|---|
| BFCL | 90,44 |
| ARC-Easy | 90,52 |
| CLINC150+OOS | 85,89 |
| FinEntity | 83,7 |
| BANKING77 | 82,11 |
| HellaSwag | 75,21 |
| ARC-Challenge | 74,97 |
| When2Call | 73,85 |
| PhishNChips | 66,8 |
| BPoMP | 66,58 |
| ToolRet | 57,36 |
| New Yorker Caption | 53,36 |
| RouterBench | 52,83 |
| ContractNLI | 49,9 |
| MMLU | 48,87 |
| BBH | 42,32 |
| RAGTruth | 42,17 |
| NLI4CT | 42,14 |
| GSM8K | 15,53 |
| ChessBench | 3,61 |
| GPQA Diamond | 3,4 |
| CRUXEval | 1,74 |

Suites internas y holdout:

| Suite | Métrica | Valor |
|---|---|---|
| Blind `di03_holdout` (2.948 filas) | Decision Index / Raw / Latencia | 39,91 / 54,23 / 32,3 ms med |
| `di03_strat2000` (2.000 filas) | Decision Index / Raw / Latencia | 40,89 / 54,83 / 34,3 ms med |
| `v9_beam_panel` (3.237 filas) | Macro Acc / Micro Acc / ECE15 / Abstención | 0,9122 / 0,9108 / 0,0408 / 0,8606 (false_abstain = 0,0) |
| `v6long_dev` (2.302 filas, 16.384 ctx) | Overall Acc (NLI / JSON / Ground) | 0,7737 (0,8333 / 0,7852 / 0,6441) |
| `gates4_v3` | falsas rutas g1 / g4 / g4o / g4oj | 0,9287 / 0,9563 / 0,9732 / 0/900 |

No se han publicado comparaciones directas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,57 GB de pico medidos en el banco oficial con bfloat16 sobre una RTX PRO 6000; el tamaño del repo es de 10,2 GB.
- GPU recomendadas: RTX PRO 6000 (usada en la evaluación), A100 40/80 GB, H100; con 14,57 GB pico cabe en GPUs de 16 GB o más en bfloat16.
- GPU de consumo: cabe en RTX 4090 (24 GB) y potencialmente en RTX 4080 (16 GB) en bfloat16, aunque no hay mediciones publicadas en estas tarjetas.
- Despliegue: `transformers>=5.0` con `AutoModelForMultimodalLM` y `device_map="auto"`, o `vllm serve` con `--max-model-len 16384 --enable-prefix-caching --logprobs-mode processed_logprobs --return-tokens-as-token-ids --max-logprobs 64`.
- Latencia: mediana de 23,6 ms, p95 de 274,3 ms en el suite oficial; 32,3 ms de mediana en el holdout ciego. El throughput agregado no está publicado.
- El harness de referencia (`valrico_e2b_release.json`) documenta los ajustes exactos de `adapter_kwargs` y `engine_kwargs`; el servidor/wrapper independiente se publica por separado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Valrico-2B-v1 | 5,10 B totales / ~2,3 B activos | 16.384 | Decisión calibrada por puntuación de etiquetas | Apache-2.0 | Hugging Face |
| google/gemma-4-E2B-it (base) | ~5,10 B | no disponible | Modelo multimodal conversacional | Términos Gemma | Hugging Face |
| Modelos de clasificación dedicados (p. ej. DeBERTa fine-tune) | 0,1-0,4 B típicamente | 512-4.096 | Clasificación supervisada | variable | Hugging Face |

La comparación con modelos de decisión calibrada de propósito similar no está disponible en la información proporcionada. Frente a un clasificador clásico, Valrico-2B-v1 ofrece contexto mucho mayor y multimodalidad heredada, a costa de un tamaño y unos requisitos de VRAM superiores.

## Limitaciones y advertencias

- Ámbito restringido: diseñado para decisiones estructuradas, no para razonamiento matemático o simbólico de cadena larga; GSM8K 15,53, GPQA Diamond 3,4, CRUXEval 1,74 y ChessBench 3,61 evidencian un rendimiento muy bajo en esas tareas.
- Solo inglés: la model card declara únicamente `en`; no hay evidencia de calidad en castellano ni en otros idiomas.
- Riesgo de alucinación en generación libre: al no estar entrenado para texto largo, no debe usarse como modelo generativo conversacional.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al heredar el base Gemma, arrastra los sesgos de sus datos de entrenamiento.
- Licencia: el fine-tune es Apache-2.0, pero el modelo base Gemma tiene sus propios términos de uso que deben respetarse además de la licencia del derivado.
- Fuga de evaluación: la evaluación es estrictamente disjunta (cero filas de evaluación en entrenamiento), pero varios benchmarks públicos tuvieron sus splits de entrenamiento incluidos en el entrenamiento, según `license_manifest_v6.json`; conviene revisarlo antes de comparar con terceros.
- Calibración dependiente del harness: las métricas de calibración (ECE15 0,0408) se obtuvieron con ajustes concretos de simetrización y reversión según K; usar el modelo sin esos ajustes puede degradar la calibración.
- Multimodalidad no evaluada: los pesos de visión y audio son idénticos al base, pero no hay métricas publicadas de decisión sobre imagen o audio con este fine-tune.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; el ecosistema de herramientas (servidor independiente) aún está en publicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eppingt/Valrico-2B-v1
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Configuración de inferencia de referencia: https://huggingface.co/eppingt/Valrico-2B-v1/blob/main/valrico_e2b_release.json
- Manifiesto de licencias y splits: https://huggingface.co/eppingt/Valrico-2B-v1/blob/main/license_manifest_v6.json
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
