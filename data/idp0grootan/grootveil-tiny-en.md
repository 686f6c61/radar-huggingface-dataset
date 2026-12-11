# IDP0grootan/GrootVeil-tiny-en

## Resumen

GrootVeil-tiny-en es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) y reconocimiento de entidades nombradas (NER) en textos en inglés. Lo desarrolla el usuario IDP0grootan y se distribuye a través de Hugging Face como un fine-tuning del encoder jhu-clsp/ettin-encoder-68m, un modelo de la familia ModernBERT de apenas 68,4 millones de parámetros. Su propósito es servir como capa de privacidad en pipelines de procesamiento de texto, identificando y permitiendo enmascarar datos sensibles antes de que el texto llegue a otros sistemas.

El modelo se enmarca en la tendencia de construir filtros de privacidad ligeros y desplegables en local, capaces de ejecutarse en CPU o en GPUs de consumo sin depender de APIs externas. Al estar basado en un encoder ModernBERT de 68M de parámetros, su huella de memoria y su latencia son muy reducidas en comparación con alternativas generativas, lo que lo hace adecuado para preprocesado a gran escala o para entornos con requisitos estrictos de soberanía del dato.

La relevancia actual del modelo radica en la creciente demanda de herramientas de anonimización previas al envío de datos a modelos de lenguaje de terceros, así como en el cumplimiento de normativas de protección de datos. No obstante, la información pública disponible es muy limitada: no se han publicado resultados de benchmarks, detalles del dataset de entrenamiento ni la licencia concreta ("other"), y el acceso está restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, familia Ettin) |
| Parametros totales | 68.426.277 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a 8/4 bits posible via herramientas genericas, no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/ettin-encoder-68m, un encoder de la familia ModernBERT desarrollada por el grupo JHU CLSP. ModernBERT incorpora mejoras sobre el transformer encoder clasico, como attention con RoPE, alternancia de capas de attention global y local, y un preentrenamiento sobre grandes volumenes de texto. El fine-tuning realizado por IDP0grootan adapta este encoder a la tarea de token classification para PII y NER, con cabecera de clasificacion por token.

No se dispone de informacion publica sobre el dataset de entrenamiento (numero de tokens, composicion, proporción de entidades PII frente a NER generico), ni sobre si se aplicaron tecnicas de RLHF, DPO o aumentacion de datos. Tampoco se documentan innovaciones tecnicas adicionales mas alla de las inherentes a la arquitectura ModernBERT del modelo base. Cualquier afirmacion sobre el proceso de entrenamiento mas alla de lo indicado seria especulativa.

## Capacidades

- Deteccion de informacion personal identificable (PII) en texto en ingles: nombres, direcciones, numeros de telefono, correos, identificadores, etc., segun las etiquetas del dataset de entrenamiento (no documentadas publicamente).
- Reconocimiento de entidades nombradas (NER) generico, al estar etiquetado con la tarea ner.
- Clasificacion a nivel de token, adecuada para tareas de enmascaramiento o redaccion selectiva.
- Ejecucion en CPU y GPU de consumo gracias a su tamano reducido (68M parametros).
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder discriminativo, no un modelo generativo.
- Capacidades multilingues limitadas al ingles (tag en).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Anonimizacion previa a APIs de LLM: el modelo etiqueta tokens con PII en el prompt del usuario antes de enviarlo a un proveedor externo, permitiendo sustituir entidades por placeholders y reducir la exposicion de datos personales.
- Cumplimiento de RGPD en pipelines de datos: integrado como paso de preprocesado en procesos ETL, detecta y marca campos con datos personales para su redaccion o seudonimizacion antes del almacenamiento.
- Filtrado de logs y trazas: en sistemas de observabilidad, se aplica sobre lineas de log para enmascarar correos, IPs o nombres de usuario antes de enviarlas a plataformas de analitica.
- Moderacion y revision de contenido en foros: identificacion de datos personales publicados por usuarios para alertar o redactar automaticamente.
- Preprocesado para entrenamiento de modelos: deteccion de PII en corpus de texto para limpiar datasets antes de usarlos en fine-tuning de otros modelos.
- Enmascaramiento en atencion al cliente: aplicado sobre transcripciones de chat o correo para redactar datos sensibles antes de que el texto llegue a sistemas de ticketing o analisis de calidad.
- Herramienta local de privacidad en el navegador o en el endpoint: al ser un modelo de 68M, puede ejecutarse en el dispositivo del usuario sin enviar el texto a un servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en precision fp32 (68M parametros, ~274 MB de pesos); en fp16 ~137 MB; en int8 ~68 MB. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en GPU consumer: si, en todas las gamas actuales, e incluso en entornos sin GPU.
- Opciones de despliegue: transformers (pipeline token-classification), ONNX Runtime, TGI (con soporte de token classification limitado), y exportacion a llama.cpp no aplica por ser encoder. Para produccion en CPU, ONNX o TorchScript son las vias mas eficientes.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GrootVeil-tiny-en | 68,4M | no disponible | PII/NER (token classification) | other (gated) | Hugging Face, acceso restringido |
| jhu-clsp/ettin-encoder-68m | 68M | no disponible | Encoder base (fine-tunable) | no disponible | Hugging Face |
| Modelos NER genericos tipo BERT-base (p. ej. bert-base-NER) | ~110M | 512 tokens | NER generico | MIT/Apache segun variante | Hugging Face |
| Modelos PII especializados tipo Presidio (basados en spaCy/transformers) | variable | variable | PII | MIT (Presidio) | open source |

La comparativa se limita a alternativas de la misma categoria (encoders para NER/PII); no se dispone de datos de rendimiento comparativo para GrootVeil-tiny-en.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede limitar su uso en pipelines automatizados.
- Licencia "other": no se especifican los terminos exactos; es imprescindible revisar las condiciones antes de un uso comercial.
- Solo ingles: no cubre otros idiomas, lo que limita su aplicacion en entornos multilingues.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su precision en deteccion de PII, por lo que no deberia asumirse un rendimiento equiparable a soluciones consolidadas sin validacion propia.
- Riesgo de falsos negativos y positivos: como cualquier clasificador de tokens, puede dejar pasar PII no vista en entrenamiento o marcar entidades inocuas; en produccion conviene combinarlo con reglas y revision humana.
- Sesgos: no documentados; al entrenarse sobre datos no publicos, pueden heredarse sesgos del corpus, especialmente en nombres y entidades de determinadas culturas.
- Contexto maximo no documentado: se desconoce la ventana efectiva; con ModernBERT suele ser amplia, pero no hay confirmacion del autor.
- Modelo de un autor individual con 0 descargas y 0 likes: madurez y mantenimiento inciertos; no se recomienda como unica capa de privacidad en sistemas criticos sin auditoria.

## Enlaces

- Hugging Face: https://huggingface.co/IDP0grootan/GrootVeil-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
