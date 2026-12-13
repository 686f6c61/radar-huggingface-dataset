# Modusnsus/laya-typed-decisions-multilingual

## Resumen

laya-typed-decisions-multilingual es un modelo de clasificación de texto desarrollado por Modusnsus como fine-tune comunitario del encoder multilingüe convaiinnovations/laya-multilingual. Su función es actuar como una "cabeza de decisión" de tipo System One: recibe el estado o traza de un agente (herramientas usadas, errores, violaciones de restricciones, acciones irreversibles) junto con preguntas tipadas y devuelve decisiones calibradas en tiempo de milisegundos sobre CPU. Resuelve el problema de enrutamiento y supervisión de trazas de agentes: qué hacer con la traza, si requiere revisión humana y cómo terminó la tarea.

El modelo cuenta con 421.293.830 parámetros reales según los pesos en safetensors (la model card menciona 322M, discrepancia que conviene tener en cuenta), se distribuye bajo licencia Apache 2.0 y se apoya en la librería transformers. Está entrenado con la receta pública oficial sobre el dataset LocalLLaMA/typed-decisions y combina tres tipos de pregunta: elección entre opciones (choice), sí/no (noul) y puntuación ordinal (score).

Su relevancia actual radica en que ofrece una alternativa ligera y desplegable en CPU para la supervisión de agentes, con métricas declaradas que superan a la versión inglesa publicada y a varios sistemas cerrados en el mismo benchmark. No obstante, el propio autor advierte de limitaciones de robustez frente al renombrado de opciones y de que aún no hay evaluación por idioma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-base multilingüe) con cabezas de decisión |
| Parámetros totales | 421.293.830 (según safetensors; la model card indica 322M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | multilingüe (sin lista explícita; se mencionan comprobaciones en zh, es y ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del encoder multilingüe mmBERT-base (convaiinnovations/laya-multilingual) y añade cabezas de decisión entrenadas para tres tipos de tarea: choice (selección de una opción entre un conjunto de criterios, devolviendo argmax y vector completo de probabilidades), noul (pregunta binaria sí/no con probabilidad calibrada) y score (puntuación sobre una escala ordinal, devolviendo puntuación esperada y probabilidades por nivel). El entrenamiento se realizó con la receta pública oficial, el notebook de Kaggle 2xT4 sin modificaciones, sobre el dataset LocalLLaMA/typed-decisions.

La calibración se ajustó con temperaturas sobre un slice held-out del entrenamiento (choice 1.11, score 1.05, noul 1.20); el autor advierte que ese slice sigue siendo in-distribution para el benchmark, por lo que la cifra de calibración debe considerarse optimista. Un diagnóstico de robustez (ronda 4) muestra que renombrar las claves de las opciones provoca cambios en el 11,8% (nombres neutros) y el 17,5% (nombres aleatorios) de las decisiones de choice, con una pérdida de unos 4,5 puntos de accuracy, lo que indica que la cabeza se apoya en los nombres semánticos de las opciones y no solo en los textos de la rúbrica. Se ha planificado augmentación de sistemas de nombres para la siguiente ronda de entrenamiento.

## Capacidades

- Clasificación de decisiones tipadas sobre trazas de agentes: elección entre opciones (choice), sí/no (noul) y puntuación ordinal (score).
- Devolución de probabilidades completas por opción y confianza calibrada por respuesta (answer_confidence) apta para umbrales de gating.
- Inferencia en CPU en tiempo de milisegundos, adecuada para supervisión en línea.
- Enrutamiento de trazas: decidir entre continuar, observar, revisar por humano o detener.
- Evaluación de necesidad de revisión humana mediante la cabeza noul.
- Comportamiento multilingüe parcial: comprobaciones puntuales en chino, español y japonés, con supervivencia del enrutamiento choice tras el fine-tune; la calibración de la cabeza score cambió en no inglés (mejoras direccionales y una regresión en japonés).
- No dispone de tool calling, generación de texto libre ni razonamiento multi-paso; es un clasificador de decisiones, no un LLM generativo.

## Casos de uso

- Supervisión de agentes en producción: dado el estado de una traza (pasos, errores de herramienta, violaciones de restricciones, acciones irreversibles), el modelo decide si continuar, observar, derivar a revisión humana o detener, con latencia de milisegundos en CPU.
- Enrutamiento de alertas de observabilidad: integrar la cabeza noul para determinar con confianza calibrada si una traza requiere revisión humana, reduciendo el volumen de alertas enviadas a los equipos de guardia.
- Puerta de seguridad previa a acciones irreversibles: usar la salida de choice y answer_confidence para bloquear o escalar acciones de agentes antes de ejecutarlas, aprovechando el vector de probabilidades completo.
- Puntuación de calidad de trazas: emplear la cabeza score para calificar trazas en una escala ordinal (por ejemplo, calidad de cumplimiento de restricciones) y agregar métricas de operación.
- Filtrado y muestreo de trazas para auditoría: clasificar lotes de trazas y seleccionar las que caen cerca de fronteras de decisión (como continue/observe) para revisión posterior.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU, puede integrarse en servicios de backend o sidecars sin GPU, útil en pipelines de CI/CD o en clústeres sin aceleradores.
- Evaluación comparativa interna de agentes: usar el modelo como juez ligero y calibrado para comparar versiones de un agente sobre el mismo conjunto de trazas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), split oficial all/test, 400 casos / 2.000 decisiones, argmax frente a etiqueta gold:

| Modelo | choice | noul | score | total |
|---|---|---|---|---|
| laya-multilingual (zero-shot) | 0.295 | 0.497 | 0.286 | 0.352 |
| laya-typed-decisions-multilingual (este checkpoint) | 0.752 | 0.862 | 0.759 | 0.7875 |
| laya-typed-decisions (publicado, encoder inglés) | — | — | — | 0.766 |
| meraGPT Decider 1 (cerrado, zero-shot, leaderboard) | — | — | — | 0.768 |
| TypeSafe Jev 1.13.0 (cerrado, medido por la dataset card) | — | — | — | 0.727 |

ECE del checkpoint tal como se distribuye (confianza max-prob, 10 bins): 0.159, frente a 0.213 del laya-typed-decisions oficial en el mismo split y binning. El autor advierte que las cifras ECE de otras model cards proceden de arneses distintos y no son comparables.

Diagnóstico de robustez al renombrado de opciones (600 decisiones choice): 11,8% de cambios con nombres neutros (McNemar p=0.0007) y 17,5% con nombres aleatorios (p=0.014); accuracy 0.752 → 0.707 / 0.710.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 421M parámetros en fp32 el peso ronda 1,7 GB, y en fp16 unos 0,85 GB, aunque el autor no publica requisitos.
- GPU recomendadas: no disponible; el autor entrena con 2xT4 en Kaggle y reporta ejecución en CPU para inferencia.
- Cabe en GPU de consumo: previsiblemente sí por tamaño, aunque no hay confirmación oficial en la información disponible.
- Opciones de despliegue: librería laya (pip install laya) con laya.load; compatible con transformers; endpoints_compatible según los tags.
- Latencia y throughput: el autor afirma latencia de milisegundos en CPU, sin cifras concretas publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Total benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laya-typed-decisions-multilingual | 421M (safetensors) | no disponible | 0.7875 | Apache 2.0 | Hugging Face |
| laya-typed-decisions (encoder inglés) | no disponible | no disponible | 0.766 | no disponible | Hugging Face |
| meraGPT Decider 1 | no disponible | no disponible | 0.768 | cerrado | leaderboard |
| TypeSafe Jev 1.13.0 | no disponible | no disponible | 0.727 | cerrado | comercial |

## Limitaciones y advertencias

- Sensibilidad al nombre de las opciones: renombrar las claves de criteria altera hasta el 17,5% de las decisiones choice y reduce la accuracy unos 4,5 puntos; la cabeza se apoya en nombres semánticos como stop o success.
- Calibración optimista: las temperaturas se ajustaron sobre un slice held-out que sigue siendo in-distribution para el benchmark; el ECE de 0.159 debe tomarse con cautela.
- Sin evaluación de accuracy por idioma: el autor no reclama cifras multilingües; solo hay comprobaciones puntuales en zh, es y ja, con una regresión de calibración en japonés.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de decisiones erróneas en trazas fuera de distribución.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base convaiinnovations/laya-multilingual.
- Métricas no verificadas (verified: false) y de un único autor comunitario; el modelo tiene 0 descargas y 0 likes en el momento de la consulta.
- No es un LLM generativo: no soporta tool calling, agentes multi-paso ni generación libre; su uso está acotado a clasificación de decisiones tipadas.

## Enlaces

- Hugging Face: https://huggingface.co/Modusnsus/laya-typed-decisions-multilingual
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Paper citado: https://arxiv.org/abs/2609.26758
- Repositorio del autor: https://github.com/modusensus
- Discusión con resultados y comprobaciones multilingües: https://github.com/NandhaKishorM/laya/discussions/482
- Issue de referencia: https://github.com/NandhaKishorM/laya/issues/320
- Dataset: LocalLLaMA/typed-decisions (en Hugging Face)
