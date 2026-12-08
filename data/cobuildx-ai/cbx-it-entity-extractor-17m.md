# CobuildX-AI/cbx-it-entity-extractor-17M

## Resumen

cbx-it-entity-extractor-17M es un modelo de reconocimiento de entidades nombradas (NER) especializado en tickets de soporte técnico y mesas de ayuda (ITSM/helpdesk). Lo desarrolla CobuildX-AI y se obtiene por fine-tuning del encoder Ettin 17m de jhu-clsp, un transformer tipo encoder de 16,9 millones de parámetros. Su función es extraer automáticamente 25 tipos de entidades técnicas de texto libre en inglés: nombres de host, direcciones IP y MAC, aplicaciones, controladores, códigos y mensajes de error, comandos, servicios cloud, bases de datos, ubicaciones y expresiones temporales.

El modelo resuelve un problema muy concreto en la automatización de mesas de ayuda: convertir tickets no estructurados en campos etiquetados y accionables (enriquecimiento de tickets, enrutamiento, búsqueda y correlación de incidencias) sin depender de expresiones regulares frágiles ni de modelos generativos grandes. Con 16,9M de parámetros y un tamaño de repositorio de 0,1 GB, está pensado para inferencia en CPU: la model card declara unos 1,5 ms por ticket en un portátil.

Es relevante por su relación coste/prestación: alcanza 0,744 de F1 en un benchmark propio de 3.000 tickets con 3.162 entidades anotadas, con licencia Apache-2.0 para uso comercial, y se distribuye en formato safetensors compatible con transformers y con el pipeline `token-classification`. Existe además una variante de 68M parámetros del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT/Ettin), fine-tuned para token classification |
| Parametros totales | 16.876.339 (16,9M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 510 tokens por pasada (unas 380 palabras); tickets mas largos se procesan en ventanas solapadas |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser un modelo de 17M cabe en FP32/FP16 sin problema) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia Ettin (linaje ModernBERT), concretamente el checkpoint Ettin encoder 17m de jhu-clsp, adaptado mediante fine-tuning supervisado a una tarea de etiquetado a nivel de token (token classification) con 25 etiquetas de entidad. La salida es una lista plana de spans con offsets de caracteres, una etiqueta y una puntuación de confianza por span, sin solapamientos.

Los datos de entrenamiento no se detallan en la información disponible (número de tokens, composición del corpus, uso de RLHF/DPO). Lo que sí se documenta es la evaluación: un benchmark propio de 3.000 tickets en inglés con 3.162 entidades etiquetadas (entre 120 y 179 por tipo), separado de los datos de entrenamiento y no utilizado ni para entrenar ni para seleccionar checkpoint. El autor menciona además un post-procesado específico (`cbx_entity.py`) que ajusta los spans a palabras completas, une fragmentos partidos y recorta puntuación final; con ese post-procesado se obtiene 0,744 F1, frente a 0,716 F1 usando el pipeline estándar sin esos pasos. Esto indica que parte del rendimiento declarado depende del pipeline de decodificación, no solo de los pesos.

## Capacidades

- Extracción de entidades nombradas en inglés sobre texto de tickets: 25 etiquetas agrupadas en software, hardware y máquinas, red, servidores/cloud/datos, errores y comandos, y contexto.
- Etiquetas concretas: `APPLICATION`, `SOFTWARE_COMPONENT`, `OPERATING_SYSTEM`, `SOFTWARE_VERSION`, `DEVICE`, `HARDWARE_COMPONENT`, `ASSET_ID`, `HOSTNAME`, `IP_ADDRESS`, `MAC_ADDRESS`, `DOMAIN_NAME`, `URL`, `NETWORK_RESOURCE`, `SERVER_RESOURCE`, `CLOUD_SERVICE`, `DATABASE`, `FILE_PATH`, `ERROR_CODE`, `ERROR_MESSAGE`, `COMMAND`, `ENVIRONMENT`, `TICKET_ID`, `SERVICE_NAME`, `LOCATION`, `TIME_EXPRESSION`.
- Salida estructurada con offsets de caracteres y confianza por span, apta para consumo programático.
- Procesamiento de tickets largos mediante ventanas solapadas más allá de los 510 tokens.
- Convenciones de span documentadas (por ejemplo, tiempos con su primera palabra, rutas de fichero completas, mensajes de error con su puntuación final).
- No soporta tool calling ni razonamiento multi-paso: es un modelo discriminativo de extracción, no generativo.
- No extrae nombres de personas, correos ni teléfonos (el autor recomienda un modelo de PII aparte).
- Capacidades multilingües: no disponibles; solo inglés.

## Casos de uso

- Enriquecimiento y etiquetado automático de tickets: al recibir un ticket, el modelo extrae host, IP, aplicación, código de error y servicio afectado, y esos campos se escriben en el sistema ITSM para facilitar búsquedas y filtros. Es adecuado por su salida con offsets y por su coste de inferencia en CPU.
- Enrutamiento y triaje: las entidades extraídas (por ejemplo `NETWORK_RESOURCE` o `SERVER_RESOURCE`) permiten asignar el ticket al equipo de red o de infraestructura sin intervención humana.
- Correlación de incidencias: agrupar tickets que mencionan el mismo `HOSTNAME`, `IP_ADDRESS` o `ERROR_CODE` para detectar incidentes masivos; el modelo normaliza la mención a un span concreto.
- Búsqueda y recuperación sobre histórico: indexar las entidades de cada ticket y permitir consultas del tipo "todos los tickets con el error 18456 en sql-ledger-04", usando los spans como términos de búsqueda estructurados.
- Extracción de contexto para agentes y asistentes de soporte: pasar al LLM de turno un resumen estructurado (host, versión, error, comando) en lugar del ticket completo, reduciendo tokens y alucinaciones.
- Monitorización y analítica de la mesa de ayuda: agregar por `APPLICATION`, `OPERATING_SYSTEM` o `ERROR_CODE` para detectar regresiones tras actualizaciones de drivers o parches.
- Preprocesado en pipelines de automatización de resolución (runbooks): detectar `COMMAND` y `FILE_PATH` para proponer o validar pasos de remediación.
- Anonimización selectiva previa a otros modelos: aunque no detecta PII, sí identifica IPs, MACs, hosts y rutas que pueden enmascararse antes de enviar el texto a un servicio externo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| IT entity benchmark propio (3.000 tickets, 3.162 entidades) | F1 con post-procesado `cbx_entity.py` | 0,744 |
| Mismo benchmark | F1 con pipeline `transformers` estándar | 0,716 |
| Inferencia en CPU de portátil | Latencia por ticket | ~1,5 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni comparaciones numéricas con otros modelos NER en la misma tabla.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para los 16,9M de parámetros; en la práctica cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) sobra para lotes grandes. En servidor, A100/H100 no aportan ventaja significativa para este tamaño.
- Cabe en GPU consumer: sí, en todas.
- Despliegue: `transformers` con `pipeline("token-classification")`, el wrapper propio `cbx_entity` del autor, y servidores de inferencia compatibles con modelos transformers (por ejemplo TGI o endpoints de Hugging Face, marcados como `endpoints_compatible`). Para CPU pura, ONNX Runtime o cuantización a INT8 son opciones razonables aunque no estén publicadas por el autor.
- Latencia y throughput: ~1,5 ms por ticket en CPU de portátil según el autor; el throughput escala linealmente con núcleos de CPU y con el tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbx-it-entity-extractor-17M | 16,9M | 510 tokens | NER de entidades IT (25 etiquetas) | Apache-2.0 | Hugging Face |
| cbx-it-entity-extractor-68M | ~68M (no confirmado) | no disponible | NER de entidades IT | Apache-2.0 (presumible, no confirmado) | Hugging Face |
| Ettin encoder 17m (base) | 16,9M | no disponible | Encoder general, sin fine-tuning NER | no disponible en la informacion | Hugging Face |
| Modelos NER genéricos (BERT/DistilBERT fine-tuned) | 60-110M | 512 tokens | NER general (PER, ORG, LOC, MISC) | variable | Hugging Face |

No se dispone de datos de rendimiento de los modelos alternativos en el mismo benchmark, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Solo inglés: los tickets en castellano u otros idiomas no están soportados y producirán extracciones poco fiables.
- Ventana de 510 tokens por pasada: tickets muy largos requieren ventanas solapadas, lo que puede duplicar o fragmentar entidades en los bordes.
- El F1 de 0,744 depende del post-procesado del autor; sin él baja a 0,716. Cualquier integración debe replicar ese post-procesado o asumir la pérdida.
- No extrae PII (nombres, correos, teléfonos); no debe usarse como única capa de anonimización.
- Riesgo de alucinación bajo en sentido generativo (es un modelo discriminativo), pero sí de falsos positivos y fronteras de span incorrectas, especialmente en texto ruidoso o con jerga no vista.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre tickets de soporte, puede estar sesgado hacia vocabulario y convenciones de entornos corporativos concretos (nombres de host, códigos de error de Windows/Linux).
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Ettin y de los datos de entrenamiento, no detalladas.
- Versión v0.1: el autor recomienda fijar `revision="v0.1"`; el modelo puede cambiar sin aviso si se publican nuevas revisiones.
- Sin datos de benchmarks estándar ni de robustez ante dominios distintos al de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-it-entity-extractor-17M
- Variante de 68M: https://huggingface.co/CobuildX-AI/cbx-it-entity-extractor-68M
- Modelo base Ettin encoder 17m: https://huggingface.co/jhu-clsp/ettin-encoder-17m
