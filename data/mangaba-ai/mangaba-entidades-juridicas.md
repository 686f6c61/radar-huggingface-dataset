# mangaba-ai/Mangaba-Entidades-Juridicas

## Resumen

Mangaba-Entidades-Juridicas es un modelo de reconocimiento de entidades nombradas (NER) especializado en textos juridicos brasilenos, publicado por mangaba-ai. Extrae seis tipos de entidad: persona, organizacion, local, fecha, legislacion y jurisprudencia. Se distribuye como un ajuste fino del modelo base sagui-nlp/debertinha-ptbr-xsmall-lenerbr, una variante de DeBERTa-v2 en portugues de Brasil.

El modelo tiene 40,9 millones de parametros y un tamano de repositorio de 0,2 GB, lo que permite ejecutarlo en CPU sin GPU dedicada. Su relevancia radica en que ofrece un F1 de 89,7% en el conjunto de prueba oficial de LeNER-Br con solo 41 millones de parametros, frente al 40,7% de GLiNER multilingue (289 millones de parametros) sin ejemplos del dominio. Esta pensado para pipelines de procesamiento de documentos judiciales y legislativos en portugues de Brasil, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (encoder transformer) |
| Parametros totales | 40.948.237 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; ejecutable en CPU) |
| Idiomas soportados | portugues (pt, pt-BR) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | token-classification (NER) |
| Modelo base | sagui-nlp/debertinha-ptbr-xsmall-lenerbr |
| Dataset de entrenamiento | lener_br (LeNER-Br) |
| Tamano del repositorio | 0,2 GB |
| Descargas | 87 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en DeBERTa-v2, concretamente el checkpoint sagui-nlp/debertinha-ptbr-xsmall-lenerbr de Campiotti et al. (DeBERTinha, 2023), ajustado para etiquetado de secuencias (token classification) sobre el dataset LeNER-Br. Segun la model card, los pesos son los del modelo base "sin alteracion" y han sido evaluados por Mangaba AI; la ficha no detalla hiperparametros de ajuste, numero de tokens de entrenamiento ni si hubo tecnicas adicionales como RLHF o DPO (no aplicables a un encoder de NER).

La innovacion practica del modelo no es arquitectonica sino de eficiencia: consigue un F1 de 89,7% en LeNER-Br con 41 millones de parametros, lo que lo hace viable en CPU (1.389 frases procesadas en 107 segundos en una CPU de Mac). El tokenizador no reconoce el simbolo `§`, que aparece como `<unk>`; la model card recomienda usar las posiciones `start`/`end` para recortar el texto original de la entidad.

## Capacidades

- Reconocimiento de entidades nombradas en textos juridicos brasilenos en portugues.
- Seis tipos de entidad: persona, organizacion, local, fecha, legislacion y jurisprudencia.
- Etiquetado a nivel de token con puntuaciones de confianza por entidad (seqeval).
- Ejecucion en CPU sin necesidad de GPU.
- Integracion directa con la libreria `transformers` mediante el pipeline `token-classification` con `aggregation_strategy="simple"`.
- No soporta generacion de texto, tool calling, agentes, vision ni audio (es un modelo discriminativo de clasificacion de tokens).

## Casos de uso

- Extraccion de entidades en decisiones judiciales: procesar sentencias y acuerdos para poblar bases de datos con personas, organizaciones, fechas y legislacion citada, aprovechando el F1 de 89,7% en LeNER-Br.
- Indexacion y busqueda semantica de jurisprudencia: extraer legislacion y jurisprudencia citadas para construir indices de referencias cruzadas entre documentos.
- Automatizacion de flujos de analisis legal: identificar partes (persona, organizacion) y fechas en expedientes para alimentar sistemas de gestion de casos.
- Anonimizacion y seudonimizacion: detectar personas y organizaciones en documentos para enmascarar datos antes de compartirlos o publicarlos.
- Analisis de cumplimiento normativo: localizar legislacion citada en contratos y documentos regulatorios para revisiones automatizadas.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en CPU (1.389 frases en 107 s en una CPU de Mac), es adecuado para pipelines nocturnos de digitalizacion de archivos judiciales.
- Extraccion de metadatos para resumenes de expedientes: combinar fechas, local y legislacion para generar fichas estructuradas de cada documento.

## Benchmarks y rendimiento

Test oficial de LeNER-Br: 1.389 frases de decisiones y leyes, 1.536 entidades. F1 por entidad con seqeval.

| Modelo | F1 | Parametros |
|---|---|---|
| GLiNER multilingue, sin ejemplos del dominio | 40,7% | 289 M |
| Mangaba-Entidades-Juridicas | 89,7% | 41 M |

Desglose por tipo de entidad:

| Tipo de entidad | F1 |
|---|---|
| Legislacion | 94,2% |
| Fecha | 93,7% |
| Persona | 91,9% |
| Organizacion | 86,7% |
| Jurisprudencia | 86,2% |
| Local | 75,7% |

Tiempo de inferencia: 1.389 frases en 107 s en una CPU de Mac.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; con 41 millones de parametros y pesos en safetensors de 0,2 GB cabe en memoria RAM convencional.
- GPU recomendadas: no son necesarias; cualquier GPU consumer (por ejemplo RTX 4090) aceleraria la inferencia, pero el modelo esta disenado para CPU.
- Cabe en GPU consumer: si, aunque no es su escenario principal.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), servidores de inferencia compatibles con modelos de `transformers`; no se documentan despliegues especificos con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 1.389 frases en 107 s en CPU de Mac (aproximadamente 13 frases por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en LeNER-Br | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Entidades-Juridicas | 41 M | no disponible | 89,7% | MIT | Hugging Face |
| GLiNER multilingue (sin ejemplos del dominio) | 289 M | no disponible | 40,7% | no disponible | Hugging Face |
| sagui-nlp/debertinha-ptbr-xsmall-lenerbr (base) | 41 M | no disponible | no disponible | MIT | Hugging Face |

La comparativa disponible en la model card solo incluye GLiNER multilingue. No se han publicado datos comparativos con otros modelos NER juridico en portugues en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado en decisiones de tribunales y leyes federales; contratos, peticiones y documentos digitalizados (OCR) pueden tener un rendimiento menor.
- Los locales son el tipo de entidad mas debil (F1 75,7%).
- El tokenizador no conoce el simbolo `§`, que aparece como `<unk>` en el texto de la entidad; se recomienda usar las posiciones `start`/`end` para recortar el fragmento original.
- Solo soporta portugues (pt-BR); no hay soporte multilingue documentado.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de falsos positivos y falsos negativos en la extraccion de entidades.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; los pesos base pertenecen a sagui-nlp y siguen su licencia MIT.
- La model card indica que el ajuste, los pesos resultantes y el card son propiedad intelectual de Mangaba AI, con titularidad registrada a nombre del fundador hasta la apertura del CNPJ.
- No se documenta longitud de contexto maxima ni tipos de cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Entidades-Juridicas
- Modelo base: https://huggingface.co/sagui-nlp/debertinha-ptbr-xsmall-lenerbr
- Relatorio del autor: https://www.mangaba.ia.br/artigos/entidades-juridicas-decisoes-judiciais
- Sitio de Mangaba AI: https://mangaba.ia.br
- Coleccion de modelos de tarea: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-de-tarefa-6b0c19c9f9d501e3a87187e4
- Todos los modelos de Mangaba AI: https://huggingface.co/mangaba-ai
