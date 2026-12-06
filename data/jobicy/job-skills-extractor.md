# jobicy/job-skills-extractor

## Resumen

Jobicy Job Skills Extractor v2.1.4 es un modelo de extracción de habilidades (skill extraction) para descripciones de puestos de trabajo en inglés, desarrollado por Jobicy. Se trata de un modelo de token-classification basado en DeBERTa-v3, afinado sobre el dataset SkillSpan y exportado a ONNX para inferencia local en CPU sin necesidad de API ni servicio externo. Su propósito es identificar menciones de habilidades (SKILL) y conocimientos (KNOWLEDGE) en ofertas de empleo, devolviendo los spans exactos del texto fuente junto con nombres canónicos normalizados y flags de revisión.

El modelo sustituye la versión experimental v0.1 por una arquitectura especializada con dos cabezas BIO aprendidas y decodificación CRF, lo que permite distinguir entre habilidades de acción (competencias, capacidades) y conocimientos (herramientas, tecnologías, materias). Funciona con ventanas de subtokens solapadas que cubren entradas de hasta 100.000 caracteres, sin truncar a la primera página ni muestrear frases, lo que lo hace adecuado para descripciones de empleo completas en HTML.

Es relevante porque ofrece una solución de extracción de habilidades ejecutable localmente, con contrato de integración explícito, evidencia de spans verificable (`text == original_input[start:end]`) y métricas publicadas sobre el conjunto de test oficial de SkillSpan. Su licencia Apache 2.0 facilita la integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 con dos cabezas BIO aprendidas y decodificación CRF, exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de subtokens solapadas; entradas de hasta 100.000 caracteres |
| Tipos de cuantizacion | no disponible (export ONNX; el repo ocupa 0,3 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (librería onnxruntime) |

## Arquitectura y entrenamiento

El modelo parte de `srish327/deberta-v3-skillspan-crf`, un DeBERTa-v3 afinado sobre SkillSpan para token-classification. Sobre esa base, Jobicy implementa dos cabezas BIO independientes (SKILL y KNOWLEDGE) con decodificación CRF, en lugar de una única softmax de seis clases. Esto implica que un `transformers.pipeline` estándar o un argmax ONNX no reproducen el comportamiento del release: es necesario usar la API o CLI propios del repositorio. Los spans de las dos cabezas pueden solaparse y ambos se conservan.

El entrenamiento se realizó sobre el dataset `jjzha/skillspan`. El modelo incorpora un catálogo de normalización de 428 alias y 382 nombres canónicos que mapea spans exactos aprendidos, sin generar detecciones adicionales. Los umbrales del modo precision se seleccionaron únicamente sobre datos de validación (SKILL 0,994; KNOWLEDGE 0,978) y se congelaron antes de la evaluación en test. Además, se aplican reglas locales conservadoras para detectar negaciones, "not required" y beneficios de formación, que excluyen spans de las etiquetas automáticas. Las puntuaciones son medias geométricas no calibradas de marginales de tokens CRF.

## Capacidades

- Extracción de spans de habilidades (SKILL: acciones y capacidades) y conocimientos (KNOWLEDGE: herramientas, tecnologías, materias) con evidencia exacta del texto fuente.
- Dos modos de operación: precision (por defecto, alta precisión y baja cobertura) y balanced (mayor cobertura, más falsos positivos).
- Normalización de spans a nombres canónicos mediante catálogo de 428 alias / 382 nombres; `canonical_id: null` indica frase no mapeada.
- Procesamiento de HTML como texto, excluyendo scripts, estilos, templates y noscript; no ejecuta HTML ni JavaScript.
- Soporte de índices en puntos de código Unicode (`start`/`end`) y UTF-16 (`start_utf16`/`end_utf16`) para JavaScript.
- Detección de cues locales de negación, no requerido y beneficios de formación para excluir spans de etiquetas automáticas.
- Procesamiento por lotes mediante `extract_many`.
- Sin capacidad de generación de texto, razonamiento libre, tool calling ni agentes: es un modelo discriminativo de etiquetado de tokens.
- Solo inglés.

## Casos de uso

- Indexación de ofertas de empleo: extraer habilidades y conocimientos de descripciones completas (hasta 100.000 caracteres) para construir índices de búsqueda y filtros por competencia en portales de empleo.
- Matching candidato-oferta: usar los nombres canónicos normalizados para comparar las habilidades requeridas en una vacante con el perfil de un candidato, aprovechando el modo precision para reducir falsos positivos.
- Analítica de mercado laboral: agregar las habilidades más demandadas por sector o región procesando grandes volúmenes de ofertas en lote con `extract_many`, en CPU y sin coste de API.
- Enriquecimiento de pipelines de datos: integrar el extractor en procesos ETL que parsean HTML de ofertas, usando los índices UTF-16 y los spans exactos para resaltar evidencias en la interfaz.
- Revisión asistida de currículos y vacantes: el modo balanced devuelve todos los spans candidatos con flags de revisión para que un revisor humano valide las extracciones dudosas.
- Extracción de tecnologías en ofertas técnicas: la cabeza KNOWLEDGE identifica herramientas y lenguajes (por ejemplo SQL) con normalización a identificadores canónicos para alimentar taxonomías internas.
- Automatización de cribado documental: procesar descripciones de puesto para generar listas de requisitos con evidencia textual verificable, útil en flujos de compliance o auditoría de ofertas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test oficial de SkillSpan (3.569 frases), con coincidencia exacta de spans tipados por carácter. Umbrales congelados antes de la evaluación en test.

| Salida | Precision | Recall | F1 |
|---|---:|---:|---:|
| Spans brutos balanced | 59,94% | 61,90% | 60,90% |
| Spans aceptados en modo precision | 84,73% | 25,47% | 39,17% |
| Spans KNOWLEDGE balanced | 66,13% | 70,19% | 68,10% |
| Spans SKILL balanced | 52,88% | 52,98% | 52,93% |

En el mismo subconjunto de 2.660 frases usado por v0.1.0, el F1 de spans exactos en modo balanced subió del 33,71% al 59,12%. La comprobación de anclaje sobre 27 categorías de vacantes reales mejoró de 38/58 a 47/58 detecciones solapadas (81,03%). Estas métricas son de extracción, no de idoneidad de candidatos ni de precisión de identificadores canónicos.

## Requisitos de hardware

- Inferencia en CPU: el modelo está exportado a ONNX y diseñado para ejecutarse localmente en CPU tras la descarga, sin GPU ni API key.
- VRAM: no requiere GPU; no aplica memoria de vídeo.
- GPU recomendadas: no aplica; el despliegue validado es CPU (validado en Python 3.14 / Windows x64, dependencias fijadas para Python 3.12+).
- Cabe en cualquier equipo de consumo: el repositorio ocupa 0,3 GB.
- Opciones de despliegue: API Python propia (`SkillExtractor`), CLI (`extract.py`) y `onnxruntime`; no se soporta `transformers.pipeline` estándar ni argmax ONNX directo.
- Latencia y throughput: no disponibles. Procesa entradas de hasta 100.000 caracteres con ventanas de subtokens solapadas.

## Comparativa con modelos similares

| Modelo | Base | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jobicy Job Skills Extractor v2.1.4 | DeBERTa-v3 + CRF (ONNX) | Extracción de spans SKILL/KNOWLEDGE | Hasta 100.000 caracteres | Apache 2.0 | Hugging Face, CPU local |
| srish327/deberta-v3-skillspan-crf | DeBERTa-v3 + CRF | Token-classification sobre SkillSpan | no disponible | no disponible | Hugging Face |
| Modelos NER genéricos (p. ej. spaCy, BERT-NER) | Transformer encoder | NER general (persona, organización, lugar) | típicamente 512 tokens | variable | amplia |

La comparación directa con alternativas específicas de extracción de habilidades no está disponible en la información proporcionada. Frente a NER genéricos, este modelo está especializado en dominios de empleo y distingue SKILL de KNOWLEDGE con normalización canónica; frente a su modelo base, añade dos cabezas BIO, decodificación CRF y export ONNX con contrato de integración.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- El modo precision tiene recall bajo (25,47%): muchas habilidades reales quedan como evidencia rechazada y no en la lista automática `skills`.
- El modo balanced mejora la cobertura pero incluye más falsos positivos.
- Las puntuaciones no están calibradas: un 0,99 no equivale a un 99% de probabilidad de entidad correcta ni de idoneidad del candidato.
- Las reglas de negación y "no requerido" son conservadoras y no un parser semántico completo; el alcance complejo requiere revisión humana.
- El catálogo de normalización no crea detecciones adicionales ni cubre una taxonomía completa; `canonical_id: null` indica frase no mapeada, no inválida.
- Riesgo de alucinación no aplica como en modelos generativos, pero sí hay riesgo de spans incorrectos o incompletos en textos ambiguos.
- No es compatible con `transformers.pipeline` estándar ni con argmax ONNX directo; requiere la API o CLI del repositorio.
- Para despliegues reproducibles conviene fijar el commit verificado del Hub con `--revision COMMIT_SHA`.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset SkillSpan y del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jobicy/job-skills-extractor
- Modelo base: https://huggingface.co/srish327/deberta-v3-skillspan-crf
- Dataset SkillSpan: https://huggingface.co/datasets/jjzha/skillspan
- Jobicy: https://jobicy.com
- API de empleo remoto / MCP: https://jobicy.com/jobs-rss-feed
