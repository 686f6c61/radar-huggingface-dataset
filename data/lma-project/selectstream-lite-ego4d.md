# lma-project/selectstream-lite-ego4d

## Resumen

selectstream-lite-ego4d es un conjunto de checkpoints de investigación publicados por el proyecto lma-project para la tarea de memoria de streaming en vídeo de larga duración sobre el conjunto de datos Ego4D. No es un modelo completo: se trata únicamente de los módulos entrenables (codificador de segmentos, escritor con compuertas, lector de grafo DMG/GAR, inyector de evidencia y un scorer de señal de escritura) que se montan sobre el backbone congelado Qwen2.5-VL-7B-Instruct, el cual debe descargarse por separado desde su repositorio original.

El problema que aborda es el de responder preguntas sobre flujos de vídeo continuos sin poder mantener todo el histórico en el contexto del modelo. Para ello implementa un mecanismo de memoria selectiva: decide qué segmentos escribir en memoria (señal de sorpresa suavizada, scorer aprendido, etiquetas oráculo o segmentos de longitud fija) y posteriormente recupera evidencia relevante mediante un lector de grafo para inyectarla en el prompt del backbone de visión-lenguaje.

Su relevancia es acotada y experimental: se publica con un único seed, con resultados preliminares en validación y con advertencias explícitas del propio autor sobre la fiabilidad de las métricas de respuesta. Resulta útil como referencia reproducible para investigadores que trabajen en memoria episódica para vídeo, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Módulos de memoria (codificador de segmentos, escritor con compuertas, lector de grafo DMG/GAR, inyector de evidencia, scorer) sobre backbone Qwen2.5-VL-7B-Instruct congelado |
| Parametros totales | no disponible (el repo pesa 18,7 GB e incluye checkpoints, logs y features; el backbone de 7B no está incluido) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone Qwen2.5-VL-7B-Instruct, no especificada en la model card) |
| Tipos de cuantizacion | no disponible (checkpoints en fp16 según la configuración de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia no estándar, sin detallar en la model card) |
| Formato de pesos | PyTorch `.pt` (`weights.pt`, `scorer.pt`), `.npy` para el centrado de segmentos y JSON para calibración |

## Arquitectura y entrenamiento

La arquitectura es un sistema de memoria en dos etapas sobre un VLM congelado. La etapa R entrena lector y escritor (brazo A, señal de sorpresa) durante 2 épocas, 419 pasos y 838 flujos de entrenamiento. La etapa W reentrena únicamente el escritor durante 50 pasos sobre 4 flujos partiendo de R_A, una variante por cada brazo de escritura. Los brazos de escritura son: A (sorpresa suavizada, el del paper), B (scorer aprendido), C (etiquetas oráculo, cota superior) y D (segmentos de longitud fija L = 24). El lector incorpora un grafo de memoria dinámica (DMG) con capas GAR, ranking por coseno, prior de pregunta zero-shot, sesgos de score aprendidos y temperatura de recuperación aprendible.

El entrenamiento se realizó con 4 × RTX 2080 Ti en fp16, un único seed (42). Las características visuales por fotograma están precalculadas y congeladas en el repo `amritha27/selectstream-lite-ego4d-features` con forma [frames, 3584] en fp32, de modo que el codificador visual nunca se ejecuta durante el streaming. Los checkpoints requieren los cambios de recuperación posteriores al commit `f7aa8cd` (temperatura de recuperación aprendible, prior de pregunta zero-shot, sesgos de score aprendibles y entrada centrada del codificador de segmentos). No se documenta el volumen de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Respuesta a preguntas sobre vídeo (video-qa) en flujos de larga duración con memoria selectiva.
- Recuperación de evidencia temporal mediante lector de grafo con múltiples saltos de vecindad.
- Localización de momentos en vídeo (NLQ, natural language query) sobre Ego4D.
- Escritura selectiva en memoria según cuatro políticas alternativas (sorpresa, scorer aprendido, oráculo, longitud fija).
- Inyección de evidencia recuperada en el prompt del backbone Qwen2.5-VL-7B-Instruct.
- Preguntas compuestas con descomposición (ablación Q2 planificada, resultados no disponibles).
- Capacidades multilingües: no disponible.
- Tool calling, agentes y modo thinking: no disponible (no se mencionan en la model card).

## Casos de uso

- Investigación en memoria episódica para vídeo: sirve como base reproducible para comparar políticas de escritura en memoria (sorpresa frente a scorer aprendido) sobre un benchmark estandarizado como Ego4D, con código y configuraciones publicadas.
- Asistentes de revisión de grabaciones corporales o de egocentrismo (cámaras corporales, gafas inteligentes): el mecanismo de segmentación y recuperación permite responder preguntas sobre horas de metraje sin cargar todo el vídeo en contexto.
- Análisis de vídeo de vigilancia o domótica: el pipeline de características congeladas permite procesar flujos continuos en tiempo de streaming sin ejecutar el codificador visual en cada fotograma.
- Búsqueda de momentos concretos en archivos audiovisuales largos: la tarea NLQ del checkpoint permite localizar ventanas temporales a partir de una consulta en lenguaje natural.
- Reproducción de experimentos académicos: los logs, configuraciones y predicciones en `runs/full_v3/eval_*` permiten replicar y auditar los resultados publicados.
- Estudio de selectividad de memoria en modelos VLM: las ablaciones de escritura (AB-B1, AB-G2, AB-U1) sirven para analizar el compromiso entre precisión de recuperación y coste de memoria.
- Prototipado de agentes con memoria a largo plazo: la arquitectura escritor-lector es trasladable a otros dominios con flujos de eventos, aunque requeriría reentrenamiento.

## Benchmarks y rendimiento

Resultados en validación, una sola ejecución, con diferencias pareadas e intervalo de confianza al 95 % por bootstrap sobre vídeos. QA: 243 flujos y 3.751 preguntas. NLQ: 300 flujos y 4.552 preguntas.

| Brazo | Tarea | Recall@M | Mejor IoU | Contains |
|---|---|---|---|---|
| A (sorpresa) | QA | 0,518 | 0,192 | 0,220 |
| B (scorer) | QA | 0,465 | 0,168 | 0,220 |
| A (sorpresa) | NLQ | 0,522 | 0,220 | no disponible |
| B (scorer) | NLQ | 0,473 | 0,190 | no disponible |
| Sin entrenar | QA | 0,484 | 0,195 | 0,043 |
| B − A | QA | −0,053 [−0,074, −0,034] | −0,024 [−0,033, −0,016] | +0,000 [−0,002, +0,001] |

Ablaciones destacadas: C − A da +0,006 [−0,006, +0,018] de IoU con N = 16 en replay offline; B − A da −0,03. La longitud mínima de segmento L_min = 2 degrada el brazo A de 0,236 a 0,175 de IoU. El AUC intra-vídeo del scorer como predictor de fotogramas se queda en torno a 0,55 para todas las señales. Cortar por sorpresa y valorar con el scorer aporta +0,004 [+0,002, +0,007]. La comparación entrenado frente a no entrenado da +0,034 de Recall@M y +0,178 de contains.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El entrenamiento se hizo con 4 × RTX 2080 Ti en fp16 con el backbone congelado; el repo de 18,7 GB incluye checkpoints y features, no solo pesos del modelo.
- GPU recomendadas: RTX 2080 Ti (usadas en el entrenamiento); para inferencia con el backbone Qwen2.5-VL-7B en fp16 se requiere al menos una GPU de 24 GB, aunque este dato no lo confirma la model card.
- GPU de consumo: el backbone de 7B en fp16 no cabe en GPUs de 8-12 GB; en cuantización de 4 bits podría caber en una RTX 4090 o RTX 3090, pero no se documenta soporte de cuantización para estos checkpoints.
- Despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El código está en la rama `ego4d-pipeline` del repositorio selectstream-lite y requiere un commit posterior a `f7aa8cd`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| selectstream-lite-ego4d | Módulos sobre backbone 7B | no disponible | Video-QA con memoria de streaming | other | Hugging Face, checkpoints de investigación |
| Qwen2.5-VL-7B-Instruct | 7B | no disponible en esta ficha | VLM generalista | no disponible en esta ficha | Hugging Face |
| Alternativas de memoria de vídeo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada; la comparación directa con otros sistemas de memoria de streaming para Ego4D no está disponible.

## Limitaciones y advertencias

- Un único seed (42) en todas las etapas; los intervalos de confianza se calculan sobre vídeos, no sobre ejecuciones de entrenamiento.
- Problema conocido grave: las respuestas de QA apenas dependen de la evidencia recuperada. Los brazos A y B predicen lo mismo en el 99,4 % de las preguntas, y el contains-match es 0,215 cuando la evidencia cae en la ventana frente a 0,226 cuando no cae. Las métricas de respuesta deben tratarse con cautela.
- Recall@M cuenta cualquier solapamiento; los nodos abarcan 120-150 s frente a ventanas de respuesta de unos 4 s, lo que deja una precisión de aproximadamente 0,03.
- Las métricas de entrenamiento en `logs/` se calculan sobre los propios flujos ajustados, no sobre datos held-out.
- El backbone Qwen2.5-VL-7B-Instruct no está incluido y debe descargarse por separado, con su propia licencia.
- La licencia es "other" y no se detalla en la model card: es necesario consultar los términos antes de cualquier uso comercial.
- Los checkpoints dependen de cambios de recuperación posteriores al commit `f7aa8cd`; con versiones anteriores del código los resultados no son reproducibles.
- El repositorio incluye salidas de pilotos y pruebas de humo que no constituyen resultados.
- No se documentan sesgos, cobertura idiomática ni comportamiento fuera del dominio Ego4D.
- Riesgo de alucinación: no evaluado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lma-project/selectstream-lite-ego4d
- Repositorio de características: https://huggingface.co/datasets/amritha27/selectstream-lite-ego4d-features
- Backbone base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Código: rama `ego4d-pipeline` del repositorio selectstream-lite (URL no disponible en la información proporcionada)
- Paper, blog o demo: no disponible en la información proporcionada
