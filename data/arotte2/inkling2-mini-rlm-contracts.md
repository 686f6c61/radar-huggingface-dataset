# Arotte2/inkling2-mini-rlm-contracts

## Resumen

Inkling-2-Mini RLM contracts (M3) es un ajuste fino del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario Arotte2 para la competicion White Circle Halo (track ft-inkling). El modelo se ha post-entrenado como agente de modelo de lenguaje recursivo (RLM) especializado en responder preguntas sobre paquetes de contratos largos, desde 8.000 hasta 512.000 tokens, manteniendo cada peticion dentro de una ventana de 8.192 tokens. En lugar de procesar el documento completo de una vez, el modelo lo mantiene en una consola Python y lo lee por partes mediante llamadas a herramientas (busqueda, impresion de extractos) hasta emitir una respuesta final con una cita de apoyo.

El modelo parte de una arquitectura multimodal image-text-to-text con 26.388.646.440 parametros (segun los pesos safetensors), y se distribuye bajo licencia Apache 2.0. La innovacion principal no esta en la arquitectura base sino en el procedimiento de post-entrenamiento: un SFT con trazas RLM rechazadas y dos rondas de GRPO offline, cada una entrenando un adaptador LoRA efimero que se pliega en los pesos en fp32 y se almacena en bf16. El resultado es un modelo que mejora sustancialmente al base en tareas de contratos (media global de 49,0 a 73,1 sobre 1.400 preguntas) y que termina con respuesta final en el 99,5% de las ejecuciones, frente al 68,7% del base.

Es relevante ahora porque aborda un problema practico concreto: el analisis de contratos legales de gran longitud con recursos acotados, usando una ventana pequena y delegacion recursiva en lugar de ventanas de contexto masivas. El modelo esta pensado para el harness de evaluacion de la competicion y su uso general fuera de ese entorno requiere adaptar el bucle de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (modelo base Inkling-2-Mini), post-entrenado como agente RLM |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens por peticion (ventana de trabajo del harness RLM); los documentos de entrada pueden ser de 8k a 512k tokens |
| Tipos de cuantizacion | 8-bit (tag modelopt); no se detallan otras variantes |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre thinkingmachines/Inkling-2-Mini, un modelo multimodal image-text-to-text, y se post-entrena para operar como agente RLM: el documento permanece en una consola Python y el modelo lo consulta mediante llamadas a herramientas (busqueda, impresion de extractos) hasta dar una respuesta final con cita de apoyo. El harness permite ademas que el modelo se invoque a si mismo como lector sobre un extracto, con ventanas de root 2.048, reader 1.024 y answer 2.048 tokens dentro de un contexto total de 8.192.

El entrenamiento consta de tres fases. Primero, un SFT (M1) con trazas RLM muestreadas por rechazo del modelo base sobre tareas sinteticas de contratos: 15.084 filas de turnos mas 2.662 filas de UltraChat para conservar chat general, con lr 1e-4, 2 epocas, checkpoint 120 y semilla 17. Despues, dos rondas de GRPO offline: M1 respondio 550 preguntas 8 veces cada una (542 grupos) con dr_grpo, ventajas z-norm, lr 5e-5, 1 epoca (268 pasos) para producir M2; y M2 respondio 550 preguntas mas dificiles 8 veces (547 grupos) con ventajas centradas en la media y un empuje de 1,5x a la mejor completacion de cada grupo, lr 5e-5, 1 epoca (271 pasos) para producir M3. Cada paso entrena un LoRA nuevo (r 16, alpha 32, solo capas de atencion) que se pliega como W += (alpha/r)·B·A = 2,0·B·A en fp32, se guarda en bf16 y se verifica bit a bit. La recompensa combina la puntuacion de la tarea menos 0,5 por ausencia de respuesta final, menos 0,5 por falso positivo en contrato limpio y menos 0,02 por cada turno raiz por encima de 5.

Los datos de contratos combinan un contrato de consumo generado (que contiene las respuestas) entre documentos distractores de presentaciones SEC EDGAR: 400 filings del 2026-10-01 al 2026-12-08, con 286 EX-10 del espejo ZipLime/sec-8k-events (revision ac9d19a) y 91 EX-4 mas 23 EX-3 descargados de sec.gov. Se excluyeron los filings de evaluacion, sus familias de emisores y casi duplicados, y un guardia de fuga revisa cada fila. El computo total fue de aproximadamente 90 dolares en Modal (unas 7,5 horas de H100 y 6 horas de H200).

## Capacidades

- Generacion de texto y respuesta a preguntas sobre documentos largos de contratos (8k a 512k tokens) mediante lectura por partes con herramientas.
- Razonamiento multi-paso y uso de herramientas: busqueda en el documento y extraccion de extractos a traves de llamadas en una consola Python.
- Auto-invocacion recursiva: el modelo puede llamarse a si mismo como lector sobre un extracto concreto.
- Emision de respuesta final con cita de apoyo obligatoria.
- Modo de razonamiento configurable (low reasoning effort en la evaluacion), con etiquetas think.
- Capacidad multimodal image-text-to-text heredada del modelo base.
- Soporte de tool calling y function calling (tag tool-use).
- Capacidades de chat general conservadas mediante el entrenamiento con UltraChat.
- Funcionamiento en ingles unicamente.

## Casos de uso

- Revision de contratos de consumo: el modelo localiza terminos y clausulas concretas dentro de paquetes de hasta 512k tokens leyendo por partes, lo que permite auditar contratos extensos sin necesidad de una ventana de contexto masiva.
- Extraccion de comisiones y cargos: responde a la tarea R2 (Find all fees) recorriendo el documento con busquedas sucesivas y devolviendo la lista de comisiones con citas.
- Deteccion de riesgos contractuales: la tarea C3 (Find risks) alcanza un F1 de 93,3 en el test bloqueado y 97,0 en el conjunto fresco, adecuada para triaje de clausulas de riesgo en revisiones legales.
- Abstencion controlada: la tarea C1 (Answer or abstain) permite al modelo declinar responder cuando la informacion no esta en el paquete, util para evitar respuestas inventadas en entornos de compliance.
- Comparacion de documentos: la tarea C6 (Compare documents) sirve para contrastar dos contratos o versiones y senalar diferencias, aunque con mayor tasa de falsas acusaciones (9,3 de 92 en test y fresco).
- Analisis de presentaciones SEC (EX-10, EX-4, EX-3): el modelo esta entrenado sobre este tipo de filings, por lo que puede responder preguntas sobre contratos adjuntos a informes 8-K y registros de la SEC.
- Integracion en pipelines de revision documental: al soportar tool calling y operar con una ventana de 8.192 tokens, puede desplegarse en infraestructura modesta comparado con modelos de contexto largo, conectando el bucle RLM a un backend de busqueda sobre el documento.

## Benchmarks y rendimiento

Resultados de la model card, escala 0 a 100, media de 3 semillas (17, 18 y 19), base frente a M3:

| Preguntas de contratos | base | M3 |
|---|---:|---:|
| 1.400 preguntas test + frescas (paquetes 8k-512k): media global | 49,0 | 73,1 |
| Test bloqueado 8k-128k (600): media global | 50,1 | 73,3 |
| Test bloqueado 512k (200): media global | 47,8 | 73,4 |
| Frescas 8k-128k (450): media global | 48,3 | 72,3 |
| Frescas 512k (150): media global | 48,2 | 74,5 |
| Find risks (C3) F1 principal, test bloqueado / frescas | 70,3 / 63,0 | 93,3 / 97,0 |
| Ejecuciones con respuesta final, 1.400 (%) | 68,7 | 99,5 |
| Falsos positivos C3 en contratos limpios, test + frescas (de 92) | 0,7 | 0,0 |
| Falsas acusaciones C6 en contratos limpios, test + frescas (de 92) | 3,3 | 9,3 |

Semilla 17 unicamente, con M2 para comparacion:

| Preguntas de contratos, semilla 17 | base | M2 | M3 |
|---|---:|---:|---:|
| 1.400 preguntas test + frescas: media global | 49,7 | 71,3 | 74,1 |
| Test bloqueado 8k-128k (600): media global | 52,4 | 71,4 | 73,7 |
| Test bloqueado: F1 principal C3 | 65,2 | 94,6 | 91,2 |
| Test bloqueado 512k (200): media global | 48,9 | 70,8 | 75,1 |
| Frescas 8k-128k (450): media global | 46,5 | 70,1 | 72,6 |
| Frescas 512k (150): media global | 49,6 | 75,4 | 79,2 |
| Falsos positivos C3 en limpios, test + frescas | 0/92 | 1/92 | 0/92 |
| Falsas acusaciones C6 en limpios, test + frescas | 4/92 | 7/92 | 9/92 |

Suites publicas (semilla 17):

| Suites publicas (semilla 17) | base | M2 | M3 |
|---|---:|---:|---:|
| GSM8K (300) | 86,0 | 86,7 | 88,7 |
| IFEval (300) | 89,7 | 90,3 | 90 (dato truncado en la model card) |

A semilla 17, la diferencia M3 menos M2 sobre las 1.400 preguntas es de +2,8 puntos, con intervalo bootstrap del 95% sobre paquetes de +0,7 a +4,9; el intervalo cubre solo el muestreo de preguntas, no la variacion entre semillas. M2 no se reevaluo en las semillas 18 y 19.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 26.388.646.440 parametros, en bf16 se requieren del orden de 53 GB solo para pesos, y en 8-bit del orden de 26-27 GB, sin contar cache KV ni el harness RLM.
- GPU recomendadas: la evaluacion se ejecuto con vLLM sobre 1x H100; el entrenamiento uso 1x H100 para muestreo y evaluaciones y 1x H200 para entrenamiento.
- Cabe en GPU de consumo: no disponible; por tamano, una RTX 4090 (24 GB) no cubriria los pesos en bf16 ni en 8-bit con margen para cache, por lo que no es viable sin cuantizacion adicional no documentada.
- Opciones de despliegue: transformers y vLLM estan documentados; llama.cpp, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible; la model card no publica cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en contratos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini RLM contracts (M3) | 26.388.646.440 | 8.192 tokens por peticion; documentos de 8k a 512k | Media global 73,1 sobre 1.400 preguntas; F1 C3 93,3/97,0 | apache-2.0 | Hugging Face (Arotte2/inkling2-mini-rlm-contracts) |
| Inkling-2-Mini (base) | 26.388.646.440 | no disponible | Media global 49,0; F1 C3 70,3/63,0 | no disponible | Hugging Face (thinkingmachines/Inkling-2-Mini) |
| M2 (ronda GRPO 1) | 26.388.646.440 | 8.192 tokens por peticion | Media global 71,3 (semilla 17); F1 C3 94,6 | apache-2.0 (adaptadores) | Hugging Face (Arotte2/inkling2-mini-rlm-contracts-adapters) |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada para una comparativa mas amplia.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se declara cobertura multilingue.
- Mayor tasa de falsas acusaciones en la tarea de comparacion de documentos (C6): 9,3 de 92 en test y frescas, frente a 3,3 del base, y mas falsas acusaciones que el base en todas las semillas (7 a 12 de 92 frente a 2 a 4).
- El rendimiento depende del harness RLM: ventana de 8.192 tokens con root 2.048, reader 1.024 y answer 2.048; fuera de ese bucle de herramientas el comportamiento no esta caracterizado.
- La evaluacion usa un unico muestreo por pregunta, temperatura 0,6 y top-p 0,95; la varianza entre semillas es de hasta 1,8 puntos en la media global, pero el F1 de C3 de un split puede variar mucho mas (55,0 a 74,5 en el base sobre frescas).
- El intervalo bootstrap de +0,7 a +4,9 puntos frente a M2 cubre solo el muestreo de preguntas, no la variacion entre semillas, y M2 no se reevaluo en las semillas 18 y 19.
- Riesgo de alucinacion no cuantificado de forma independiente; la metrica de abstencion (C1) y la exigencia de cita de apoyo mitigan parcialmente el problema, pero no se publican tasas de alucinacion especificas.
- Sesgos conocidos: no disponible; la model card no documenta evaluaciones de sesgo.
- Los datos de entrenamiento incluyen contratos sinteticos y filings SEC reales; el modelo puede no generalizar a otros dominios contractuales fuera de los formatos cubiertos (EX-10, EX-4, EX-3 y contratos de consumo generados).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de terceros (UltraChat con licencia MIT, filings de SEC EDGAR) pueden imponer condiciones adicionales que no se detallan.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de competicion sin validacion externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arotte2/inkling2-mini-rlm-contracts
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptadores: https://huggingface.co/Arotte2/inkling2-mini-rlm-contracts-adapters
- Dataset SFT: https://huggingface.co/datasets/Arotte2/inkling2-mini-rlm-contracts-sft
- Dataset GRPO ronda 1: https://huggingface.co/datasets/Arotte2/inkling2-mini-rlm-contracts-grpo-r1
- Dataset GRPO ronda 2: https://huggingface.co/datasets/Arotte2/inkling2-mini-rlm-contracts-grpo-r2
- Competicion White Circle Halo: https://github.com/whitecircle/halo/tree/competition
- Repositorio Halo: https://github.com/whitecircle/halo
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Espejo SEC 8-K events: https://huggingface.co/datasets/ZipLime/sec-8k-events
- SEC EDGAR: https://www.sec.gov
