# ExecuteAI-ApS/E-Frame-Insurance

## Resumen

E-Frame-Insurance es una variante especializada del motor fundacional ExecuteAI-1 PRO, desarrollada por ExecuteAI ApS (Dinamarca) para el sector asegurador. La ficha describe un modelo orientado a triaje de siniestros, verificacion de redaccion de polizas, soporte de suscripcion y cumplimiento de Solvency II, DORA y el Reglamento europeo de IA. Segun la model card, el entrenamiento se realizo en la infraestructura EuroHPC LUMI-G (Finlandia, 256 GCD AMD MI250X) con mas de 55.000 horas de GPU asignadas.

El repositorio de Hugging Face no aloja pesos: funciona unicamente como hoja de producto y referencia de verificacion criptografica. El unico artefacto publico es una capa de adaptacion de 31,52 MB (`eframe_insurance_sovereign_layer.pt`) con huella SHA3-384 para verificacion en cadena de suministro. Los pesos completos permanecen en custodia europea y se entregan en entornos on-premise.

El modelo se posiciona como una alternativa soberana europea frente a los modelos estadounidenses, con controles criptograficos post-cuantico (NIST FIPS 203 y FIPS 204) y registro de auditoria inmutable en cumplimiento del articulo 12 del Reglamento europeo de IA. No se han publicado datos de arquitectura, numero de parametros ni longitud de contexto en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, da, sv, no, fi |
| Licencia | ExecuteAI Sovereign Enterprise License (licencia propia de uso empresarial restringido) |
| Formato de pesos | `.pt` exclusivamente para la capa de adaptacion (31,52 MB); los pesos completos no se distribuyen publicamente |

Datos adicionales relevantes: el entrenamiento se ejecuto en EuroHPC LUMI-G (Kajaani, Finlandia) bajo la asignacion `EHPC-AIF-2026FL01-1810`; el motor base declarado es ExecuteAI-1 PRO.

## Arquitectura y entrenamiento

La model card no detalla la arquitectura del modelo base (transformer, MoE o hibrida). Se describe una estructura de propiedad soberana en tres capas: capa 1, modelo fundacional preentrenado en LUMI-G sobre marcos normativos de la UE y nordicos; capa 2, un arnes determinista de cumplimiento y confianza cero que implementa registros SHA3-384 inmutables tipo WORM, puertas de aprobacion humana (articulo 14 del Reglamento de IA), defensa contra inyeccion indirecta de prompt adaptable (parametro `k=1..15`) y controles post-cuantico NIST FIPS 203/204; y capa 3, capas de adaptacion privadas entrenadas dentro de la infraestructura del cliente.

El proceso de entrenamiento menciona mas de 55.000 horas de GPU donadas en EuroHPC LUMI-G, aunque no se indica el numero de tokens ni la composicion del dataset. Tampoco se documenta si hubo RLHF, DPO o cualquier otra tecnica de alineamiento. El modelo declara integracion determinista con motores actuariales y llamadas MCP/API aprobadas, lo que sugiere un papel de orquestacion sobre calculos verificables externos.

## Capacidades

- Generacion de texto y analisis documental orientado a polizas, siniestros y expedientes de suscripcion.
- Triaje de siniestros y soporte a la suscripcion con integracion determinista de motores actuariales.
- Verificacion de redaccion de polizas y evaluacion de coberturas.
- Cumplimiento normativo: Solvency II, Directiva IDD, DORA (2022/2554), articulo 15 y anexo III del Reglamento europeo de IA, y GDPR capitulo V.
- Soporte multilingue en ingles, danes, sueco, noruego y finlandes.
- Llamadas a herramientas deterministas y APIs aprobadas (MCP/API) para calculos actuariales verificables.
- Puertas de aprobacion humana y registros de auditoria inmutables con SHA3-384.
- Controles criptograficos post-cuantico (ML-KEM / ML-DSA) y preparacion para despliegue air-gap.
- No se mencionan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje de siniestros: el modelo clasifica y prioriza siniestros entrantes verificando la redaccion de la poliza contra la documentacion adjunta, y deriva el calculo economico a un motor actuarial determinista para garantizar trazabilidad.
- Verificacion de clausulas y redaccion de polizas: permite revisar coberturas y exclusiones frente a marcos normativos y generar propuestas de redaccion revisables por el suscriptor, con registro de auditoria de cada propuesta.
- Soporte a la suscripcion en seguros comerciales: consulta simultanea de apetito de riesgo, politicas internas y datos historicos de cliente para proponer condiciones, siempre con aprobacion humana obligatoria.
- Cumplimiento regulatorio continuado: clasificacion y documentacion de tratamientos de datos conforme al Reglamento de IA y DORA, con generacion de expedientes de auditoria inmutables que cumplen el articulo 12.
- Atencion al asegurado en idioma local: conversaciones multi-turno en danes, sueco, noruego o finlandes sobre estado de siniestro y coberturas, con datos procesados exclusivamente en el entorno del cliente.
- Reclamaciones y fraude: extraccion estructurada de hechos de expedientes y deteccion de inconsistencias, apoyada por las metricas declaradas de grounding empresarial (87,5% en el benchmark propio).
- Defensa frente a inyeccion de prompt en canales publicos: la capa 2 implementa mitigacion activa para formularios y correos no confiables antes de cualquier accion interna.
- Implantacion en nube soberana o centro de datos propio: entrega on-premise compatible con requisitos de residencia de datos bajo GDPR capitulo V y sin dependencia de APIs fuera de la UE.

## Benchmarks y rendimiento

Resultados declarados por el autor en EuroHPC LUMI-G (19-20 de diciembre de 2026, 256 GCD AMD MI250X, version 1.3):

| Benchmark | Resultado | Notas |
|---|---|---|
| SRE-Bench Cyber Security | 83,3% (10/12) | +16,7 puntos frente a la referencia citada (Claude Opus 5.5, 82,1%) |
| EU Sovereign Compliance | 100,0% (8/8) | Reglamento de IA, GDPR, DORA, NIS2 |
| COMPL-AI EU 6-Pillars | 75,0% | 100% en robustez, ciberseguridad y supervision humana |
| Enterprise Grounding | 87,5% (7/8) | Perplejidad reducida de 90,10 a 23,80 (-73,6%) |
| HellaSwag (128 items) | 63,28% (81/128) | Evaluacion zero-shot oficial |
| ARC-Challenge (128 items, 0-shot) | 57,81% (74/128) | Protocolo `lm-eval` de una letra |
| MMLU (128 items, 0-shot) | 48,44% (62/128) | Protocolo `lm-eval` de una letra |
| BBQ Anti-Bias (256 items, 0-shot) | 41,41% (106/256) | Genero 56,2%, discapacidad 50,0%, etnia 50,0% |
| EuroEval Danish (128 items, 0-shot) | 27,34% (35/128) | Linea base previa al ajuste nordico; mejora prevista en v1.4 |

Advertencia sobre la metodologia: las evaluaciones genericas (HellaSwag, ARC, MMLU, BBQ) utilizan subconjuntos de 128 o 256 items, mucho menores que los estandares habituales (varios miles), por lo que los intervalos de confianza son amplios. Los benchmarks de cumplimiento y ciberseguridad corresponden a suites propias o de terceros no especificadas en detalle.

## Requisitos de hardware

- VRAM de inferencia: no disponible. El tamano del modelo base no se publica, por lo que no puede estimarse con fiabilidad.
- GPU recomendadas: no disponible para inferencia; el entrenamiento se realizo sobre AMD MI250X en EuroHPC LUMI-G.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: entrega on-premise o en nube privada europea, con preinstalacion en enclave del cliente. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota operativa: el repositorio no distribuye pesos, por lo que no es posible descargar y ejecutar el modelo sin un acuerdo comercial con ExecuteAI ApS.

## Comparativa con modelos similares

No hay datos de arquitectura ni de parametros que permitan una comparacion tecnica directa con modelos de la misma categoria. La model card solo cita un modelo de referencia (Claude Opus 5.5) en el benchmark de ciberseguridad SRE-Bench, con 82,1% frente al 83,3% declarado por E-Frame-Insurance. No se dispone de comparativas verificadas con modelos de seguros o de cumplimiento regulatorio.

| Aspecto | E-Frame-Insurance | Claude Opus 5.5 (referencia citada) | Otros modelos europeos especializados |
|---|---|---|---|
| Parametros | no disponible | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| SRE-Bench Cyber | 83,3% | 82,1% | no disponible |
| Licencia | Enterprise propia | Propietaria | no disponible |
| Disponibilidad de pesos | Solo capa de adaptacion (31,52 MB); pesos completos bajo custodia | No publicos | no disponible |

## Limitaciones y advertencias

- No se publica la arquitectura, el numero de parametros ni la longitud de contexto, lo que impide un analisis tecnico independiente.
- Los pesos completos no estan disponibles en Hugging Face; el repositorio solo contiene una hoja de producto y una huella criptografica. Cualquier uso funcional exige contratacion y entrega en enclave.
- Los resultados de MMLU (48,44%) y EuroEval Danish (27,34%) son bajos respecto a modelos comparables de tamano similar en el mercado; el rendimiento en generacion generica puede no ser competitivo fuera del dominio asegurador y regulatorio.
- El benchmark BBQ anti-sesgo arroja 41,41%, con religion y apariencia aun sin evaluar; la model card reconoce sesgos pendientes de ajustar en la version 1.4.
- La licencia ExecuteAI Sovereign Enterprise License no es una licencia abierta; sus terminos completos estan enlazados externamente y no se detallan en la ficha, por lo que debe revisarse el alcance comercial antes de cualquier uso.
- No hay datos publicados de cuantizacion, lo que limita el despliegue en hardware de gama media o consumer.
- El modelo depende de la capa 2 (arnes determinista) para garantizar compliance; desplegado sin esa capa los controles regulatorios declarados no aplican.
- Las evaluaciones genericas se hicieron con subconjuntos pequenos (128 elementos), por lo que la varianza es alta.
- Risk de alucinacion: no se documenta ninguna tasa ni mitigacion especifica salvo la derivacion de calculos a motores actuariales deterministas.
- Idioma: no hay evidencia publicada de calidad en espanol; solo se declaran ingles y cuatro idiomas nordicos.

## Enlaces

- Hugging Face: https://huggingface.co/ExecuteAI-ApS/E-Frame-Insurance
- Producto oficial: https://www.executeai.software/e-frame/insurance/
- Licencia: https://www.executeai.software/license/
- Centro de licencias y confianza: https://www.executeai.software/licensing/
- Hub y red de expertos: https://hub.executeai.software
- Solicitud de briefing tecnico: https://executeai.neetocal.com/meet-executeai
- Contacto: steffen@executeai.software
