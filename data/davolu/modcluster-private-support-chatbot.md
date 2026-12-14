# davolu/modcluster-private-support-chatbot

## Resumen

ModCluster Private Support & Offline Chatbot v1 es un paquete de cinco modelos compactos desarrollado por el usuario davolu (bajo el identificador `davolu/modcluster-private-support-chatbot`) que implementa un pipeline completo de atención al cliente ejecutable íntegramente en CPU y sin llamadas a API externas. El conjunto combina un enrutador de intenciones, un clasificador de escalado, un "grounder" de políticas, un guardrail de PII y un pequeño modelo Mamba de 116 millones de parámetros para abrir respuestas.

El objetivo es ofrecer una alternativa soberana y de bajo coste para despliegues de soporte donde la privacidad de los datos y la ausencia de dependencias de red son requisitos duros. Cada componente está especializado en una tarea concreta (clasificación de intención, detección de entidades sensibles, recuperación de evidencia documental) y se ha entrenado y medido sobre particiones held-out en CPU, con latencias declaradas por el autor.

El paquete es relevante ahora porque demuestra que un pipeline de soporte multi-etapa puede ejecutarse en hardware modesto con latencias de milisegundos por petición, sin GPU ni servicios gestionados, lo que encaja con escenarios regulados (finanzas, salud, administración pública) donde enviar conversaciones a terceros no es viable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de 5 submodelos: TCN (intent router), BiGRU con attention pooling (escalation classifier), BiLSTM cross-encoder (policy grounder), char-CNN + BiLSTM token tagger (PII guardrail) y Mamba-1 de 24 capas (reply opener) |
| Parametros totales | Aproximadamente 144,6 M en conjunto: 7,26 M + 7,34 M + 7,97 M + 6,94 M + 115,69 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 QAT en el modelo reply-opener; el resto se distribuye en precisión completa (no se especifica) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (tamano del repo: 0,1 GB; ficheros del reply-opener de 63,44 MB) |

## Arquitectura y entrenamiento

El sistema no es un único transformer, sino una cadena de cinco modelos especializados que se ejecutan secuencialmente por petición. El enrutador de intenciones emplea una TCN (red convolucional 1D dilatada con conexiones residuales) de 7,26 M de parámetros y 10,07 MB en disco, entrenada para clasificar nueve intenciones (refund, order_status, billing, login_account, technical_bug, cancellation, policy_question, escalation, other). El clasificador de escalado usa una BiGRU de dos capas con attention pooling (7,34 M de parámetros, 7,63 MB) y produce tres cabeceras: `angry`, `human_requested` y `legal_compliance_risk`. El policy grounder es un cross-encoder BiLSTM con características de coincidencia exacta (7,97 M de parámetros, 8,26 MB) que selecciona evidencia documental y decide si la consulta es respondible. El guardrail de PII es un char-CNN combinado con un BiLSTM token tagger (6,94 M de parámetros, 7,79 MB) que etiqueta nueve tipos de entidad sensible y añade una cabecera de detección de inyección de prompt. Por último, el reply opener es un Mamba-1 puro de 24 capas y 115,69 M de parámetros (63,44 MB), afinado con QAT en int4 sobre una base chat-SFT en inglés del propio autor.

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La model card indica que todas las métricas proceden de particiones held-out medidas en CPU y que ninguna es estimada, lo que sugiere un proceso de evaluación reproducible, aunque no se documenta la metodología de entrenamiento.

## Capacidades

- Clasificación de intención en nueve categorías de soporte con precisión y recall declarados por clase.
- Detección de escalado con tres cabeceras independientes: enfado del cliente, petición explícita de humano y riesgo legal o de cumplimiento.
- Grounding de políticas: selección de evidencia documental y decisión de respondibilidad de la consulta.
- Detección y etiquetado token a token de PII en nueve categorías (tarjeta de crédito, SSN/ID nacional, contraseña o secreto, email, teléfono, cuenta bancaria, dirección IP, nombre de persona, dirección postal).
- Detección de inyección de prompt mediante cabecera dedicada del guardrail.
- Generación de apertura de respuesta en inglés con un modelo Mamba de 116 M de parámetros.
- Ejecución 100 % offline en CPU, sin GPU ni API externas.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Atención al cliente automatizada en sectores regulados: el pipeline completo se ejecuta en CPU dentro de la infraestructura del cliente, de modo que las conversaciones con datos personales no salen del perímetro. El guardrail de PII filtra la entrada antes de que llegue al resto de etapas.
- Enrutamiento de tickets en mesas de ayuda: el intent router clasifica cada mensaje en milisegundos (mediana de 3,09 ms a batch 1 y un hilo) y permite asignar automáticamente a colas de facturación, devoluciones, incidencias técnicas o cancelaciones.
- Escalado a agentes humanos: el clasificador de escalado decide con tres cabeceras si la conversación debe pasar a un humano por enfado, petición explícita o riesgo legal, lo que permite priorizar colas y cumplir SLA.
- Cumplimiento y auditoría de conversaciones: el guardrail de PII etiqueta entidades sensibles token a token, lo que facilita redactar o anonimizar transcripciones antes de almacenarlas o enviarlas a sistemas de analítica.
- Respuestas de soporte basadas en políticas internas: el policy grounder selecciona la evidencia documental y decide si la consulta es respondible, evitando que el sistema invente respuestas cuando no hay política aplicable.
- Despliegue en entornos sin conectividad: al no requerir GPU ni llamadas a API, el paquete puede instalarse en sucursales, plantas industriales o infraestructura on-premise con recursos limitados.
- Filtrado previo contra inyección de prompt: la cabecera dedicada del guardrail permite rechazar entradas maliciosas antes de que lleguen al modelo generativo.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a particiones held-out medidas en CPU. Se resumen a continuación las métricas principales.

| Modelo | Particion | Metrica principal | Valor |
|---|---|---|---|
| support-intent-router | test (n=14.580) | accuracy / macro F1 | 0,9978 / 0,9980 |
| support-intent-router | test_human (n=3.054) | accuracy / macro F1 | 0,8919 / 0,8552 |
| support-intent-router | test_xvertical (n=23.793) | accuracy / macro F1 | 0,8487 / 0,8382 |
| support-intent-router | val (n=15.292) | accuracy / macro F1 | 0,9933 / 0,9942 |
| support-escalation-classifier | test (n=17.360) | F1 angry / human_requested / legal_compliance_risk | 1,0 / 0,9986 / 0,9895 |
| support-escalation-classifier | test_human (n=5.427) | F1 angry | 0,5325 |
| support-escalation-classifier | test_xvertical (n=23.793) | F1 human_requested | 0,7810 |
| support-policy-grounder | test (n=63.347) | top1_evidence_accuracy_answerable / answerability_accuracy | 0,8234 / 0,6147 |
| support-policy-grounder | val (n=12.000) | top1_evidence_accuracy_answerable / answerability_accuracy | 0,8638 / 0,7573 |
| support-pii-guardrail | test (n=5.000) | F1 por entidad (rango) | 0,9401 a 0,9938 |
| support-pii-guardrail | test_planted (n=6.112) | F1 password_secret | 0,8167 |

Latencias declaradas a batch 1:

| Modelo | Hilo 1 (mediana / p95) | 4 hilos (mediana / p95) |
|---|---|---|
| support-intent-router | 3,09 ms / 3,74 ms | 5,09 ms / 5,83 ms |
| support-escalation-classifier | 2,44 ms / 2,85 ms | 10,76 ms / 15,09 ms |
| support-policy-grounder | 3,55 ms / 5,81 ms | 28,60 ms / 47,71 ms |
| support-pii-guardrail | 11,20 ms / 21,15 ms | 82,87 ms / 159,17 ms |

No se han publicado resultados de benchmarks para el reply-opener Mamba en la información disponible.

## Requisitos de hardware

- El paquete está diseñado para ejecutarse en CPU; no requiere GPU.
- Tamaño total del repositorio: 0,1 GB, con el reply-opener ocupando 63,44 MB en int4.
- Memoria RAM estimada: unos pocos cientos de MB para cargar los cinco modelos, dado su tamaño reducido.
- Cabe en cualquier portátil o servidor consumer; no se especifican modelos de GPU concretos porque el despliegue objetivo es CPU.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI). El formato de pesos no está disponible en la model card.
- Latencia por etapa: entre 2,44 ms y 11,20 ms de mediana a batch 1 con un hilo para los cuatro clasificadores. No se publica latencia del reply-opener.
- Throughput: no disponible.

## Comparativa con modelos similares

No disponible. La model card no incluye comparativas con otros modelos, y no se dispone de datos externos verificados sobre alternativas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- El paquete solo soporta inglés (`en`); no hay evidencia de capacidades multilingües.
- El rendimiento cae de forma notable fuera de la distribución de entrenamiento: el intent router pasa de 0,9978 de accuracy en test a 0,8919 en test_human y 0,8487 en test_xvertical.
- La cabecera `angry` del clasificador de escalado tiene un F1 de 0,5325 en test_human y 0,5303 en val, lo que indica un rendimiento bajo en detección de enfado.
- La cabecera `human_requested` baja a F1 0,7810 en test_xvertical.
- El policy grounder tiene una accuracy de respondibilidad de 0,6147 en test, lo que implica un riesgo apreciable de decidir mal si una consulta es respondible.
- La detección de `password_secret` en el guardrail cae a F1 0,8167 en test_planted.
- No se documenta el formato de pesos ni las opciones de despliegue, lo que dificulta la integración en producción.
- La licencia Apache-2.0 permite uso comercial, pero no se especifican garantías ni limitaciones adicionales.
- El modelo no dispone de descargas ni likes en Hugging Face en el momento de la consulta, lo que sugiere un proyecto reciente y sin validación comunitaria.
- No se han publicado detalles sobre sesgos, datos de entrenamiento ni metodología de evaluación más allá de las métricas declaradas.

## Enlaces

- Hugging Face: https://huggingface.co/davolu/modcluster-private-support-chatbot
