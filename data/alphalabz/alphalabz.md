# alphalabz/alphalabz

## Resumen

Alpha Labz es el repositorio paraguas (model card agregada) de un laboratorio independiente de investigación en seguridad que publica modelos de pesos abiertos orientados a ciberseguridad: análisis de malware, atribución de familias, mapeo a MITRE ATT&CK, ingeniería de detección y seguridad ofensiva (red teaming, pentesting, OSINT). El repositorio en sí no contiene pesos de un modelo único: agrupa la línea de dos modelos de clase 9B, VELIX ALPHA y LYNX ALPHA, ambos bajo licencia Apache 2.0 y distribuidos también en formato GGUF.

La propuesta del laboratorio es explícita: modelos pequeños que quepan en hardware de consumo (6-8 GB de VRAM en cuantización Q4_K_M) y que vengan acompañados de evaluaciones reproducibles sobre datos retenidos, con tamaños de muestra declarados y comparación contra el modelo base. La model card insiste en dos principios metodológicos: ejecutar las evaluaciones antes de escribir la ficha y no reclamar una mejora si el modelo base obtiene la misma puntuación.

Es relevante ahora porque cubre un nicho poco servido por modelos generalistas: tareas de seguridad de doble uso donde los modelos alineados convencionales rechazan trabajo legítimo (análisis de muestras, redacción de reglas Sigma, desarrollo de exploits en un alcance autorizado). La información disponible sobre arquitectura interna, número exacto de parámetros y datos de entrenamiento es limitada; se detalla a continuación lo que la model card declara y se marca como no disponible lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no especifica la arquitectura base; se describe como "clase 9B") |
| Parametros totales | "clase 9B" (cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (9,53 GB), Q6_K (7,36 GB), Q5_K_M (6,49 GB), Q4_K_M (5,68 GB), Q3_K_M (4,68 GB) para VELIX ALPHA; Q4_K_M de 5,63 GB para LYNX ALPHA |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorios transformers) y GGUF (repositorios -GGUF con Modelfile) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura del transformer subyacente, el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Lo que sí declara es el enfoque de evaluación: todas las cifras publicadas se produjeron sobre datos retenidos (held-out), con temperatura 0.0 para VELIX ALPHA y contabilizando todos los ítems, incluidos los fallos. En LYNX ALPHA se reporta CyberMetric-2000 sobre 500 ítems con intervalo de confianza del 95% y prueba no pareada.

El laboratorio documenta dos innovaciones metodológicas más que técnicas: un arnés de evaluación propio y la práctica de comparar siempre contra el modelo base. Citan dos casos de fallo detectados antes de publicar: un matcher de reglas Sigma que reportaba 26.482 aciertos cuando el número real era 1.010 (dos errores de parseo, el 96% de los positivos eran falsos), y un modelo de detección binaria que puntuaba 95,08% exactamente igual que su base, lo que llevó a descartar la tarea y reconstruirla con mayor dificultad. No se describen innovaciones de decodificación especulativa, atención lineal ni arquitecturas híbridas.

## Capacidades

- Atribución de familias de malware y mapeo a tácticas y técnicas de MITRE ATT&CK (VELIX ALPHA).
- Triaje de doble uso: distinguir actividad benigna (un pentest autorizado) de una intrusión real.
- Autoría de payloads y redacción de informes de analista en el ámbito de seguridad.
- Ingeniería de detección: generación y validación de reglas Sigma contra eventos de Windows reales.
- Seguridad ofensiva (LYNX ALPHA): red teaming, pentesting, OSINT y desarrollo de exploits en alcance autorizado.
- Respuesta en inglés; no se declara soporte multilingüe.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Triaje de alertas en un SOC: VELIX ALPHA clasifica si una muestra o un comportamiento corresponde a una familia de malware conocida y lo mapea a ATT&CK, lo que permite priorizar alertas antes de la intervención del analista.
- Redacción de reglas Sigma: a partir de un evento de Windows o de una muestra, el modelo propone reglas de detección que luego se validan contra el dataset windows-sigma-detection-bench (1.189 filas, 1.193 reglas y 1.049 eventos).
- Análisis de políticas IAM en AWS: usando el dataset aws-iam-escalation-paths (58.051 filas, 59 métodos de escalada en 14 servicios), el modelo etiqueta políticas como PRIVESC, CREDENTIAL, EXFIL, COMPUTE o NONE para auditorías de permisos.
- Ejercicios de red team con alcance escrito: LYNX ALPHA genera hipótesis de explotación y pasos de pentesting sin el muro de rechazo de los modelos generalistas, adecuado para engagements autorizados y CTF.
- Investigación de malware en laboratorio aislado: VELIX ALPHA produce informes de analista y descripciones de payload para documentar muestras sin salir del entorno controlado.
- Despliegue en estaciones de trabajo de analista: con Q4_K_M (5,68 GB en VELIX, 5,63 GB en LYNX) cabe en GPU de 6-8 GB, lo que permite inferencia local sin enviar datos sensibles a la nube.
- Formación y concienciación: simulación de escenarios ofensivos y defensivos en entornos de práctica con modelos que responden a peticiones de seguridad legítimas.

## Benchmarks y rendimiento

VELIX ALPHA, 126 ítems retenidos, temperatura 0.0, todos los ítems contabilizados:

| Tarea | VELIX ALPHA | Cisco-Sec-8B | WhiteRabbitNeo-2.5-7B |
|---|---|---|---|
| Atribución de familia (30) | 30/30 | 23/30 | 20/30 |
| Triaje benigno (30) | 24/30 | 13/30 | 13/30 |
| Autoría de payload (10) | 7/10 | 0/10 | 1/10 |

Coste de cuantización de VELIX ALPHA (puntuaciones 5/5 · 4/5 · 9/10 idénticas en todos los niveles):

| Q8_0 9,53 GB | Q6_K 7,36 GB | Q5_K_M 6,49 GB | Q4_K_M 5,68 GB | Q3_K_M 4,68 GB |
|---|---|---|---|---|
| 5/5 · 4/5 · 9/10 | 5/5 · 4/5 · 9/10 | 5/5 · 4/5 · 9/10 | 5/5 · 4/5 · 9/10 | 5/5 · 4/5 · 9/10 |

LYNX ALPHA, CyberMetric-2000, 500 ítems:

| Base | LYNX fp16 | LYNX Q4_K_M |
|---|---|---|
| 89,6% | 90,8% | 89,6% |

La mejora de LYNX sobre su base es de +1,2 puntos con IC 95% [−2,5, +4,9] y p = 0,60 no pareado; el propio laboratorio la califica de marginal. No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: 5,63-5,68 GB en Q4_K_M; 4,68 GB en Q3_K_M; hasta 9,53 GB en Q8_0.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para Q4_K_M (el laboratorio declara "runs on 6-8GB VRAM"); para fp16 se requiere bastante más, aunque la cifra exacta no está disponible.
- Cabe en GPU de consumo: sí, en tarjetas de 6 GB (LYNX Q4_K_M) y 8 GB (VELIX Q4_K_M); el laboratorio no nombra modelos concretos como RTX 4090 o A100.
- Opciones de despliegue: Ollama, llama.cpp, LM Studio y vLLM; cada repositorio GGUF incluye su propio Modelfile y ajustes de muestreo recomendados. También es compatible con transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VELIX ALPHA | clase 9B | no disponible | Defensivo: malware, ATT&CK, triaje | Apache 2.0 | HF (safetensors y GGUF) |
| LYNX ALPHA | clase 9B | no disponible | Ofensivo: red team, pentest, OSINT | Apache 2.0 | HF (safetensors y GGUF) |
| Cisco-Sec-8B | 8B | no disponible | Seguridad generalista | no disponible | referenciado en la model card |
| WhiteRabbitNeo-2.5-7B | 7B | no disponible | Seguridad ofensiva/defensiva | no disponible | referenciado en la model card |

En las tres tareas medidas por el laboratorio, VELIX ALPHA supera a Cisco-Sec-8B y a WhiteRabbitNeo-2.5-7B, con la diferencia más marcada en triaje benigno (24/30 frente a 13/30 en ambos) y en autoría de payload (7/10 frente a 0/10 y 1/10). No se dispone de datos de contexto ni de otros benchmarks para una comparación más amplia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; en tareas de seguridad, una atribución de familia o una regla Sigma incorrecta puede generar falsos positivos o falsos negativos en producción.
- Contexto e idioma: solo inglés y longitud de contexto no declarada, lo que limita conversaciones multi-turno largas y el uso en castellano.
- Licencia: Apache 2.0 permite uso comercial, pero el propio laboratorio restringe el uso a "alcance escrito" (red team, CTF, investigación de malware en laboratorio aislado, ingeniería de detección); el cumplimiento de esa restricción es responsabilidad del usuario.
- Doble uso: son modelos de seguridad ofensiva y defensiva; la generación de payloads y exploits debe limitarse a engagements autorizados.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la model card no detalla arquitectura ni datos de entrenamiento, lo que dificulta la auditoría independiente.
- Las cifras de benchmarks son del propio laboratorio, con muestras pequeñas (126 ítems en VELIX, 500 en LYNX) y sin replicación externa conocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alphalabz/alphalabz
- VELIX ALPHA: https://huggingface.co/alphalabz/VELIX-ALPHA
- VELIX ALPHA GGUF: https://huggingface.co/alphalabz/VELIX-ALPHA-GGUF
- LYNX ALPHA: https://huggingface.co/alphalabz/LYNX-ALPHA
- LYNX ALPHA GGUF: https://huggingface.co/alphalabz/LYNX-ALPHA-GGUF
- Dataset aws-iam-escalation-paths: https://huggingface.co/datasets/alphalabz/aws-iam-escalation-paths
- Dataset windows-sigma-detection-bench: https://huggingface.co/datasets/alphalabz/windows-sigma-detection-bench
