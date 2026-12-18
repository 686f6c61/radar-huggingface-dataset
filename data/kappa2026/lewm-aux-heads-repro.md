# kappa2026/lewm-aux-heads-repro

## Resumen

`kappa2026/lewm-aux-heads-repro` es un repositorio de reproducción independiente que investiga si dos cabezas auxiliares de entrenamiento (una cabeza de dinámica inversa y otra de acciones condicionadas al objetivo) aceleran la convergencia de LeWorldModel (LeWM), un modelo del mundo autoentrenado basado en JEPA. El autor, `kappa2026`, reproduce el enfoque DA-LeWM (arXiv:2608.18746) sobre LeWM (arXiv:2603.19312) y lo evalúa en el entorno PushT con un protocolo emparejado y más estricto que el original: todos los brazos se entrenan con el mismo script y se evalúan sobre los mismos 200 problemas de inicio-objetivo con las mismas semillas de CEM.

El resultado principal es que, a 20.000 pasos de entrenamiento, la tasa de éxito pasa del 43,5% (sin cabezas) al 78,0% (con cabezas), con McNemar emparejado p = 2,2e-14. Continuando el modelo con cabezas hasta 40.000 pasos se alcanza el 90,0% (180/200), estadísticamente empatado con los pesos oficiales congelados evaluados en los mismos 200 problemas (87,0%, 174/200; p = 0,263). El entrenamiento completo requiere unas 2 horas en una única RTX 4090.

El repositorio tiene un tamaño de 0,3 GB, licencia MIT y 0 descargas en el momento de la consulta. No es un modelo de lenguaje generalista, sino un artefacto de investigación sobre modelos del mundo latentes para planificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LeWM: codificador ViT-tiny (12 capas, 3 cabezas, hidden 192) + predictor autorregresivo de 6 capas (historial 3, 16 cabezas, MLP 2048), embeddings de 192 dimensiones, con regularización SIGReg (peso 0,09) |
| Parametros totales | 18.034.478 (recuento del autor incluyendo todos los submódulos; el paper cita ~15M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como contexto de texto; en planificación: horizonte 5 chunks × 5 pasos de entorno = 25 pasos, horizonte deslizante 5 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo del mundo sobre imágenes/estados, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible explícitamente; el repo ocupa 0,3 GB e incluye checkpoints del entrenamiento (formato exacto no indicado) |

## Arquitectura y entrenamiento

LeWM combina un codificador visual ViT-tiny (12 capas, 3 cabezas de atención, dimensión oculta 192) que produce embeddings de 192 dimensiones, y un predictor autorregresivo de 6 capas con historial de 3 pasos, 16 cabezas de atención y MLP de 2048, regularizado con SIGReg (peso 0,09). Sobre esta base, la reproducción añade dos cabezas MLP auxiliares de 2 capas ocultas (anchura 256, GELU + LayerNorm, entrada 2×192, salida 10): una cabeza de dinámica inversa con pérdida `L_inv = ||h_inv(z_t, z_{t+1}) − a_t||²` sobre t = 0..T−2 de cada ventana de 4 fotogramas, y una cabeza de acciones condicionadas al objetivo con pérdida `L_goal = ||h_goal(z_k, z_{T−1}) − a_k||²` sobre k = 0..T−2. La pérdida total es `L = L_WM + 0.1·L_inv + 0.1·L_goal`. Las cabezas solo se usan en entrenamiento y se descartan en evaluación.

Los datos provienen de `quentinll/lewm-pusht` (`pusht_expert_train.h5`, 2.336.736 fotogramas / 18.685 episodios), con `num_steps=4`, `frameskip=5`, imágenes de 224×224 y split de entrenamiento del 90% con semilla fija 3072. El optimizador es AdamW con lr 5e-5, weight decay 1e-3, batch 128, bf16, grad clip 1.0 y schedule cosine con warmup lineal. Se entrenan 20.000 pasos desde cero para cada brazo (B1 con cabezas, B0 sin cabezas) y B1r continúa B1 otros 20.000 pasos con nuevo ciclo de LR y estado del optimizador reiniciado. Cada ejecución tarda 63–65 minutos en una RTX 4090 a 4,6–5,7 it/s.

La evaluación usa 200 escenarios fijos (semilla 20261223) muestreados de 400 episodios: estado inicial uniforme sobre episodios y filas de 5 pasos, objetivo = estado 25 pasos de entorno después en el mismo episodio, presupuesto de interacción de 50 pasos. El planificador es CEM con 300 candidatos, 30 iteraciones, 30 élites, varianza inicial 1, horizonte 5 chunks × 5 pasos = 25 pasos, horizonte deslizante 5. El coste es la distancia latente al cuadrado entre el embedding final predicho y el del objetivo. El éxito lo determina el propio `eval_state` del entorno. Se documentan además dos experimentos negativos pre-registrados: el coste de consistencia en planificación ACID no ayudó (86,5% vs 90,0%, p = 0,092) y el modelo con cabezas no generalizó mejor que el oficial en 3 de 4 ejes fuera de distribución.

## Capacidades

- Modelo del mundo latente para planificación por búsqueda (CEM) en el entorno PushT.
- Predicción autorregresiva de estados latentes a partir de observaciones visuales de 224×224.
- Aprendizaje de dinámica inversa y de acciones condicionadas al objetivo mediante cabezas auxiliares solo en entrenamiento.
- Planificación con horizonte deslizante (5 chunks de 5 pasos, replanificación tras ejecutar el plan completo).
- Evaluación reproducible con semillas fijas y protocolo emparejado.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, visión general, tool calling, agentes conversacionales ni multilingüismo.

## Casos de uso

- Reproducción de resultados de investigación: validar de forma independiente las ganancias de las cabezas auxiliares DA-LeWM sobre LeWM usando el mismo script y el mismo conjunto de 200 problemas, lo que permite separar el efecto del método del efecto del presupuesto de entrenamiento.
- Estudio de curvas de convergencia: comparar brazos con y sin cabezas a 5k, 10k, 15k y 20k pasos para medir cuánto acelera el entrenamiento la señal auxiliar, con pruebas estadísticas emparejadas (McNemar) ya calculadas.
- Planificación robótica en entornos 2D tipo PushT: usar el modelo entrenado como base para un planificador CEM que selecciona acciones a partir de la distancia latente al objetivo, con un presupuesto de 50 pasos de interacción.
- Línea base para nuevos métodos de regularización o cabezas auxiliares: el protocolo fijo (datos, splits, semillas de CEM, métricas) sirve como referencia reproducible para comparar variantes de modelos del mundo.
- Análisis de generalización fuera de distribución: el repositorio documenta 4 ejes OOD donde el modelo con cabezas no supera al oficial en 3 de ellos, útil para diseñar experimentos de robustez.
- Formación y docencia en modelos del mundo: el código de entrenamiento (~2 horas en una RTX 4090) y la evaluación completa son lo bastante ligeros para usarse en prácticas de laboratorio sobre JEPA, planificación latente y evaluación estadística emparejada.
- Auditoría de protocolos de evaluación: el repositorio señala discrepancias entre el paper (10 épocas para PushT, 20.000 episodios) y el repositorio oficial (`max_epochs: 100`, 18.685 episodios), lo que lo hace útil para revisar cómo se convierten pasos en "porcentaje de cómputo oficial".

## Benchmarks y rendimiento

Resultados emparejados en distribución (200 problemas fijos, semilla 20261223):

| Pasos | B1 con cabezas | B0 sin cabezas | Δ | McNemar (W/L) | p (bilateral) |
|---|---|---|---|---|---|
| 5k | 13,5% (27/200) | 8,5% (17/200) | +5,0 pp | 21 / 11 | 0,110 |
| 10k | 38,0% (76/200) | 20,5% (41/200) | +17,5 pp | 55 / 20 | 1,1e-4 |
| 15k | 73,0% (146/200) | 39,0% (78/200) | +34,0 pp | 80 / 12 | <1e-12 |
| 20k | 78,0% (156/200) | 43,5% (87/200) | +34,5 pp | 80 / 11 | 2,2e-14 |

Comparación con los pesos oficiales congelados y con el modelo extendido:

| Modelo | Pasos | Éxito en 200 problemas | Comparación emparejada |
|---|---|---|---|
| B1r (con cabezas, continuación) | 40k | 90,0% (180/200) | — |
| Pesos oficiales LeWM | — | 87,0% (174/200) | p = 0,263 frente a B1r (empate estadístico, +3 pp) |
| B1 + ACID (coste de consistencia en planificación) | 20k | 86,5% | p = 0,092 frente a B1r (no ayuda) |
| LeWM paper (referencia publicada) | — | 96,0 ± 2,83% | protocolo del paper, no directamente comparable |

El paper de LeWM reporta 96,0 ± 2,83% en PushT con su propio protocolo; el repositorio advierte de que las diferencias de épocas, tamaño del dataset y protocolo de evaluación impiden comparar directamente. El repositorio también indica que el 66% de "B0@20k" citado en otra comparación anterior procede de una ejecución y un protocolo distintos, por lo que no es comparable con el 43,5% de este estudio.

## Requisitos de hardware

- Entrenamiento: una única RTX 4090 es suficiente; cada ejecución de 20.000 pasos tarda 63–65 minutos a 4,6–5,7 it/s en bf16.
- Inferencia y evaluación: no se detalla VRAM exacta, pero el modelo tiene 18.034.478 parámetros y el repo ocupa 0,3 GB, por lo que cabe holgadamente en GPUs de consumo (RTX 4090, RTX 3090, RTX 4080 y similares).
- El planificador CEM (300 candidatos, 30 iteraciones, horizonte 25 pasos) es la parte más costosa en evaluación, no el modelo en sí.
- Opciones de despliegue: no disponibles en la información proporcionada; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo del mundo).
- Latencia y throughput: no disponibles para inferencia; solo se reporta la velocidad de entrenamiento (4,6–5,7 it/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Rendimiento PushT | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kappa2026/lewm-aux-heads-repro` (B1r) | 18.034.478 | Horizonte 25 pasos (5×5), deslizante 5 | 90,0% (180/200) en 200 problemas fijos | MIT | Hugging Face (0 descargas) |
| LeWM oficial (arXiv:2603.19312) | ~15M según paper (18.034.478 contando submódulos) | Mismo protocolo de planificación | 96,0 ± 2,83% según paper; 87,0% (174/200) en la evaluación de esta reproducción | no disponible en esta ficha | Pesos congelados oficiales citados en el repositorio |
| DA-LeWM (arXiv:2608.18746) | no disponible | no disponible | Ganancias grandes reportadas por los autores originales | no disponible | Paper; sin reproducción independiente previa citada |

La comparativa se limita a estos tres por ser los únicos referenciados en la información disponible; no se han encontrado otros modelos comparables en la búsqueda.

## Limitaciones y advertencias

- Modelo de investigación restringido al entorno PushT y a planificación latente; no es un modelo de lenguaje ni un modelo multimodal general.
- El propio repositorio documenta dos resultados negativos: ACID no mejora la planificación (86,5% vs 90,0%, p = 0,092) y el modelo con cabezas no generaliza mejor que el oficial en 3 de 4 ejes fuera de distribución.
- Discrepancias entre paper y repositorio oficial en épocas de entrenamiento (10 vs `max_epochs: 100`) y tamaño del dataset (20.000 vs 18.685 episodios), que afectan a cualquier conversión de pasos a "porcentaje de cómputo oficial".
- El resultado de 96,0 ± 2,83% del paper no es directamente comparable con el 87,0–90,0% de esta reproducción por diferencias de protocolo y datos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni mantenimiento.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- No se dispone de información sobre sesgos, alucinación, cuantizaciones ni formatos de pesos; el modelo no genera texto, por lo que los riesgos típicos de alucinación lingüística no aplican, pero sí los de error de planificación en el entorno.
- El éxito se mide con el `eval_state` del propio entorno PushT; los resultados dependen del planificador CEM y de sus hiperparámetros (300 candidatos, 30 iteraciones, 30 élites).

## Enlaces

- Hugging Face: https://huggingface.co/kappa2026/lewm-aux-heads-repro
- Paper DA-LeWM: arXiv:2608.18746 (citado en los tags y en la model card)
- Paper LeWM: arXiv:2603.19312 (citado en los tags y en la model card)
- Dataset de entrenamiento: `quentinll/lewm-pusht` (`pusht_expert_train.h5`)
