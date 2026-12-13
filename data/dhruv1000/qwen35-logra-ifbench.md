# Dhruv1000/qwen35-logra-ifbench

## Resumen

`Dhruv1000/qwen35-logra-ifbench` no es un modelo de lenguaje generativo al uso, sino un repositorio de investigación que combina código, artefactos de evidencia y dos borradores de manuscrito sobre el uso de aprendizaje por refuerzo con verificación (RLVR) y técnicas de *gradient sketching* (LoGRA) aplicadas a modelos Qwen3.5 de la familia pequeña (0.8B, 2B y 4B). El autor, Dhruv1000, parte del modelo base `Qwen/Qwen3.5-0.8B` y publica un adaptador LoRA entrenado con GRPO sobre el dataset `allenai/IF_multi_constraints_upto5`, orientado a mejorar el seguimiento de instrucciones (instruction following) y a auditar la fiabilidad de los verificadores utilizados en ese tipo de entrenamiento.

El interés del repositorio es doble. Por un lado, documenta un intento de RL con recompensas verificables sobre un modelo de menos de mil millones de parámetros, con resultados que el propio autor califica de negativos o no concluyentes en varios frentes. Por otro, publica una auditoría metodológica de los verificadores de IFBench e IFEval, incluyendo 24 fallos reconstruidos de upstream y un análisis de precisión de alarmas. Es, por tanto, material relevante para investigadores interesados en reproducibilidad de RLVR, en evaluación de instruction following y en los límites de los modelos pequeños como generadores de casos de prueba.

Conviene subrayar que los dos manuscritos son borradores no enviados a revisión por pares, sin DOI ni aceptación, y que las etiquetas y oráculos fueron asistidos por IA sin adjudicación humana independiente. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y ocupa 9.0 GB, lo que sugiere que buena parte del peso corresponde a artefactos de evidencia y no solo a los pesos del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.5-0.8B) con adaptador LoRA entrenado mediante GRPO/RLVR; el repositorio incluye además código de gradient sketching (LoGRA) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3.5-0.8B tiene 0.8B (según nomenclatura del autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible explícitamente; el repositorio usa `transformers` y contiene un adaptador LoRA, aunque no se detalla el formato de los ficheros de pesos |

## Arquitectura y entrenamiento

El trabajo se apoya en Qwen3.5-0.8B como modelo base y aplica un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization) dentro de un esquema de RLVR (Reinforcement Learning with Verifiable Rewards). La innovación declarada es LoGRA, una variante que incorpora *gradient sketching* para reducir el coste computacional del entrenamiento por refuerzo. El dataset de entrenamiento es `allenai/IF_multi_constraints_upto5`, compuesto por instrucciones con hasta cinco restricciones verificables, y la evaluación se realiza sobre `allenai/IFBench_test` y `google/IFEval`.

El repositorio documenta hitos M0 a M12 y publica dos manuscritos. El Paper A compara familias de generación de tests con presupuestos igualados de llamadas al verificador sobre paneles de fallos inyectados (RESERVE, Panel S, Panel F), 24 fallos reconstruidos de upstream, precisión de alarmas y sensibilidad de la puntuación de benchmark. El Paper B evalúa Qwen3.5-0.8B, 2B y 4B como generadores de entradas para detectar fallos reales en verificadores de instruction following, con un protocolo congelado y una ejecución confirmatoria sobre 24 fallos retenidos. Los resultados principales indican que el modelo de 4B no supera al mejor baseline convencional (contraste primario +0.029, IC 95% [−0.104, +0.158], margen predeclarado de +0.10 no alcanzado) y que la detección mejora con el tamaño del modelo, pero sin establecer superioridad estadística del enfoque prompt-only.

## Capacidades

- Generación de texto y seguimiento de instrucciones con restricciones múltiples (hasta cinco restricciones verificables por prompt, según el dataset de entrenamiento).
- Entrenamiento y evaluación de RLVR con recompensas verificables mediante GRPO.
- Aplicación de LoRA y de gradient sketching (LoGRA) para reducir el coste del entrenamiento por refuerzo.
- Generación de entradas de prueba (inputs) para auditar verificadores de instruction following.
- Auditoría de benchmarks: comparación de familias de test-generation a presupuestos igualados, precisión de alarmas y sensibilidad de puntuaciones.
- Reproducibilidad: el repositorio incluye índices de reproducción, ledger verificado de coste en GPU y artefactos de evidencia.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Investigación en RLVR con modelos pequeños: el adaptador y el código permiten reproducir el pipeline GRPO + LoRA sobre Qwen3.5-0.8B con el dataset de restricciones de allenai, útil para estudiar la estabilidad del entrenamiento por refuerzo a esa escala.
- Auditoría de verificadores de instruction following: el repositorio proporciona paneles de fallos inyectados y fallos reconstruidos de upstream que se pueden reutilizar para medir la precisión de alarmas de un verificador propio antes de desplegarlo en producción.
- Evaluación de la fiabilidad de benchmarks: los scripts y datos permiten replicar el análisis de sensibilidad de la puntuación de IFBench e IFEval ante fallos del verificador, útil para equipos que publican resultados en esos benchmarks.
- Estudio de gradient sketching en RL: el código de LoGRA sirve como referencia para experimentar con técnicas de compresión de gradiente en entrenamientos por refuerzo con presupuesto limitado de GPU.
- Docencia y formación en metodología experimental: los dos manuscritos y sus índices de evidencia son material para enseñar diseño predeclarado, presupuestos igualados y análisis de resultados negativos.
- Reproducción de resultados negativos: investigadores que quieran verificar la afirmación de que un modelo de 4B prompt-only no supera a un baseline convencional en detección de fallos pueden partir del protocolo congelado y de los artefactos publicados.
- Selección de tamaño de modelo para generación de tests: la tabla de probabilidad de detección por número de llamadas (25, 100, 200, 500) permite decidir si merece la pena usar 0.8B, 2B o 4B en una tarea de auditoría concreta.

## Benchmarks y rendimiento

Los datos publicados en la model card se centran en la probabilidad de detección de fallos retenidos (24 fallos, ejecución confirmatoria, fichero `runs/m12/analysis_heldout.json`):

| Llamadas | 4B G2 | 2B G2 | 0.8B G2 | RD-B2 | RD-B9 | P1 |
|---|---|---|---|---|---|---|
| 25 | 0.250 | 0.267 | 0.233 | 0.406 | 0.358 | 0.217 |
| 100 | 0.442 | 0.433 | 0.325 | 0.533 | 0.506 | 0.290 |
| 200 | 0.517 | 0.483 | 0.400 | 0.577 | 0.583 | 0.308 |
| 500 | 0.642 | 0.542 | 0.433 | 0.613 | 0.646 | 0.319 |

Contraste primario (4B-G2 − RD-B2, N=500): +0.029, IC 95% [−0.104, +0.158]; el margen predeclarado de +0.10 no se alcanza. Contraste 4B − P1: +0.323 [+0.113, +0.531], Holm 0.042. Resultado representativo del Paper A (Panel F, N=500, 190 mutantes, 22 plantillas): B2 0.700, B5 0.846, B6 0.798, B6P 0.923 (B6P usa k× llamadas y no está igualado en presupuesto). Coste real en GPU reportado: aproximadamente 113 segundos de GPU por stream de 500 llamadas con el modelo de 4B.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Para el modelo base de 0.8B en precisión completa se puede estimar un rango de 2 a 4 GB, y para el adaptador LoRA un sobrecoste pequeño; para las variantes de 2B y 4B mencionadas en el Paper B, el rango sería proporcionalmente mayor, pero el repositorio no publica cifras de VRAM.
- GPU recomendadas: no disponibles. El ledger de coste reporta aproximadamente 113 segundos de GPU por stream de 500 llamadas con el modelo de 4B, sin especificar el modelo de GPU empleado.
- Cabe en GPU de consumo: probablemente sí para el modelo de 0.8B en cuantización de 8 o 4 bits, pero el repositorio no lo confirma ni detalla el hardware usado.
- Opciones de despliegue: el repositorio declara `library_name: transformers` y la etiqueta `endpoints_compatible`, por lo que el adaptador se puede cargar con la librería `transformers` y con el stack de Hugging Face Inference Endpoints. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se publica el coste agregado en segundos de GPU por stream de 500 llamadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Dhruv1000/qwen35-logra-ifbench` | Adaptador sobre Qwen3.5-0.8B | No disponible | RLVR con GRPO + LoRA + gradient sketching | Apache 2.0 | Hugging Face, 0 descargas |
| `Qwen/Qwen3.5-0.8B` | 0.8B | No disponible | Modelo base decoder-only | No disponible en la información | Hugging Face |
| Qwen3.5-2B (mencionado en Paper B) | 2B | No disponible | Modelo base decoder-only | No disponible en la información | Uso interno en el estudio |
| Qwen3.5-4B (mencionado en Paper B) | 4B | No disponible | Modelo base decoder-only | No disponible en la información | Uso interno en el estudio |

La comparativa relevante en el propio repositorio no es contra otros modelos, sino contra baselines convencionales de generación de tests (RD-B2, RD-B9, P1) y contra el modelo base sin adaptador. No se dispone de datos de rendimiento de los Qwen3.5-2B y 4B fuera del contexto de este estudio.

## Limitaciones y advertencias

- Los dos manuscritos son borradores no enviados a revisión por pares, sin DOI ni aceptación; no deben citarse como resultados consolidados.
- Las etiquetas, oráculos e interpretaciones de especificación fueron asistidos por IA y no han sido adjudicados por humanos de forma independiente; seis desacuerdos de especificación de oráculo quedan como materia de interpretación.
- El resultado principal del Paper B es negativo: el modelo de 4B prompt-only no establece superioridad sobre el baseline convencional más fuerte (margen predeclarado de +0.10 no alcanzado).
- La detección de fallos depende de la existencia de un padre conocido como correcto; no se cubren escenarios sin referencia fiable.
- Las alarmas sin referencia tienen baja precisión a prevalencias realistas, según el Paper A.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 9.0 GB que incluye artefactos de evidencia; no es un paquete de pesos optimizado para producción.
- No se documentan idiomas soportados, longitud de contexto, cuantizaciones ni formato de pesos, lo que dificulta su uso directo en despliegues.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al tratarse de un adaptador de investigación sobre un modelo de 0.8B, es razonable esperar limitaciones propias de esa escala, pero no hay mediciones publicadas.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero el contenido principal son manuscritos y código de investigación; conviene revisar el fichero `LICENSE_REVIEW.md` del repositorio antes de reutilizar artefactos concretos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dhruv1000/qwen35-logra-ifbench
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/IF_multi_constraints_upto5
- Dataset de evaluación IFBench: https://huggingface.co/datasets/allenai/IFBench_test
- Dataset de evaluación IFEval: https://huggingface.co/datasets/google/IFEval
- Paper A (PDF): https://huggingface.co/Dhruv1000/qwen35-logra-ifbench/blob/main/release/papers/Paper_A_M10/Paper_A.pdf
- Paper B (PDF): https://huggingface.co/Dhruv1000/qwen35-logra-ifbench/blob/main/release/papers/Paper_B_M11_M12/Paper_B.pdf
- Índice de papers: https://huggingface.co/Dhruv1000/qwen35-logra-ifbench/blob/main/docs/index/PAPER_INDEX.md
- Índice de experimentos M8–M12: https://huggingface.co/Dhruv1000/qwen35-logra-ifbench/blob/main/docs/index/EXPERIMENT_INDEX_M8_M12.md
- Índice de reproducción: https://huggingface.co/Dhruv1000/qwen35-logra-ifbench/blob/main/docs/index/REPRODUCTION_INDEX.md
- Informe final M12: https://huggingface.co/Dhruv1000/qwen35-logra-ifbench/blob/main/docs/research/m12/M12_FINAL_REPORT.md
- Ledger verificado de coste en GPU: https://huggingface.co/Dhruv1000/qwen35-logra-ifbench/blob/main/docs/research/m12/VERIFIED_COST_LEDGER_M12.md
- Auditoría de seguridad y privacidad: https://huggingface.co/Dhruv1000/qwen35-logra-ifbench/blob/main/docs/release/SECURITY_PRIVACY_RELEASE_AUDIT.md
- Revisión de licencia: https://huggingface.co/Dhruv1000/qwen35-logra-ifbench/blob/main/docs/release/LICENSE_REVIEW.md
- Historial de investigación (incluye afirmaciones retiradas): https://huggingface.co/Dhruv1000/qwen35-logra-ifbench/blob/main/docs/technical/RESEARCH_HISTORY.md
- README previo al lanzamiento: https://huggingface.co/Dhruv1000/qwen35-logra-ifbench/blob/main/docs/archive/README_pre_release_M5C3.md
- QA final M13: https://huggingface.co/Dhruv1000/qwen35-logra-ifbench/blob/main/docs/reports/M13_FINAL_QA.md
- Verificación en Hugging Face M13: https://huggingface.co/Dhruv1000/qwen35-logra-ifbench/blob/main/docs/reports/M13_HF_VERIFICATION.md
- Cierre final del proyecto M13: https://huggingface.co/Dhruv1000/qwen35-logra-ifbench/blob/main/docs/reports/M13_FINAL_PROJECT_CLOSEOUT.md
