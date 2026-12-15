# dragonscale-ai/kniv-v8-tiny-en

## Resumen

kniv-v8-tiny-en es un encoder multi-tarea en inglés desarrollado por Dragonscale (dragonscale-ai), destilado a partir de los profesores kniv-v8-xlarge-u-en y kniv-v8-xlarge-d-en y construido sobre el encoder base jhu-clsp/ettin-encoder-17m (17 millones de parámetros). Resuelve un problema concreto: el análisis lingüístico completo y la extracción de conocimiento (entidades, relaciones, hechos con polaridad, modalidad, emisor y tiempo) en una sola pasada, sin necesidad de ajuste fino por esquema.

Su relevancia actual radica en que permite definir los tipos de entidad y las relaciones en tiempo de inferencia, o no definir ninguno y obtener hechos sin esquema (tripletas sujeto-predicado-objeto). La versión v8 añade un verificador de hechos que relee cada candidato en su contexto para decidir si el texto lo afirma, y una capa de hechos sin esquema. Al ser el modelo más pequeño y rápido de la familia v8, está pensado para CPU y navegador, con exportaciones ONNX en fp16 e int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer multi-tarea (ModernBERT/Ettin) con verificador de hechos |
| Parametros totales | 17 millones (base jhu-clsp/ettin-encoder-17m) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 1.024 subwords por ventana |
| Tipos de cuantizacion | fp16, int8 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (biblioteca onnx; repo de 1,3 GB) |
| Version | kniv v8.1.1 (runtime 2026-12-10, modelos 2026-12-06) |
| Pipeline | token-classification |
| Modelo base | jhu-clsp/ettin-encoder-17m |

## Arquitectura y entrenamiento

El modelo es un encoder transformer multi-tarea con dos capas funcionales: una capa lingüística (etiquetado POS, morfología, lemas, entidades nombradas, árboles de dependencias, roles semánticos, acto de diálogo y sentimiento por oración, y correferencia) y una capa de conocimiento (entidades de los tipos indicados, hechos para las relaciones indicadas y, para cada hecho, polaridad, modalidad, emisor y tiempo). En una conversación cada hablante es una entidad, de modo que "I live in Berlin" produce `(user, lives in, Berlin)`.

Es un estudiante destilado: su capa de conocimiento y su verificador aprendieron de los dos profesores v8 (kniv-v8-xlarge-u-en y kniv-v8-xlarge-d-en). La versión v8 mantiene el encoder y la capa lingüística de v7.1 y reentrena la capa de conocimiento; añade un verificador de hechos que relee cada candidato en su contexto y fija polaridad y modalidad, y hechos sin esquema decodificados de la capa lingüística que el verificador filtra y mapea a la relación conocida más cercana. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Análisis lingüístico: part of speech, morfología, lematización, entidades nombradas, árboles de dependencias, roles semánticos, acto de diálogo y sentimiento por oración, y correferencia.
- Extracción de entidades y relaciones definidas en tiempo de inferencia (tipos de entidad y relaciones con nombre y descripción opcional), sin ajuste fino.
- Hechos sin esquema (sujeto, predicado, objeto) decodificados de la capa lingüística, mapeados a la relación conocida más cercana.
- Verificador de hechos: decide si el texto afirma un candidato y determina su polaridad y modalidad.
- Extracción de hechos con emisor y tiempo en conversaciones (cada hablante es una entidad).
- Clasificación zero-shot de relaciones y verificación de hechos.
- Soporte de memoria de agente y de conversación, y construcción de grafos de conocimiento.
- No incluye generación de texto, tool calling, agentes autónomos, visión ni audio; es un encoder de análisis, no un modelo generativo.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Memoria de agente y de conversación: el modelo extrae hechos con emisor y tiempo de cada turno (por ejemplo `(user, lives in, Berlin)`) para construir y actualizar la memoria persistente de un asistente sin esquema previo.
- Construcción de grafos de conocimiento: se definen tipos de entidad y relaciones en inferencia y el modelo devuelve entidades y hechos con polaridad y modalidad listos para insertar en un grafo.
- Extracción de información en documentos: análisis de prosa en inglés para obtener entidades, relaciones y hechos verificados en pipelines de analítica documental.
- Búsqueda y enriquecimiento de índice: la capa lingüística (lemas, POS, dependencias, entidades) permite generar metadatos estructurados para motores de búsqueda.
- Verificación de afirmaciones: el verificador relee cada candidato en su contexto y decide si el texto lo afirma, útil para control de calidad de extracciones previas.
- Análisis de sentimiento y actos de diálogo por oración: clasificación de conversaciones para monitorización de atención al cliente o análisis de transcripciones.
- Despliegue en navegador o en CPU: al ser un modelo de 17M en ONNX con cuantización int8, puede ejecutarse en entornos sin GPU para análisis en cliente.

## Benchmarks y rendimiento

Datos comparativos publicados en la model card frente a kniv-v7-tiny-en (v7.1.2):

| Metrica | kniv-v7-tiny-en (v7.1.2) | kniv-v8-tiny-en |
|---|---|---|
| Precision en textos cortos held-out (mismo recall) | referencia | +18 puntos |
| Falsos hechos por 100 textos | referencia | 308 menos |
| CoNLL04 (relaciones, entidades gold) | 0.203 | 0.456 |
| FewRel zero-shot (5-way) | 0.773 | 0.849 |
| Conversaciones de negocio plantilladas exactas (de 400) | 22 | 147 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 17M de parámetros y exportaciones fp16/int8, la huella es muy reducida (el repo completo ocupa 1,3 GB por incluir múltiples grafos ONNX).
- GPU recomendadas: no requiere GPU; está diseñado para CPU y navegador. Cualquier GPU consumer (por ejemplo RTX 4090) es sobrada.
- Cabe en consumer GPU y en CPU: sí, en ambos.
- Opciones de despliegue: ONNX Runtime (dependencia declarada `onnxruntime`), con el paquete `kniv_v8` incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Base encoder | Rol | Contexto | Licencia |
|---|---|---|---|---|
| kniv-v8-tiny-en | ettin-encoder-17m | estudiante destilado | 1.024 subwords | Apache-2.0 |
| kniv-v8-small-en | ettin-encoder-32m | estudiante destilado | no disponible | no disponible |
| kniv-v8-medium-en | ettin-encoder-68m | estudiante destilado | no disponible | no disponible |
| kniv-v8-large-en | ModernBERT-base | estudiante destilado | no disponible | no disponible |
| kniv-v8-xlarge-d-en | deberta-v3-large | profesor | no disponible | no disponible |
| kniv-v8-xlarge-u-en | UltraBERT-380M | profesor | no disponible | no disponible |
| kniv-v7-tiny-en | ettin-encoder-17m | versión anterior (v7.1.2) | no disponible | no disponible |

## Limitaciones y advertencias

- Solo inglés: cualquier otro idioma queda fuera del alcance declarado.
- No debe usarse para actuar sobre hechos extraídos sin revisión en contextos donde los errores importan (decisiones médicas, legales, financieras o de empleo sobre personas).
- No debe usarse para perfilar individuos sin su consentimiento.
- Riesgo de alucinación en la extracción de hechos: aunque el verificador reduce falsos positivos (308 menos por 100 textos frente a v7.1), sigue siendo un modelo de 17M destilado y requiere validación en producción.
- Ventana limitada a 1.024 subwords por ventana; documentos más largos deben segmentarse.
- No es un modelo generativo: no produce texto ni ejecuta tool calling.
- La licencia Apache-2.0 permite uso comercial, pero el uso responsable queda condicionado por las limitaciones anteriores.
- Al actualizar desde v7.1 hay que cambiar el paquete a `kniv_v8`; `kniv_v7` no ejecuta modelos v8 y omitiría el verificador.

## Enlaces

- Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v8-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Versión anterior: https://huggingface.co/dragonscale-ai/kniv-v7-tiny-en
- Profesor (deberta-v3-large): https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-d-en
- Profesor (UltraBERT-380M): https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-u-en
- Variante small: https://huggingface.co/dragonscale-ai/kniv-v8-small-en
- Variante medium: https://huggingface.co/dragonscale-ai/kniv-v8-medium-en
- Variante large: https://huggingface.co/dragonscale-ai/kniv-v8-large-en
