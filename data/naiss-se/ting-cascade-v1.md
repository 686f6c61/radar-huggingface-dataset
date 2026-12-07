# naiss-se/ting-cascade-v1

## Resumen

`naiss-se/ting-cascade-v1` no es un modelo de lenguaje único, sino un sistema de enrutamiento en cascada de tres niveles (decision cascade) publicado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) y Renaissance Labs. Resuelve un problema concreto: la revisión de casos del sector público sueco, la auditoría de calidad y el modelado de recompensas para RLVR (reinforcement learning with verifiable rewards). El sistema combina tres modelos de distinto tamaño con umbrales de calibración conformal que deciden cuándo un caso puede resolverse en un nivel inferior y cuándo debe escalarse.

El repositorio contiene el router (`cascade_router.py`), la configuración de umbrales (`cascade_config.json`), el juez conformal para entrenamiento GRPO (`rl_judge.py`) y los informes de evaluación. El nivel 0 usa un modelo pequeño de 0,4B sobre embeddings suecos; el nivel 1 un Qwen3.5-4B; y el nivel 2 un Gemma-4-31B-it. La innovación principal es el enrutamiento con abstención conformal: los casos inciertos se escalan en lugar de forzar una predicción.

Según la model card, el sistema ocupa los puestos 1 y 2 del ranking SwedishDecisionBench v1 con sus niveles 1 y 2 respectivamente. La licencia es Apache-2.0 y el idioma declarado es únicamente sueco (sv). El tamaño del repositorio es de 0,0 GB, lo que sugiere que los pesos de los modelos que componen la cascada no están alojados aquí, sino en sus repositorios respectivos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cascada de decisión de 3 niveles con enrutamiento conformal (no es un transformer único) |
| Parámetros totales | No disponible como sistema; los componentes son 0,4B (nivel 0), 4B (nivel 1) y 31B (nivel 2) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Sueco (sv) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (el repo de 0,0 GB contiene scripts, configuración e informes; los pesos residen en los repos de cada nivel) |

## Arquitectura y entrenamiento

El sistema es una cascada de tres niveles con calibración de probabilidades y abstención conformal. Cada nivel recibe los casos que el anterior ha rechazado por baja confianza. El nivel 0 (`ting-saga-0.4b-v1`, sobre el embedding `sv-embed-saga-v2`) resuelve el 50,7% de los casos en milisegundos con una precisión selectiva del 93,53% (umbral tau_95 = 0,84, ECE = 0,0287). El nivel 1 (`ting-qwen35-4b-v1`, basado en Qwen3.5-4B) alcanza un SDB score de 94,30 con precisión del 95,16% y ECE de 0,0104. El nivel 2 (`ting-gemma4-31b-v1`, basado en Gemma-4-31B-it) gestiona los casos más difíciles y genera motivaciones legales estructuradas en sueco, con un SDB score de 93,21 y Macro-F1 de 85,88%.

El entrenamiento de los componentes no se detalla en la información disponible. La model card menciona RLVR y el uso del juez conformal `CascadeRLJudge` dentro del entrenamiento GRPO de la familia Hemma, lo que indica que la calibración y el enrutamiento se diseñaron también como componente de recompensa para ajuste por refuerzo. No se especifican volúmenes de tokens, composición del dataset ni si hubo RLHF o DPO en los modelos base.

## Capacidades

- Clasificación de texto para revisión de casos del sector público sueco en tres niveles de escalado.
- Abstención calibrada: el router decide cuándo no predecir y escalar al siguiente nivel, con umbrales conformales configurables.
- Estimación de confianza calibrada (ECE entre 0,0104 y 0,0287 según nivel), apta para auditoría de calidad.
- Generación de motivaciones legales estructuradas en sueco en el nivel 2 (Gemma-4-31B-it).
- Actuación como juez de recompensa conformal (`CascadeRLJudge`) en pipelines de entrenamiento GRPO.
- Enrutamiento de bajo coste: el nivel 0 resuelve más de la mitad de los casos en milisegundos.
- Soporte exclusivo del idioma sueco; no se declaran capacidades multilingües.
- No se documentan tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Revisión de expedientes administrativos: el nivel 0 filtra en milisegundos los casos claros (50,7% del volumen) y solo los inciertos llegan a modelos mayores, reduciendo coste computacional en producción.
- Auditoría de calidad de decisiones: la calibración ECE baja permite fijar umbrales de confianza y derivar a revisión humana los casos por debajo del umbral conformal.
- Generación de motivaciones legales: el nivel 2 produce texto estructurado en sueco para resoluciones que requieren justificación formal.
- Modelado de recompensas en RLVR: `rl_judge.py` implementa un juez conformal que puede integrarse en bucles GRPO para filtrar recompensas poco fiables.
- Triaje de reclamaciones ciudadanas: la cascada clasifica y prioriza entradas según su dificultad, enviando las ambiguas a los niveles superiores.
- Evaluación comparativa de modelos suecos: el sistema y su leaderboard SwedishDecisionBench v1 sirven como referencia para medir modelos en tareas administrativas en sueco.
- Despliegue por niveles según presupuesto: organizaciones con recursos limitados pueden operar solo el nivel 0 o los niveles 0 y 1, aceptando menor cobertura.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre SwedishDecisionBench v1:

| Modelo (nivel) | SDB score | Acc (%) | Macro-F1 (%) | ECE ↓ | Sel@90% |
|---|---:|---:|---:|---:|---:|
| `ting-qwen35-4b-v1` (nivel 1) | 94,30 | 95,16 | 85,66 | 0,0104 | 98,60 |
| `ting-gemma4-31b-v1` (nivel 2) | 93,21 | 93,55 | 85,88 | 0,0174 | 97,29 |
| `kev_myndighet_4b_v1` | 92,52 | 93,46 | 85,63 | 0,0297 | 96,90 |
| `kev_27b` | 83,58 | 81,21 | 74,86 | 0,0247 | 85,02 |
| `openjev_27b` | 80,53 | 78,25 | 72,35 | 0,0568 | 81,62 |
| `ting-saga-0.4b-v1` (nivel 0) | 78,50 | 79,41 | 57,52 | 0,0225 | 83,47 |
| `typesafe_jev_latest` | 77,68 | 74,63 | 66,09 | 0,0370 | 77,70 |
| `sven_myndighet_06b_v1` | 76,64 | 77,98 | 63,26 | 0,1160 | 82,42 |
| `kev_9b` | 76,11 | 74,40 | 62,98 | 0,0467 | 78,63 |
| `kev_4b` | 71,27 | 68,80 | 57,41 | 0,0823 | 73,46 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia por componente: el nivel 0 (0,4B) cabe en cualquier GPU de consumo; el nivel 1 (4B) requiere aproximadamente 8-10 GB en FP16; el nivel 2 (31B) requiere del orden de 60 GB en FP16 o 30-35 GB en cuantización de 8 bits, según estimaciones habituales para esos tamaños.
- GPU recomendadas: el nivel 2 requiere A100 80 GB o H100 para FP16; el nivel 1 funciona en RTX 4090 o A10; el nivel 0 en cualquier GPU consumer.
- Cabe en GPU consumer: sí para los niveles 0 y 1; el nivel 2 solo con cuantización agresiva en GPUs de 24 GB.
- Opciones de despliegue: vLLM o TGI para los niveles 1 y 2, llama.cpp u Ollama para los niveles pequeños; el router se ejecuta como script Python (`cascade_router.py`).
- Latencia y throughput: el nivel 0 resuelve el 50,7% de los casos en milisegundos según la model card; no se publican cifras de latencia para los niveles 1 y 2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SDB score | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ting-cascade-v1` | 0,4B + 4B + 31B | No disponible | 94,30 (nivel 1) | Apache-2.0 | Hugging Face |
| `kev_myndighet_4b_v1` | 4B | No disponible | 92,52 | No disponible | No disponible |
| `openjev_27b` | 27B | No disponible | 80,53 | No disponible | No disponible |
| `kev_27b` | 27B | No disponible | 83,58 | No disponible | No disponible |

La comparativa se limita al leaderboard SwedishDecisionBench v1; no se dispone de datos de otros benchmarks ni de especificaciones de contexto para los modelos rivales.

## Limitaciones y advertencias

- El sistema está diseñado exclusivamente para sueco; no se declaran capacidades en otros idiomas.
- El repositorio no contiene los pesos de los modelos; es necesario descargar cada nivel por separado y verificar sus licencias individuales (Qwen3.5-4B y Gemma-4-31B-it tienen términos propios, aunque la card indique Apache-2.0 para el conjunto).
- El nivel 2 usa Gemma-4-31B-it, cuyos términos de uso pueden imponer restricciones adicionales al uso comercial no cubiertas por la licencia Apache-2.0 del repositorio de la cascada.
- Riesgo de alucinación en la generación de motivaciones legales del nivel 2; la card no documenta verificadores posteriores.
- Los umbrales conformales (`tau_95 = 0,84` en el nivel 0) están calibrados para el dominio de casos suecos; su validez fuera de esa distribución no está garantizada.
- No hay información sobre sesgos demográficos o lingüísticos, ni sobre el proceso de anotación del dataset de evaluación.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es mínima.
- Algunos datos de la card (fechas de creación en 2026, referencias a Qwen3.5 y Gemma-4) no han podido contrastarse con fuentes externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/ting-cascade-v1
- Nivel 0: https://huggingface.co/naiss-se/ting-saga-0.4b-v1
- Nivel 1: https://huggingface.co/naiss-se/ting-qwen35-4b-v1
- Nivel 2: https://huggingface.co/naiss-se/ting-gemma4-31b-v1
- Embedding sueco: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Familia Hemma (LLMs): https://huggingface.co/naiss-se/hemma-qwen4-35b-a3b-v0.5 y https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.5
- Paper técnico (referenciado en la card, ruta relativa): `./paper/ting_decision_cascade.pdf`
- Leaderboard completo (ruta relativa): `./sdb_v1_full_leaderboard.md`
