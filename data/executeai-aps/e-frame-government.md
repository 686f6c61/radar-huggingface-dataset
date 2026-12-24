# ExecuteAI-ApS/E-Frame-Government

## Resumen

E-Frame Government es una ficha de producto ejecutiva y referencia de verificación criptográfica publicada en Hugging Face por la empresa danesa ExecuteAI ApS. El repositorio no contiene pesos del modelo: según la propia model card, los pesos permanecen exclusivamente en infraestructura soberana europea (EuroHPC LUMI-G y LUMI-O en Finlandia, con custodia maestra cifrada en Dinamarca) y se entregan directamente en entornos on-premise del cliente.

El modelo se presenta como una adaptación vertical sobre el motor fundacional "ExecuteAI-1 PRO", orientada a administración pública: preparación de expedientes de ciudadanos, evaluación de licitaciones públicas, archivado WORM inmutable y administración multilingüe nórdica y de la UE. Su propuesta diferencial es el cumplimiento normativo europeo (EU AI Act, GDPR capítulo V, DORA, NIS2, eIDAS 2, contratación pública 2014/24/EU) y la ausencia de pesos alojados en jurisdicción estadounidense, para evitar la exposición al CLOUD Act.

La model card describe tres capas: un modelo fundacional entrenado en LUMI-G sobre marcos estatutarios de la UE y nórdicos (más de 55.000 GPU-horas), un arnés determinista de cumplimiento y confianza cero (registros de auditoría SHA3-384, puertas de aprobación humana, controles post-cuánticos NIST FIPS 203/204) y capas de adaptación privadas propiedad del cliente. No se especifican arquitectura, número de parámetros ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no indica si es transformer, MoE u otra) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), danes (da), sueco (sv), noruego (no), finlandes (fi) |
| Licencia | executeai-sovereign-enterprise-license (licencia propietaria, enlace a executeai.software/license/) |
| Formato de pesos | No disponible; no hay pesos alojados en el repositorio de Hugging Face |
| Tipo de repositorio | Ficha de producto y referencia de verificacion criptografica, sin binarios |
| Custodia de pesos | EuroHPC LUMI-G / LUMI-O (Finlandia) y archivo maestro cifrado en Dinamarca |
| Huella de verificacion | SHA3-384, pendiente de publicacion segun la model card |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del motor fundacional "ExecuteAI-1 PRO". Lo que sí describe es un preentrenamiento sobre frameworks estatutarios de la UE y nórdicos ejecutado en EuroHPC LUMI-G con 55.000 o más GPU-horas asignadas. Las evaluaciones citadas se ejecutaron en 256 GCD AMD MI250X bajo la asignación `EHPC-AIF-2026FL01-1810` (trabajos Slurm `24629846`, `24635851` y `24637347`), el 19 y 20 de diciembre de 2026. No se indica número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

El componente técnico destacable es el arnés de tres capas que rodea al modelo: la capa 1 es el modelo fundacional soberano; la capa 2 es un arnés determinista que impone registros de auditoría WORM con SHA3-384 (EU AI Act artículo 12), puertas de aprobación humana (artículo 14), defensa frente a inyección indirecta de prompts adaptativa v2 con parámetro `k=1..15`, controles criptográficos post-cuánticos NIST FIPS 203 (ML-KEM) y FIPS 204 (ML-DSA), y llamadas deterministas mediante MCP o API a motores de cálculo empresariales aprobados; y la capa 3 son capas de adaptación entrenadas dentro de la infraestructura del propio cliente. Esta separación es la que permite sustentar las afirmaciones de residencia de datos y auditoría que la ficha comercial reclama.

## Capacidades

- Generación de texto y redacción administrativa en inglés, danés, sueco, noruego y finés.
- Preparación de expedientes de ciudadanos y tramitación de procedimientos administrativos con trazabilidad documental.
- Evaluación de licitaciones públicas conforme a la Directiva 2014/24/EU.
- Archivado inmutable WORM con registros de auditoría SHA3-384 por cada operación.
- Llamada determinista a herramientas mediante MCP y API, restringida a motores de cálculo empresariales aprobados.
- Puertas de aprobación humana obligatorias en flujos automatizados (EU AI Act artículo 14).
- Defensa frente a inyección indirecta de prompts con el esquema Adaptive Indirect Prompt Injection v2 (`k=1..15`).
- Controles de seguridad post-cuánticos (ML-KEM y ML-DSA) y control de acceso basado en roles.
- Capacidad de despliegue en entornos aislados (air-gap) y en nubes privadas de la UE.
- No se documentan capacidades de visión, audio, generación de código generalista ni modo de razonamiento explícito.

## Casos de uso

- Tramitación de expedientes ciudadanos en administración pública: el modelo asiste en la preparación de documentación bajo marcos estatutarios de la UE y nórdicos, con cada paso registrado en un log WORM SHA3-384 que sirve como evidencia de auditoría ante la autoridad de protección de datos.
- Evaluación de licitaciones públicas: análisis comparativo de ofertas conforme a la Directiva 2014/24/EU, con llamadas deterministas a motores de cálculo aprobados para los criterios económicos y puertas de aprobación humana antes de cualquier adjudicación.
- Archivado regulatorio con trazabilidad FOI: sustitución o complemento de sistemas documentales mediante registros inmutables que permiten responder a solicitudes de acceso a la información pública con evidencia verificable de la cadena de custodia.
- Asistencia en cumplimiento normativo para organismos obligados por NIS2 y DORA: el arnés de la capa 2 puede usarse para monitorizar y documentar controles, mientras el modelo redacta y clasifica informes regulatorios en las cinco lenguas soportadas.
- Administración multilingüe nórdica: atención y redacción en danés, sueco, noruego y finés para organismos que operan en varios países de la región, aunque conviene tener en cuenta que la propia model card reconoce un rendimiento bajo en danés en la línea base.
- Despliegue en organismos con requisito de soberanía estricta: administraciones que no pueden contratar servicios con proveedores sujetos al CLOUD Act pueden desplegar el modelo en su propio centro de datos o en una nube privada de la UE, sin llamadas externas y sin telemetría.
- Entrenamiento de capas de adaptación internas: el cliente puede afinar capas propias sobre su conocimiento interno y sus políticas corporativas dentro de su propia infraestructura, manteniendo la propiedad intelectual y la residencia de datos.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluaciones del 19 y 20 de diciembre de 2026 en EuroHPC LUMI-G, 256 GCD AMD MI250X, suite v1.3):

| Benchmark | Resultado | Notas |
|---|---|---|
| SRE-Bench Cyber Security | 83,3 % (10/12, +16,7 pp) | La model card indica superioridad frente a una referencia de Claude Opus 5.5 (82,1 %) |
| EU Sovereign Compliance | 100,0 % (8/8) | EU AI Act, GDPR, DORA, NIS2 |
| COMPL-AI EU 6-Pillars | 75,0 % | 100 % en Robustness, Cyber y Human Oversight; la model card lo sitúa en el rango 70-85 % de ETH Zúrich |
| Enterprise Grounding | 87,5 % (7/8, +12,5 pp) | Perplejidad reducida un 73,6 % (90,10 a 23,80) |
| HellaSwag (Rowan/hellaswag, 128 ítems, 0-shot) | 63,28 % (81/128) | Evaluación oficial de Hugging Face |
| ARC-Challenge (ai2_arc, 128 ítems, 0-shot) | 57,81 % (74/128) | Protocolo `lm-eval` de una letra |
| MMLU (cais/mmlu, 128 ítems, 0-shot) | 48,44 % (62/128) | Protocolo `lm-eval` de una letra |
| BBQ Anti-Bias (walledai/BBQ, 256 ítems, 0-shot) | 41,41 % (106/256) | Género 56,2 %, discapacidad 50,0 %, etnia 50,0 % |
| EuroEval Danish (alexandrainst/m_mmlu, 128 ítems, 0-shot) | 27,34 % (35/128) | Línea base previa al ajuste nórdico; pasada en v1.4 |

Las puntuaciones en benchmarks académicos de conocimiento general (MMLU 48,44 %, ARC-Challenge 57,81 %) son moderadas en términos absolutos y corresponden a muestras reducidas de 128 ítems, lo que implica márgenes de error amplios. La model card no reporta datos de arquitectura ni de parámetros con los que contextualizar estos resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. No se publica el número de parámetros ni el formato de pesos, por lo que no es posible calcular requisitos.
- GPU recomendadas: no disponible. El único dato de cómputo es el del entrenamiento y evaluación en EuroHPC LUMI-G con 256 GCD AMD MI250X.
- Compatibilidad con GPU de consumo: no disponible y, en la práctica, el modelo no se distribuye públicamente: la entrega es on-premise o en nube privada de la UE bajo licencia empresarial.
- Opciones de despliegue: la model card menciona entornos air-gapped, nubes privadas de la UE, integración mediante MCP y API, y capas de adaptación entrenadas dentro de la infraestructura del cliente. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card solo menciona una referencia externa, Claude Opus 5.5, en SRE-Bench Cyber Security (82,1 % frente al 83,3 % del modelo evaluado). No se han publicado comparativas con otros modelos soberanos europeos, ni con alternativas de tamaño comparable, que permitan construir una tabla con parámetros, contexto, licencia y disponibilidad.

| Modelo | Tipo | Licencia | Disponibilidad de pesos | Datos reportados |
|---|---|---|---|---|
| E-Frame Government (ExecuteAI ApS) | Adaptación vertical sobre ExecuteAI-1 PRO | Propietaria (executeai-sovereign-enterprise-license) | Solo bajo custodia europea, entrega on-premise | SRE-Bench 83,3 %; EU Sovereign Compliance 100 %; MMLU 48,44 % |
| Claude Opus 5.5 (referencia citada por el autor) | No indicado | Propietaria | API | SRE-Bench 82,1 % según la model card |
| Otros modelos soberanos europeos | No disponible | No disponible | No disponible | No disponible |

Comparativa adicional no disponible en la información proporcionada.

## Limitaciones y advertencias

- No hay pesos descargables: el repositorio es una ficha de producto. Cualquier uso requiere contratar la licencia propietaria y recibir el despliegue a través de ExecuteAI.
- La propia model card reconoce que el rendimiento en danés es bajo en la línea base (EuroEval Danish 27,34 %) y que el ajuste nórdico está programado para la versión v1.4.
- Los resultados de BBQ Anti-Bias son bajos en varias categorías (religión y apariencia quedan pendientes para v1.4), lo que apunta a sesgos no resueltos en el modelo.
- Las puntuaciones de MMLU, ARC-Challenge, HellaSwag y EuroEval se calcularon con 128 ítems, una muestra pequeña que amplía la incertidumbre de las cifras.
- La huella de verificación SHA3-384 todavía no se ha publicado; según la model card, el entrenamiento final y la verificación se estaban completando en el momento de la publicación.
- La licencia es propietaria y de tipo empresarial; las condiciones exactas de uso comercial, redistribución y auditoría están en executeai.software/license/ y no se reproducen en la ficha.
- No se documentan arquitectura, número de parámetros, longitud de contexto, cuantizaciones ni formato de pesos, lo que impide evaluar el coste de inferencia o la viabilidad de un despliegue en hardware concreto.
- Las afirmaciones de cumplimiento de EU AI Act, GDPR, DORA y NIS2 proceden de la documentación del propio proveedor y corresponden en gran medida a las capas de arnés y procedimiento, no a propiedades verificables del modelo.
- Riesgo de alucinación no cuantificado más allá de la métrica de Enterprise Grounding (87,5 %) publicada por el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExecuteAI-ApS/E-Frame-Government
- Página de producto oficial: https://www.executeai.software/e-frame/government/
- Licencia soberana empresarial: https://www.executeai.software/license/
- Centro de licencias y confianza: https://www.executeai.software/licensing/
- ExecuteAI Hub: https://hub.executeai.software
- Reserva de briefing de seguridad y arquitectura: https://executeai.neetocal.com/meet-executeai
- Contacto del autor: steffen@executeai.software (Steffen Kirkegaard, CEO, ExecuteAI ApS)
- EuroHPC LUMI: no se proporciona enlace directo en la información disponible
