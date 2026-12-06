# BurnyCoder/novelty-es-qwen2.5-0.5b-reward-only-seed0

## Resumen

Novelty ES pilot: reward_only es un ajuste fino del modelo Qwen2.5-0.5B-Instruct desarrollado por BurnyCoder como parte de un experimento de investigacion sobre estrategias evolutivas (evolution strategies, ES) aplicadas al entrenamiento de modelos de lenguaje. El objetivo del experimento es evaluar si anadir un termino de "novedad" al bucle de optimizacion mejora el rendimiento frente a un control que solo usa la recompensa de la tarea. El modelo resultante es un checkpoint de la rama control (reward_only) entrenado sobre la tarea Countdown, un problema aritmetico que consiste en alcanzar un numero objetivo combinando numeros dados con operaciones basicas.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-0.5B-Instruct, con 494.032.768 parametros totales, y se distribuye en formato safetensors bajo licencia Apache 2.0. No es un modelo de proposito general: la model card lo describe explicitamente como una "adaptacion aritmetica solo para investigacion, sin evidencia de mejoras generales del lenguaje". Su relevancia es metodologica, no practica: documenta un experimento preregistrado con auditoria cientifica independiente y mediciones crudas inmutables.

Los resultados publicados muestran una precision greedy del 1,12% en el conjunto de test, frente al 0,29% del modelo original, si bien el autor advierte que esta mejora mezcla ganancias aritmeticas con el aprendizaje del formato de respuesta corta. La hipotesis principal (que la novedad direccional mejora el rendimiento) no quedo respaldada en esta semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros. El ajuste fino no emplea descenso de gradiente clasico sino estrategias evolutivas: se perturban los coeficientes del modelo, se evaluan los candidatos sobre la tarea Countdown y se actualiza segun la recompensa obtenida. La rama reward_only (este checkpoint) usa unicamente la recompensa de la tarea, sin el termino adicional de novedad que define la rama principal del experimento.

El entrenamiento se realizo sobre problemas Countdown, en los que el modelo debe producir una expresion Python valida que alcance un numero objetivo a partir de un conjunto de numeros dados. La model card documenta comprobaciones post-hoc: el termino de novedad aporto de media un 0,18% de la norma de cada vector de coeficientes aplicado en la rama principal, y los coeficientes de ambas ramas empiezan a divergir en la generacion 2, con un coseno de 0,86 en la generacion 19. El autor senala que casi toda la diferencia entre ramas proviene de la divergencia de puntuaciones de tarea, no del termino de novedad directo, y que una sola pareja de semillas no permite distinguir un efecto sistematico de la variabilidad propia de la trayectoria.

## Capacidades

- Generacion de texto y razonamiento aritmetico restringido a la tarea Countdown (combinar numeros con operaciones basicas para alcanzar un objetivo).
- Produccion de expresiones en sintaxis Python restringida, aceptadas por un verificador historico que admite expresiones desnudas o un bloque de respuesta completo.
- Aprendizaje del formato de respuesta corta: el modelo entrenado deja de agotar el limite de tokens (0 de 2048 respuestas alcanzan el tope, frente a 529 de 2048 del original).
- Generacion de multiples expresiones legales por problema (el modelo original tambien las produce, pero con menor frecuencia).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles; el entrenamiento se centra en la tarea aritmetica, no en competencia linguistica general.

## Casos de uso

- Investigacion sobre estrategias evolutivas: sirve como checkpoint de control en experimentos que comparan optimizacion por recompensa pura frente a recompensa con termino de novedad, permitiendo replicar el diseno preregistrado.
- Reproducibilidad de experimentos: al estar acompanado de mediciones crudas inmutables y auditoria cientifica, permite verificar los resultados publicados y reejecutar el analisis estadistico.
- Estudio de formatos de respuesta: util para analizar como el ajuste fino cambia el comportamiento de parada (el modelo original agota tokens; el ajustado no) y la validez sintactica de las expresiones generadas.
- Analisis de legalidad de expresiones: permite estudiar la diferencia entre producir expresiones sintacticamente validas y alcanzar realmente el objetivo aritmetico, con datos desglosados por numero de operandos (tres, cuatro y cinco numeros).
- Docencia sobre evaluacion de modelos: ejemplo concreto de como interpretar intervalos de confianza, pruebas de McNemar y comparaciones pareadas en experimentos con una sola semilla.
- Referencia metodologica para auditorias: el modelo y sus artefactos asociados sirven como plantilla de trazabilidad (revision base fijada, semillas registradas, configuracion de decodificacion anclada) en publicaciones de investigacion.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, agentes ni ninguna aplicacion generalista, segun la propia model card.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (una respuesta greedy por problema):

| Condicion | Precision greedy test | Intervalo 95% | Precision greedy hard (5 numeros) | pass@1 test original | pass@8 test original |
|---|---|---|---|---|---|
| original | 0,29% | 0,10% - 0,54% | 0,10% | 0,12% | 0,89% |
| main | 1,12% | 0,68% - 1,61% | 0,00% | 0,27% | 2,06% |
| reward_only | 1,12% | 0,68% - 1,61% | 0,10% | 0,22% | 1,67% |

Datos adicionales de la model card: el modelo original alcanzo el limite de tokens en 529 de 2048 respuestas, mientras que ambas ramas entrenadas en 0 de 2048. En problemas con solucion solo por resta, la precision fue del 0,28% en ambas ramas entrenadas. La comparacion principal frente al control arrojo una diferencia de +0,000 puntos porcentuales (intervalo pareado del 95%: -0,244 a +0,244) y un valor p exacto de McNemar bilateral de 1.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16 para los 494 millones de parametros, mas overhead de activaciones y cache KV; el repo ocupa 1,0 GB.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para inferencia lenta.
- GPU recomendadas para experimentacion: cualquier GPU con al menos 4-8 GB de VRAM; para reentrenar con estrategias evolutivas se requiere evaluar muchos candidatos, por lo que conviene una GPU dedicada.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible); llama.cpp y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: la model card advierte que las horas de pared registradas no son medidas de horas de computo GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision Countdown (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| novelty-es-qwen2.5-0.5b-reward-only-seed0 | 494 M | no disponible | 1,12% greedy | apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (original) | 494 M | no disponible | 0,29% greedy | apache-2.0 | Hugging Face |
| novelty-es-qwen2.5-0.5b (rama main) | 494 M | no disponible | 1,12% greedy | apache-2.0 | Hugging Face (mismo autor) |

La comparacion con modelos de proposito general del mismo tamano no resulta significativa porque este checkpoint solo esta adaptado a la tarea Countdown y no conserva necesariamente las capacidades conversacionales del modelo base. No se dispone de datos de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de investigacion: la model card indica "sin evidencia de mejoras generales del lenguaje"; no debe usarse como modelo conversacional o de proposito general.
- Precision absoluta muy baja (1,12% greedy), insuficiente para cualquier aplicacion practica de resolucion de Countdown.
- La mejora frente al original mezcla ganancias aritmeticas con el aprendizaje del formato de respuesta corta; no se puede atribuir solo a mejor razonamiento.
- La hipotesis principal del experimento no quedo respaldada en esta semilla; los intervalos excluyen la variabilidad entre semillas de entrenamiento.
- Una sola pareja de semillas: no permite distinguir efectos sistematicos de variabilidad especifica de la semilla.
- La validez de expresiones empeora en problemas de cinco numeros respecto al modelo original, por lo que la mejora no se transfiere de forma uniforme.
- El scorer historico aceptaba un bloque de respuesta aunque apareciera un delimitador extra; aplicar una lectura balanceada de etiquetas cambiaria 9 recompensas de la rama de novedad y 11 del control en esta etapa, con un efecto neto de +0,000 puntos porcentuales en las salidas finales.
- Penalizacion de repeticion de 1,1 heredada en ambas rutas de decodificacion.
- Riesgo de alucinacion y sesgos: no documentados especificamente, pero aplican los del modelo base Qwen2.5-0.5B-Instruct.
- Licencia Apache 2.0 permite uso comercial, pero el propio autor desaconseja cualquier uso fuera de investigacion dada la ausencia de capacidades generales verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/novelty-es-qwen2.5-0.5b-reward-only-seed0
- Repositorio del proyecto (preregistro, codigo, procedencia): https://github.com/BurnyCoder/evolutionary-strategies-novelty-search-llm-training
- Auditoria cientifica independiente: https://github.com/BurnyCoder/evolutionary-strategies-novelty-search-llm-training/blob/main/reports/reviews/scientific-audit-2026-11-26.md
- Revision independiente (2026-12-05): https://github.com/BurnyCoder/evolutionary-strategies-novelty-search-llm-training/blob/main/reports/reviews/neurips-review-2026-12-05.md
- Mediciones crudas inmutables: https://huggingface.co/datasets/BurnyCoder/novelty-es-pilot-artifacts/tree/949e2dcb385bc2b7088c40444ef879b76596317d
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Configuracion de decodificacion anclada: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/7ae557604adf67be50417f59c2c2f167def9a775/generation_config.json
- Configuracion de truncado de MiniLM: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/blob/1110a243fdf4706b3f48f1d95db1a4f5529b4d41/sentence_bert_config.json
- Sintaxis de expresiones Python del verificador: https://docs.python.org/3.12/reference/expressions.html
