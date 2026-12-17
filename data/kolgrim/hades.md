# Kolgrim/hades

## Resumen

HADES es un modelo de lenguaje de dominio especifico para ciberseguridad desarrollado por Selby Mashiki (usuario Kolgrim en Hugging Face) como proyecto de investigacion independiente. Su rasgo diferencial es que se entrena desde inicializacion aleatoria: tokenizador BPE propio de 16k, arquitectura Transformer propia y corpus propio, sin partir de un modelo preentrenado existente. El objetivo declarado es el analisis de logs de autenticacion y sistema en Linux, la explicacion de vulnerabilidades y la reconstruccion de incidentes con un principio de diseno "evidence-first": separar hechos observados de inferencias y comunicar incertidumbre.

El checkpoint publicado, `hades-small-report-sft5.pt`, tiene 40,5 millones de parametros (d_model 512, 10 capas, 8 cabezas de atencion, contexto de 1024 tokens) y esta afinado con SFT para redactar informes sobre ventanas de logs de autenticacion Linux. El propio autor lo etiqueta como modelo de investigacion temprana, no apto para produccion, y advierte de que no debe usarse como control de seguridad. La ruta fiable hoy es el analizador determinista incluido en el repositorio (`python -m hades.analyze`), que no requiere modelo.

Su relevancia actual es metodologica mas que de rendimiento: documenta de forma reproducible un pipeline completo (tokenizador, arquitectura, corpus, entrenamiento, evaluacion) y publica resultados honestos que muestran la brecha entre logs sinteticos (99,7 % de acierto de veredicto en distribucion) y logs reales de Loghub (81,7 %), con tasas de falsas alarmas del 17,8 % y ataques no detectados del 13,3 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only propio (d_model 512, 10 capas, 8 cabezas) |
| Parametros totales | 40,5 M (checkpoint `hades-small-report-sft5.pt`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; GGUF planificado como objetivo a largo plazo) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`); tokenizador BPE de 16k en `hades/tokenizer/` |

## Arquitectura y entrenamiento

Arquitectura Transformer decoder-only definida en `hades/model/model.py` con la configuracion `configs/small.yaml`: dimension de modelo 512, 10 capas, 8 cabezas de atencion y ventana de contexto de 1024 tokens. El tokenizador es un BPE de 16.000 tokens entrenado especificamente para el proyecto. El modelo base `hades-small-base.pt` se entreno desde inicializacion aleatoria durante 3.815 pasos, con una perdida final de entrenamiento de 2,106. Sobre esa base se aplico un ajuste supervisado (SFT) en cinco rondas para la generacion de informes; el checkpoint evaluado corresponde a la ronda 5 (`sft5`). No se menciona RLHF ni DPO.

El corpus de entrenamiento reside en un repositorio de dataset separado y, segun la model card, la mayor parte de los datos de la etapa de informes es sintetica. La evaluacion se realiza contra el analizador determinista como referencia, con decodificacion greedy y hasta 320 tokens nuevos. El proyecto incluye un analizador deterministico (`analyze/`) que produce informes con hechos citados por numero de linea, inferencias matizadas, limitaciones de lo que el log no puede establecer y acciones defensivas; el modelo se evalua por su capacidad de reproducir ese formato y esas conclusiones. No se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles orientada a informes tecnicos de seguridad.
- Analisis de ventanas de logs de autenticacion Linux: identificacion de eventos, conteo de fallos y veredicto (incluido `insufficient_evidence`).
- Citacion de evidencia por numero de linea dentro del log analizado.
- Separacion explicita entre hechos observados e inferencias, con lenguaje de incertidumbre.
- Recomendacion de acciones defensivas a partir de la evidencia.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (vision, audio, modo de razonamiento con etiquetas think): no disponibles.

## Casos de uso

- Analisis de logs de autenticacion en entornos de laboratorio: el modelo puede generar informes sobre ventanas de `auth.log` sinteticas con citas de linea, util para validar pipelines de deteccion antes de pasar a datos reales. Su contexto de 1024 tokens limita el analisis a ventanas cortas.
- Generacion de datos de evaluacion: al estar entrenado sobre logs sinteticos con formato de informe evidence-first, sirve para producir borradores de informes que luego se contrastan con el analizador determinista.
- Investigacion reproducible en modelos from-scratch: el repositorio documenta tokenizador, arquitectura, logs de entrenamiento y evaluaciones, lo que permite reproducir el pipeline completo con recursos modestos (40,5 M de parametros).
- Prototipado de asistentes de triaje en SOC con datos anonimizados: como paso previo a un modelo mayor, permite medir cuanto aporta el ajuste SFT frente al analizador determinista en tareas de resumen de incidentes.
- Formacion y docencia en seguridad: los informes generados ilustran la diferencia entre evidencia observada e inferencia, con ejemplos de logs de Loghub (no redistribuidos en el repo).
- Integracion como componente auxiliar en herramientas locales: al ser un checkpoint PyTorch pequeno, puede cargarse en CPU o GPU consumer para experimentar con generacion de informes en entornos sin conectividad, siempre que no se use como control de seguridad.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados contra el analizador determinista con decodificacion greedy y hasta 320 tokens nuevos:

| Conjunto | n | Acierto de veredicto | Citas validas | IP inventadas | Errores de conteo | Falsas alarmas | Ataques no detectados |
|---|---|---|---|---|---|---|---|
| Sintetico (en distribucion) | 300 | 99,7 % | 100 % | 0,0 % | 3,4 % | 0,0 % | 0,0 % |
| Sintetico (held-out) | 300 | 97,7 % | 100 % | 0,0 % | 33,9 % | 0,0 % | 3,2 % |
| Loghub (logs reales) | 60 | 81,7 % | 100 % | 0,0 % | 39,0 % | 17,8 % | 13,3 % |
| Loghub (ventanas largas) | 40 | 82,5 % | n/a | 2,5 % | 59,2 % | 5,9 % | 13,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (40,5 M de parametros en fp32 ocupan aproximadamente 162 MB de pesos, mas activaciones y cache KV para 1024 tokens); cuantizado a 8 bits o 4 bits quedaria por debajo de 100 MB, aunque no se distribuyen pesos cuantizados.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: el repositorio usa PyTorch directamente (`python -m hades.evals.report_eval`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay distribucion GGUF todavia (es un objetivo declarado a largo plazo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables directos en la informacion disponible: HADES es un modelo from-scratch de 40,5 M de parametros especializado en analisis de logs de seguridad, una categoria sin alternativas publicadas equivalentes en los datos proporcionados.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HADES (small-report-sft5) | 40,5 M | 1024 | From-scratch, logs de seguridad, evidence-first | Apache 2.0 | Pesos PyTorch en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo es de investigacion temprana y no apto para produccion; no debe usarse como control de seguridad.
- En logs reales (Loghub) el modelo genera falsas alarmas en el 17,8 % de los casos, no detecta ataques en el 13,3 % y comete errores en las cifras de conteo en el 39-59 % de las afirmaciones.
- La muestra de logs reales es pequena (100 ventanas) y los datos de entrenamiento de la etapa de informes son mayoritariamente sinteticos, lo que explica la caida de rendimiento fuera de distribucion.
- Riesgo de alucinacion: en ventanas largas de logs reales se observo un 2,5 % de IPs inventadas.
- Contexto limitado a 1024 tokens, insuficiente para analizar ficheros de log completos sin trocear en ventanas.
- Solo soporta ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propio autor desaconseja su uso en produccion por la falta de fiabilidad demostrada.
- El texto de Loghub no se redistribuye en el repositorio, por lo que la evaluacion sobre logs reales no es directamente reproducible sin obtener el dataset por separado.
- Para analisis real de logs, la ruta recomendada es el analizador determinista incluido en el repositorio, que no depende del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kolgrim/hades
- Perfil del autor en Hugging Face: https://huggingface.co/Kolgrim
- Repositorio de codigo: no disponible como URL en la informacion proporcionada (estructura descrita en la model card: `analyze/`, `tokenizer/`, `model/`, `data/`, `train/`, `eval/`, `configs/`, `scripts/`, `docs/`)
- Repositorio del corpus de entrenamiento: no disponible como URL en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
