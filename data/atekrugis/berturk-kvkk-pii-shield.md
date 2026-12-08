# atekrugis/berturk-kvkk-pii-shield

## Resumen

BERTurk KVKK PII Shield es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en turco, con semántica alineada con la ley turca de protección de datos KVKK (equivalente al RGPD europeo). Lo desarrolla el usuario atekrugis y parte del modelo base dbmdz/bert-base-turkish-cased (BERTurk), un transformer encoder de arquitectura BERT con 110 millones de parámetros. El modelo resuelve un problema concreto: las herramientas NER genéricas etiquetan cualquier nombre de persona, organización o lugar, mientras que un proxy de privacidad necesita distinguir entre una mención operativa inocua y una revelación real de datos personales.

La innovación principal es el etiquetado con 24 etiquetas BIO (12 categorías por B/I) que siguen la taxonomía de la KVKK, incluyendo las categorías especiales del artículo 6 (salud, religión, etnia, opinión política, afiliación sindical, condenas penales, vida sexual y datos biométricos). El modelo está pensado como componente "C1" de un proxy de privacidad para LLM: escanea las peticiones antes de que lleguen a un modelo alojado y un componente posterior enmascara o sustituye los spans detectados por marcadores pseudónimos.

El modelo se distribuye en formatos safetensors y ONNX, con licencia CC BY-SA 4.0, y está entrenado sobre aproximadamente 131.000 documentos de cinco fuentes con licencias limpias. Su relevancia actual radica en que cubre un nicho poco atendido: la detección de PII con criterio jurídico en turco, un idioma con morfología aglutinante y sufijación apostrofada que complica los enfoques NER convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (BERTurk, dbmdz/bert-base-turkish-cased) |
| Parametros totales | 110.045.977 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con max_len 64) |
| Tipos de cuantizacion | No disponible (se distribuyen safetensors y ONNX) |
| Idiomas soportados | Turco (tr) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, ONNX |
| Tarea | Token classification (deteccion de spans PII, 24 etiquetas BIO) |
| Tamano del repositorio | 1,2 GB |
| Descargas | 82 |
| Fecha de creacion | 2026-11-16 |
| Ultima actualizacion | 2026-12-08 |

## Arquitectura y entrenamiento

La arquitectura es un BERT encoder estándar (BERTurk cased) adaptado a clasificación de tokens con una cabeza de 24 etiquetas BIO. El entrenamiento se realizó durante 5 épocas con batch de 128, learning rate 2e-5, longitud máxima de secuencia 64, precisión fp16 y tres semillas (13, 42 y 1234), seleccionando el mejor checkpoint según el F1 sobre el conjunto T2 reservado. La dispersión entre semillas fue de 0,030 con un F1 medio de 0,8773.

El corpus de entrenamiento suma aproximadamente 131.000 documentos de cinco fuentes: 18.000 documentos sintéticos generados de forma determinista con identidades fabricadas, motor de sufijación morfológica y aumentación de ruido (des-ascii, cambios de mayúsculas, eliminación de apóstrofos); 83.138 documentos de BTX24/turkish-privacy-pii-ner (CC BY 4.0); 10.000 de neondijital/neonredact-tr (CC BY 4.0); 7.893 fragmentos de yusuf-said/turkish-privacy-filter-dataset (MIT) con texto desordenado de OCR, logs, CRM y 12 escenarios; 1.600 de negentropi/belgin-pii-dataset (CC BY 4.0); y 9.537 del split de entrenamiento de turkish-wikiNER (CC BY-SA 4.0), donde solo se anotan spans PERSON y los LOC/ORG se usan como negativos explícitos.

La innovación técnica destacable es la supervisión con negativos duros de nombres públicos: figuras públicas reales (Nazım Hikmet, Barış Manço), instituciones (Ziraat Bankası, Merkez Bankası) y lugares emblemáticos aparecen en documentos limpios sin spans, de modo que el modelo aprende que la prosa operativa que los menciona no constituye una revelación de datos personales. También se manejan los sufijos apostrofados según la morfología turca ("Tarkan Yalçın'ün" produce un span que cubre solo "Tarkan Yalçın").

## Capacidades

- Detección de spans PII en texto turco con 24 etiquetas BIO sobre 12 categorías: PERSON, ADDRESS, LOCATION, ORGANISATION, HEALTH, RELIGION, ETHNICITY, POLITICAL, UNION, CRIMINAL, SEXUAL y BIOMETRIC.
- Distinción entre menciones operativas inocuas y revelaciones de datos personales mediante negativos duros de nombres públicos e institucionales.
- Manejo de texto desordenado: OCR degradado, logs de servidor, exportaciones de CRM y tickets de soporte.
- Procesamiento de morfología turca con sufijación apostrofada y variantes de mayúsculas/minúsculas.
- Detección de categorías especiales del artículo 6 de la KVKK (salud, religión, etnia, política, sindicato, condenas, vida sexual, biometría).
- Integración como componente de proxy de privacidad previo a un LLM alojado, con enmascaramiento o sustitución por marcadores pseudónimos en un componente posterior.
- Pipeline de transformers (`token-classification`) con estrategia de agregación configurable.
- No cubre identificadores reglados (TCKN, IBAN, VKN, teléfono, correo, tarjetas, matrículas, fechas): quedan intencionalmente fuera del alcance.

## Casos de uso

- Proxy de privacidad para LLM: el modelo escanea cada petición en turco antes de enviarla a un modelo alojado y permite enmascarar los spans PII detectados, reduciendo la exposición de datos personales en entornos con requisitos KVKK.
- Cumplimiento normativo en atención al cliente: procesamiento de tickets y conversaciones multi-turno para detectar y anonimizar nombres, direcciones y datos de salud antes de almacenarlos o analizarlos.
- Redacción de documentos legales y de RR. HH.: identificación de datos personales en contratos, expedientes y comunicaciones internas para su revisión por el departamento de protección de datos.
- Saneamiento de exportaciones de CRM: detección de PII en volcados de bases de datos y logs de servidor con texto desordenado (OCR, formatos inconsistentes) antes de compartirlos con terceros o usarlos en entrenamiento.
- Anonimización previa a fine-tuning: limpieza de corpus turcos antes de usarlos para entrenar o ajustar modelos, evitando memorizar información personal.
- Moderación y auditoría de contenido: marcado de categorías especiales (salud, religión, opinión política) en foros o reseñas para su tratamiento conforme al artículo 6 de la KVKK.
- Enrutamiento de datos sensibles: clasificación de documentos entrantes para decidir si requieren un flujo con controles reforzados de privacidad.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| T2 held-out synthetic (3.000 docs, 24 etiquetas) | Micro F1 (umbrales optimos) | 0,910 | Ajuste por etiqueta a partir de T2 |
| T2 held-out synthetic | Micro Precision | 0,934 | Umbrales optimos |
| T2 held-out synthetic | Micro Recall | 0,887 | Umbrales optimos |
| SPIKE-001 gold set (60 docs, servicio al cliente) | Micro F1 (sin ajuste) | 0,976 | Recall 1,000 |
| G3-mini challenge set (80 docs) | Micro F1 (sin ajuste) | 0,652 | Categorias especiales, muestras unicas |
| turkish-wikiNER test (P1, 1.000 frases) | No disponible | No disponible | Datos truncados en la informacion |

Rendimiento por etiqueta en T2 (F1 con umbrales ajustados):

| Etiqueta | F1 |
|---|---|
| PERSON | 0,976 |
| ADDRESS | 0,995 |
| LOCATION | 0,953 |
| ORGANISATION | 0,887 |
| HEALTH | 0,766 |
| RELIGION | 0,773 |
| ETHNICITY | 0,972 |
| POLITICAL | 0,640 |
| UNION | 0,785 |
| CRIMINAL | 0,612 |
| SEXUAL | 0,973 |
| BIOMETRIC | 0,847 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp16 (110 millones de parámetros) y menos de 0,5 GB en cuantización de 8 bits; el repositorio completo ocupa 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este modelo y se aprovecharían mejor con batching masivo.
- Cabe en cualquier GPU de consumo, incluidas GTX 1650, RTX 3060, RTX 4060 o incluso CPU para cargas moderadas.
- Opciones de despliegue: transformers con pipeline de token-classification, ONNX Runtime (hay pesos ONNX en el repositorio), y servidores de inferencia compatibles con modelos de transformers como TGI. No se indica soporte nativo de llama.cpp u Ollama por tratarse de un encoder de clasificación.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Con secuencias de 64 tokens y un encoder de 110 millones de parámetros, la latencia esperada por documento es de milisegundos en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| berturk-kvkk-pii-shield | 110 M | No disponible (max_len 64 en entrenamiento) | Deteccion PII turca con taxonomia KVKK | CC BY-SA 4.0 | Hugging Face |
| dbmdz/bert-base-turkish-cased | 110 M | 512 tokens (BERT estandar) | Modelo base de lenguaje turco | No disponible en la informacion | Hugging Face |
| Modelos NER turcos genericos (p. ej. basados en BERTurk o XLM-R) | Variable | 512 tokens tipicamente | NER generico (PER, LOC, ORG) | Variable | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada. La diferencia cualitativa principal frente a los modelos NER genéricos es el etiquetado con semántica de privacidad (categorías del artículo 6 de la KVKK y negativos duros de nombres públicos) y la cobertura de texto desordenado.

## Limitaciones y advertencias

- Solo soporta turco; no está entrenado para otros idiomas.
- Los identificadores reglados (TCKN, IBAN, VKN, teléfono, correo, tarjetas, matrículas, fechas) quedan intencionalmente fuera del alcance y deben cubrirse con reglas deterministas.
- Rendimiento bajo en categorías especiales escasas: CRIMINAL (F1 0,612), POLITICAL (0,640), HEALTH (0,766), RELIGION (0,773) y UNION (0,785), lo que implica riesgo de falsos negativos en datos sensibles.
- El conjunto G3-mini, con muestras únicas de categorías especiales, arroja un F1 de 0,652, lo que sugiere degradación en casos poco representados.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente; además, T2 y SPIKE-001 son conjuntos privados no reproducibles.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos y falsos negativos en la detección de spans.
- Sesgos potenciales derivados de las fuentes de entrenamiento (datos sintéticos, wikiNER y datasets de terceros) no documentados en la información disponible.
- Licencia CC BY-SA 4.0: permite uso comercial pero exige atribución y compartir las obras derivadas bajo la misma licencia, lo que puede condicionar su integración en productos propietarios.
- Longitud máxima de entrenamiento de 64 tokens: documentos largos requieren segmentación previa, con posible pérdida de contexto entre fragmentos.
- El modelo es un componente de detección, no de anonimización: necesita un componente posterior que enmascare o sustituya los spans.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atekrugis/berturk-kvkk-pii-shield
- Modelo base BERTurk: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Dataset BTX24/turkish-privacy-pii-ner: no disponible (referenciado en la model card sin URL)
- Dataset neondijital/neonredact-tr: no disponible (referenciado en la model card sin URL)
- Dataset yusuf-said/turkish-privacy-filter-dataset: no disponible (referenciado en la model card sin URL)
- Dataset negentropi/belgin-pii-dataset: no disponible (referenciado en la model card sin URL)
- Dataset turkish-wikiNER: no disponible (referenciado en la model card sin URL)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
