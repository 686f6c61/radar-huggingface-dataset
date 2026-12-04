# arclabs561/gliner-bi-edge-v2.0-f16

## Resumen

GLiNER Bi Edge v2.0 F16 es una conversión a media precisión (F16) del modelo de reconocimiento de entidades nombradas zero-shot `knowledgator/gliner-bi-edge-v2.0`, publicada por el usuario arclabs561. No se ha reentrenado ni podado ningún componente: todos los tensores F32 del checkpoint original se han redondeado a F16 (redondeo al par más cercano) y se han reordenado las claves, con el objetivo de servir el modelo desde el lector `GLiNERBiCandle` de la librería Anno, que lo ejecuta en el navegador dentro de la aplicación Saltglass Reach.

El modelo pertenece a la familia GLiNER, un enfoque de NER zero-shot que combina un codificador de texto con un codificador de etiquetas: en lugar de clasificar sobre un conjunto fijo de tipos de entidad, el modelo recibe en tiempo de inferencia las etiquetas deseadas (por ejemplo, "persona", "organización", "fármaco") y detecta los spans correspondientes. Esta variante "Bi" utiliza un codificador de etiquetas basado en `sentence-transformers/all-MiniLM-L6-v2` y un codificador de texto ModernBERT, lo que la hace adecuada para despliegue en entornos con recursos limitados.

La relevancia de esta ficha reside en que se trata de un artefacto de conversión de precisión, no de un modelo nuevo: su interés práctico está en el despliegue ligero (navegador, CPU, edge) y en la trazabilidad criptográfica de los ficheros, no en mejoras de calidad respecto al modelo base. El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER bi-encoder: codificador de texto ModernBERT + capas de span + codificador de etiquetas all-MiniLM-L6-v2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (media precisión); el modelo base se distribuye en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model-f16.safetensors`) |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | anno (`GLiNERBiCandle`) |
| Modelo base | knowledgator/gliner-bi-edge-v2.0 (revision `3a401e49`) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base GLiNER Bi Edge v2.0, un esquema bi-encoder para NER zero-shot. El checkpoint contiene tres bloques: el codificador de texto ModernBERT, las capas de predicción de spans y el codificador de etiquetas basado en all-MiniLM-L6-v2. En inferencia, las etiquetas de entidad se codifican con el codificador de etiquetas y se comparan con las representaciones de tokens del texto para puntuar spans candidatos, lo que permite definir tipos de entidad arbitrarios sin reentrenamiento.

Esta publicación concreta no aporta entrenamiento nuevo: es una conversión de precisión. Según la model card, cada tensor F32 del `pytorch_model.bin` original se ha redondeado a F16 con redondeo al par más cercano y las claves se han ordenado; el `gliner_config.json` y el `tokenizer.json` se copian sin cambios, y el tokenizador de etiquetas proviene de `sentence-transformers/all-MiniLM-L6-v2` (revisión `1110a243`). La conversión replica la que realiza Candle en su conversión F16 nativa, y la model card proporciona hashes SHA-256 de cada fichero para verificar la integridad. No se detallan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO; esa información correspondería al modelo base y no se incluye en la información disponible.

## Capacidades

- Reconocimiento de entidades nombradas zero-shot: permite especificar las etiquetas de entidad en tiempo de inferencia sin reentrenar el modelo.
- Extracción de spans de texto: detecta los límites exactos de cada entidad, no solo la clase.
- Codificación de etiquetas mediante all-MiniLM-L6-v2, lo que habilita etiquetas en lenguaje natural.
- Inferencia en navegador y entornos edge mediante el lector `GLiNERBiCandle` de la librería Anno.
- Ejecución en media precisión (F16), con menor huella de memoria que el checkpoint F32 original.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión, audio, tool calling ni agentes; el modelo es exclusivamente un extractor de entidades.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Extracción de entidades en aplicaciones web sin backend: al ejecutarse en el navegador con Anno y Candle, el modelo permite resaltar personas, organizaciones y lugares en un texto pegado por el usuario sin enviar datos a un servidor, lo que reduce latencia y mejora la privacidad.
- Anonimización previa a registro: integrado en un pipeline de cliente, detecta nombres, direcciones y otros identificadores antes de que el texto se almacene o se envíe a un servicio externo.
- Etiquetado asistido de corpus: para investigadores que construyen datasets de NER, el modelo genera preanotaciones zero-shot con etiquetas definidas ad hoc, que luego se revisan manualmente, reduciendo el coste de anotación inicial.
- Enrutamiento de documentos por tipo de contenido: en un gestor documental, la detección de entidades como "factura", "contrato" o "número de pedido" permite clasificar y dirigir documentos a la cola adecuada.
- Extracción de campos en formularios y correos: identificar nombres de clientes, importes o referencias en texto libre para poblar estructuras de datos en aplicaciones de CRM o atención al cliente.
- Procesamiento en dispositivos con recursos limitados: al ser F16 y ocupar del orden de 0,1 GB, puede desplegarse en portátiles, navegadores o dispositivos edge donde un modelo F32 o un LLM no cabrían.
- Búsqueda semántica de entidades: usar los spans detectados para indexar y recuperar documentos por las entidades que contienen, por ejemplo en un archivo de prensa o en un repositorio legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, recall o F1 para esta conversión F16, ni comparaciones con el checkpoint F32 original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 0,1 GB, por lo que la huella en F16 es del orden de decenas o pocos cientos de MB, muy por debajo de un LLM.
- GPU recomendadas: no disponibles; el modelo está pensado para ejecución en navegador y CPU mediante Candle, por lo que no requiere GPU dedicada.
- Compatibilidad con GPU de consumo: sí, cabe holgadamente en cualquier GPU de consumo, aunque no se documentan requisitos mínimos.
- Opciones de despliegue: librería Anno con el lector `GLiNERBiCandle` (Candle, Rust); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no están orientados a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| arclabs561/gliner-bi-edge-v2.0-f16 | NER zero-shot (GLiNER bi-encoder) | no disponible | no disponible | Apache-2.0 | safetensors F16 | Conversion F16 del base, orientada a navegador |
| knowledgator/gliner-bi-edge-v2.0 | NER zero-shot (GLiNER bi-encoder) | no disponible | no disponible | Apache-2.0 | pesos originales F32 | Modelo base; misma arquitectura y calidad esperada |
| Modelos NER supervisados tipo BERT (p. ej., bert-base-NER) | Clasificacion token a token | ~110 M (BERT-base) | 512 tokens | variable | safetensors/PyTorch | Conjunto fijo de etiquetas; requiere reentrenamiento para nuevas clases |

La comparación con modelos NER supervisados es cualitativa: no se dispone de métricas de rendimiento publicadas para esta conversión ni para el modelo base en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de conversión de precisión: el redondeo a F16 puede introducir diferencias numéricas mínimas frente al checkpoint F32; no se han publicado evaluaciones que cuantifiquen su impacto en F1.
- El modelo solo realiza extracción de entidades; no genera texto ni razona, por lo que no debe emplearse como sustituto de un LLM en tareas generativas.
- Riesgo de alucinación de spans: como todo modelo NER zero-shot, puede detectar entidades inexistentes o con límites incorrectos, especialmente con etiquetas ambiguas o textos fuera de dominio.
- Sesgos: no se documentan análisis de sesgo; al heredar el comportamiento del modelo base y de all-MiniLM-L6-v2, puede reflejar sesgos presentes en sus datos de entrenamiento.
- Idiomas y longitud de contexto: no disponibles; conviene validar el comportamiento en castellano antes de usarlo en producción.
- Licencia Apache-2.0: permite uso comercial y modificación, pero exige conservar los avisos de licencia y atribución correspondientes; deben respetarse también las licencias del modelo base y de all-MiniLM-L6-v2.
- Dependencia de la librería Anno y de Candle: el formato y el lector están pensados para ese ecosistema; usarlo fuera de él requiere adaptar la carga de pesos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arclabs561/gliner-bi-edge-v2.0-f16
- Modelo base: https://huggingface.co/knowledgator/gliner-bi-edge-v2.0
- Revision del modelo base usada en la conversion: https://huggingface.co/knowledgator/gliner-bi-edge-v2.0/tree/3a401e4902d93df04971c795fb1f42f37801aced
- Codificador de etiquetas: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Aplicacion Saltglass Reach: https://arclabs561.github.io/saltglass/
- Libreria Anno: no disponible
- Paper de GLiNER: no disponible en la informacion proporcionada
