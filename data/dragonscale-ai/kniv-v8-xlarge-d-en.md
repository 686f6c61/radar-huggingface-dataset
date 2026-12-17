# dragonscale-ai/kniv-v8-xlarge-d-en

## Resumen

kniv-v8-xlarge-d-en es un encoder multi-tarea en inglés desarrollado por Dragonscale (dragonscale-ai), construido sobre microsoft/deberta-v3-large y distribuido en formato ONNX. Resuelve un problema doble: por un lado, análisis lingüístico completo (POS, morfología, lemas, NER, árboles de dependencias, roles semánticos, actos de diálogo, sentimiento y correferencia); por otro, extracción de conocimiento con esquema definido en tiempo de inferencia (tipos de entidad y relaciones que el usuario nombra) o sin esquema (hechos sujeto-predicado-objeto decodificados de la capa lingüística).

La versión v8 introduce dos componentes nuevos: un verificador de hechos que relee cada hecho candidato en su contexto para decidir si el texto lo afirma y fijar su polaridad y modalidad, y la extracción de hechos sin esquema. El modelo está pensado para memoria de agentes, grafos de conocimiento, búsqueda y analítica documental, con ventana de 512 subwords por ventana de entrada y licencia Apache-2.0.

Es relevante ahora porque permite extraer entidades y relaciones personalizadas sin fine-tuning, algo habitualmente reservado a modelos generativos mucho más grandes, y porque forma parte de una familia con estudiantes destilados (17M a 380M) que cubren distintos presupuestos de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multi-tarea (DeBERTa-v3-large) con verificador de hechos |
| Parametros totales | No disponible (modelo base DeBERTa-v3-large; el repo ocupa 21,3 GB por incluir múltiples grafos ONNX y cuantizaciones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 subwords por ventana |
| Tipos de cuantizacion | FP16 e INT8 (etiquetas `fp16`, `int8`, `quantized`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos ONNX + tokenizer + settings + paquete Python `kniv_v8`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer DeBERTa-v3-large adaptado a múltiples cabeceras de tarea: etiquetado de secuencias (POS, morfología, NER, roles semánticos, actos de diálogo, sentimiento), parsing de dependencias, lematización y resolución de correferencia, más una capa de conocimiento que extrae entidades y relaciones con esquema definido en inferencia. La versión v8.1.1 corresponde a los identificadores internos `deberta-v3-large-v8p3-d123t-span` y verificador `deberta-v3-large-v8p3-d123-ver3g` (modelos de 2026-12-06, runtime de 2026-12-10).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Sí se documenta que v8 mantiene el encoder y la capa lingüística de v7.1 y reentrena la capa de conocimiento, añadiendo el verificador de hechos y los hechos sin esquema. El modelo actúa como uno de los dos profesores de la familia v8, junto a kniv-v8-xlarge-u-en (UltraBERT-380M), del que se destilan los estudiantes tiny, small, medium y large.

## Capacidades

- Análisis lingüístico completo: part of speech, morfología, lemas, entidades nombradas, árboles de dependencias, roles semánticos, actos de diálogo y sentimiento por oración, y correferencia.
- Extracción de entidades y relaciones con esquema definido en tiempo de inferencia (nombre de tipo o relación más descripción opcional), sin fine-tuning.
- Extracción de hechos sin esquema: tripletas (sujeto, predicado, objeto) decodificadas de la capa lingüística, mapeadas a la relación conocida más cercana.
- Verificador de hechos: relee cada hecho candidato en su contexto, decide si el texto lo afirma y asigna polaridad y modalidad.
- Modelado de conversaciones multi-turno: cada hablante se trata como una entidad, de modo que "I live in Berlin" produce `(user, lives in, Berlin)`.
- Soporte de memoria conversacional y memoria de agentes mediante la extracción de hechos por hablante.
- No dispone de generación de texto, tool calling, visión ni audio: es un encoder de análisis, no un modelo generativo.

## Casos de uso

- Memoria de agentes conversacionales: el modelo procesa los turnos etiquetados por hablante y devuelve hechos con sujeto, relación, objeto, polaridad y modalidad, que se almacenan como memoria estructurada del agente entre sesiones.
- Construcción de grafos de conocimiento: definiendo tipos de entidad y relaciones en la llamada, se extraen tripletas listas para insertar en un grafo, con verificación de que el texto realmente las afirma.
- Búsqueda y analítica documental: la capa lingüística (lemas, POS, dependencias, NER) permite indexar documentos con anotaciones ricas y consultar por entidades, relaciones o roles semánticos.
- Verificación de hechos en texto: el verificador relee cada candidato en su contexto y determina polaridad y modalidad, útil para descartar hechos negados o hipotéticos antes de downstream.
- Análisis de conversaciones de negocio: con 343 de 400 conversaciones de negocio con plantilla resueltas de forma exacta, es adecuado para extraer datos estructurados de diálogos de atención al cliente o ventas.
- Anotación lingüística para pipelines de NLP: POS, lematización, parsing y correferencia en un único pase ONNX, útil como preprocesado para sistemas de resumen, traducción o análisis de sentimiento.
- Clasificación de actos de diálogo y sentimiento por oración: permite enrutar turnos en sistemas de diálogo o monitorizar tono en conversaciones.
- Destilación y evaluación: al ser profesor de la familia v8, sirve como referencia para comparar estudiantes destilados en tareas de extracción.

## Benchmarks y rendimiento

Los datos comparativos disponibles son frente a kniv-v7-xlarge-d-en (v7.1.2), el modelo del mismo tamaño de la versión anterior:

| Metrica | v7.1 xlarge-d | v8 xlarge-d |
|---|---|---|
| Precisión en textos cortos held-out (a igual recall) | referencia | +24 puntos, 154 hechos falsos menos por cada 100 textos |
| CoNLL04 con entidades gold | 0,429 | 0,525 |
| CoNLL04 end-to-end | 0,330 | 0,407 |
| Conversaciones de negocio con plantilla (exactas) | 146 de 400 | 343 de 400 |
| Conversaciones de negocio naturales (exactas) | 9 de 212 | 67 de 212 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 21,3 GB por incluir múltiples grafos ONNX y cuantizaciones. Con DeBERTa-v3-large en FP16 la inferencia cabe holgadamente en GPUs de consumo, y en INT8 el consumo es menor.
- GPU recomendadas: no especificadas por el autor; por tamaño del encoder base, caben en RTX 3090/4090 y en GPUs de datacenter (A100, H100) para lotes grandes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más en FP16 y menos en INT8; el dato exacto no está disponible.
- Opciones de despliegue: ONNX Runtime (dependencia declarada: `onnxruntime`, `tokenizers`, `numpy`, `huggingface_hub`), con el paquete Python `kniv_v8` incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Rol | Licencia |
|---|---|---|---|---|---|
| kniv-v8-xlarge-d-en | DeBERTa-v3-large | no disponible | 512 subwords | profesor | Apache-2.0 |
| kniv-v8-xlarge-u-en | UltraBERT-380M | ~380M | no disponible | profesor | Apache-2.0 |
| kniv-v8-large-en | ModernBERT-base | no disponible | no disponible | estudiante destilado | Apache-2.0 |
| kniv-v8-medium-en | ettin-encoder-68m | ~68M | no disponible | estudiante destilado | Apache-2.0 |
| kniv-v8-small-en | ettin-encoder-32m | ~32M | no disponible | estudiante destilado | Apache-2.0 |
| kniv-v8-tiny-en | ettin-encoder-17m | ~17M | no disponible | estudiante destilado | Apache-2.0 |
| kniv-v7-xlarge-d-en | DeBERTa-v3-large | no disponible | 512 subwords | versión anterior | Apache-2.0 |

## Limitaciones y advertencias

- Solo inglés: el modelo no soporta otros idiomas.
- Ventana de 512 subwords por ventana, lo que obliga a trocear documentos largos y puede perder dependencias entre fragmentos.
- Riesgo de alucinación de hechos: aunque el verificador reduce falsos positivos (154 hechos falsos menos por cada 100 textos frente a v7.1), persisten errores; el autor desaconseja actuar sobre hechos extraídos sin revisión en decisiones médicas, legales, financieras o laborales sobre personas.
- No debe usarse para perfilar individuos sin su consentimiento.
- El paquete `kniv_v7` no ejecuta modelos v8 (se saltaría el verificador); es necesario migrar a `kniv_v8`.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución.
- Al ser un encoder, no genera texto ni mantiene conversaciones por sí mismo; requiere un pipeline externo para tareas generativas.
- El tamaño del repositorio (21,3 GB) implica una descarga considerable si solo se necesita una cuantización concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-d-en
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
- Versión anterior: https://huggingface.co/dragonscale-ai/kniv-v7-xlarge-d-en
- Profesor alternativo: https://huggingface.co/dragonscale-ai/kniv-v8-xlarge-u-en
- Estudiantes destilados: https://huggingface.co/dragonscale-ai/kniv-v8-large-en, https://huggingface.co/dragonscale-ai/kniv-v8-medium-en, https://huggingface.co/dragonscale-ai/kniv-v8-small-en, https://huggingface.co/dragonscale-ai/kniv-v8-tiny-en
- Organización: https://huggingface.co/dragonscale-ai
