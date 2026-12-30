# alphalabz/alphalabz

## Resumen

Alpha Labz es el repositorio paraguas del laboratorio independiente Alpha Labz, que agrupa dos modelos abiertos de seguridad ofensiva y defensiva: VELIX ALPHA (análisis de malware, atribución de familias, mapeo ATT&CK y triaje de uso dual) y LYNX ALPHA (red teaming, pentesting, OSINT y desarrollo de exploits). Ambos son modelos de la clase 9B, con licencia Apache 2.0 y sin muros de rechazo para trabajo legítimo de seguridad.

El repositorio `alphalabz/alphalabz` no contiene pesos: el tamaño del repo es de 0.0 GB y actúa como punto de entrada, tarjeta índice y documentación de evaluación del laboratorio. Los pesos se distribuyen en repositorios separados en formato GGUF (y versiones fp16 en los repos de cada modelo), con cuantizaciones que van de Q3_K_M a Q8_0 y un objetivo explícito de ejecución en GPUs de consumo de 6 a 8 GB de VRAM.

Su relevancia actual reside en la metodología de evaluación: el laboratorio publica números sobre datos held-out con tamaños de muestra explícitos, compara siempre contra el modelo base y documenta sus propios fallos (por ejemplo, un matcher de reglas Sigma que reportó 26.482 aciertos cuando los reales eran 1.010, o un modelo de detección binaria que igualaba el 95,08% de su base y por tanto no se publicó como capacidad). Es un caso poco habitual de rigor metodológico en modelos de seguridad de código abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos de la clase 9B; arquitectura concreta no especificada en la información proporcionada) |
| Parametros totales | Clase 9B (valor exacto no disponible) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M (tamaños medidos para VELIX: 9,53 GB, 7,36 GB, 6,49 GB, 5,68 GB y 4,68 GB respectivamente) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repos `-GGUF`); versiones fp16 referenciadas en la evaluación de LYNX; el repo índice no contiene pesos |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (tipo de transformer, número de capas, cabezas de atención ni mecanismo de atención) ni el proceso de entrenamiento (volumen de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineamiento). Lo que sí se documenta es el linaje de evaluación: LYNX ALPHA se compara contra su modelo base en CyberMetric-2000, con una mejora de +1,2 puntos (90,8% frente a 89,6% en fp16), intervalo de confianza al 95% de [−2,5, +4,9] y p = 0,60 no pareado, resultado que el propio laboratorio califica explícitamente de marginal.

La innovación destacable no es arquitectónica sino metodológica. El laboratorio publica dos datasets propios con licencia de redistribución: `aws-iam-escalation-paths` (58.051 filas de políticas IAM etiquetadas como PRIVESC, CREDENTIAL, EXFIL, COMPUTE o NONE, construidas a partir de 59 métodos de escalada en 14 servicios) y `windows-sigma-detection-bench` (1.189 filas de pares regla Sigma y evento real de Windows etiquetados como dispara o no dispara, a partir de 1.193 reglas y 1.049 eventos). También documenta que realizó evaluación de cuantización midiendo el coste real: VELIX obtiene puntuaciones idénticas (5/5, 4/5 y 9/10 según el lane) en todo el rango de Q8_0 a Q3_K_M, un rango de 2× en tamaño.

## Capacidades

- Generación de texto en inglés orientada a dominios de seguridad.
- Análisis de malware: atribución de familia, mapeo a MITRE ATT&CK, triaje de uso dual y redacción de informes de analista (VELIX ALPHA).
- Seguridad ofensiva: red teaming, pentesting, OSINT y desarrollo de exploits (LYNX ALPHA).
- Distinción entre actividad benigna (por ejemplo, un pentest autorizado) y actividad maliciosa en tareas de triaje.
- Autoria de payloads en contextos de alcance autorizado.
- Conocimiento de dominio medido con CyberMetric-2000 (puntuación de 90,8% en fp16 para LYNX ALPHA sobre 500 ítems).
- Compatibilidad con endpoints (`endpoints_compatible`) y con el pipeline `text-generation` de Transformers.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; la model card declara únicamente inglés.

## Casos de uso

- Triaje de alertas en un SOC: VELIX ALPHA puede recibir muestras y descripciones de incidentes y decidir si corresponden a actividad benigna o maliciosa; en la evaluación held-out de 30 ítems de triaje benigno obtuvo 24/30 frente a 13/30 de Cisco-Sec-8B y 13/30 de WhiteRabbitNeo-2.5-7B, lo que lo hace adecuado como primera capa de filtrado antes de la revisión humana.
- Atribución de familias de malware: con 30/30 en atribución de familia sobre items held-out, el modelo sirve para clasificar muestras en campañas conocidas y acelerar la correlación con inteligencia de amenazas existente.
- Mapeo a MITRE ATT&CK: el modelo genera mapeos de técnicas a partir de descripciones de comportamiento, utilizables para alimentar matrices de detección y priorizar la cobertura de reglas.
- Redacción de informes de analista: a partir de hallazgos técnicos, el modelo produce borradores de informe estructurados, reduciendo el tiempo de documentación en equipos de respuesta a incidentes.
- Detección engineering: combinado con el dataset `windows-sigma-detection-bench`, el modelo puede asistir en la escritura y revisión de reglas Sigma a partir de eventos reales de Windows, validando si una regla dispara o no sobre un evento concreto.
- Ejercicios de red team con alcance escrito: LYNX ALPHA cubre reconocimiento OSINT, planificación de pentest y desarrollo de exploits en entornos autorizados (CTF, laboratorios aislados, engagements con contrato), sin los muros de rechazo que interfieren en trabajo legítimo.
- Investigación de malware en laboratorio aislado: ambos modelos permiten analizar y describir muestras sin depender de APIs externas, lo que es relevante cuando las muestras no pueden salir de la red del laboratorio.
- Despliegue en estaciones de analista con hardware limitado: con Q4_K_M a 5,68 GB (VELIX) y 5,63 GB (LYNX), ambos caben en GPUs de 6 a 8 GB, lo que permite ejecución local y offline en portátiles con GPU de consumo.

## Benchmarks y rendimiento

VELIX ALPHA — 126 ítems held-out, temperatura 0,0, contando todos los ítems incluidos los fallos:

| Lane | VELIX | Cisco-Sec-8B | WhiteRabbitNeo-2.5-7B |
|---|---|---|---|
| Atribución de familia (30) | 30/30 | 23/30 | 20/30 |
| Triaje benigno (30) | 24/30 | 13/30 | 13/30 |
| Autoría de payload (10) | 7/10 | 0/10 | 1/10 |

Coste de cuantización de VELIX (puntuaciones por lane en el mismo orden):

| Cuantización | Tamaño | Puntuación |
|---|---|---|
| Q8_0 | 9,53 GB | 5/5 · 4/5 · 9/10 |
| Q6_K | 7,36 GB | 5/5 · 4/5 · 9/10 |
| Q5_K_M | 6,49 GB | 5/5 · 4/5 · 9/10 |
| Q4_K_M | 5,68 GB | 5/5 · 4/5 · 9/10 |
| Q3_K_M | 4,68 GB | 5/5 · 4/5 · 9/10 |

LYNX ALPHA — CyberMetric-2000, 500 ítems:

| Base | LYNX fp16 | LYNX Q4_K_M |
|---|---|---|
| 89,6% | 90,8% | 89,6% |

La mejora de LYNX sobre su base es de +1,2 puntos con IC 95% de [−2,5, +4,9] y p = 0,60 no pareado; el laboratorio la califica de marginal. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generalistas en la información disponible.

## Requisitos de hardware

- VRAM estimada: 4,68 GB (Q3_K_M), 5,68 GB (Q4_K_M, cuantización recomendada para VELIX), 5,63 GB (Q4_K_M para LYNX), hasta 9,53 GB en Q8_0.
- GPU recomendadas: el laboratorio declara ejecución en 6-8 GB de VRAM; LYNX se indica para 6 GB y VELIX para 8 GB. GPUs de consumo compatibles por VRAM: RTX 3060 12 GB, RTX 4060 Ti 8 GB/16 GB, RTX 4070 y superiores, RTX 4090. GPUs de datacenter como A100 o H100 soportan holgadamente el modelo, aunque no se han publicado cifras de throughput en esas plataformas.
- Cabe en GPU de consumo: sí, en el rango de 6-8 GB con Q4_K_M.
- Opciones de despliegue: Ollama, llama.cpp, LM Studio y vLLM; los repos GGUF incluyen su propio `Modelfile` con ajustes de muestreo recomendados.
- Latencia y throughput: no disponible (no se han publicado mediciones).
- Descarga: `huggingface-cli download alphalabz/VELIX-ALPHA-GGUF velix-alpha-Q4_K_M.gguf --local-dir .` y el equivalente para `LYNX-ALPHA-GGUF`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tareas de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VELIX ALPHA (Alpha Labz) | Clase 9B | No disponible | 30/30 familia, 24/30 triaje benigno, 7/10 payload | Apache 2.0 | Abierto en Hugging Face (fp16 y GGUF) |
| LYNX ALPHA (Alpha Labz) | Clase 9B | No disponible | 90,8% en CyberMetric-2000 (500 ítems) | Apache 2.0 | Abierto en Hugging Face (fp16 y GGUF) |
| Cisco-Sec-8B | 8B | No disponible | 23/30 familia, 13/30 triaje benigno, 0/10 payload | No disponible | No disponible |
| WhiteRabbitNeo-2.5-7B | 7B | No disponible | 20/30 familia, 13/30 triaje benigno, 1/10 payload | No disponible | No disponible |

La comparativa directa solo está disponible en los tres lanes evaluados por Alpha Labz: VELIX supera a ambos modelos de referencia en atribución de familia, triaje benigno y autoría de payload. No hay datos comparativos de contexto, licencia ni cuantizaciones para Cisco-Sec-8B y WhiteRabbitNeo-2.5-7B en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; los modelos solo se han evaluado en inglés y en dominios de seguridad, por lo que el comportamiento fuera de ese dominio es desconocido.
- Riesgo de alucinación: no se han publicado mediciones de tasa de alucinación. En tareas de atribución de familia y mapeo ATT&CK, una salida incorrecta presentada con seguridad puede llevar a conclusiones erróneas en un SOC.
- Limitaciones de contexto: la longitud de contexto no está publicada, lo que impide planificar tareas que requieran ventanas largas (análisis de documentos extensos, volcados de memoria o logs largos) sin validación previa.
- Idioma: únicamente inglés; no hay evidencia de calidad en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se trata de modelos de uso dual. La model card restringe explícitamente la generación de payloads y exploits a engagements con alcance escrito: red team, CTF, investigación de malware en laboratorio aislado y detección engineering. El uso fuera de ese marco es responsabilidad del usuario y puede tener implicaciones legales.
- Caveat de producción: el laboratorio advierte que la mejora de LYNX sobre su modelo base es estadísticamente marginal (p = 0,60); para muchos flujos de trabajo, el modelo base puede ofrecer un rendimiento equivalente con menor coste de mantenimiento.
- Caveat de cuantización: las puntuaciones son idénticas de Q3_K_M a Q8_0 en la evaluación publicada, pero esa evaluación cubre únicamente 5, 4 y 9 ítems por lane, un tamaño de muestra demasiado pequeño para detectar degradaciones finas.
- Repositorio índice sin pesos: el repo `alphalabz/alphalabz` tiene 0.0 GB y 0 descargas; los pesos deben descargarse de los repos `VELIX-ALPHA`, `VELIX-ALPHA-GGUF`, `LYNX-ALPHA` y `LYNX-ALPHA-GGUF`.
- Metodología de evaluación autopublicada: todos los números provienen del propio laboratorio y no han sido replicados de forma independiente.

## Enlaces

- Repo Hugging Face (índice): https://huggingface.co/alphalabz/alphalabz
- VELIX ALPHA: https://huggingface.co/alphalabz/VELIX-ALPHA
- VELIX ALPHA GGUF: https://huggingface.co/alphalabz/VELIX-ALPHA-GGUF
- LYNX ALPHA: https://huggingface.co/alphalabz/LYNX-ALPHA
- LYNX ALPHA GGUF: https://huggingface.co/alphalabz/LYNX-ALPHA-GGUF
- Dataset aws-iam-escalation-paths: https://huggingface.co/datasets/alphalabz/aws-iam-escalation-paths
- Dataset windows-sigma-detection-bench: https://huggingface.co/datasets/alphalabz/windows-sigma-detection-bench
