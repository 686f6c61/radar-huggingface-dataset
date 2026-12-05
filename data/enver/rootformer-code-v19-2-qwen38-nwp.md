# enver/rootformer-code-v19.2-qwen38-nwp

## Resumen

Rootformer-Code v19.2 es un ajuste fino (fine-tune) de tipo instructivo y orientado a código y agentes sobre el modelo oficial Qwen/Qwen3.8-27B. Lo desarrolla el usuario independiente enver, y se distribuye bajo licencia Apache 2.0 en Hugging Face. El modelo parte de una arquitectura transformer densa de 27 781 427 952 parámetros (unos 27,8 mil millones), con pesos en bfloat16 y un repositorio de 56,3 GB, lo que refleja pesos completos sin cuantizar y compatibilidad con transformers y vLLM.

El problema que aborda es el desperdicio de presupuesto de razonamiento en modelos con modo de pensamiento: según la model card, en el modelo base una parte importante de las generaciones agota los tokens dentro de las etiquetas think sin llegar a producir código. La propuesta del autor es una técnica de dos fases denominada Qaṭʿ al-Waswasa, que limita el presupuesto de pensamiento y fuerza el cierre de la fase de razonamiento antes de generar la respuesta, además de un runtime de adjudicación simétrica llamado NWP-v2.

La relevancia actual es doble: por un lado, muestra cómo un ajuste fino ligero (el autor afirma que el 99,97 % de los parámetros son idénticos al modelo base) puede mejorar métricas de código con un envoltorio de inferencia adecuado; por otro, incorpora un componente inusual de razonamiento gramatical y jurídico árabe clásico, con soporte declarado de inglés, árabe y código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8; tag qwen3_5/qwen3.8), multimodal image-text-to-text segun tags |
| Parametros totales | 27 781 427 952 (27,8 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Pesos publicados en bfloat16; compatible con vLLM (FP8 citado en la evaluacion). Otras cuantizaciones (GGUF, AWQ, GPTQ): no disponibles |
| Idiomas soportados | Ingles (en), arabe (ar) y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen/Qwen3.8-27B oficial, un transformer denso de aproximadamente 27,8 mil millones de parámetros. Los tags de Hugging Face incluyen qwen3_5 y qwen3.8, y la pipeline declarada es text-generation, aunque el tag image-text-to-text sugiere que la familia base admite entradas multimodales. Los pesos se publican en bfloat16 completos, sin pérdida aparente, y el autor afirma que el 99,97 % de los parámetros son bit a bit idénticos al modelo base, lo que indica un ajuste muy conservador centrado en el comportamiento más que en reescribir los pesos.

El entrenamiento declarado se apoya en el dataset companion enver/KhalilAlgoWorks, compuesto por 16 libros clásicos y 84 principios de ingeniería de software e IA verificados por máquina (121/121). La model card no detalla el número de tokens de entrenamiento, la composición exacta del corpus ni si se emplearon RLHF o DPO. La innovación técnica destacable no está tanto en el entrenamiento como en el procedimiento de inferencia: la técnica Qaṭʿ al-Waswasa en dos fases, que aplica una parada temprana en el cierre de la etiqueta think con un presupuesto de pensamiento de 1600 a 2200 tokens, cierra de forma determinista la fase de razonamiento si se agota el presupuesto y genera el código después, aprovechando el prefix caching de vLLM. Se complementa con NWP-v2, una adjudicación simétrica que ejecuta un juez en ambos órdenes (A,B y B,A) y solo acepta cambios de veredicto cuando hay unanimidad.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con modo de pensamiento acotado.
- Generación de código en múltiples lenguajes, con énfasis en tareas de estilo HumanEval+, MBPP+ y BigCodeBench-Hard.
- Razonamiento agéntico y resolución de bugs en repositorios con suites de tests reales (evaluado en TurāthAgent-Hard-12).
- Predicción de siguiente fragmento de código (next-codewazn-prediction) y tareas de ingeniería de software.
- Razonamiento gramatical árabe clásico y algoritmos de uṣūl al-fiqh (razonamiento jurídico islámico), según el dataset KhalilAlgoWorks.
- Soporte declarado de inglés, árabe y código.
- Compatibilidad con vLLM y con el ecosistema transformers; endpoints compatibles según tags.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de visión: los tags incluyen image-text-to-text, pero no se detallan en la model card.

## Casos de uso

- Generación de código en producción con presupuesto de razonamiento controlado: usar la fase Qaṭʿ al-Waswasa con parada en el cierre de la etiqueta think y un presupuesto de 1600 a 2200 tokens evita que el modelo consuma toda la ventana pensando y no emita código, un fallo documentado en el modelo base.
- Reparación automática de bugs en repositorios: el modelo se evaluó con 12/12 en TurāthAgent-Hard-12, tareas con tests reales de pytest, por lo que encaja en pipelines de resolución de issues con verificación automática.
- Evaluación y adjudicación de soluciones candidatas: el runtime NWP-v2 ejecuta un juez simétrico sobre pares de respuestas y acepta cambios solo con unanimidad, útil para seleccionar la mejor salida en sistemas de generación con múltiples muestras.
- Asistencia a desarrolladores en dominios técnicos especializados: su entrenamiento con principios de ingeniería de software verificados permite generar explicaciones y parches en contextos de arquitectura y sistemas.
- Procesamiento de texto árabe clásico y jurídico: el ajuste con gramática árabe y algoritmos de uṣūl al-fiqh lo hace adecuado para tareas de análisis morfológico, extracción de principios legales y consulta de corpus tradicionales.
- Despliegue en infraestructura propia con vLLM: al publicarse en safetensors bfloat16 y ser compatible con vLLM (evaluado en FP8 sobre H100), puede servirse con prefix caching para reducir latencia en flujos de dos fases.
- Generación de aplicaciones web de una sola pasada: la model card cita un showcase de tres aplicaciones HTML5 generadas en un solo intento, útil para prototipado rápido de interfaces.

## Benchmarks y rendimiento

Los resultados publicados por el autor se obtuvieron con vLLM 0.34.0 en FP8 sobre una H100 de 80 GB, con 627 tareas en total y verificación de cero filtraciones. La tabla siguiente recoge los datos disponibles en la información proporcionada; las celdas incompletas se indican como no disponibles.

| Modelo y modo | TurāthCode-40 | HumanEval+ (164) | MBPP+ (378) | BCB-Hard (33) | Total 615 tareas |
|---|---:|---:|---:|---:|---:|
| Qwen3.8-27B oficial, Pass@1 puro | 25/40 (62,50 %) | no disponible | no disponible | no disponible | 462/615 (75,12 %) |
| Rootformer v19.2, solo pesos Pass@1 | no disponible | no disponible | no disponible | no disponible | 466/615 (75,77 %) |
| Rootformer v19.2, Qaṭʿ al-Waswasa una pasada | 29/40 (72,50 %) | 150/164 (91,46 %) | 306/378 (80,95 %) | no disponible | 495/615 (80,49 %) |
| Rootformer v19.2, runtime NWP-v2 completo | 37/40 (92,50 %) | 148/164 (90,24 %) | 311/378 (82,28 %) | no disponible | 506/615 (82,28 %) + 12/12 en TurāthAgent-Hard-12 = 518/627 (82,62 %) |

Datos adicionales citados en la model card: en HumanEval+ la versión v18.8 alcanzó 154/164 (93,90 %); en BigCodeBench-Hard-33 el Oracle@8 llegó a 16-17/33 (48,5-51,5 %), mientras que el juez automático se quedó en 10-11/33. El autor también menciona un modelo posterior, rootformer-code-v25-khalilswe-27b, con 62,0 % en SWE-bench Verified 100 (63,2 % en tareas no vistas) y 81,63 % en Dev-615.

## Requisitos de hardware

- VRAM estimada: con pesos bfloat16 de 27,8 mil millones de parámetros, la inferencia requiere aproximadamente 56 GB solo para los pesos, más overhead de caché KV y activaciones; en la práctica, al menos 64-80 GB para servicio cómodo.
- Cuantización FP8: reduce los pesos a unos 28 GB, permitiendo despliegue en GPU de 40-48 GB; el autor evaluó con vLLM en FP8 sobre H100 80 GB.
- GPU recomendadas: H100 80 GB (configuración usada en la evaluación), A100 80 GB, y GPUs de 48 GB como L40S o RTX 6000 Ada con cuantización.
- GPU de consumo: no cabe en bfloat16 en tarjetas de 24 GB; requeriría cuantizaciones de 4-8 bits no publicadas en la información disponible.
- Opciones de despliegue: vLLM (soporte confirmado, con prefix caching) y transformers. llama.cpp, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles; la model card solo indica el uso de prefix caching para acelerar la fase de generación posterior al razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Rootformer-Code v19.2 | 27,8 mil millones | no disponible | Apache 2.0 | Hugging Face (safetensors, vLLM) | Fine-tune de Qwen3.8-27B con enfoque en código y árabe clásico |
| Qwen/Qwen3.8-27B (base) | 27,8 mil millones | no disponible | Apache 2.0 (heredada) | Hugging Face | Modelo original; el autor reporta 462/615 en su suite frente a 466/615 del fine-tune solo con pesos |
| Qwen4-35B-A3B | 35 mil millones totales (MoE) | no disponible | no disponible | citado en la model card | Comparado en el showcase del autor: 3/6 frente a 4/6 en bugs no vistos de GitHub para la versión v25 |
| rootformer-code-v25-khalilswe-27b | 27 mil millones (derivado) | no disponible | no disponible | Hugging Face | Versión posterior del mismo autor con mejores resultados declarados (62,0 % en SWE-bench Verified 100) |

## Limitaciones y advertencias

- El autor reconoce que en BigCodeBench-Hard-33 el juez automático comparte los mismos puntos ciegos de interpretación de especificaciones que el generador, lo que limita la mejora en tareas ambiguas (10-11/33 frente a un techo Oracle de 16-17/33).
- Riesgo de alucinación inherente a un modelo de 27,8 mil millones de parámetros; no se documentan evaluaciones de veracidad factual fuera de los benchmarks de código.
- Sesgos conocidos: no se documentan en la información disponible; el corpus de entrenamiento incluye textos clásicos árabes, lo que puede introducir sesgos de dominio.
- Limitaciones de idioma: solo se declaran inglés, árabe y código; el rendimiento en castellano u otros idiomas no está evaluado.
- Longitud de contexto no documentada; el uso de presupuestos de pensamiento de 1600 a 2200 tokens y ventanas de evaluación de hasta 10 240 tokens sugiere límites prácticos que conviene validar antes de producción.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones heredadas del modelo base Qwen3.8-27B.
- El modelo depende de un procedimiento de inferencia específico (dos fases y runtime NWP-v2) para alcanzar las cifras más altas; con generación estándar el beneficio es marginal (466 frente a 462 tareas).
- El autor es un desarrollador independiente y las métricas provienen de su propia evaluación, sin replicación externa documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enver/rootformer-code-v19.2-qwen38-nwp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset companion: https://huggingface.co/datasets/enver/KhalilAlgoWorks
- Space de comparación interactiva: https://huggingface.co/spaces/enver/rootformer-code-v19-2-showcase
- Versión posterior v25: https://huggingface.co/enver/rootformer-code-v25-khalilswe-27b
- Space de la versión v25: https://huggingface.co/spaces/enver/rootformer-code-v25-showcase
