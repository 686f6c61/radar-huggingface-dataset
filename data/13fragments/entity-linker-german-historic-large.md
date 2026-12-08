# 13fragments/entity-linker-german-historic-large

## Resumen

El entity linker para alemán histórico de 13fragments es un modelo de cross-encoder basado en XLM-RoBERTa-large (559,9 millones de parámetros) que resuelve la tarea de enlazado de entidades (entity linking) en textos alemanes históricos, incluyendo documentos impresos en tipografía fraktur. El modelo recibe un texto y los spans de caracteres de los nombres detectados previamente y devuelve el identificador QID de Wikidata y, cuando existe, el identificador GND (Gemeinsame Normdatei) correspondiente, o indica que no hay enlace (NIL). Está pensado para archivos y proyectos de humanidades digitales que necesitan una licencia permisiva para uso comercial.

La relevancia del modelo reside en su licencia CC BY-SA 4.0, que lo distingue de alternativas más precisas pero restringidas a uso no comercial, como impresso-project/nel-mgenre-multilingual (CC BY-NC 4.0). El autor reconoce explícitamente que impresso es más preciso en todos los conjuntos medidos, pero ofrece esta alternativa para proyectos que no pueden asumir las restricciones de la licencia no comercial.

El modelo se distribuye en formato safetensors y ONNX, con soporte para transformers.js y text-embeddings-inference, lo que permite despliegues tanto en servidor como en navegador. Su pipeline es text-ranking y está especializado exclusivamente en alemán.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en XLM-RoBERTa-large (transformer) |
| Parametros totales | 559.891.457 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX quantized (model_quantized.onnx); no se detallan mas variantes |
| Idiomas soportados | aleman (de), incluyendo aleman historico y fraktur |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un cross-encoder construido sobre FacebookAI/xlm-roberta-large (MIT), una arquitectura transformer con 559,9 millones de parámetros. La tarea de text-ranking implica que el modelo puntúa pares (mención, candidato) para seleccionar el enlace correcto entre un conjunto de candidatos. Los candidatos provienen exclusivamente de la Wikipedia alemana, con un máximo de 16 candidatos por mención; según la model card, la entidad correcta se encuentra entre esos 16 candidatos para el 78 % de los nombres enlazados en validación.

Los datos de entrenamiento incluyen contextos de enlace de Wikipedia alemana (dump del 2026-11-06, CC BY-SA 4.0) y datos de entrenamiento de NewsEye en alemán (CC BY 4.0). El modelo base XLM-RoBERTa-large tiene licencia MIT, y las atribuciones se detallan en el fichero NOTICE. No se especifica en la información disponible el número total de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Enlazado de entidades (entity linking) en textos alemanes históricos: asigna QID de Wikidata y, cuando existe, identificador GND a nombres detectados previamente.
- Manejo de tipografía fraktur y ortografía histórica alemana.
- Detección de menciones sin entidad correspondiente (clase NIL), con una precisión NIL de 0.717 en el conjunto de cartas de 1800.
- Integración con el modelo NER complementario ner-german-historic-large para la detección previa de spans de nombres.
- Soporte de inferencia en navegador mediante transformers.js y ONNX.
- Soporte de despliegue en servidor mediante text-embeddings-inference y endpoints compatibles.
- Capacidad de enlazar personas, organizaciones y lugares, aunque con rendimiento desigual según el tipo de entidad.
- No se mencionan capacidades de generación de texto, razonamiento general, código, matemáticas, visión, tool calling ni agentes; es un modelo especializado exclusivamente en ranking/enlazado.

## Casos de uso

- Digitalización de archivos históricos: procesar colecciones de documentos alemanes de los siglos XVIII y XIX en fraktur, enlazando nombres de personas y lugares a Wikidata y GND para facilitar la búsqueda y la interoperabilidad con catálogos bibliotecarios.
- Proyectos de humanidades digitales con requisitos de licencia permisiva: instituciones que necesitan uso comercial o redistribución bajo CC BY-SA 4.0 pueden integrar este modelo donde impresso (CC BY-NC 4.0) no sería viable.
- Enriquecimiento de corpus de prensa histórica: combinado con el NER histórico, permite construir grafos de entidades sobre colecciones de periódicos alemanes (NewsEye, SoNAR) para análisis prosopográfico y de redes.
- Catalogación bibliotecaria automatizada: enlazar nombres de autores y personas citadas en registros históricos con identificadores GND, facilitando la reconciliación con sistemas de bibliotecas.
- Investigación genealógica y biográfica: enlazar menciones de personas en cartas y documentos personales a entidades de Wikidata para reconstruir trayectorias biográficas.
- Despliegue en navegador para investigadores: la demo con transformers.js permite a investigadores sin infraestructura GPU probar el enlazado sobre sus propios textos directamente en el navegador, aunque con latencia alta (~43 s por nombre sin GPU).
- Preprocesamiento para pipelines de búsqueda semántica en archivos: normalizar entidades a QID antes de indexar, mejorando la recuperación cross-lingüe y la desambiguación en catálogos digitales.

## Benchmarks y rendimiento

Conjunto de 66 cartas de alrededor de 1800 no vistas por ningún modelo comparado, 1.655 nombres de persona, una ejecución del modelo publicado:

| Sistema | F1 | Linked accuracy | NIL accuracy |
|---|---|---|---|
| Este modelo | 0.409 | 0.331 | 0.717 |
| impresso (CC BY-NC 4.0) | 0.473 | 0.357 | 0.911 |
| Name prior | 0.206 | 0.222 | 0.104 |

Puerta de release (periódicos históricos, test NewsEye y SoNAR, 4 semillas): F1 0.540 ± 0.010 frente a 0.399 del name prior; superada. impresso obtiene 0.808 en ese conjunto, pero fue entrenado con esas fuentes.

Rendimiento por tipo de entidad y longitud (según la model card):
- Nombres de persona de una sola palabra enlazados: 32 % de QID correcto (1.012 casos).
- Nombres de persona más largos: 38 % de QID correcto.
- Organizaciones: F1 0.321 en el test de NewsEye.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 559,9 millones de parámetros en fp16 se estiman aproximadamente 1,1 GB de pesos, más overhead de activaciones y del índice SQLite de candidatos.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en GPUs consumer como RTX 3060/4060/4090 y en A100/H100 para despliegues de alto throughput.
- Cabe en GPU consumer: sí, por el tamaño del modelo (menos de 600 M de parámetros).
- Opciones de despliegue: transformers (Python), ONNX Runtime (backend="onnx", ), transformers.js en navegador, text-embeddings-inference y endpoints compatibles.
- Latencia: en navegador sin GPU, aproximadamente 43 s por nombre (Chromium headless, 4 hilos). No se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (cartas 1800) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (13fragments) | 559,9 M | no disponible | 0.409 | CC BY-SA 4.0 | Hugging Face |
| impresso-project/nel-mgenre-multilingual | no disponible | no disponible | 0.473 | CC BY-NC 4.0 (no comercial) | Hugging Face |
| Name prior (baseline) | n/a | n/a | 0.206 | n/a | baseline interno |

El modelo se posiciona como alternativa con licencia permisiva frente a impresso, que es más preciso pero restringido a uso no comercial. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los candidatos provienen exclusivamente de la Wikipedia alemana: la entidad correcta está entre los 16 candidatos solo para el 78 % de los nombres enlazados en validación, lo que impone un techo estructural de rendimiento.
- Los nombres de persona en cartas son difíciles: solo el 32 % de los nombres de una palabra y el 38 % de los más largos reciben el QID correcto.
- Las organizaciones son un punto débil: F1 de 0.321 en el test de NewsEye.
- impresso-project/nel-mgenre-multilingual es más preciso en todos los conjuntos medidos; este modelo es una alternativa por licencia, no por rendimiento.
- La licencia CC BY-SA 4.0 exige compartir bajo la misma licencia las obras derivadas y atribuir al autor; verificar compatibilidad con el uso previsto en producción.
- Latencia muy alta en navegador sin GPU (~43 s por nombre), lo que limita su uso interactivo en cliente.
- Especializado exclusivamente en alemán; no soporta otros idiomas.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar el procesamiento de documentos largos.
- Riesgo de alucinación de enlaces: el modelo puede asignar un QID incorrecto en lugar de NIL cuando la entidad no está en el índice; la precisión NIL de 0.717 implica que aproximadamente el 28 % de los casos sin entidad no se detectan correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/13fragments/entity-linker-german-historic-large
- Modelo NER complementario: https://huggingface.co/13fragments/ner-german-historic-large
- Demo en navegador: https://huggingface.co/spaces/13fragments/historical-german-entity-linking-demo
- Dataset de índice de entidades: https://huggingface.co/datasets/13fragments/entity-index-german-wikipedia
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Modelo comparado impresso: impresso-project/nel-mgenre-multilingual (en Hugging Face)
- Datos HIPE-2022 (SoNAR test): https://github.com/hipe-eval/HIPE-2022-data
- Resultados detallados de evaluación: eval/RESULTS.md (dentro del repositorio del modelo)
