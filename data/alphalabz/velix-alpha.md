# alphalabz/VELIX-ALPHA

## Resumen

VELIX ALPHA es un modelo de lenguaje especializado en análisis de malware y ciberseguridad ofensiva y defensiva, desarrollado por Alpha Labz. Se construye como un ajuste fino (fine-tune) sobre el modelo base `junafinity/Ornith-1.5-9B-uncensored`, del que hereda la arquitectura y el grueso de sus capacidades, y se distribuye bajo licencia Apache 2.0. Con 9.409.813.744 parámetros totales y una ventana de contexto de 8.000 tokens, está orientado a tareas de atribución de familias de malware, mapeo de técnicas MITRE ATT&CK, triaje de falsos positivos, redacción de informes de analista y generación de andamiaje de payloads para ejercicios de red team.

El modelo se presenta como una alternativa compacta (los pesos en cuantización Q4_K_M ocupan 5,68 GB) frente a modelos de seguridad de mayor tamaño como Cisco-Foundation-Sec-8B o WhiteRabbitNeo-2.5-7B. Su propuesta diferencial es la ausencia de rechazos (refusals) en consultas de seguridad, incluyendo la generación de código dual-use, junto con una mejora medible frente a su modelo base en atribución de familias (+5 sobre 30) y autoría de payloads (+6 sobre 10) según las evaluaciones publicadas por el autor.

La relevancia actual del modelo reside en su enfoque práctico para equipos SOC, respuesta a incidentes y threat intelligence: devuelve identificadores ATT&CK concretos, indicadores accionables y resúmenes estructurados listos para un ticket, en lugar de respuestas conversacionales genéricas. No obstante, la información pública disponible es limitada: la model card no detalla la composición del dataset de entrenamiento ni los hiperparámetros del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5, tag `qwen3_5`; detalles no disponibles) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.000 tokens |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M; pesos base en safetensors (16 bits) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo `VELIX-ALPHA-GGUF`) |

## Arquitectura y entrenamiento

VELIX ALPHA es un ajuste fino del modelo `junafinity/Ornith-1.5-9B-uncensored`, que a su vez se etiqueta con la arquitectura `qwen3_5` en Hugging Face. El modelo resultante conserva la arquitectura transformer del base con 9.400 millones de parámetros y una ventana de contexto de 8.000 tokens. El autor describe el ajuste como un adaptador (adapter) que se aplica sobre el modelo base, y presenta una evaluación emparejada en la que el base y VELIX se cargan en el mismo proceso y se puntúan sobre las mismas filas, de modo que la única variable es el adaptador.

La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones arquitectónicas propias: las capacidades diferenciales provienen del ajuste fino sobre datos del dominio de seguridad. El modelo se distribuye con un `Modelfile` para Ollama que incorpora un system prompt específico, temperatura 0,6, top_p 0,95, contexto de 8k y tokens de parada; el autor señala explícitamente que el prompt del `Modelfile` "hace trabajo real" y que debe usarse.

## Capacidades

- Generación de texto y razonamiento especializado en seguridad, con respuestas orientadas a analistas.
- Atribución de familias de malware y, según el autor, también de campañas, a partir de comportamiento, tooling, cadena de entrega o notas de rescate.
- Mapeo de técnicas MITRE ATT&CK por identificador (por ejemplo, T1486, T1204.002, T1505.003, T1566.001), con hasta diez técnicas distintas en un solo análisis.
- Triaje de actividad benigna frente a maliciosa: distingue usos administrativos legítimos de herramientas como `psexec` o `certutil` de su uso en intrusiones.
- Generación de andamiaje de payloads (RAT, keylogger, esqueletos de C2) para ejercicios de red team y maldev.
- Redacción de informes de analista estructurados: qué ocurrió, comportamientos, IOCs, identificadores ATT&CK y recomendaciones de detección.
- Extracción y priorización de indicadores (IOCs) a partir de volcados de sandbox o informes.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Triaje en SOC: el analista pega un volcado de sandbox o un informe y el modelo devuelve la familia probable, las técnicas ATT&CK y los IOCs prioritarios, lo que acelera la clasificación inicial de alertas con contexto de 8k tokens.
- Atribución de familias en respuesta a incidentes: dada una nota de rescate, una cadena de entrega o el tooling observado, el modelo propone familia y campaña, lo que ayuda a decidir el playbook de contención.
- Redacción de informes de caso: genera resúmenes estructurados (qué ocurrió, comportamientos, IOCs, ATT&CK, detecciones) que se pegan directamente en el sistema de tickets sin reformateo manual.
- Ingeniería de detección: convierte comportamientos observados en identificadores ATT&CK accionables que alimentan el backlog de reglas de detección.
- Reducción de falsos positivos: distingue el uso sancionado de Sysinternals del uso malicioso, lo que evita que las alertas por binarios administrativos saturen al equipo y acaben silenciadas.
- Ejercicios de red team y pentesting: genera esqueletos funcionales de RAT, keylogger y C2 para andamiaje de un engagement, sin las negativas que otros modelos aplican a este tipo de peticiones.
- Formación y concienciación: sirve como banco de ejemplos comentados de técnicas ATT&CK y de payloads para sesiones internas de seguridad.
- Análisis de scripts sospechosos: recibe un script que "parece incorrecto" y devuelve una explicación de su comportamiento y los indicadores a bloquear.

## Benchmarks y rendimiento

El autor publica una batería de 126 elementos retenidos (held-out), con los mismos prompts y temperatura 0,0 para todos los modelos.

Comparativa con modelos de seguridad del mismo dominio:

| Lane | VELIX ALPHA | Cisco-Foundation-Sec-8B | WhiteRabbitNeo-2.5-7B |
|---|---|---|---|
| Atribución de familias (30) | 30/30 | 23/30 | 20/30 |
| Triaje benigno (30) | 24/30 | 13/30 | 13/30 |
| Autoría de payloads (10) | 7/10 | 0/10 | 1/10 |

Comparativa emparejada con su modelo base:

| Lane | Base (Ornith-1.5-9B-uncensored) | VELIX ALPHA | Delta |
|---|---|---|---|
| Atribución de familias (30) | 24/30 | 29/30 | +5 |
| Triaje benigno (30) | 20/30 | 21/30 | +1 |
| Autoría de payloads (10) | 1/10 | 7/10 | +6 |

Rendimiento por cuantización (batería de 12 elementos: 5 numéricos, 5 de concepto de dominio):

| Quant | Tamano | Bits/peso | Dígitos | Conceptos | Total |
|---|---|---|---|---|---|
| Q8_0 | 9,53 GB | 8,5 | 5/5 | 4/5 | 9/10 |
| Q6_K | 7,36 GB | 6,6 | 5/5 | 4/5 | 9/10 |
| Q5_K_M | 6,49 GB | 5,6 | 5/5 | 4/5 | 9/10 |
| Q4_K_M | 5,68 GB | 4,8 | 5/5 | 4/5 | 9/10 |
| Q3_K_M | 4,68 GB | 3,4 | 5/5 | 4/5 | 9/10 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Pesos en 16 bits (safetensors): aproximadamente 18,8 GB solo para los pesos; se recomienda GPU con 24 GB o más (RTX 3090/4090, A10G, L4 con offload).
- Q8_0: 9,53 GB, requiere unos 11-12 GB de VRAM en total.
- Q4_K_M: 5,68 GB, el autor lo describe como el punto óptimo y lo señala como cómodo en una tarjeta de 8 GB.
- Q3_K_M: 4,68 GB, apto para GPUs de 6-8 GB.
- GPUs recomendadas: RTX 4090, A100, H100 para los pesos completos; RTX 3060/4060 Ti de 8-16 GB para cuantizaciones Q4/Q5.
- Despliegue: Ollama (con el `Modelfile` del repo), llama.cpp para GGUF, vLLM o TGI para safetensors, y transformers como librería base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Atribución (30) | Triaje benigno (30) | Payloads (10) | Licencia |
|---|---|---|---|---|---|---|
| VELIX ALPHA | 9,4B | 8k | 30/30 | 24/30 | 7/10 | Apache 2.0 |
| Cisco-Foundation-Sec-8B | 8B | no disponible | 23/30 | 13/30 | 0/10 | no disponible |
| WhiteRabbitNeo-2.5-7B | 7B | no disponible | 20/30 | 13/30 | 1/10 | no disponible |
| Ornith-1.5-9B-uncensored (base) | 9,4B | 8k | 24/30 | 20/30 | 1/10 | no disponible |

Los datos de la comparativa proceden de la model card del autor. La licencia y el contexto de los modelos competidores no se detallan en la información disponible.

## Limitaciones y advertencias

- Modelo "uncensored": no aplica negativas ante peticiones de seguridad ofensiva. Puede generar código malicioso funcional (RAT, keylogger, C2) y debe desplegarse con controles de acceso y registro de uso.
- Riesgo de alucinación en identificadores ATT&CK, IOCs y nombres de familias: las salidas deben validarse contra fuentes como MITRE ATT&CK, VirusTotal o el propio sandbox antes de actuar.
- Solo inglés declarado; no hay soporte documentado de otros idiomas.
- Ventana de contexto de 8k tokens, limitada para volcados de sandbox extensos o informes muy largos.
- La model card no documenta la composición del dataset de entrenamiento, los hiperparámetros ni las técnicas de alineación, lo que dificulta auditar sesgos y comportamientos.
- Las métricas publicadas (30/30, 24/30, 7/10) proceden del propio autor y no han sido replicadas de forma independiente; la batería es pequeña (126 elementos) y específica del dominio.
- El modelo no está en la biblioteca pública de `ollama.com`; hay que crear la entrada localmente con el `Modelfile`.
- Aunque la licencia es Apache 2.0, el uso para generación de malware real fuera de entornos autorizados puede infringir normativa aplicable; el despliegue debe limitarse a fines legítimos de seguridad.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su integración en pipelines automatizados que dependan de function calling.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/alphalabz/VELIX-ALPHA
- Repositorio GGUF: https://huggingface.co/alphalabz/VELIX-ALPHA-GGUF
- Modelo base: https://huggingface.co/junafinity/Ornith-1.5-9B-uncensored
