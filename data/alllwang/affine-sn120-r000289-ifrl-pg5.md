# alllwang/affine-sn120-r000289-ifrl-pg5

## Resumen

affine-sn120-r000289-ifrl-pg5 es un ajuste fino de un modelo base denominado alllwang/affine-sn120-r000289, desarrollado por el usuario alllwang en el contexto de la subred 120 de Bittensor (SN120, "Affine"). El modelo parte de una arquitectura etiquetada como qwen3_5 y se entrena en cinco rondas de GRPO offline aplicadas sobre el modelo base, con LoRA de rango 64 que posteriormente se fusiona en pesos bf16 completos. El objetivo declarado es mejorar la adherencia a instrucciones verificables y el protocolo de envío de soluciones en tareas de ingeniería de software (SWE-bench).

La relevancia de esta ficha es acotada: se trata de un experimento de investigación con 4 descargas y 0 likes en el momento de la consulta, no de un modelo de propósito general. Aun así, publica resultados medidos con un protocolo de evaluación saneado (sin red, sin historial de git posterior al commit base) que arrojan un 68,8 % estricto en SWE-bench Verified, además de mejoras en IFEval e IFBench frente a su modelo base.

El modelo tiene 9.409.813.744 parámetros según los metadatos del Hub, un tamaño de repositorio de 18,8 GB y licencia MIT. No se dispone de información sobre longitud de contexto nativa, idiomas soportados ni cuantizaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3_5 en el Hub; detalles internos no disponibles) |
| Parametros totales | 9.409.813.744 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; las evaluaciones se realizaron con presupuesto de 64K tokens y el agente de SWE-bench con 128K |
| Tipos de cuantizacion | no disponible (solo se publican pesos bf16 fusionados) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16) |
| Plantilla de chat | plantilla de chat MiMo (heredada de r000289) |
| Modelo base | alllwang/affine-sn120-r000289 |
| Metodo de ajuste | GRPO offline, 5 rondas, LoRA rango 64 fusionado en pesos completos |
| Tamano del repositorio | 18,8 GB |

## Arquitectura y entrenamiento

La model card indica que el modelo mantiene "la misma arquitectura, tokenizador y plantilla de chat MiMo" que r000289, sin detallar la arquitectura interna más allá de la etiqueta qwen3_5 del Hub. El entrenamiento consiste en cinco rondas de GRPO offline: las rondas 1 a 4 (pg1 a pg4) se centraron en seguir restricciones verificables usando el conjunto allenai/IF_multi_constraints_upto5, con una ronda adicional de reparación de matemáticas y terminación. La ronda 5, que produce este modelo, parte de pg4 y mezcla tres fuentes de datos: trayectorias propias de mini-swe-agent sobre 190 tareas de SWE-rebench (169 repositorios, ninguno de los 12 repositorios de SWE-bench Verified), con estados de "a punto de enviar" y "tras error de no-tool-call" y recompensa basada en si mini-swe-agent aceptaría el envío; restricciones débiles de instruction following (no_comma, repeat_prompt, letter_frequency, forbidden_words, entre otras) con 6.000 prompts × 4 muestras on-policy; y replay de matemáticas del split de entrenamiento de MATH (niveles 3 a 5) con 2.000 × 4.

La innovación técnica destacable no está en la arquitectura sino en el protocolo de evaluación: el autor elimina de las imágenes de cada tarea todo el historial de git posterior al commit base, borra copias del paquete de la tarea fuera de /testbed y ejecuta los contenedores del agente con red deshabilitada. Esto invalida una medición anterior de 81,0 % obtenida sobre imágenes sin sanear y la sustituye por el 68,8 % estricto. También se realizó un escaneo en vivo de las trayectorias para detectar accesos a red, commits futuros, copias externas de paquetes o manipulación de tests.

## Capacidades

- Generación de texto y razonamiento en modo thinking, con presupuesto de contexto de 64K tokens en las evaluaciones.
- Seguimiento de instrucciones con restricciones verificables: IFEval prompt-strict 84,5 y prompt-loose 87,8; IFBench prompt-strict 49,8 sobre restricciones fuera de distribución.
- Razonamiento matemático: AIME 2026 90,8; HMMT Feb 2025 80,4; HMMT Nov 2025 83,8; BeyondAIME 65,3; MATH-500 98,2.
- Uso de herramientas y agentes: soporta tool calling mediante la plantilla de chat MiMo y se ha entrenado específicamente en el protocolo de envío de mini-swe-agent (primera línea de la salida `COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT`, existencia del fichero de parche y éxito del comando).
- Resolución de tareas de ingeniería de software en entornos de agente: 68,8 % estricto en SWE-bench Verified (344/500) con mini-swe-agent 2.4.6, 128K de contexto, límite de 250 pasos y decodificación con T 0,6 / top_p 0,95 / top_k 20.
- Capacidades multilingües: no disponibles; la model card no documenta idiomas.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Agente de resolución de incidencias en repositorios: el modelo está entrenado para emitir el protocolo de envío de mini-swe-agent y puede integrarse en un pipeline que reciba un issue y un checkout del repositorio, ejecute el agente y entregue un parche. Es adecuado porque el 68,8 % de SWE-bench Verified se ha medido con ese mismo agente y protocolo.
- Evaluación de instruction following en producción: con IFEval prompt-strict de 84,5 y IFBench de 49,8, sirve para tareas donde el prompt impone restricciones verificables (longitud, formato, palabras prohibidas, repeticiones) y se necesita un modelo que las respete de forma medible.
- Automatización de tareas matemáticas de competición: los resultados en AIME 2026 (90,8) y HMMT (80-84) lo hacen utilizable en generación de soluciones paso a paso con verificación posterior, aunque con tasas de corte de contexto del 1,7 % al 9,6 % según el conjunto.
- Reparación de terminación y formato en agentes: la ronda de reparación incluida en pg1-pg4 y el entrenamiento específico sobre estados "tras error de no-tool-call" lo orientan a recuperar trayectorias que fallan por formato; solo 4 de 500 trayectorias terminan en RepeatedFormatError en SWE-bench Verified.
- Investigación sobre GRPO offline con LoRA fusionado: el modelo documenta una receta reproducible (rango 64, cinco rondas, mezcla de datos con recompensas verificables) útil como referencia para experimentos de ajuste por refuerzo sin entorno online.
- Banco de pruebas de protocolos de evaluación anti-fuga: el autor publica el detalle del saneado de imágenes (borrado de historial git, eliminación de copias de paquetes, red deshabilitada, escaneo de trayectorias), lo que convierte al modelo en un caso de estudio para diseñar evaluaciones de agentes sin contaminación.
- Comparación de modelos en la subred 120 de Bittensor: el modelo forma parte de una serie (r000289, pg1 a pg5) con métricas emparejadas, por lo que sirve para analizar el efecto incremental de cada ronda de GRPO sobre instruction following y matemáticas.

## Benchmarks y rendimiento

SWE-bench Verified (mini-swe-agent 2.4.6, 128K de contexto, 250 pasos, T 0,6 / top_p 0,95 / top_k 20, vLLM 0.35, harness 4.1.0, sin red y con historial git saneado):

| Metrica | pg5 |
|---|---|
| Estricto | 344/500 (68,8 %) |
| Laxo (último git diff si falla el protocolo de envío) | 347/500 (69,4 %) |
| Trayectorias con RepeatedFormatError | 4 |

Instruction following (presupuesto de 64K, thinking activado, 4 muestras por prompt, T 0,6):

| Metrica | r000289 | pg4 | pg5 |
|---|---|---|---|
| IFEval prompt-strict | 76,9 | 83,5 | 84,5 (+7,6 ± 1,0 pp vs r289) |
| IFEval prompt-loose | 80,4 | 86,9 | 87,8 |
| IFBench prompt-strict (OOD) | 43,7 | 48,8 | 49,8 (+6,2 ± 1,5 pp vs r289) |

Matematicas (presupuesto de 64K, T 1,0, top_p 0,95, top_k 20, 8 muestras por problema; MATH-500 con 1 muestra):

| Metrica | r000289 | pg4 | pg5 | pg5 − r000289 (emparejado) |
|---|---|---|---|---|
| AIME 2026 | 90,4 | 90,0 | 90,8 | +0,4 ± 3,1 |
| HMMT Feb 2025 | 80,8 | 80,8 | 80,4 | −0,4 ± 2,1 |
| HMMT Nov 2025 | 82,1 | 82,9 | 83,8 | +1,7 ± 2,2 |
| BeyondAIME (100) | 67,5 | 65,9 | 65,3 | −2,3 ± 1,0 |
| Los cuatro conjuntos (190 problemas) | 75,5 | 74,7 | 74,6 | −0,9 ± 0,9 (no significativo) |
| MATH-500 | 98,8 | 99,4 | 98,2 | −0,6 ± 0,6 |

Tasas de corte por agotar los 64K tokens: AIME26 1,7 % (0,4 % en r000289), HMMT Feb 9,6 % (11,7 %), HMMT Nov 6,3 % (5,8 %), BeyondAIME 5,6 % (6,5 %), MATH-500 0,4 % (0,2 %).

Terminal-Bench 2.1 (Claude Code 2.1.126, 89 tareas × 5, timeout de agente de 4 h, 32 CPU y 48 GB por tarea): en curso en el momento de la model card; se advierte que pg4 se midió en 8×H100 y pg5 en 8×H200, por lo que una decodificación más rápida puede reducir la tasa de timeouts y la comparación no es directa.

No se han publicado resultados de benchmarks adicionales en la información disponible, y no se proporcionan comparaciones contra modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 9,41 mil millones de parámetros en bf16, los pesos ocupan aproximadamente 18,8 GB, por lo que la inferencia en bf16 requiere al menos esa cantidad más la caché KV; no se publican cifras de cuantización.
- GPU recomendadas: la model card menciona ejecuciones en 8×H100 (r000289 y pg4) y 8×H200 (pg5) para Terminal-Bench 2.1, y el protocolo de SWE-bench emplea vLLM 0.35 con 128K de contexto.
- Cabe en GPU de consumo: no disponible; el tamaño del repositorio (18,8 GB) supera la VRAM de las GPU de consumo habituales en bf16, y no se publican versiones cuantizadas.
- Opciones de despliegue: vLLM 0.35 está documentado y validado en las evaluaciones. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card solo señala cualitativamente que la decodificación en H200 es más rápida que en H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | IFEval prompt-strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| affine-sn120-r000289-ifrl-pg5 | 9,41 B | 64K en evaluaciones (128K en el agente) | 68,8 % estricto | 84,5 | MIT | Hugging Face (4 descargas) |
| affine-sn120-r000289 (modelo base) | 9,41 B (mismo linaje) | 64K en evaluaciones | no disponible | 76,9 | MIT | Hugging Face |
| affine-sn120-r000289-ifrl-pg4 (ronda previa) | 9,41 B (mismo linaje) | 64K en evaluaciones | no disponible | 83,5 | MIT | Hugging Face |

No se dispone de datos de modelos externos de la misma categoría en la información proporcionada, por lo que no se incluyen comparaciones con alternativas fuera de la serie SN120.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta sesgos ni evaluaciones de seguridad.
- Riesgo de alucinación: no se han publicado mediciones de factualidad ni de alucinación; el modelo está orientado a tareas verificables (restricciones, matemáticas, parches), no a generación abierta fiable.
- Limitaciones de contexto e idioma: la longitud de contexto nativa no se documenta; las evaluaciones usan 64K y el agente de SWE-bench 128K. No hay información sobre idiomas soportados, por lo que el rendimiento fuera del inglés no está caracterizado.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo deriva de alllwang/affine-sn120-r000289 y hereda la plantilla de chat MiMo, cuyos términos no se detallan en la información disponible.
- Caveat de evaluación: el resultado de 68,8 % en SWE-bench Verified es válido únicamente bajo el protocolo saneado (sin red, sin historial git futuro, sin copias externas de paquetes). La cifra anterior de 81,0 % no es válida y está explícitamente retirada por el autor. Cualquier comparación con otros modelos debe comprobar si se midieron con el mismo saneado.
- Caveat de comparación en Terminal-Bench 2.1: los resultados están en curso y pg4 se ejecutó en H100 frente a H200 en pg5, lo que introduce un sesgo por velocidad de decodificación y tasa de timeouts.
- Madurez: 4 descargas y 0 likes en el Hub; no hay pipeline declarado ni idiomas declarados, y la model card no documenta cuantizaciones ni requisitos de hardware. No es un modelo recomendado para producción sin evaluación propia.
- Tasa de corte de contexto: hasta un 9,6 % en HMMT Feb 2025 y un 5,6 % en BeyondAIME con presupuesto de 64K, lo que implica respuestas truncadas en una fracción apreciable de problemas matemáticos difíciles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alllwang/affine-sn120-r000289-ifrl-pg5
- Modelo base: https://huggingface.co/alllwang/affine-sn120-r000289
- Conjunto de datos de restricciones de instruction following citado: allenai/IF_multi_constraints_upto5 (no se proporciona URL en la información disponible)
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
