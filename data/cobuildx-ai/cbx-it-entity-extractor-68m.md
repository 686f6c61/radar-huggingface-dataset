# CobuildX-AI/cbx-it-entity-extractor-68M

## Resumen

cbx-it-entity-extractor-68M es un modelo de reconocimiento de entidades nombradas (NER) especializado en tickets de service desk y sistemas ITSM, desarrollado por CobuildX-AI. Se trata de un fine-tuning del encoder Ettin 68M (jhu-clsp/ettin-encoder-68m), una arquitectura ModernBERT de 68,4 millones de parametros, orientado a la extraccion de 25 tipos de entidades propias del dominio de soporte IT: hostnames, direcciones IP y MAC, aplicaciones, controladores, codigos y mensajes de error, comandos, servicios cloud, bases de datos, ubicaciones y expresiones temporales.

El modelo resuelve un problema concreto de enriquecimiento de tickets: convertir texto libre de incidencias en campos estructurados que puedan alimentar un sistema de ticketing, un motor de enrutamiento o un pipeline de analitica. Frente a un NER generico, incorpora etiquetas especificas del dominio (SERVER_RESOURCE, SOFTWARE_COMPONENT, ERROR_CODE, TICKET_ID) y convenciones de span pensadas para ese uso, como incluir la palabra de tipo en los controladores o el punto final en los mensajes de error.

Es relevante por su relacion tamano/rendimiento: con solo 68,4M de parametros reporta 0,761 F1 en el benchmark propio del autor (3.000 tickets en ingles, 3.162 entidades anotadas) y unos 8,0 ms por ticket en CPU de portatil, lo que lo hace viable para procesamiento masivo en infraestructura modesta. La version actual es v0.1, con licencia Apache-2.0 y uso comercial libre. Existe tambien una variante de 17M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base Ettin encoder 68M) |
| Parametros totales | 68.433.459 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 510 tokens por pasada (ventana deslizante con solapamiento para tickets mas largos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/ettin-encoder-68m, un encoder de la familia ModernBERT de 68,4M de parametros, y se afina como clasificador de tokens (token-classification) para 25 etiquetas de entidad del dominio IT. La salida es una lista plana de spans con offsets de caracteres, una etiqueta y una puntuacion de confianza por span, sin solapamientos. El modelo procesa hasta 510 tokens en una sola pasada (unos 380 palabras) y, para tickets mas largos, aplica ventanas solapadas.

El autor no detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en un encoder NER). Si se documenta la evaluacion: un benchmark propio de 3.000 tickets en ingles con 3.162 entidades anotadas (entre 120 y 179 por tipo), separado de los datos de entrenamiento y no utilizado para seleccionar checkpoint. El autor menciona ademas utilidades de post-proceso en `cbx_entity.py` (ajuste de spans a palabras completas, union de fragmentos partidos y recorte de puntuacion final) que elevan el F1 de 0,745 a 0,761.

## Capacidades

- Extraccion de entidades nombradas en texto de tickets de soporte IT, con 25 etiquetas agrupadas en software, hardware y maquinas, red, servidores/cloud/datos, errores y comandos, y contexto.
- Etiquetas especificas: APPLICATION, SOFTWARE_COMPONENT, OPERATING_SYSTEM, SOFTWARE_VERSION, DEVICE, HARDWARE_COMPONENT, ASSET_ID, HOSTNAME, IP_ADDRESS, MAC_ADDRESS, DOMAIN_NAME, URL, NETWORK_RESOURCE, SERVER_RESOURCE, CLOUD_SERVICE, DATABASE, FILE_PATH, ERROR_CODE, ERROR_MESSAGE, COMMAND, ENVIRONMENT, TICKET_ID, SERVICE_NAME, LOCATION y TIME_EXPRESSION.
- Salida con offsets de caracteres y confianza por span, apta para integracion directa en pipelines.
- Procesamiento de tickets largos mediante ventanas solapadas.
- Uso via `transformers` pipeline o mediante el wrapper `cbx_entity.py` del autor.
- No soporta tool calling, razonamiento multi-paso ni agentes: es un encoder discriminativo, no un modelo generativo.
- No extrae nombres de personas, correos ni telefonos (el autor recomienda un modelo de PII aparte).
- Solo ingles.

## Casos de uso

- Enriquecimiento automatico de tickets en un ITSM: extraer hostname, servidor, aplicacion y codigo de error de cada incidencia y volcarlos en campos estructurados para busqueda, filtrado y reporting.
- Enrutamiento inteligente de tickets: usar las entidades detectadas (SERVICE_NAME, SERVER_RESOURCE, ENVIRONMENT) para asignar el ticket al equipo o cola correctos sin intervencion manual.
- Deteccion de duplicados y agrupacion de incidencias: comparar conjuntos de entidades entre tickets para identificar problemas recurrentes sobre el mismo host o servicio.
- Alimentacion de un motor de diagnostico o runbooks: extraer COMMAND, ERROR_CODE y SOFTWARE_COMPONENT para sugerir automatizaciones o articulos de conocimiento.
- Analitica de tendencias de soporte: agregar entidades a lo largo del tiempo para detectar que aplicaciones, controladores o servicios generan mas incidencias.
- Preprocesado para un LLM generativo: usar el extractor como paso barato (8 ms por ticket en CPU) que estructura el ticket antes de pasarlo a un modelo mayor, reduciendo coste y latencia.
- Monitorizacion de SLA y tiempos: extraer TIME_EXPRESSION y TICKET_ID para calcular duraciones y correlacionar con registros del sistema.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| F1 en benchmark propio de entidades IT (3.000 tickets, 3.162 entidades) | 0,761 |
| F1 con pipeline `transformers` sin post-proceso | 0,745 |
| Latencia por ticket (CPU de portatil) | ~8,0 ms |

No se han publicado en la informacion disponible resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparativas con otros modelos NER.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 68,4M de parametros en fp32 ocupa del orden de 0,3 GB de pesos, y menos aun en fp16 o int8.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; una GPU consumer acelera el throughput en lotes grandes.
- Despliegue: `transformers` (pipeline token-classification), wrapper `cbx_entity.py` del autor, y servidores de inferencia compatibles con transformers (por ejemplo TGI o endpoints compatibles). No se documentan ficheros GGUF para llama.cpp u Ollama.
- Latencia: ~8,0 ms por ticket en CPU de portatil segun el autor; el throughput en lote dependera del hardware y del tamano de batch, dato no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbx-it-entity-extractor-68M | 68,4M | 510 tokens | NER dominio IT (25 etiquetas) | Apache-2.0 | Hugging Face |
| cbx-it-entity-extractor-17M | ~17M (no confirmado) | no disponible | NER dominio IT | Apache-2.0 (segun variante) | Hugging Face |
| jhu-clsp/ettin-encoder-68m (base) | 68,4M | no disponible | Encoder generico, sin NER afinado | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento de modelos NER alternativos en la informacion proporcionada para una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo trabaja en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Ventana de 510 tokens por pasada: tickets muy largos dependen del troceado con solapamiento y pueden perder entidades en los bordes.
- El F1 de 0,761 procede del benchmark propio del autor; no hay validacion independiente, por lo que conviene evaluar sobre datos propios antes de produccion.
- Riesgo de alucinacion de spans: como todo NER, puede etiquetar fragmentos incorrectos o asignar confianza alta a entidades mal delimitadas.
- No extrae PII (nombres, correos, telefonos); requiere un modelo complementario para ese fin.
- Las convenciones de span (incluir la palabra de tipo, el punto final del mensaje) obligan a adaptar el post-proceso si se integra fuera del wrapper del autor.
- Version v0.1: API y comportamiento pueden cambiar; el autor recomienda fijar `revision="v0.1"`.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Ettin.
- No se documentan sesgos especificos ni composicion del dataset de entrenamiento, lo que limita el analisis de equidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-it-entity-extractor-68M
- Variante de 17M: https://huggingface.co/CobuildX-AI/cbx-it-entity-extractor-17M
- Modelo base Ettin encoder 68M: https://huggingface.co/jhu-clsp/ettin-encoder-68m
