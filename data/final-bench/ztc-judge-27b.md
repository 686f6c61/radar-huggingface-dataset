# FINAL-Bench/ZTC-Judge-27B

## Resumen

ZTC-Judge-27B es un modelo verificador de respuestas desarrollado por FINAL-Bench, diseñado para puntuar la fiabilidad de una respuesta generada por cualquier otro modelo sin producir ni un solo token. Forma parte del ecosistema Zero-Token Confidence (ZTC), en el que la confianza se extrae del estado interno de una pasada forward en lugar de pedirle al modelo que verbalice su seguridad. Con 27.781.427.952 parámetros reales (según safetensors), se construye sobre la arquitectura Qwen3.5 y se distribuye bajo licencia Apache 2.0.

El problema que aborda es concreto: cuando se pregunta a un modelo por su propia confianza, el resultado es esencialmente aleatorio (AUC 0.500). ZTC-Judge-27B, en cambio, procesa el par pregunta-respuesta ajeno, extrae el hidden state de la última capa (5.120 dimensiones) y aplica un producto escalar con una sonda lineal entrenada, obteniendo una señal de ranking con AUC de 0.7289 en un leaderboard independiente de 2.018 ítems con validación leave-one-domain-out.

Su relevancia actual reside en que permite filtrar alucinaciones en pipelines de producción con latencia de una sola pasada forward y sin acceso a los pesos, logits ni log-probabilidades del modelo que generó la respuesta. El texto de la respuesta es la única entrada necesaria, lo que lo hace agnóstico al generador y compatible con despliegues por lotes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5), con sonda lineal de lectura sobre el hidden state final |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers); sondas en `.npz` |
| Pipeline | text-classification (image-text-to-text en tags) |
| Dimension del hidden state | 5.120 |
| Tamano del repositorio | 55,6 GB |

## Arquitectura y entrenamiento

El modelo se apoya en un backbone transformer de la familia qwen3_5 con 27.781 millones de parámetros. La innovación no está en el backbone sino en el mecanismo de lectura: una pasada forward sobre la concatenación de pregunta y respuesta, toma del hidden state de la última capa en la posición final (vector de 5.120 dimensiones) y un único producto escalar con una sonda lineal entrenada. No hay decodificación, por lo que los tokens generados son cero. El score resultante es un número real sin acotar, pensado como señal de ranking y no como probabilidad calibrada.

Se publican dos sondas con protocolos de ajuste distintos. `ztc_curve_probe.npz` (v1) se ajustó sobre un conjunto donde el 79 % de las respuestas provienen de una misma familia de modelos, y es la referencia del resultado de 0.7289 en el leaderboard. `ztc_curve_probe_v2.npz` se ajustó sobre respuestas de varios modelos y está pensada para evaluar salidas de generadores no vistos. La model card documenta explícitamente que la especialización de v1 ayuda en su distribución y penaliza fuera de ella: bajo un método idéntico sobre el benchmark de 2.018 preguntas, v2 alcanza 0.7066 frente a 0.7236 de v1. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Verificación de respuestas: puntúa si una respuesta de cualquier modelo es fiable, sin generar tokens.
- Detección de alucinaciones: señal de ranking útil para filtrar salidas incorrectas antes de mostrarlas.
- Estimación de confianza zero-token: una sola pasada forward, sin acceso a pesos, logits ni log-probabilidades del generador.
- Clasificación por dominio: la API acepta un parámetro `domain` (por ejemplo `scientific_reasoning`) que ajusta la AUC de referencia.
- Puntuación por lotes: `score_batch` explota la ausencia de decodificación, de modo que el tamaño de lote se traduce directamente en throughput.
- Multilingüe limitado: inglés y coreano según los metadatos de idioma.
- Integración con transformers: carga mediante `ZTCJudge.from_pretrained` del paquete `ztc_judge`.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible` en el repositorio.

## Casos de uso

- Filtrado de alucinaciones en producción: cada respuesta generada por el modelo principal se pasa por ZTC-Judge-27B y se compara el score con un umbral derivado del presupuesto de revisión; las respuestas por debajo del umbral se envían a revisión humana o se regeneran.
- Enrutamiento con presupuesto de revisión: dado un volumen diario de respuestas, se elige el umbral que deja pasar solo el porcentaje que el equipo humano puede auditar, usando el score como ranking.
- Evaluación de modelos de terceros: al no requerir pesos ni logits del generador, permite auditar respuestas de APIs cerradas comparando el score con etiquetas propias.
- Control de calidad en pipelines RAG: se puntúa la respuesta final antes de entregarla al usuario, detectando casos en los que el modelo respondió con seguridad pero incorrectamente.
- Verificación en dominios científicos: con el parámetro `domain` ajustado, se emplea como verificador en conjuntos de razonamiento científico y otras cinco categorías del benchmark.
- Selección entre múltiples candidatos: ante varias respuestas a la misma pregunta, el score sirve para ordenarlas y elegir la más fiable sin coste de decodificación adicional.
- Monitorización de deriva: al evaluar respuestas de modelos no vistos con `ztc_curve_probe_v2.npz`, se detecta degradación de calidad al cambiar de generador o de versión.

## Benchmarks y rendimiento

Leaderboard independiente Typed Decision Leaderboard, 2.018 ítems, validación leave-one-domain-out:

| Sistema | AUC |
|---|---|
| JEV (TypeSafe AI) | 0.7350 |
| ZTC-Judge-27B | 0.7289 |
| Darwin-397B-ZTC | 0.7272 |
| GPT-5.2 preguntado directamente | 0.7148 |
| open-jev 4B | 0.6844 |
| Solo longitud y formato de la respuesta | 0.6223 |

Evaluación sobre respuestas de un modelo no visto (Claude Haiku 4.5, 1.939 respuestas a las mismas 2.018 preguntas):

| Sonda | AUC |
|---|---|
| `ztc_curve_probe_v2.npz` | 0.7752 |
| JEV | 0.7521 |
| `ztc_curve_probe.npz` (v1) | 0.7349 |
| Solo longitud y formato de la respuesta | 0.4334 |

Comparaciones pareadas con 3.000 remuestreos bootstrap pareados, ponderadas por dominio:

| Comparación | Diferencia | Intervalo 95 % | Lectura |
|---|---|---|---|
| v2 sobre JEV | +0.0230 | [+0.0056, +0.0412] | separable |
| v2 sobre v1 | +0.0402 | [+0.0247, +0.0562] | separable |
| v1 sobre JEV | −0.0172 | [−0.0356, +0.0001] | no separable |

La model card advierte que las cifras anteriores de 0.7364 (Darwin-397B-ZTC) y 0.7282 (ZTC-Judge-27B) procedían de una ejecución con estadísticas de estandarización calculadas sobre los cinco dominios, incluido el reservado, y fueron revisadas el 2026-09-21.

## Requisitos de hardware

- VRAM para inferencia en precisión original: el repositorio ocupa 55,6 GB, por lo que se necesita al menos una GPU de 80 GB (A100 80 GB, H100 80 GB) o reparto en varias GPU.
- Cuantización: no se documentan tipos de cuantización soportados; con cuantización a 8 bits podría reducirse a unos 28 GB, y a 4 bits a unos 14 GB, pero son estimaciones no confirmadas por el autor.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en precisión completa; requeriría cuantización agresiva no documentada.
- Despliegue: librería transformers con el paquete `ztc_judge`; el repositorio está marcado como `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: una sola pasada forward por par pregunta-respuesta, sin decodificación; el coste escala linealmente con el tamaño de lote, por lo que el batching incrementa directamente el throughput. No se publican cifras absolutas de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | AUC (leaderboard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZTC-Judge-27B | 27,8 B | Sonda zero-token sobre hidden state | 0.7289 | Apache 2.0 | Hugging Face |
| Darwin-397B-ZTC | 397 B (según nombre) | Sonda de autolectura del propio modelo | 0.7272 | no disponible | Hugging Face |
| JEV (TypeSafe AI) | no disponible | Verificador de respuestas | 0.7350 | no disponible | no disponible |
| open-jev 4B | 4 B | Verificador de respuestas | 0.6844 | no disponible | no disponible |
| GPT-5.2 (preguntado directamente) | no disponible | Confianza verbalizada | 0.7148 | propietaria | API |

## Limitaciones y advertencias

- El score no es una probabilidad calibrada: es una señal de ranking sin acotar; el umbral debe fijarse según el presupuesto de revisión propio.
- Las dos sondas publicadas no coinciden y la dirección se invierte según la distribución: v2 rinde mejor con modelos no vistos (0.7752 frente a 0.7349) pero peor en el benchmark de referencia (0.7066 frente a 0.7236). La elección debe hacerse de forma deliberada.
- El benchmark de referencia tiene un sesgo de familia: el 79 % de las respuestas provienen de una sola familia de modelos, lo que puede especializar la sonda v1 a esa familia.
- Idiomas limitados a inglés y coreano; no se garantiza comportamiento en castellano.
- No se documentan sesgos conocidos, composición del dataset de entrenamiento ni proceso de alineación.
- Riesgo de que la sonda aprenda correlatos espurios de formato o longitud: la model card reporta que una línea base basada solo en longitud y formato alcanza 0.6223 en el leaderboard y 0.4334 en el conjunto de modelo no visto, lo que acota pero no elimina este riesgo.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía sobre el rendimiento en dominios fuera de los evaluados.
- Requiere hardware de gama alta (55,6 GB de pesos) para inferencia sin cuantizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/ZTC-Judge-27B
- Darwin-397B-ZTC: https://huggingface.co/FINAL-Bench/Darwin-397B-ZTC
- Demo Gate Arcade: https://huggingface.co/spaces/FINAL-Bench/gate-tetris
- Leaderboard Typed Decision: https://huggingface.co/spaces/mayafree/typed-decision-leaderboard
- Playground Verifier: https://huggingface.co/spaces/mayafree/verifier-playground
- Sitio del proyecto: https://vidraft.net
