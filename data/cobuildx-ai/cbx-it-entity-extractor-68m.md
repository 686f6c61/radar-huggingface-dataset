# CobuildX-AI/cbx-it-entity-extractor-68M

## Resumen

cbx-it-entity-extractor-68M es un modelo de reconocimiento de entidades nombradas (NER) especializado en tickets de soporte técnico y service desk, desarrollado por CobuildX-AI. Se trata de un fine-tuning del encoder Ettin 68M de JHU CLSP, un transformer tipo encoder de la familia ModernBERT, con 68.433.459 parámetros. El modelo resuelve un problema muy concreto: extraer automáticamente 25 tipos de entidades IT (hostnames, direcciones IP y MAC, aplicaciones, drivers, códigos de error, comandos, servicios cloud, bases de datos, ubicaciones y expresiones temporales) del texto libre de una incidencia, para enriquecer y estructurar tickets de ITSM.

La relevancia del modelo reside en su especialización y eficiencia: alcanza 0.761 de F1 en un benchmark propio de 3.000 tickets con 3.162 entidades etiquetadas, y procesa un ticket en aproximadamente 8,0 ms en CPU de portátil. Con solo 68M de parámetros y licencia Apache-2.0, es adecuado para despliegues de bajo coste en pipelines de enriquecimiento de tickets, sin necesidad de GPU.

El modelo está entrenado únicamente en inglés y se distribuye en formato safetensors a través de la librería transformers, con pipeline de token-classification. Existe también una variante de 17M parámetros del mismo autor. La versión actual es v0.1, que puede fijarse mediante `revision="v0.1"`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base Ettin encoder 68M) |
| Parametros totales | 68.433.459 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 510 tokens por pasada (ventanas solapadas para tickets mas largos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | token-classification (NER) |
| Etiquetas de entidad | 25 tipos |
| Tamano del repositorio | 0.3 GB |
| Version | v0.1 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning supervisado de token classification sobre jhu-clsp/ettin-encoder-68m, un encoder de 68,4M de parámetros de la familia ModernBERT. La tarea es NER con 25 etiquetas agrupadas en seis categorías: software, hardware y máquinas, red, servidores/cloud/datos, errores y comandos, y contexto. La salida es una lista plana de spans con offsets de caracteres, una etiqueta y una puntuación de confianza por span, sin solapamientos.

El autor no detalla en la model card el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a un encoder NER). Sí se especifica que el benchmark de evaluación consta de 3.000 tickets ingleses con 3.162 entidades etiquetadas (entre 120 y 179 por tipo), mantenido aparte de los datos de entrenamiento y no usado para seleccionar checkpoint. El modelo incluye un script auxiliar (`cbx_entity.py`) que ajusta los spans a palabras completas, une fragmentos divididos y recorta puntuación final; con este postprocesado se obtiene 0.761 F1, frente a 0.745 F1 usando el pipeline estándar de transformers.

## Capacidades

- Extracción de entidades nombradas en inglés sobre texto de tickets de soporte, con 25 tipos de entidad predefinidos.
- Identificación de infraestructura: hostnames, direcciones IPv4/IPv6, direcciones MAC, dominios, URLs, recursos de red (SSID, VPN, VLAN, subredes).
- Identificación de software: aplicaciones, componentes de software (drivers, librerías, runtimes, plugins, firmware), sistemas operativos y versiones.
- Identificación de hardware: dispositivos por marca/modelo, componentes físicos y etiquetas de activo.
- Identificación de errores y acciones: códigos de error, mensajes de diagnóstico y comandos.
- Identificación de contexto: entorno de despliegue, ID de ticket, nombre de servicio, ubicación y expresión temporal.
- Salida con offsets de caracteres y confianza por span, apta para postprocesado y enriquecimiento estructurado.
- Procesamiento por ventanas solapadas para tickets de más de 510 tokens (aproximadamente 380 palabras).
- No soporta tool calling, agentes, visión ni audio; es un encoder NER puro, no un modelo generativo.

## Casos de uso

- Enriquecimiento automático de tickets ITSM: extraer hostname, aplicación, código de error y ubicación de cada incidencia para rellenar campos estructurados y facilitar el enrutamiento al equipo correcto.
- Clasificación y triaje de incidencias: usar las entidades extraídas (servicio afectado, entorno, recurso de red) como features para un clasificador de prioridad o categoría.
- Correlación de incidencias: agrupar tickets que mencionan el mismo servidor, base de datos o dirección IP para detectar incidentes masivos recurrentes.
- Búsqueda y recuperación sobre base de conocimiento: indexar tickets por entidades para localizar rápidamente resoluciones previas que afectan al mismo componente de software o hardware.
- Extracción de datos para analítica operativa: agregar métricas por aplicación, driver o servicio cloud a partir de tickets históricos sin intervención manual.
- Detección de errores recurrentes: monitorizar la aparición de códigos de error y mensajes de diagnóstico concretos para disparar alertas o artículos de KB.
- Preprocesado para modelos generativos: enriquecer el prompt de un LLM de resumen de tickets con entidades ya extraídas, reduciendo alucinaciones y coste de contexto.
- Automatización de runbooks: detectar comandos y rutas de fichero mencionados en un ticket para sugerir pasos de resolución verificables.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| IT entity benchmark propio (3.000 tickets, 3.162 entidades) | F1 con postprocesado `cbx_entity.py` | 0.761 |
| IT entity benchmark propio (misma evaluacion) | F1 con pipeline estandar de transformers | 0.745 |
| Latencia por ticket | CPU de portatil | ~8,0 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo es un encoder NER y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (68,4M de parámetros, ~0,27 GB de pesos); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier tarjeta con al menos 2 GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU; el autor reporta ~8,0 ms por ticket en CPU de portátil.
- Opciones de despliegue: transformers (pipeline token-classification), script propio `cbx_entity.py`, y potencialmente servidores de inferencia compatibles con modelos de la familia transformers (por ejemplo, TGI o endpoints compatibles, dado el tag `endpoints_compatible`). No se documenta soporte GGUF/llama.cpp/Ollama.
- Throughput estimado: no disponible de forma agregada; a partir de 8,0 ms/ticket en CPU se pueden procesar del orden de 125 tickets por segundo por núcleo en condiciones ideales, aunque el dato no está confirmado por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbx-it-entity-extractor-68M | 68,4M | 510 tokens | NER IT (25 etiquetas) | Apache-2.0 | Hugging Face |
| cbx-it-entity-extractor-17M | no disponible | no disponible | NER IT | no disponible | Hugging Face |
| jhu-clsp/ettin-encoder-68m (base) | 68,4M | no disponible | Encoder general | no disponible | Hugging Face |
| Modelos NER genericos (p. ej. BERT-base NER) | ~110M | 512 tokens | NER general (PER, LOC, ORG) | variable | Hugging Face |

La comparativa con modelos NER genéricos es limitada: no se dispone de resultados comparativos publicados en la información proporcionada. La ventaja diferencial del modelo es su conjunto de 25 etiquetas específicas de IT frente a las etiquetas genéricas de los NER estándar.

## Limitaciones y advertencias

- Solo inglés: no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- No extrae datos personales: nombres de personas, correos electrónicos y teléfonos no están entre las etiquetas; el autor recomienda usar un modelo de PII específico para ello.
- Riesgo de alucinación de spans: como todo NER, puede etiquetar incorrectamente fragmentos ambiguos o perder entidades en texto muy ruidoso o mal formateado.
- Ventana de 510 tokens: tickets largos requieren procesamiento por ventanas solapadas, lo que puede introducir duplicados o fragmentos cortados en los bordes.
- El F1 de 0.761 se ha medido en un benchmark propio del autor; el rendimiento en dominios distintos puede ser inferior.
- El pipeline estándar de transformers es menos preciso (0.745 F1) que el script propio; para producción conviene usar el postprocesado incluido.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento originales, no detalladas en la model card.
- Modelo en versión v0.1: fijar la revisión con `revision="v0.1"` para evitar cambios inesperados.
- No es un modelo generativo: no sirve para resumir, responder o razonar; solo etiqueta entidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-it-entity-extractor-68M
- Variante de 17M: https://huggingface.co/CobuildX-AI/cbx-it-entity-extractor-17M
- Modelo base Ettin encoder 68M: https://huggingface.co/jhu-clsp/ettin-encoder-68m
