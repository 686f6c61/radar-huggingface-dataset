# CobuildX-AI/cbx-it-entity-extractor-17M

## Resumen

cbx-it-entity-extractor-17M es un modelo de reconocimiento de entidades nombradas (NER) especializado en tickets de soporte técnico y service desk, desarrollado por CobuildX-AI. Se trata de un fine-tuning del encoder Ettin de 17M de parámetros (jhu-clsp/ettin-encoder-17m), una arquitectura ModernBERT compacta, y resuelve el problema de extraer automáticamente entidades estructuradas de texto libre en incidencias IT: nombres de host, direcciones IP y MAC, aplicaciones, controladores, códigos de error, comandos, servicios cloud, bases de datos, ubicaciones y expresiones temporales, entre otras.

El modelo cubre 25 tipos de entidad y está entrenado exclusivamente en inglés. Su principal atractivo es la relación entre precisión y coste computacional: con solo 16,9 millones de parámetros alcanza un F1 de 0,744 en el benchmark interno de 3.000 tickets del autor, a unos 1,5 ms por ticket en CPU de portátil. Esto lo hace apto para enriquecer tickets en tiempo real dentro de pipelines ITSM sin necesidad de GPU.

La versión actual es v0.1 (fijable mediante `revision="v0.1"`) y existe una variante mayor de 68M parámetros. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales. Es relevante ahora porque automatiza la clasificación y el enrutado de incidencias en mesas de ayuda, un caso de uso con alto volumen y bajo valor añadido por ticket.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base Ettin) |
| Parametros totales | 16.876.339 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 510 tokens por pasada (ventanas solapadas para tickets mas largos) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | token-classification (NER) |
| Etiquetas de entidad | 25 tipos |
| Tamano del repositorio | 0,1 GB |
| Modelo base | jhu-clsp/ettin-encoder-17m |
| Version | v0.1 |

## Arquitectura y entrenamiento

El modelo parte de Ettin encoder 17M, un encoder de la familia ModernBERT con 16,9 millones de parámetros, optimizado para eficiencia en CPU. Sobre esa base se aplica un fine-tuning supervisado para token classification con 25 etiquetas BIO de entidades IT. La entrada es un ticket en texto plano (asunto y/o cuerpo), con un máximo de 510 tokens por pasada (unas 380 palabras); los tickets más largos se procesan en ventanas solapadas y los resultados se fusionan.

El autor no detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, aunque indica que el benchmark de evaluación (3.000 tickets, 3.162 entidades etiquetadas, entre 120 y 179 por tipo) se mantuvo separado del conjunto de entrenamiento y no se usó para seleccionar checkpoint. No se menciona RLHF ni DPO, algo esperable en un modelo discriminativo de este tamaño. La innovación práctica está en las convenciones de span (frases naturales completas, con palabra de tipo o unidad) y en el post-procesado del script `cbx_entity.py`, que ajusta los spans a palabras completas, une fragmentos partidos y recorta puntuación final, mejorando el F1 de 0,716 (pipeline estándar) a 0,744.

## Capacidades

- Extracción de entidades nombradas en 25 tipos agrupados en software, hardware y máquinas, red, servidores/cloud/datos, errores y comandos, y contexto.
- Salida como lista plana de spans con offsets de carácter, una etiqueta y una puntuación de confianza por span; los spans no se solapan.
- Procesamiento de tickets largos mediante ventanas solapadas más allá de los 510 tokens.
- Inferencia muy rápida en CPU (aproximadamente 1,5 ms por ticket en portátil).
- Integración con `transformers` mediante `pipeline("token-classification")` y con el wrapper propio `EntityExtractor`.
- Capacidad de distinguir entidades sutiles: `SERVER_RESOURCE` (servidores, VM, clústeres) frente a `HOSTNAME` (máquinas de usuario), o `SOFTWARE_COMPONENT` (controladores con su palabra de tipo) frente a `APPLICATION`.
- No soporta tool calling, agentes ni generación de texto: es un modelo exclusivamente discriminativo de etiquetado.
- No extrae nombres de personas, correos ni teléfonos (requiere un modelo de PII aparte).

## Casos de uso

- Enrutado automático de tickets en mesas de ayuda: el modelo identifica `SERVICE_NAME`, `APPLICATION` y `ENVIRONMENT` en el asunto y cuerpo, permitiendo asignar la incidencia al equipo correcto sin intervención humana y con latencia de milisegundos.
- Enriquecimiento de registros ITSM: extrae `HOSTNAME`, `IP_ADDRESS`, `MAC_ADDRESS` y `ASSET_ID` para poblar campos estructurados del sistema de ticketing y vincular la incidencia al activo afectado en el CMDB.
- Detección de errores recurrentes: al extraer `ERROR_CODE` y `ERROR_MESSAGE` se pueden agrupar tickets por causa raíz y alimentar dashboards de problemas frecuentes o bases de conocimiento.
- Automatización de respuestas de primer nivel: los `COMMAND` y `FILE_PATH` extraídos permiten ofrecer al agente o al usuario los comandos de diagnóstico pertinentes y las rutas de logs a revisar.
- Análisis de tendencias y correlación temporal: `TIME_EXPRESSION`, `LOCATION` y `NETWORK_RESOURCE` permiten detectar caídas concentradas en una sede, una red Wi-Fi o una franja horaria concreta.
- Preprocesado para modelos generativos: usar este extractor como paso previo que estructura el ticket antes de pasarlo a un LLM mayor, reduciendo coste y alucinación al dar contexto ya normalizado.
- Monitorización de cambios de infraestructura: la extracción de `SOFTWARE_VERSION`, `OPERATING_SYSTEM` y `CLOUD_SERVICE` facilita inventariar versiones desplegadas y detectar obsolescencias a partir de los tickets.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| F1 en benchmark interno (3.000 tickets, 3.162 entidades) | 0,744 con post-procesado `cbx_entity.py` |
| F1 con pipeline estandar de transformers | 0,716 |
| Latencia por ticket (CPU de portatil) | ~1,5 ms |

El benchmark es propio del autor (3.000 tickets en inglés, 120-179 entidades por tipo) y no se ha contrastado con MMLU, HumanEval ni otros benchmarks generales, que no aplican a un modelo de token classification. No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 0,1 GB en FP32 (16,9M parámetros), irrelevante para GPU; el modelo está pensado para CPU.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU moderna. En GPU, cualquier tarjeta con más de 1 GB de memoria es suficiente (GTX 1650, RTX 3060, A100, H100), pero no aporta ventaja práctica.
- Cabe en cualquier consumer GPU y en CPU de portátil; el autor reporta ~1,5 ms por ticket en CPU.
- Opciones de despliegue: `transformers` (pipeline o wrapper `EntityExtractor`), servidores de inferencia compatibles con endpoints de Hugging Face (`endpoints_compatible` en las etiquetas). No se documenta soporte específico para vLLM, llama.cpp u Ollama, que están orientados a modelos generativos.
- Throughput estimado: del orden de varios cientos de tickets por segundo por núcleo de CPU, según la latencia reportada; no se ofrece cifra agregada oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (benchmark propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbx-it-entity-extractor-17M | 16,9M | 510 tokens | 0,744 | Apache-2.0 | Hugging Face |
| cbx-it-entity-extractor-68M | ~68M (no confirmado) | no disponible | no disponible | Apache-2.0 (probable, no confirmado) | Hugging Face |
| Ettin encoder 17M (base) | 16,9M | no disponible | no aplica (sin fine-tuning NER) | no disponible | Hugging Face |
| NER generico (p. ej. modelos BERT-base NER) | ~110M | 512 tokens | no comparable (sin etiquetas IT) | variable | Hugging Face |

La comparación con modelos NER genéricos no es directa porque las 25 etiquetas IT son específicas del dominio y no existen equivalentes públicos con el mismo esquema. La variante de 68M del mismo autor es la alternativa natural si se necesita mayor precisión a costa de latencia.

## Limitaciones y advertencias

- Solo inglés: no está entrenado ni evaluado en castellano ni otros idiomas, por lo que su uso en tickets en español no está respaldado.
- Ventana de 510 tokens por pasada; tickets muy largos dependen de la fusión de ventanas solapadas, lo que puede generar spans duplicados o cortados en los bordes.
- No extrae PII (nombres, correos, teléfonos); para anonimización hay que combinar con otro modelo.
- Riesgo de alucinación de spans: como todo NER, puede etiquetar fragmentos incorrectos, especialmente en texto ambiguo o con jerga no vista en entrenamiento; conviene umbralizar por `score`.
- El F1 de 0,744 es sobre el benchmark propio del autor; el rendimiento en dominios distintos (tickets de otras empresas, otros idiomas, otros formatos) puede degradarse y no hay evaluación externa independiente.
- El pipeline estándar de `transformers` rinde peor (0,716) que el wrapper propietario; para producción conviene usar `cbx_entity.py` o replicar su post-procesado.
- Licencia Apache-2.0 permite uso comercial, pero no hay garantías ni soporte del autor; es un modelo v0.1 con solo 57 descargas y sin likes, lo que sugiere escasa validación comunitaria.
- No se documentan sesgos específicos; al ser un modelo pequeño y de dominio acotado, el riesgo de sesgo social es bajo, pero puede reflejar sesgos de los tickets de entrenamiento (por ejemplo, sesgo hacia ciertos productos o entornos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-it-entity-extractor-17M
- Variante de 68M: https://huggingface.co/CobuildX-AI/cbx-it-entity-extractor-68M
- Modelo base Ettin encoder 17M: https://huggingface.co/jhu-clsp/ettin-encoder-17m
