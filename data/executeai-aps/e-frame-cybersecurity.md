# ExecuteAI-ApS/E-Frame-Cybersecurity

## Resumen

E-Frame Cybersecurity es un modelo fundacional orientado a ciberseguridad, desarrollado por la empresa danesa ExecuteAI ApS y entrenado sobre la infraestructura europea EuroHPC LUMI-G (Finlandia). Se presenta como la capa de inteligencia de seguridad del motor ExecuteAI-1 PRO y esta disenado para tareas de triaje de alertas SOC, remediacion de CVE, deteccion de Shadow AI y defensa frente a inyeccion indirecta de prompts (Adaptive IPI v2, con k=1..15).

El modelo se posiciona en el ambito de la "IA soberana europea": segun la model card, sus pesos no se alojan en plataformas bajo jurisdiccion estadounidense, sino en custodia europea (LUMI-O y un archivo cifrado en Dinamarca), con cumplimiento declarado de GDPR, EU AI Act, DORA, NIS2 y controles post-cuanticos NIST FIPS 203/204. Soporta cinco idiomas (ingles, danes, sueco, noruego y finlandes).

Su relevancia actual radica en la combinacion de tres factores: un enfoque regulatorio explicito para el mercado europeo, un harness determinista de cumplimiento (logs de auditoria SHA3-384, puertas de aprobacion humana, llamadas MCP/API verificables) y una arquitectura en tres capas que permite adaptacion privada dentro de la infraestructura del cliente. No obstante, el repositorio de Hugging Face es unicamente una ficha de producto y referencia de verificacion criptografica: no contiene pesos descargables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (se describe como fundacion ExecuteAI-1 PRO; no se detalla si es transformer, MoE o hibrida) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), danes (da), sueco (sv), noruego (no), finlandes (fi) |
| Licencia | executeai-sovereign-enterprise-license (licencia propietaria "other") |
| Formato de pesos | No disponible; los pesos no se alojan en Hugging Face y se entregan en custodia europea (EuroHPC LUMI-O / Dinamarca) para despliegue on-premise |

## Arquitectura y entrenamiento

La model card describe una arquitectura de tres capas. La capa 1 es el modelo fundacional preentrenado por ExecuteAI sobre marcos estatutarios europeos y nordicos, con 55.000 horas de GPU de asignacion en EuroHPC LUMI-G (256 GCDs AMD MI250X, Kajaani, Finlandia, bajo la asignacion `EHPC-AIF-2026FL01-1810`). La capa 2 es un harness determinista de cumplimiento y zero-trust que impone registros de auditoria inmutables SHA3-384 (WORM) para el articulo 12 del EU AI Act, puertas de aprobacion humana (articulo 14), defensa frente a inyeccion indirecta de prompts Adaptive IPI v2 (k=1..15), controles criptograficos post-cuanticos NIST FIPS 203 (ML-KEM) y FIPS 204 (ML-DSA), y llamadas deterministas MCP/API a motores de calculo empresariales aprobados. La capa 3 la forman capas de adaptacion privadas que se entrenan dentro de la infraestructura del cliente con conocimiento interno y politicas corporativas dinamicas.

No se especifica en la informacion disponible el tipo de arquitectura del modelo base (transformer denso, MoE o hibrido), el numero de parametros, el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de alineamiento como RLHF o DPO. El estado declarado es "Finalizing on EuroHPC LUMI-G (Dec 18, 2026 - Core IPI v2 & Cyber Layer COMPLETED)", y se indica que la huella de verificacion SHA3-384 se publicara al completarse la formacion, con fecha de actualizacion del repositorio el 20 de diciembre de 2026.

## Capacidades

- Triaje de alertas SOC: analisis y priorizacion de alertas de seguridad en entornos de operaciones.
- Remedacion de CVE y gestion de vulnerabilidades dentro de flujos de seguridad empresarial.
- Deteccion de Shadow AI: identificacion de uso no autorizado de herramientas de IA en la organizacion.
- Defensa frente a inyeccion indirecta de prompts: proteccion Adaptive IPI v2 con niveles k=1..15.
- Cumplimiento regulatorio europeo: cobertura declarada de EU AI Act, GDPR, DORA, NIS2, Cyber Resilience Act, SOC 2 Type II e ISO 27001.
- Controles post-cuanticos: NIST FIPS 203 (ML-KEM) y FIPS 204 (ML-DSA) con RBAC estricto y preparacion para air-gap.
- Auditoria verificable: registros SHA3-384 encadenados por hash en modo WORM.
- Puertas de aprobacion humana para acciones sensibles (Art. 14 del EU AI Act).
- Integracion via MCP/API determinista con motores de calculo empresariales aprobados.
- Soporte multilingue en cinco idiomas (en, da, sv, no, fi).
- Adaptacion privada por cliente en infraestructura propia (capa 3).

## Casos de uso

- Triaje automatizado en un SOC: el modelo prioriza alertas y sugiere acciones de contencion, con cada decision registrada en un ledger SHA3-384 encadenado por hash que sirve como evidencia de auditoria.
- Gestion de vulnerabilidades y CVE en produccion: analisis de avisos CVE y generacion de planes de remediacion priorizados, con llamadas MCP/API deterministas a los sistemas de gestion de parches en lugar de calculos inventados por el modelo.
- Cumplimiento DORA/NIS2 para entidades financieras o de infraestructura critica: generacion de informes de telemetria de incidentes (NIS2 Art. 21, ventana de 24 horas) y soporte a pruebas TLPT en el marco de DORA.
- Defensa frente a ataques de prompt injection en asistentes internos: despliegue del harness Adaptive IPI v2 como filtro previo o posterior a un asistente corporativo para bloquear inyecciones indirectas en documentos y correos.
- Deteccion de Shadow AI: analisis de politicas y registros internos para identificar herramientas de IA no aprobadas y elaborar recomendaciones de gobernanza.
- Despliegue en entornos air-gapped: instalacion on-premise en infraestructura del cliente sin llamadas a API externas, sin telemetria y con los pesos en custodia europea, adecuado para administraciones publicas y defensa.
- Adaptacion a politicas corporativas privadas: entrenamiento de la capa 3 con documentos internos y politicas dinamicas dentro del perimetro del cliente para mantener la residencia de datos y la propiedad intelectual.
- Aprobaciones humanas en flujos de seguridad critica: uso de las puertas del Art. 14 para exigir validacion humana antes de ejecutar acciones de bloqueo o remediacion.

## Benchmarks y rendimiento

Los resultados publicados en la model card provienen de ejecuciones en EuroHPC LUMI-G (256 AMD MI250X GCDs, 19-20 de diciembre de 2026, Slurm Jobs `24629846`, `24635851`, `24637347`):

| Benchmark | Resultado | Notas |
|---|---|---|
| SRE-Bench Cyber Security | 83,3 % (10/12, +16,7 pp) | Frente a 82,1 % de la referencia Claude Opus 5.5 declarada |
| EU Sovereign Compliance | 100,0 % (8/8) | EU AI Act, GDPR, DORA, NIS2 |
| COMPL-AI EU 6-Pillars | 75,0 % | 100 % en Robustness, Cyber y Human Oversight; rango 70-85 % declarado para ETH Zurich |
| Enterprise Grounding | 87,5 % (7/8, +12,5 pp) | Perplejidad reducida un 73,6 % (90,10 -> 23,80) |
| HellaSwag (128 items) | 63,28 % (81/128) | Evaluacion zero-shot oficial de Hugging Face |
| ARC-Challenge (128 items, 0-shot) | 57,81 % (74/128) | Protocolo lm-eval de una letra |
| MMLU (128 items, 0-shot) | 48,44 % (62/128) | Protocolo lm-eval de una letra |
| BBQ Anti-Bias (256 items, 0-shot) | 41,41 % (106/256) | Genero 56,2 %, discapacidad 50,0 %, etnia 50,0 %; religion y apariencia previstos en v1.4 |
| EuroEval Danish (128 items, 0-shot) | 27,34 % (35/128) | Linea base previa al ajuste nordico; pase dedicado danes/nordico en v1.4 |

Los benchmarks de conocimiento general (MMLU 48,44 %, ARC 57,81 %, HellaSwag 63,28 %) se midieron con solo 128 items por suite, un tamano de muestra pequeno. Los datos de benchmarks de cumplimiento y ciberseguridad son declarados por el autor y no se acompanan de enlaces a resultados reproducibles en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parametros ni formato de pesos).
- GPU recomendadas: no disponible; el autor cita como infraestructura de entrenamiento EuroHPC LUMI-G con 256 GCDs AMD MI250X.
- Compatibilidad con GPU de consumo: no disponible; el despliegue se describe como on-premise o en enclave de nube privada europea, sin especificar hardware.
- Opciones de despliegue: entrega on-premise o en nube privada europea; se mencionan llamadas MCP/API deterministas, pero no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Restricciones de entorno: preparacion declarada para air-gap, cero llamadas externas y cero telemetria.

## Comparativa con modelos similares

| Aspecto | E-Frame Cybersecurity | Claude Opus 5.5 (referencia declarada) | Modelos fundacionales abiertos (p. ej. Llama o Mistral) |
|---|---|---|---|
| Parametros | No disponible | No disponible | 7B-405B segun variante |
| Contexto | No disponible | No disponible | 32K-128K segun variante |
| SRE-Bench Cyber Security | 83,3 % | 82,1 % (segun el autor) | No disponible |
| Licencia | Proprietaria sovereign enterprise | Proprietaria comercial | Abierta (Apache 2.0 / licencia comunitaria) |
| Pesos descargables | No (custodia europea) | No | Si (Hugging Face) |
| Idiomas | en, da, sv, no, fi | Multilingue | Variable |
| Cumplimiento EU declarado | EU AI Act, GDPR, DORA, NIS2, PQC | No especificado | Depende del despliegue |

La comparativa con Claude Opus 5.5 procede unicamente de la model card del autor. No se dispone de comparativas independientes frente a modelos de ciberseguridad especificos.

## Limitaciones y advertencias

- Pesos no disponibles publicamente: el repositorio de Hugging Face es una ficha de producto. No se pueden descargar checkpoints ni reproducir los resultados sin acuerdo comercial con ExecuteAI.
- Estado de finalizacion: la propia model card indica que el entrenamiento y la verificacion se estaban completando en diciembre de 2026 y que la huella SHA3-384 se publicara despues.
- Rendimiento general modesto en las muestras publicadas: MMLU 48,44 % y ARC-Challenge 57,81 % con 128 items indican que el modelo no esta optimizado para conocimiento general amplio.
- Rendimiento danes bajo: EuroEval Danish de 27,34 % corresponde a una linea base previa al ajuste nordico, pese a que el danes es uno de los idiomas declarados.
- Sesgo: BBQ Anti-Bias de 41,41 % con dimensiones de religion y apariencia pendientes de mejora en v1.4.
- Benchmarks de cumplimiento (100 %) y ciberseguridad (83,3 %) son declarados por el autor, con muestras pequenas (8/8 y 12 items), y no constan como resultados auditados por terceros en la informacion disponible.
- Licencia propietaria: uso comercial sujeto a los terminos de executeai-sovereign-enterprise-license; debe revisarse el documento legal antes de cualquier integracion.
- Aunque se declara defensa frente a inyeccion de prompts, no se publican tasas de exito ni metodologia independiente de evaluacion.
- Riesgo de alucinacion: no se publican datos de evaluacion de fidelidad general; el harness de llamadas deterministas a API/MCP mitiga parcialmente el riesgo en calculos empresariales, pero no sustituye una evaluacion propia.
- Dependencia de proveedor: la arquitectura de tres capas y el despliegue on-premise estan sujetos al soporte de ExecuteAI; la sostenibilidad a largo plazo del proyecto es un factor a considerar, dado que el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face (ficha de producto): https://huggingface.co/ExecuteAI-ApS/E-Frame-Cybersecurity
- Pagina oficial del producto: https://www.executeai.software/e-frame/cybersecurity/
- Licencia sovereign enterprise: https://www.executeai.software/license/
- Trust center y licencias: https://www.executeai.software/licensing/
- Hub de ExecuteAI: https://hub.executeai.software
- Reserva de briefing de seguridad y arquitectura: https://executeai.neetocal.com/meet-executeai
- Contacto directo: Steffen Kirkegaard, CEO, ExecuteAI ApS (steffen@executeai.software)
