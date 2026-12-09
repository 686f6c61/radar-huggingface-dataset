# dragonscale-ai/kniv-v8-large-en

## Resumen

kniv-v8-large-en es un codificador transformer multi-tarea desarrollado por Dragonscale (dragonscale-ai) para el análisis lingüístico completo y la extracción de conocimiento en inglés. Se construye sobre answerdotai/ModernBERT-base y actúa como estudiante destilado de dos profesores de mayor tamaño (kniv-v8-xlarge-u-en y kniv-v8-xlarge-d-en). El modelo combina una capa lingüística clásica (POS, morfología, lemas, NER, dependencias, roles semánticos, actos de diálogo, sentimiento y correferencia) con una capa de conocimiento que extrae entidades y hechos según un esquema definido por el usuario en tiempo de inferencia, o sin esquema.

La novedad principal de la versión v8 es el verificador de hechos (fact verifier), que relee cada hecho candidato en su contexto para decidir si el texto lo afirma y asignar polaridad y modalidad, junto con la extracción de hechos sin esquema (sujeto, predicado, objeto) decodificada desde la capa lingüística. Esto lo hace relevante para memoria de agentes, grafos de conocimiento y analítica documental sin necesidad de ajuste fino.

El modelo está empaquetado en formato ONNX con cuantizaciones fp16 e int8, tiene una ventana de 1.024 subpalabras por ventana, licencia Apache-2.0 y soporte exclusivo de inglés. Su tamaño de repositorio es de 8,3 GB, lo que refleja los múltiples grafos exportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder multi-tarea (ModernBERT-base) con verificador de hechos |
| Parámetros totales | no disponible (base ModernBERT-base) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 subpalabras por ventana |
| Tipos de cuantización | fp16, int8 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos), tokenizer y paquete Python kniv_v8 incluidos |

## Arquitectura y entrenamiento

El modelo es un codificador transformer multi-tarea basado en ModernBERT-base, con una capa lingüística que produce POS, morfología, lemas, entidades nombradas, árboles de dependencias, roles semánticos, actos de diálogo y sentimiento por oración, y correferencia. Sobre esta capa se añade una capa de conocimiento que extrae entidades de tipos definidos por el usuario y hechos para relaciones nombradas (con nombre y descripción opcional), incluyendo polaridad, modalidad, titular y tiempo de cada hecho. En conversaciones, cada hablante se trata como una entidad, de modo que "I live in Berlin" produce el hecho (user, lives in, Berlin).

La versión v8 incorpora un verificador de hechos que relee cada hecho candidato en su contexto para decidir si el texto lo afirma y fijar polaridad y modalidad, además de hechos sin esquema (sujeto, predicado, objeto) decodificados desde la capa lingüística, que el verificador filtra y mapea a la relación conocida más cercana. El modelo large es un estudiante destilado cuyas capas de conocimiento y verificador aprendieron de los dos profesores v8 (kniv-v8-xlarge-u-en y kniv-v8-xlarge-d-en). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Análisis lingüístico completo: etiquetado POS, morfología, lematización, NER, árboles de dependencias, roles semánticos, actos de diálogo y sentimiento por oración, y correferencia.
- Extracción de entidades y relaciones con esquema definido por el usuario en tiempo de inferencia, sin ajuste fino.
- Extracción de hechos sin esquema (sujeto, predicado, objeto) con mapeo a la relación conocida más cercana.
- Verificación de hechos: decide si el texto afirma un hecho candidato y asigna polaridad y modalidad.
- Extracción de hechos con titular y tiempo, útil para memoria conversacional y de agentes.
- Soporte de conversaciones multi-turno con cada hablante tratado como entidad.
- Capacidades multilingües: no disponibles (solo inglés).
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento o thinking: no disponible en la información proporcionada.

## Casos de uso

- Memoria de agentes conversacionales: el modelo extrae hechos como (user, lives in, Berlin) de cada turno, con hablante, polaridad y tiempo, lo que permite construir una memoria estructurada y verificada del agente sin esquema previo.
- Construcción de grafos de conocimiento: a partir de documentos en inglés, se definen tipos de entidad y relaciones en inferencia y el modelo devuelve entidades y hechos listos para poblar un grafo, con verificación para reducir falsos positivos.
- Analítica documental y búsqueda semántica: la capa lingüística (dependencias, roles semánticos, correferencia) permite enriquecer índices y consultas con estructura sintáctica y semántica.
- Verificación de afirmaciones en pipelines de fact-checking: el verificador relee cada hecho candidato en su contexto y decide si el texto lo afirma, con polaridad y modalidad, adecuado para triaje automatizado con revisión humana.
- Análisis de sentimiento y actos de diálogo en atención al cliente: por oración y por turno, permite clasificar intención, sentimiento y actos de diálogo en conversaciones multi-turno de hasta 1.024 subpalabras por ventana.
- Extracción de información en dominios de negocio: la model card reporta exactitud en 96 de 212 conversaciones de negocio naturales, lo que lo hace útil para extraer entidades y relaciones en correos, chats y transcripciones con revisión.
- Enriquecimiento de pipelines NLP existentes: al ser un encoder ONNX con cuantización int8/fp16, se integra en servicios de extracción de entidades y relaciones ya desplegados sin necesidad de GPU de gran tamaño.

## Benchmarks y rendimiento

| Benchmark | kniv-v8-large-en | kniv-v7-large-en (v7.1.2) |
|---|---|---|
| CoNLL04 (con entidades gold) | 0.429 | 0.265 |
| FewRel zero-shot (5-way) | 0.852 | 0.798 |
| Precisión en textos cortos held-out (al recall de v7.1 large) | +17 puntos, 204 hechos falsos menos por 100 textos | referencia |
| Conversaciones plantilladas exactas | 231 de 400 | 48 de 400 |
| Conversaciones de negocio naturales exactas | 96 de 212 | 5 de 212 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 8,3 GB por incluir múltiples grafos ONNX (fp16 e int8), pero la inferencia usa un grafo a la vez.
- GPU recomendadas: no especificadas en la información disponible; al ser un encoder de tamaño base, es apto para GPU consumer.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con suficiente VRAM para el grafo elegido (int8 reduce el requisito); no se detalla el mínimo exacto.
- Opciones de despliegue: ONNX Runtime (onnxruntime), con el paquete Python kniv_v8 incluido en el repositorio; requiere onnxruntime, tokenizers, numpy y huggingface_hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| kniv-v8-large-en | ModernBERT-base | 1.024 subpalabras | inglés | Apache-2.0 | Estudiante destilado, multi-tarea con verificador |
| kniv-v8-xlarge-u-en | UltraBERT-380M | no disponible | inglés | no disponible | Profesor del large |
| kniv-v8-xlarge-d-en | deberta-v3-large | no disponible | inglés | no disponible | Profesor del large |
| kniv-v7-large-en | no disponible | no disponible | inglés | no disponible | Versión anterior (v7.1.2) |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; queda fuera de alcance cualquier otro idioma.
- No debe usarse para actuar sobre hechos extraídos sin revisión en decisiones médicas, legales, financieras o de empleo sobre personas.
- Prohibido el perfilado de individuos sin su consentimiento.
- Riesgo de alucinación y de falsos hechos: aunque el verificador reduce errores (204 hechos falsos menos por 100 textos frente a v7.1), persisten imprecisiones en textos cortos y conversaciones naturales.
- Ventana limitada a 1.024 subpalabras por ventana, lo que exige segmentar documentos largos.
- La licencia Apache-2.0 permite uso comercial, pero el autor declara usos fuera de alcance que conviene respetar.
- El paquete kniv_v7 no ejecuta modelos v8 (se saltaría el verificador); es necesario usar kniv_v8.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v8-large-en
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Profesor kniv-v8-xlarge-u-en: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-u-en
- Profesor kniv-v8-xlarge-d-en: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-d-en
- Versión anterior kniv-v7-large-en: https://huggingface.co/dragonscale-ai/kniv-v7-large-en
- kniv-v8-tiny-en: https://huggingface.co/dragonscale-ai/kniv-v8-tiny-en
- kniv-v8-small-en: https://huggingface.co/dragonscale-ai/kniv-v8-small-en
- kniv-v8-medium-en: https://huggingface.co/dragonscale-ai/kniv-v8-medium-en
