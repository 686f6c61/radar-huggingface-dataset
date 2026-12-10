# mradermacher/arabic-english-pii-classifier-GGUF

## Resumen

El modelo arabic-english-pii-classifier-GGUF es una versión cuantizada en formato GGUF del modelo base Alaa-Labban/arabic-english-pii-classifier, publicada por el usuario mradermacher. Se trata de un clasificador especializado en la detección de información personal identificable (PII) en textos en árabe e inglés, orientado a casos de uso de prevención de pérdida de datos (DLP) y cumplimiento normativo de privacidad, con referencia explícita a la PDPL (regulación saudí de protección de datos).

El modelo base cuenta con 278.044.419 parámetros (aproximadamente 278 millones) y está construido sobre la librería transformers. Esta versión GGUF no aporta cambios arquitectónicos ni de entrenamiento: su función es ofrecer los pesos del modelo original en un formato optimizado para inferencia en CPU y GPU de consumo mediante llama.cpp y ecosistemas compatibles, con múltiples niveles de cuantización que van desde Q2_K (0,3 GB) hasta f16 (0,7 GB).

Es relevante para desarrolladores que necesitan desplegar un detector de PII bilingüe árabe-inglés en entornos con recursos limitados, pipelines locales o arquitecturas de borde, donde el formato GGUF permite ejecutar el modelo sin depender de infraestructura GPU dedicada. La licencia MIT facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo transformer, segun libreria transformers) |
| Parametros totales | 278.044.419 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (version cuantizada); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. La model card del repositorio GGUF unicamente indica que se trata de cuantizaciones estaticas del modelo Alaa-Labban/arabic-english-pii-classifier, generadas con la libreria transformers como referencia y convertidas a formato GGUF. El pipeline declarado en los tags de Hugging Face es feature-extraction, coherente con un modelo de clasificacion de tokens o secuencias para deteccion de entidades.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o mecanismos de atencion lineal. El autor de las cuantizaciones indica que no se han generado cuantizaciones ponderadas ni con imatrix en el momento de la publicacion.

## Capacidades

- Deteccion de informacion personal identificable (PII) en textos en arabe e ingles.
- Clasificacion orientada a prevencion de perdida de datos (DLP) y cumplimiento de privacidad.
- Procesamiento bilingue arabe-ingles en el mismo modelo.
- Extraccion de caracteristicas (feature-extraction) segun el pipeline declarado.
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, audio ni tool calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Redaccion de PII en pipelines de datos: el modelo puede integrarse como paso de preprocesamiento para detectar y enmascarar nombres, identificadores o datos sensibles en corpus bilingues antes de almacenarlos o entrenar otros modelos.
- Cumplimiento de la PDPL en entornos saudies: adecuado para organizaciones que procesan documentacion en arabe e ingles y necesitan un filtro automatizado de datos personales alineado con la normativa de proteccion de datos.
- Prevencion de perdida de datos (DLP) en correo corporativo: desplegado en local mediante llama.cpp, permite inspeccionar mensajes salientes en busca de PII sin enviar el contenido a servicios en la nube.
- Anonimizacion en atencion al cliente: util para detectar datos personales en transcripciones de conversaciones bilingues antes de su analisis o archivado.
- Filtrado en ingestion de documentos legales o administrativos: el modelo puede marcar fragmentos con informacion identificable en expedientes en arabe e ingles para revision humana o redaccion automatica.
- Despliegue en borde o entornos air-gapped: gracias a las cuantizaciones de 0,3-0,7 GB, puede ejecutarse en portatiles o servidores sin GPU, lo que encaja en escenarios donde los datos no pueden salir de la infraestructura local.
- Moderacion y auditoria de registros: sirve como capa de deteccion en sistemas de logging para evitar que datos personales queden persistidos en trazas o bases de datos de observabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,3 GB para cuantizaciones Q2_K a Q5_K, 0,4 GB para Q8_0 y 0,7 GB para f16 (tamanos de archivo indicados por el autor; el consumo en ejecucion es algo superior por el contexto y overhead de llama.cpp).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre es suficiente; no se requiere hardware de datacenter (A100, H100) para este tamano.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna (GTX 1060 en adelante, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el modelo base puede usarse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un modelo de ~278 M de parametros, la inferencia es ligera en CPU y muy rapida en GPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| mradermacher/arabic-english-pii-classifier-GGUF | 278 M | no disponible | ar, en | MIT | GGUF |
| Alaa-Labban/arabic-english-pii-classifier (base) | 278 M | no disponible | ar, en | MIT | safetensors |
| Otros clasificadores PII multilingues | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables alternativos en la documentacion proporcionada, ni de datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo; al entrenarse presumiblemente con corpus en arabe e ingles, puede reflejar sesgos presentes en esos datos.
- Riesgo de alucinacion o falsos positivos/negativos en la deteccion de PII: al ser un clasificador, sus errores se traducen en datos personales no detectados o en redacciones innecesarias; se recomienda validacion humana en flujos criticos.
- Cobertura limitada a arabe e ingles; no se garantiza comportamiento en otros idiomas.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de despliegues con documentos largos.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_M) pueden degradar la calidad de clasificacion; el autor recomienda Q4_K_S, Q4_K_M o Q8_0 para un mejor equilibrio.
- No hay cuantizaciones ponderadas ni imatrix disponibles en el momento de la publicacion.
- La licencia MIT permite uso comercial, pero el usuario debe verificar las obligaciones normativas aplicables (por ejemplo, PDPL o RGPD) al tratar datos personales.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/arabic-english-pii-classifier-GGUF
- Modelo base: https://huggingface.co/Alaa-Labban/arabic-english-pii-classifier
- Pagina de descargas del autor: https://hf.tst.eu/model#arabic-english-pii-classifier-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
