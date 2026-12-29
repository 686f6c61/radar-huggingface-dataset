# adolphy/wraith-jobs-bge-small

## Resumen
wraith-jobs-bge-small es un modelo de embeddings de frases derivado de BAAI/bge-small-en-v1.5, afinado por adolphy (Neithlogic) para tareas de similitud entre textos de curriculum vitae (CV) y anuncios de empleo de Kenia. Resuelve el problema de emparejar automaticamente el texto de un CV con ofertas de empleo del mismo ambito y seccion (banca, legal, RRHH, fiscal y auditoria, datos, compras, gestion de proyectos, tecnologia, ONG y practicas), y alimenta la funcionalidad "Match my CV" de wraith.neithlogic.com/jobs.

Tecnicamente es un modelo BERT pequeno de 33,36 millones de parametros con pooling CLS y embeddings normalizados, disenado para recuperacion semantica de baja latencia. Su relevancia radica en que adapta un encoder generalista a un dominio muy especifico (titulos de empleo kenianos) con ganancias medidas en un conjunto de evaluacion propio: precision@10 de campo pasa de 0,883 a 0,925 y exactitud de seccion de 0,633 a 0,668.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, BAAI/bge-small-en-v1.5) |
| Parametros totales | 33.360.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | ONNX (`onnx/model.onnx`); tamanos del repo 0,3 GB |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento
El modelo es un fine-tuning de BAAI/bge-small-en-v1.5, un transformer encoder tipo BERT de 33,36 M de parametros. Usa pooling CLS con embeddings normalizados, practica habitual en modelos sentence-transformers orientados a similitud coseno. Las consultas (texto de CV) deben llevar el prefijo de bge `Represent this sentence for searching relevant passages: `, mientras que el texto de las ofertas no lo lleva; esta asimetria es clave para reproducir el rendimiento reportado.

El entrenamiento se realizo con 4.741 ofertas de empleo etiquetadas enviadas antes del 8 de diciembre de 2026, usando GISTEmbedLoss con el modelo base como guia. En evaluacion retenida (24 CV escritos a mano frente al tablon actual) se reportan mejoras de precision@10 de campo de 0,883 a 0,925 y de exactitud de seccion de 0,633 a 0,668.

## Capacidades
- Generacion de embeddings de frases para similitud semantica y recuperacion (pipeline sentence-similarity).
- Emparejamiento de CV y ofertas de empleo por campo y seccion en el mercado laboral de Kenia.
- Aplicable a busqueda semantica y re-ranking sobre corpus de anuncios de empleo.
- Compatibilidad con text-embeddings-inference y endpoints compatibles (segun tags del Hub).
- Exportacion a ONNX para inferencia en CPU o GPU.
- Solo ingles; no dispone de capacidades generativas, de razonamiento, tool calling, vision ni audio.

## Casos de uso
- Motor de recomendacion de empleo: indexar ofertas con el modelo (sin prefijo) y vectorizar CV con prefijo; consultar con similitud coseno para devolver las 10 ofertas mas afines por campo.
- Clasificacion automatica de ofertas por seccion: comparar el embedding de cada anuncio con prototipos de seccion (banca, legal, RRHH, etc.) para asignar categoria.
- Screening de candidatos en ATS: ordenar candidatos por afinidad a una vacante concreta usando el embedding del CV frente al de la oferta.
- Busqueda semantica en portales de empleo: sustituir busqueda por palabras clave con recuperacion densa sobre un indice vectorial (FAISS, pgvector, Milvus) de bajo coste.
- Filtrado y deduplicacion de anuncios: detectar ofertas duplicadas o casi identicas comparando embeddings, con demanda de recursos minima.
- Servicio de inferencia HTTP en produccion: desplegar el `onnx/model.onnx` detras de un servidor de embeddings (TEI o similar) para atender peticiones de "Match my CV" con latencia baja en CPU.
- Analisis de tendencias laborales: agrupar ofertas por similitud para medir la distribucion de secciones y campos en el tablon de Kenia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) en la informacion disponible. El autor reporta dos metricas propias en conjunto retenido:

| Metrica | Base (bge-small-en-v1.5) | Fine-tuned (wraith-jobs-bge-small) |
|---|---|---|
| Precision@10 de campo (24 CV) | 0,883 | 0,925 |
| Exactitud de seccion (24 CV) | 0,633 | 0,668 |

## Requisitos de hardware
- VRAM estimada: al tratarse de un encoder de 33,36 M de parametros, la inferencia en fp32 ocupa alrededor de 130 MB de pesos; en ONNX cuantizado o fp16 cabe con holgura en CPU y en cualquier GPU con 1 GB o mas.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es sobrada.
- Cabe en GPU consumer: si, en practicamente todas, y tambien en CPU multinucleo.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (tag text-embeddings-inference), ONNX Runtime (`onnx/model.onnx`), servidores de embeddings compatibles con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, la latencia por frase es del orden de milisegundos en CPU y menor en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wraith-jobs-bge-small | 33,36 M | no disponible | P@10 campo 0,925; acc. seccion 0,668 (eval propio) | Apache 2.0 | Hugging Face (adolphy) |
| BAAI/bge-small-en-v1.5 | 33,36 M | no disponible | referencia base: P@10 campo 0,883; acc. seccion 0,633 | MIT (segun modelo base; no confirmado en la informacion proporcionada) | Hugging Face (BAAI) |
| Otros modelos de embeddings para empleo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Entrenado exclusivamente en ingles (`en`), por lo que no debe usarse con CV u ofertas en otros idiomas.
- Ajustado a titulos de empleo de Kenia y al tablon de Wraith; su rendimiento fuera de ese dominio o en otras geografias no esta validado.
- El conjunto de evaluacion retenido es pequeno (24 CV), por lo que las metricas publicadas tienen alta varianza.
- Riesgo de alucinacion no aplica en sentido generativo, pero si puede producir similitudes erroneas en textos muy cortos, ambiguos o fuera de dominio.
- Es obligatorio aplicar el prefijo `Represent this sentence for searching relevant passages: ` a las consultas; omitirlo degrada la recuperacion.
- Solo ofrece embeddings: no genera texto, no responde preguntas ni ejecuta herramientas.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar las atribuciones exigidas por la licencia del modelo base.
- Modelo recien publicado (0 descargas, 0 likes en el momento de la consulta): no hay evidencia comunitaria de robustez en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/adolphy/wraith-jobs-bge-small
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Aplicacion Wraith Jobs: https://wraith.neithlogic.com/jobs
- Autor/empresa: https://neithlogic.com
