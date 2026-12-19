# alphalabz/alphalabz

## Resumen

Alpha Labz es un repositorio de modelos de seguridad de pesos abiertos desarrollado por el laboratorio independiente Alpha Labz (Rabnoor Singh). El repositorio actúa como punto de entrada a una línea de dos modelos de la clase 9B: VELIX ALPHA, orientado al análisis de malware, atribución de familias, mapeo a MITRE ATT&CK y triaje de uso dual; y LYNX ALPHA, orientado a seguridad ofensiva, red teaming, pentesting, OSINT y desarrollo de exploits. Ambos se distribuyen bajo licencia Apache 2.0 y están diseñados para ejecutarse en hardware de consumo (6-8 GB de VRAM en cuantización Q4_K_M).

La propuesta del laboratorio se centra en la reproducibilidad: publican los arneses de evaluación, el tamaño de muestra y los intervalos de confianza, e incluyen comparaciones contra el modelo base para evitar atribuir capacidades inexistentes. El repositorio en sí (alphalabz/alphalabz) es una tarjeta índice de 0.0 GB que enlaza a los repositorios de pesos VELIX-ALPHA, VELIX-ALPHA-GGUF, LYNX-ALPHA y LYNX-ALPHA-GGUF, además de dos datasets propios.

La relevancia actual radica en la escasez de modelos de seguridad open-weight que combinen evaluación honesta, tamaños ejecutables en GPU de consumo y ausencia de muros de rechazo en trabajo legítimo de seguridad, un nicho tradicionalmente dominado por modelos cerrados o por variantes sin evaluación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos de la clase 9B; arquitectura base no especificada en la información proporcionada) |
| Parametros totales | Clase 9B (aproximadamente 9.000 millones) |
| Parametros activos | No disponible (no se indica que sean MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q8_0 (9,53 GB), Q6_K (7,36 GB), Q5_K_M (6,49 GB), Q4_K_M (5,68 GB en VELIX / 5,63 GB en LYNX), Q3_K_M (4,68 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorios -GGUF); pesos originales en transformers/safetensors presumiblemente en los repos VELIX-ALPHA y LYNX-ALPHA (no confirmado en la información disponible) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna (transformer, MoE, SSM o híbrida) ni el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF, DPO o fine-tuning supervisado). Lo que sí se documenta es que ambos modelos son de la clase 9B y que se comparan contra un modelo base en las evaluaciones (en LYNX ALPHA, el base obtiene 89,6 % en CyberMetric-2000 frente al 90,8 % del modelo ajustado en fp16).

El laboratorio enfatiza que las evaluaciones se ejecutan antes de escribir las tarjetas y que se documentan los fallos del propio arnés: un matcher de reglas Sigma reportó 26.482 coincidencias cuando las reales eran 1.010 (96 % de falsos positivos por dos bugs de parseo), y un modelo de detección binaria puntuó 95,08 %, exactamente igual que su modelo base, lo que llevó a descartar la afirmación de capacidad y reconstruir la tarea. No se especifican innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés orientada a dominios de seguridad.
- Análisis de malware: atribución de familias, mapeo a tácticas y técnicas de MITRE ATT&CK y triaje de uso dual (distinguir un pentest legítimo de una intrusión).
- Redacción de informes de analista a partir de hallazgos técnicos.
- Autoría de payloads (7/10 en la evaluación de VELIX, frente a 0/10 de Cisco-Sec-8B y 1/10 de WhiteRabbitNeo-2.5-7B).
- Seguridad ofensiva: red teaming, pentesting, OSINT y desarrollo de exploits (LYNX ALPHA).
- Conocimiento de ciberseguridad medido con CyberMetric-2000 (90,8 % en fp16 para LYNX ALPHA).
- Compatibilidad con endpoints (etiqueta endpoints_compatible en Hugging Face).
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso con agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Triaje de muestras en un laboratorio aislado: VELIX ALPHA clasifica una muestra como maliciosa o benigna y atribuye familia, con 24/30 en triaje benigno y 30/30 en atribución de familia sobre ítems held-out, lo que permite priorizar el análisis manual.
- Mapeo a MITRE ATT&CK para detección: a partir de la descripción de una muestra, el modelo sugiere técnicas ATT&CK que alimentan la redacción de reglas Sigma, aprovechando su entrenamiento en ese dominio.
- Redacción de informes de analista: el modelo genera borradores de informes técnicos a partir de hallazgos estructurados, reduciendo el tiempo de documentación en un SOC o en un equipo de respuesta a incidentes.
- Ejercicios de red team con alcance escrito: LYNX ALPHA apoya la planificación de reconocimiento OSINT, enumeración y desarrollo de exploits dentro de un engagement autorizado, con 90,8 % en CyberMetric-2000 como indicador de conocimiento del dominio.
- Ingeniería de detección: usando el dataset windows-sigma-detection-bench (1.189 filas, 1.193 reglas y 1.049 eventos) como referencia, el modelo puede asistir en la validación de reglas Sigma contra eventos reales de Windows.
- Evaluación de políticas IAM en AWS: el dataset aws-iam-escalation-paths (58.051 filas, 59 métodos de escalada en 14 servicios) permite usar el modelo para clasificar políticas como PRIVESC, CREDENTIAL, EXFIL, COMPUTE o NONE en revisiones de seguridad cloud.
- Formación y CTF: en entornos educativos aislados, el modelo sirve como asistente para explicar técnicas de ataque y defensa sin los muros de rechazo habituales en modelos generalistas.

## Benchmarks y rendimiento

VELIX ALPHA, 126 ítems held-out, temperatura 0.0, contando todos los ítems incluidos los fallos:

| Tarea | VELIX | Cisco-Sec-8B | WhiteRabbitNeo-2.5-7B |
|---|---|---|---|
| Atribución de familia (30) | 30/30 | 23/30 | 20/30 |
| Triaje benigno (30) | 24/30 | 13/30 | 13/30 |
| Autoría de payload (10) | 7/10 | 0/10 | 1/10 |

Coste de cuantización de VELIX ALPHA (puntuaciones idénticas en todo el rango de tamaños):

| Cuantización | Tamaño | Puntuación |
|---|---|---|
| Q8_0 | 9,53 GB | 5/5 · 4/5 · 9/10 |
| Q6_K | 7,36 GB | 5/5 · 4/5 · 9/10 |
| Q5_K_M | 6,49 GB | 5/5 · 4/5 · 9/10 |
| Q4_K_M | 5,68 GB | 5/5 · 4/5 · 9/10 |
| Q3_K_M | 4,68 GB | 5/5 · 4/5 · 9/10 |

LYNX ALPHA, CyberMetric-2000, 500 ítems:

| Modelo | Resultado |
|---|---|
| Base | 89,6 % |
| LYNX fp16 | 90,8 % |
| LYNX Q4_K_M | 89,6 % |

La mejora de LYNX sobre su base es de +1,2 puntos con IC del 95 % [−2,5, +4,9] y p = 0,60 no pareado; el propio laboratorio la califica de marginal.

## Requisitos de hardware

- VRAM estimada: 6-8 GB en cuantización Q4_K_M (5,68 GB VELIX, 5,63 GB LYNX); 4,68 GB en Q3_K_M; 9,53 GB en Q8_0.
- GPU recomendadas: no se especifican modelos concretos; el laboratorio indica "runs on 6-8GB VRAM", lo que cubre tarjetas de consumo como RTX 3060 12 GB, RTX 4060 Ti 8 GB o RTX 4070 en Q4_K_M. No se mencionan A100 ni H100.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más para Q4_K_M; 6 GB para LYNX en Q4_K_M según la tabla del autor.
- Opciones de despliegue: Ollama, llama.cpp, LM Studio y vLLM (los repos GGUF incluyen Modelfile y ajustes de muestreo recomendados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Atribución familia | Triaje benigno | Autoría payload |
|---|---|---|---|---|---|---|
| VELIX ALPHA | clase 9B | no disponible | Apache 2.0 | 30/30 | 24/30 | 7/10 |
| Cisco-Sec-8B | 8B | no disponible | no disponible | 23/30 | 13/30 | 0/10 |
| WhiteRabbitNeo-2.5-7B | 7B | no disponible | no disponible | 20/30 | 13/30 | 1/10 |

Para LYNX ALPHA, el único comparable documentado es su propio modelo base en CyberMetric-2000 (89,6 % frente a 90,8 % en fp16). No hay comparativa publicada con otros modelos ofensivos en la información disponible.

## Limitaciones y advertencias

- Son modelos de uso dual: la generación de payloads y exploits debe limitarse a engagements con alcance escrito (red team, CTF, investigación de malware en laboratorio aislado, ingeniería de detección). El autor lo indica expresamente en ambas tarjetas.
- Solo soportan inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación en atribución de familias y en mapeo ATT&CK: los resultados son sobre 30 ítems por tarea, una muestra pequeña que no garantiza generalización a familias o muestras fuera de distribución.
- La mejora de LYNX ALPHA sobre su base en CyberMetric-2000 no es estadísticamente significativa (p = 0,60), por lo que no debe presentarse como una capacidad diferencial.
- Las puntuaciones de VELIX en autoría de payload (7/10) implican un 30 % de fallos; no es un modelo fiable para generación autónoma de exploits sin revisión humana.
- No se documenta longitud de contexto, por lo que no se puede asumir ventana larga para análisis de binarios o informes extensos.
- El repositorio alphalabz/alphalabz tiene 0 descargas y 0 likes y un tamaño de 0.0 GB: es una tarjeta índice, no contiene pesos; los pesos están en los repos VELIX-ALPHA, VELIX-ALPHA-GGUF, LYNX-ALPHA y LYNX-ALPHA-GGUF.
- Ausencia de datos sobre sesgos, filtros de seguridad y comportamiento fuera de dominio.

## Enlaces

- Repositorio índice: https://huggingface.co/alphalabz/alphalabz
- VELIX ALPHA: https://huggingface.co/alphalabz/VELIX-ALPHA
- VELIX ALPHA GGUF: https://huggingface.co/alphalabz/VELIX-ALPHA-GGUF
- LYNX ALPHA: https://huggingface.co/alphalabz/LYNX-ALPHA
- LYNX ALPHA GGUF: https://huggingface.co/alphalabz/LYNX-ALPHA-GGUF
- Dataset aws-iam-escalation-paths: https://huggingface.co/datasets/alphalabz/aws-iam-escalation-paths
- Dataset windows-sigma-detection-bench: https://huggingface.co/datasets/alphalabz/windows-sigma-detection-bench
