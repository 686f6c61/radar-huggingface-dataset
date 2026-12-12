# cisco-ai/pii-scanner

## Resumen

PII Scanner es un modelo encoder compacto de 141 millones de parámetros desarrollado por Cisco AI Defense (Cisco Systems) para la detección y extracción de datos personales identificables (PII) de tipo estructurado. Se trata de un fine-tuning de jhu-clsp/mmBERT-small, un encoder multilingüe, sobre el que se han añadido dos cabezas de clasificación entrenadas conjuntamente: un clasificador global que predice qué categorías están presentes en el texto y un clasificador por token que puntúa cada categoría en cada posición. El modelo detecta 12 categorías de identificadores (desde correo electrónico o IP hasta número de pasaporte o identificador fiscal) y devuelve los fragmentos extraídos con etiqueta, posición y puntuación.

El modelo resuelve el problema de la detección de PII en pipelines de datos y aplicaciones que procesan texto libre en múltiples formatos e idiomas, con un enfoque de alta exhaustividad (recall) a una tasa de falsos positivos controlada. Su relevancia actual radica en su eficiencia: según la model card, alcanza entre 2 y 10 veces el throughput de detectores comparables (NVIDIA GLiNER-PII, Fastino GLiNER2-PII, OpenAI Privacy Filter) y utiliza entre un 94 % y un 97 % menos de memoria de GPU.

A diferencia de los modelos generativos, PII Scanner no produce texto: clasifica y extrae fragmentos del texto que se le suministra en una sola pasada por fragmento de 512 tokens. Está pensado como componente de filtrado y anonimización dentro de sistemas mayores, no como asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-small) con dos cabezas de clasificación: global y por token |
| Parametros totales | 140.502.936 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Fragmentos de 512 tokens con solapamiento de 128; procesamiento de entradas largas por chunks solapados |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Multilingüe (sin listado explícito de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Modelo base | jhu-clsp/mmBERT-small |
| Categorías detectadas | 12 (cuenta bancaria, código de routing bancario, tarjeta de crédito, permiso de conducir, email, IP, licencia médica, pasaporte, ID de paciente, teléfono, seguridad social, identificación fiscal) |
| Código personalizado | Sí (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

PII Scanner parte de jhu-clsp/mmBERT-small y añade dos cabezas que comparten el mismo encoder. La cabeza global clasifica qué categorías aparecen en la entrada; la cabeza por token genera una puntuación binaria independiente para cada una de las 12 categorías en cada token. En inferencia ambas operan en cascada: los fragmentos candidatos solo se conservan para las categorías que la cabeza global ha marcado como presentes. Una misma posición puede pertenecer a varias categorías y los fragmentos de categorías distintas pueden solaparse cuando un identificador cumple varios roles en contexto.

El entrenamiento se realizó sobre más de un millón de ejemplos procedentes de más de 70 conjuntos de datos públicos, reetiquetados bajo directrices constitucionales específicas para cada categoría (el dataset se publica como cisco-ai/pii-scanner-dataset). El procesamiento de entradas largas se hace por fragmentos solapados de 512 tokens con 128 de solapamiento; las puntuaciones de categoría y de token vistas en más de un fragmento se fusionan tomando el máximo, y después se aplican umbrales y se decodifican en fragmentos sobre la entrada completa. Los umbrales son configurables por categoría tanto a nivel global como de token.

## Capacidades

- Detección y extracción de 12 categorías de PII estructurada en una sola pasada por fragmento.
- Salida con etiqueta, posición de inicio y fin, texto del fragmento y puntuación por categoría.
- Clasificación global de categorías presentes, además de la extracción por token.
- Soporte de múltiples categorías solapadas sobre el mismo fragmento de texto.
- Procesamiento de entradas largas mediante fragmentos solapados con fusión por máximo.
- Acepta una cadena o una lista de cadenas como entrada.
- Umbrales ajustables por categoría para calibrar el equilibrio entre recall y falsos positivos.
- Capacidad multilingüe heredada del encoder base.
- No dispone de generación de texto, tool calling ni razonamiento multi-paso.

## Casos de uso

- Redacción y anonimización previa a entrenamiento: se pasa cada documento del corpus por el modelo para localizar y enmascarar correos, teléfonos, tarjetas o identificadores fiscales antes de incorporarlo a un dataset; su bajo coste de memoria permite ejecutarlo sobre corpus masivos.
- Cumplimiento y auditoría de datos: integrado en un pipeline de ingesta, marca qué categorías de PII contiene cada registro y genera un informe de exposición por documento para revisiones de RGPD.
- Filtrado en logs y telemetría: detección de IP, correo y teléfono en líneas de log antes de enviarlas a un sistema de observabilidad externo, con umbrales por categoría para reducir falsos positivos en tráfico ruidoso.
- Protección de datos en atención al cliente: preprocesado de transcripciones y correos entrantes para enmascarar identificadores antes de que el texto llegue a un modelo generativo o a un operador externo.
- Enmascaramiento en aplicaciones de salud: detección de identificadores de paciente y licencias médicas en notas clínicas, con la advertencia de que el modelo no cubre PII no estructurada.
- Preprocesado para pipelines RAG: limpieza de documentos recuperados antes de insertarlos en el contexto de un LLM, evitando que datos personales se filtren en la respuesta.
- Moderación y control de salida: ejecución sobre las respuestas de un modelo generativo para bloquear o redactar PII antes de devolverlas al usuario.

## Benchmarks y rendimiento

La model card no publica cifras numéricas de recall, precisión o F1; remite al paper para los resultados completos. Los datos cualitativos disponibles son los siguientes:

| Métrica | Resultado |
|---|---|
| Recall a presupuesto de 0,1 % de falsos positivos (etiquetas constitucionales) | Mayor recall en 11 de 14 comparaciones |
| Recall a presupuesto de 0,1 % de falsos positivos (etiquetas originales de los benchmarks) | Mayor recall en 9 de 14 comparaciones |
| Throughput frente a detectores comparables | 2–10× superior |
| Memoria de GPU en pico frente a detectores comparables | 94–97 % menor |
| Benchmarks empleados | AI4Privacy y Nemotron-PII |
| Baselines comparados | NVIDIA GLiNER-PII, Fastino GLiNER2-PII, OpenAI Privacy Filter |

No se han publicado en la información disponible valores absolutos de MMLU, HumanEval, GSM8K ni métricas equivalentes, que por otra parte no aplican a un modelo de extracción de entidades.

## Requisitos de hardware

- VRAM estimada para inferencia: con 141 M de parámetros en precisión completa (fp32) el peso ronda los 0,56 GB; en fp16 unos 0,28 GB. El consumo real depende del tamaño de lote y de la longitud de los fragmentos.
- GPU recomendadas: cualquier GPU con al menos 1–2 GB de VRAM libre es suficiente; el modelo está diseñado para ejecutarse en paralelo con otros componentes en la misma GPU.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en CPU para cargas moderadas.
- Opciones de despliegue: transformers con `AutoModel.from_pretrained(..., trust_remote_code=True)`; el código personalizado del repositorio (`modeling_pii_scanner.py`) debe estar disponible. No se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la model card indica 2–10× el throughput de los detectores comparables, pero no publica valores absolutos de tokens por segundo ni latencia por petición.

## Comparativa con modelos similares

| Modelo | Desarrollador | Enfoque | Parámetros | Licencia | Notas |
|---|---|---|---|---|---|
| PII Scanner | Cisco AI Defense | Encoder con doble cabeza (global + token) | 141 M | Apache 2.0 | 12 categorías estructuradas, 2–10× throughput, 94–97 % menos memoria |
| NVIDIA GLiNER-PII | NVIDIA | GLiNER (zero-shot NER) | no disponible | no disponible | Baseline del paper; menor recall en la mayoría de comparaciones |
| Fastino GLiNER2-PII | Fastino | GLiNER2 | no disponible | no disponible | Baseline del paper |
| OpenAI Privacy Filter | OpenAI | no disponible | no disponible | no disponible | Baseline del paper |

No se dispone en la información proporcionada de parámetros, contexto ni licencia de los tres baselines; solo se conocen los resultados comparativos de recall, throughput y memoria descritos en el paper.

## Limitaciones y advertencias

- Solo cubre PII estructurada de 12 categorías; no detecta nombres, direcciones, fechas de nacimiento ni otra información personal no estructurada.
- No es un modelo generativo: no responde preguntas ni razona; únicamente clasifica y extrae sobre el texto recibido.
- Los umbrales de la documentación son marcadores de posición; es necesario calibrarlos por categoría y dominio antes de usar el modelo en producción.
- El procesamiento por fragmentos de 512 tokens con solapamiento de 128 puede generar duplicados o fragmentos partidos en los límites; la fusión por máximo mitiga pero no elimina este efecto.
- Riesgo de falsos positivos y negativos dependiente del dominio: los resultados del paper se midieron con un presupuesto fijo de 0,1 % de falsos positivos sobre tráfico de chat real, que puede no representar otros dominios.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene revisarlo y fijar una revisión concreta antes de desplegarlo.
- La lista de idiomas soportados no se detalla; el rendimiento multilingüe puede variar entre lenguas y scripts.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y no se ofrece garantía alguna por parte del autor.
- Los resultados de benchmarks proceden del propio paper del autor; no se han verificado de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cisco-ai/pii-scanner
- Licencia: https://huggingface.co/cisco-ai/pii-scanner/blob/main/LICENSE
- Paper: https://arxiv.org/abs/2610.22597
- Dataset de entrenamiento: https://huggingface.co/datasets/cisco-ai/pii-scanner-dataset
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Cisco AI Defense: https://www.cisco.com/site/us/en/products/security/ai-defense/index.html
