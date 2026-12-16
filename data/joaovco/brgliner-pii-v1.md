# JoaoVCO/brgliner-pii-v1

## Resumen

brgliner-pii-v1 es un modelo de extracción de entidades (NER) especializado en detección de datos personales brasileños en textos en portugués. Lo desarrolla el autor JoaoVCO como parte del proyecto brazilian-gliner y consiste en un GLiNER2 basado en mDeBERTa-v3-base (aproximadamente 205 millones de parámetros) afinado con LoRA sobre el modelo base fastino/gliner2-privacy-filter-PII-multi, con el adapter ya fusionado en los pesos.

El modelo detecta identificadores brasileños específicos como CPF, CNPJ, RG, CNH, PIS, título de eleitor, cartão do SUS, OAB, matrícula RENAVAM, chave PIX, conta bancária y CEP, además de nombres, direcciones, teléfonos, correos electrónicos y fechas de nacimiento. Su relevancia radica en que cubre requisitos de la LGPD (Ley General de Protección de Datos de Brasil) para procesos de anonimización, un nicho poco cubierto por modelos genéricos de PII.

Se entrenó exclusivamente con datos sintéticos (6.002 textos de entrenamiento y 600 de validación) y está pensado para usarse junto al paquete brgliner, que añade una capa de regex con verificación de dígitos de control y funciones de anonimización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GLiNER2 sobre encoder mDeBERTa-v3-base con cabezas de extracción de entidades |
| Parámetros totales | ~205 millones (según la model card) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | portugués de Brasil (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter LoRA separado en la carpeta `adapter/`, 13 MB) |

## Arquitectura y entrenamiento

El modelo parte de fastino/gliner2-privacy-filter-PII-multi, un extractor GLiNER2 construido sobre el encoder mDeBERTa-v3-base con alrededor de 205 millones de parámetros. GLiNER2 es una familia de modelos de extracción de entidades zero-shot que aceptan descripciones textuales de etiquetas en lugar de un conjunto fijo de clases, lo que permite definir los tipos de entidad en tiempo de inferencia.

El ajuste se realizó con LoRA (r=16, alpha=32) aplicado al encoder y a las cabezas, afectando aproximadamente al 1% de los pesos. El entrenamiento usó el dataset sintético JoaoVCO/brgliner-pii-synthetic (6.002 textos de entrenamiento, 600 de validación), durante 5 épocas (3.750 pasos), con lote 4 × acumulación 2, learning rate de 1e-5 para el encoder y 5e-4 para las cabezas, en precisión bf16. El checkpoint seleccionado fue el del paso 3.500, con un F1 de validación del 98,6%. Todo el entrenamiento se ejecutó en una RTX 5050 Laptop de 8 GB en 58 minutos, con un pico de 6,4 GB de VRAM.

Un detalle técnico relevante: el modelo se entrenó con descripciones de etiquetas en inglés (por ejemplo, "Brazilian CPF individual taxpayer number"), por lo que al usarlo directamente con gliner2 hay que proporcionar esas mismas descripciones. El paquete brgliner encapsula esta lógica y añade una capa de regex con verificación de dígitos de control para entidades como el número de proceso CNJ, que queda exclusivamente en la regex.

## Capacidades

- Extracción de entidades nombradas (NER) zero-shot mediante descripciones textuales de etiquetas.
- Detección de 18 tipos de entidad: cpf, cnpj, rg, cnh, pis, titulo_eleitor, cns, oab, placa, renavam, chave_pix, conta_bancaria, cep, person, address, phone, email y birth_date.
- Reconocimiento de placas de vehículo en formato antiguo y Mercosur.
- Detección de claves PIX en cualquier formato.
- Soporte de anonimización mediante el paquete brgliner (estrategias de etiquetado y máscara).
- Procesamiento de textos largos por ventanas a través del paquete brgliner.
- Capacidad de fine-tuning adicional: el adapter LoRA se distribuye por separado en la carpeta `adapter/`.
- No dispone de tool calling, razonamiento multi-paso, visión ni audio: es un modelo exclusivamente de token classification.

## Casos de uso

- Anonimización de documentos legales y contratos: el modelo detecta CPF, CNPJ, nombres, direcciones y fechas en textos jurídicos en portugués, permitiendo sustituirlos por etiquetas antes de compartir el documento con terceros o almacenarlo en sistemas de gestión documental.
- Cumplimiento de la LGPD en pipelines de datos: integrado en procesos ETL que ingieren textos de clientes, el modelo marca los campos personales para su enmascaramiento o seudonimización antes de persistirlos en bases analíticas.
- Redacción de expedientes de atención al cliente: en sistemas de ticketing o CRM, el modelo permite eliminar datos personales de las conversaciones antes de enviarlas a sistemas de análisis, auditoría o entrenamiento de otros modelos.
- Procesamiento de registros de salud: la detección específica de cartão do SUS (cns), nombres y fechas de nacimiento lo hace adecuado para anonimizar historiales clínicos antes de compartirlos con equipos de investigación.
- Preprocesado para entrenamiento de modelos: como primera pasada en la construcción de datasets de texto en portugués, el modelo identifica y elimina PII de corpus web o internos, reduciendo el riesgo legal de los datos de entrenamiento.
- Auditoría de fugas de datos en repositorios y logs: el paquete brgliner permite analizar ficheros de texto, logs de aplicación o exportaciones de bases de datos para localizar identificadores brasileños expuestos accidentalmente.
- Enriquecimiento de documentos con verificación de dígitos: la combinación del modelo con la capa de regex del paquete permite validar CPF, CNPJ, PIS y otros identificadores con dígitos de control, útil en procesos de onboarding o verificación de identidad.

## Benchmarks y rendimiento

Los resultados publicados corresponden a un conjunto de test congelado de 300 textos y 1.187 entidades, generado con otro LLM (qwen3:8b, mientras el entrenamiento usó gemma3:4b) e incluyendo 46 textos escritos a mano. La métrica "exacto" exige el mismo rótulo y los mismos límites de la entidad; "vazamento" (fuga) indica entidades sin ninguna marca, lo crítico para anonimización.

| Sistema | F1 exacto | Fuga |
|---|---|---|
| fastino/gliner2-privacy-filter-PII-multi sin ajuste (prompts en descripción) | 78,2% | 10,7% |
| regex + el mismo modelo sin ajuste (mejor combinación sin entrenamiento) | 93,9% | 5,1% |
| brgliner-pii-v1 (+ regex solo en processo_cnj) | 94,8% | 1,0% |

Recall exacto por rótulo en el test: cpf 97,3 · cnpj 100 · rg 97,7 · cnh 69,2 · pis 100 · titulo_eleitor 71,4 · cns 70,5 · oab 100 · placa 100 · renavam 100 · chave_pix 100 · conta_bancaria 100 · cep 100 · person 98,1 · address 98,9 · phone 99,0 · email 97,5 · birth_date 100.

Los errores en cnh, titulo_eleitor y cns son mayoritariamente de rótulo y no de detección: de 125 entidades de esos tres tipos, solo 5 quedaron sin marcar. El Detector del paquete corrige parte de estos errores con regex y verificación de dígitos de control, aunque esa corrección se diseñó observando los errores de este test y no cuenta todavía con una evaluación independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. El entrenamiento consumió un pico de 6,4 GB en una GPU de 8 GB, lo que da una referencia del orden de magnitud para el ajuste, no necesariamente para la inferencia.
- GPU recomendadas: no disponible. El modelo es lo suficientemente pequeño (~205 millones de parámetros) para ejecutarse en GPU consumer, aunque no se publican requisitos específicos.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del modelo, pero no se confirma en la información disponible.
- Opciones de despliegue: el modelo se usa a través de la librería gliner2 (AutoExtractor) o del paquete brgliner, que añade capa de regex y anonimización. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (F1 exacto en el test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brgliner-pii-v1 | ~205 M | no disponible | 94,8% (con regex en processo_cnj) | Apache 2.0 | Hugging Face |
| fastino/gliner2-privacy-filter-PII-multi | no disponible (mismo backbone GLiNER2) | no disponible | 78,2% sin ajuste; 93,9% con regex | Apache 2.0 | Hugging Face |
| GLiNER2 genérico (cualquier variante) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa más relevante es con el modelo base fastino/gliner2-privacy-filter-PII-multi: el ajuste con LoRA mejora el F1 exacto de 78,2% a 94,8% y reduce la fuga de 10,7% a 1,0% en el test del autor. No se dispone de datos de otros modelos de PII en portugués de Brasil para comparar.

## Limitaciones y advertencias

- Dados sintéticos: no se usó ningún texto real con datos personales. Los valores se generan con dígitos de control válidos y los textos provienen de LLM, modelos de frase y del corpus jurídico LeNER-Br con los nombres sustituidos. En texto real se esperan métricas inferiores.
- Sesgo en fechas: en los datos de entrenamiento casi toda fecha antigua era fecha de nacimiento, por lo que el modelo aprendió el atajo "año antiguo = nacimiento" y puede marcar como birth_date la fecha de un contrato de 1998. El autor indica que la próxima versión corrige esto.
- Solo portugués de Brasil: no reconoce documentos de otros países ni formatos de identificación no brasileños.
- No es una garantía de anonimización: debe usarse como primera pasada con revisión humana para datos sensibles. Nombres muy poco comunes, apodos y datos escritos de forma atípica pueden escaparse.
- Confusión entre identificadores numéricos largos sin puntuación: cnh, titulo_eleitor y cns se confunden ocasionalmente entre sí o con CPF, PIS y CNPJ.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El número de proceso CNJ (processo_cnj) no lo detecta el modelo: depende exclusivamente de la regex del paquete brgliner.
- Al usar gliner2 directamente es obligatorio proporcionar las descripciones de etiquetas en inglés, tal como se entrenó el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JoaoVCO/brgliner-pii-v1
- Modelo base: https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi
- Dataset de entrenamiento: https://huggingface.co/datasets/JoaoVCO/brgliner-pii-synthetic
- Repositorio del proyecto: https://github.com/jvecodev/brazilian-gliner
- Definición de etiquetas: https://github.com/jvecodev/brazilian-gliner/blob/main/src/brgliner/labels.py
