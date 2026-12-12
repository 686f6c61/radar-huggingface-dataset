# aarochu/halo-ci-diagnosis-qwen3-4b

## Resumen

Halo CI Diagnosis es un ajuste fino del modelo Qwen3-4B-Instruct-2507 desarrollado por el usuario aarochu, orientado especificamente a la diagnosis automatica de ejecuciones de integracion continua (CI) fallidas. El modelo actua como un agente que lee los logs de build mediante herramientas, identifica la causa raiz del fallo, cita las lineas de log que la evidencian y declara su nivel de confianza en el diagnostico. Se trata de un modelo de 4.022 millones de parametros con licencia Apache 2.0, entrenado mediante aprendizaje por refuerzo online con el algoritmo GRPO.

La relevancia de este modelo radica en su especializacion: partiendo de un modelo base generalista de 4B, consigue superar en la tarea concreta de diagnosis de CI a modelos mucho mayores como Qwen3-235B-A22B o Gemma 4 26B-A4B, segun los resultados reportados por el autor. Esto lo convierte en un ejemplo de como el ajuste fino con RL sobre tareas acotadas puede ofrecer rendimiento competitivo con un coste de inferencia muy inferior.

El modelo fue creado el 9 de diciembre de 2026 y cuenta con 35 descargas y 2 likes en Hugging Face. El repositorio ocupa 8,1 GB en formato safetensors. La informacion publica sobre idiomas soportados no esta disponible en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.022 millones de parametros. Sobre esa base se aplica un ajuste fino con aprendizaje por refuerzo online mediante GRPO (Group Relative Policy Optimization), en el marco que el autor denomina Halo. El entrenamiento se ejecuto durante 50 de 100 pasos previstos, con tasa de aprendizaje 1e-6, coeficiente KL beta de 0.04, 8 generaciones por prompt, hasta 12 turnos de uso de herramientas, semilla 42 y 2 GPU H200.

La funcion de recompensa es compuesta y evaluada por un grader basado en LLM: 0,1 por formato de respuesta, 0,4 por acertar la causa raiz, 0,3 por evidencia aceptada y 0,1 por calibracion de la confianza. El autor reporta una correccion importante: una version anterior de la model card indicaba un 0% de evidencia aceptada, pero se trataba de un bug del grader (usaba `str.splitlines()`, que rompe con los retornos de carro de las barras de progreso y mostraba extractos erroneos). Los numeros actuales re-evaluan las mismas respuestas guardadas con el grader corregido. Dado que el entrenamiento uso el grader defectuoso, la parte de evidencia de la recompensa estuvo mayormente rota durante el entrenamiento. Un segundo entrenamiento con semilla 1 y paso 100 alcanzo 0,758-0,792, lo que confirma que la mejora sobre el modelo base se replica.

## Capacidades

- Diagnosis de fallos de CI: lee logs de build mediante herramientas y determina la causa raiz del fallo.
- Citacion de evidencia: identifica y cita las lineas concretas del log que demuestran el diagnostico.
- Calibracion de confianza: declara un nivel de confianza asociado al diagnostico emitido.
- Uso de herramientas (tool calling): el agente interactua con herramientas para leer y explorar logs en hasta 12 turnos.
- Razonamiento multi-paso: encadena lecturas de log y razonamiento hasta emitir el diagnostico final.
- Generacion de texto y razonamiento general heredados del modelo base Qwen3-4B-Instruct-2507.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: la model card no menciona etiquetas think para este ajuste.

## Casos de uso

- Triaje automatico de pipelines CI/CD: el modelo se integra como paso posterior a un fallo de build para leer el log y devolver la causa raiz con evidencia, reduciendo el tiempo de diagnostico manual del equipo de desarrollo.
- Asistente en pull requests: al fallar los checks de CI, el agente publica un comentario con la causa probable y las lineas de log relevantes, acelerando la revision.
- Enrutamiento de incidencias: la causa raiz y la confianza declarada permiten clasificar automaticamente el fallo (dependencia, test, compilacion, infraestructura) y asignarlo al equipo correspondiente.
- Analisis de logs en produccion de builds: dado que el modelo usa herramientas para leer logs por turnos, puede explorar logs extensos sin necesidad de cargarlos completos en el contexto.
- Reduccion de falsos positivos en alertas: la exigencia de citar evidencia verificable y declarar confianza permite filtrar diagnosticos poco fiables antes de escalar.
- Base para ajuste fino adicional: al ser un modelo de 4B con licencia Apache 2.0, sirve como punto de partida para especializar la diagnosis en otros dominios de logs (despliegues, tests de integracion, infraestructura).
- Evaluacion de agentes con herramientas: util como caso de referencia para medir tecnicas de RL con recompensa compuesta en tareas de diagnosis.

## Benchmarks y rendimiento

Resultados en 13 casos no vistos x 4 intentos, con juez binario. Un aprobado requiere acertar la causa raiz y citar lineas de log que la evidencien.

| Modelo | Recompensa media | Aprobado completo | Causa correcta | Evidencia aceptada |
|---|---|---|---|---|
| Base Qwen3-4B | 0.304 | 25% | 29% | 44% |
| **Este modelo** | **0.790** | **77%** | 78% | 96% |
| Qwen3-235B-A22B | 0.773 | 75% | 76% | 100% |
| Gemma 4 26B-A4B | 0.610 | 60% | 82% | 100% |
| gpt-oss-20b | 0.492 | 48% | 81% | 97% |
| Mistral Small 3.2 24B | 0.375 | 33% | 54% | 86% |

El autor indica que un segundo entrenamiento (semilla 1, paso 100) alcanzo 0,758-0,792, y que las variantes de recompensa binaria y descompuesta acaban siendo aproximadamente equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 8 GB solo para pesos; en cuantizacion de 8 bits, unos 4-5 GB; en 4 bits, unos 2,5-3 GB (estimaciones a partir de los 4.022 millones de parametros; el autor no publica cifras de VRAM).
- GPU recomendadas: el entrenamiento se realizo en 2 x H200. Para inferencia, una GPU con 16 GB o mas (RTX 4090, A100, H100) permite ejecutar el modelo en bf16 con margen para el contexto.
- Cabe en GPU consumer: si, en tarjetas con 8-16 GB de VRAM segun la cuantizacion (por ejemplo, RTX 3060 12 GB en 8 bits o 4 bits, RTX 4090 en bf16).
- Opciones de despliegue: vLLM y TGI para servido en bf16; llama.cpp u Ollama si se generan cuantizaciones GGUF (no publicadas por el autor, habria que convertirlas). El uso de herramientas requiere un orquestador que gestione los turnos de tool calling.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recompensa media (tarea CI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Halo CI Diagnosis) | 4.022 M | no disponible | 0.790 | Apache 2.0 | Hugging Face |
| Base Qwen3-4B-Instruct-2507 | 4.022 M | no disponible | 0.304 | Apache 2.0 | Hugging Face |
| Qwen3-235B-A22B | 235B (MoE) | no disponible | 0.773 | no disponible | Hugging Face |
| Gemma 4 26B-A4B | 26B (MoE, 4B activos) | no disponible | 0.610 | no disponible | Hugging Face |
| gpt-oss-20b | 20B | no disponible | 0.492 | no disponible | Hugging Face |
| Mistral Small 3.2 24B | 24B | no disponible | 0.375 | no disponible | Hugging Face |

La comparativa se limita a los datos de la tarea de diagnosis de CI reportados por el autor; no se dispone de resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este ajuste.

## Limitaciones y advertencias

- El ajuste esta especializado en diagnosis de fallos de CI; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- El entrenamiento se detuvo en el paso 50 de 100, por lo que el modelo puede no haber convergido completamente.
- El grader usado durante el entrenamiento tenia un bug que afecto a la recompensa de evidencia; aunque los resultados se re-evaluaron con el grader corregido, el proceso de entrenamiento no fue optimo en esa componente.
- La evaluacion se basa en solo 13 casos no vistos x 4 intentos; el tamano muestral es reducido y los intervalos de confianza son amplios.
- Riesgo de alucinacion: el modelo puede citar lineas de log inexistentes o atribuir causas raiz incorrectas, especialmente en logs con formatos no vistos durante el entrenamiento.
- La calibracion de confianza depende de la recompensa de calibracion (peso 0.1) y no esta validada de forma independiente.
- Idiomas soportados no especificados; el modelo base Qwen3 es multilingue, pero el ajuste se entreno presumiblemente con logs en ingles.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- No se publican cuantizaciones oficiales ni datos de contexto maximo para este ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aarochu/halo-ci-diagnosis-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
