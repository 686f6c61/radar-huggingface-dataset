# eulogik/adgm-legal-reranker

## Resumen

El ADGM Legal Reranker es un cross-encoder de 149,6 millones de parametros basado en la arquitectura ModernBERT, desarrollado por Eulogik y publicado con licencia Apache 2.0. Su funcion es reordenar (reranking) pasajes recuperados en un pipeline de busqueda semantica especializada en preguntas sobre proteccion de datos del marco regulatorio ADGM (Abu Dhabi Global Market). No es un modelo generativo: es un clasificador de pares consulta-pasaje que emite una puntuacion de relevancia.

El modelo resuelve un fallo concreto de los rerankers genericos: cuando la recuperacion de primera etapa encuentra el pasaje correcto, un pasaje que simplemente lo referencia de forma cruzada suele puntuar mas alto por solapamiento lexico. Entrenado con pares contrastivos que enfrentan explicitamente la respuesta correcta contra su referencia cruzada, el modelo aprende a distinguir entre ambas.

Es relevante para equipos que construyen sistemas RAG (generacion aumentada por recuperacion) en el dominio legal y regulatorio, donde la precision del top-1 importa mas que el recall amplio. Con 149M de parametros y pesos en safetensors de 0,6 GB, se puede desplegar en hardware modesto, incluido un Apple Silicon o una GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, cross-encoder) |
| Parametros totales | 149.605.633 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por par consulta-pasaje |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `eulogik/flashrank-pro-base`, un cross-encoder ModernBERT de 149M de parametros. ModernBERT introduce mejoras sobre el transformer clasico: atencion con rotacion posicional (RoPE), capas alternas de atencion local y global, y un preentrenamiento sobre contextos largos. En este caso la longitud de entrada se limita a 512 tokens por par, lo que cubre la mayoria de disposiciones regulatorias pero trunca provisiones extensas.

El ajuste fino se realizo sobre 246 pares contrastivos extraidos de las particiones train y dev del dataset `RegNLP/xrefrag-adgm-dpel`. La tarea es clasificacion binaria sobre los logits: la respuesta correcta se etiqueta como 1 y el pasaje de referencia cruzada como 0, con entropia cruzada binaria como objetivo. Se entrenaron 5 epocas con AdamW, tasa de aprendizaje 1e-5, tamano de lote 8, precision fp32 y longitud maxima de 512, en una Mac mini M4. La particion de test se mantuvo reservada durante todo el proceso, incluida la seleccion de modelo.

## Capacidades

- Reordenacion de pasajes (reranking) para busqueda semantica en el dominio de proteccion de datos ADGM.
- Puntuacion de relevancia consulta-pasaje mediante cross-encoder, con salida sigmoide en rango 0-1.
- Distincion entre pasaje que responde y pasaje que solo referencia de forma cruzada, gracias al entrenamiento contrastivo.
- Integracion en pipelines de recuperacion de dos etapas: recuperar top-k con un modelo de embeddings y reordenar con este cross-encoder.
- Compatibilidad con `transformers` y con `text-embeddings-inference` (el modelo declara `endpoints_compatible`).
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni audio; es exclusivamente un clasificador de pares.

## Casos de uso

- RAG sobre normativa ADGM de proteccion de datos: recuperar los 10 mejores pasajes con un modelo de embeddings y reordenarlos con este cross-encoder para que el pasaje que responde quede en la primera posicion, mejorando la precision del contexto entregado al LLM generador.
- Asistentes de cumplimiento normativo: dado que el modelo distingue la respuesta de su referencia cruzada, reduce el riesgo de que un asistente cite una disposicion que remite a otra en lugar de la disposicion aplicable.
- Busqueda interna en despachos y departamentos legales: indexar un corpus de disposiciones regulatorias y ofrecer busqueda semantica con reordenacion especializada, con latencia baja gracias a los 149M de parametros.
- Evaluacion de calidad de pipelines de recuperacion: usar el modelo como componente de referencia para medir si un cambio en el retriever mejora o empeora la precision del top-1 en preguntas regulatorias.
- Filtrado de candidatos en revision documental: puntuar pares pregunta-fragmento para priorizar la revision humana sobre los pasajes mas relevantes.
- Despliegue en entornos con recursos limitados: al caber en una GPU de consumo o incluso ejecutarse en CPU con latencia aceptable, permite montar un servicio de reranking sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre la particion de test reservada: 44 preguntas profesionales, corpus de 304 pasajes, top 10 candidatos obtenidos con `google/embeddinggemma-2`.

| Pipeline | Recall@1 | Recall@5 | MRR@10 |
|---|---:|---:|---:|
| Solo retriever base | 0.4091 | 1.0000 | 0.6549 |
| Base + reranker generico | 0.4318 | 0.9545 | 0.6468 |
| Base + ADGM reranker (este modelo) | 0.6591 | 0.9773 | 0.7962 |

La mejora es de +0,25 en Recall@1 respecto al retriever y de +0,23 respecto al reranker generico, que en esta tarea empeora el resultado del retriever. La muestra de 44 preguntas es pequena: la ganancia equivale a unas 11 respuestas correctas adicionales en top-1.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6 GB en fp32 para los pesos; en fp16 alrededor de 0,3 GB. Con activaciones y lote pequeno, cabe holgadamente en 2 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas, incluidas RTX 3060, RTX 4090, A100 y H100. No requiere GPU de datacenter.
- GPU de consumo: si, cabe en practicamente cualquier GPU de consumo moderna e incluso en CPU para volumenes moderados.
- Opciones de despliegue: `transformers` (referencia del autor), `text-embeddings-inference` (declara compatibilidad con endpoints), y servidores de inferencia estandar compatibles con modelos de clasificacion de `transformers`.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor entreno en una Mac mini M4, lo que sugiere viabilidad en hardware de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eulogik/adgm-legal-reranker | 149M | 512 tokens/par | Cross-encoder especializado en ADGM | Apache 2.0 | Hugging Face |
| eulogik/flashrank-pro-base (modelo base) | 149M | no disponible | Cross-encoder generico | no disponible | Hugging Face |
| Reranker generico de busqueda web (usado como baseline) | no disponible | no disponible | Cross-encoder de proposito general | no disponible | no disponible |

El modelo base y el reranker generico de la comparativa son los unicos terminos de referencia publicados por el autor. No se dispone de datos de otros rerankers legales comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio unico: entrenado exclusivamente sobre material de proteccion de datos de ADGM; no se debe asumir transferencia a otras jurisdicciones legales.
- Solo ingles: no se ha probado arabe ni otros idiomas, a pesar de que ADGM opera en un contexto bilingue.
- Longitud limitada: pares de 512 tokens; las disposiciones mas largas se truncan y pueden perder informacion relevante.
- Las puntuaciones ordenan, no calibran: no deben interpretarse como probabilidades de relevancia.
- Muestra de evaluacion pequena (44 preguntas), por lo que las metricas tienen alta varianza.
- Riesgo de sobreajuste al corpus de entrenamiento (246 pares), con posible degradacion fuera de la distribucion de preguntas del dataset.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre exactitud legal; no sustituye asesoramiento juridico.
- No se han publicado datos sobre sesgos especificos del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eulogik/adgm-legal-reranker
- Modelo base: https://huggingface.co/eulogik/flashrank-pro-base
- Repositorio de codigo y scripts de entrenamiento/evaluacion: https://github.com/eulogik/Bharat-Embed
- Perfil del autor: https://github.com/eulogik
- Dataset de entrenamiento: https://huggingface.co/datasets/RegNLP/xrefrag-adgm-dpel
- Retriever usado en la evaluacion: https://huggingface.co/google/embeddinggemma-2
