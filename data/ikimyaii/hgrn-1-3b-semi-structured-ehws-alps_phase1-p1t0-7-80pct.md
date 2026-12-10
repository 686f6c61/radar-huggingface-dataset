# ikimyaii/HGRN-1.3B-semi-structured-EHWS-ALPS_phase1-p1t0.7-80pct

## Resumen

HGRN-1.3B-semi-structured-EHWS-ALPS_phase1-p1t0.7-80pct es una variante podada del modelo base fla-hub/hgrn-1.3B-100B, publicado por el usuario ikimyaii en Hugging Face. El modelo aplica una poda semi-estructurada del 80 % de los pesos en las capas lineales, manteniendo exactamente el mismo número de pesos no nulos (el 20 % superior) en cada fila de cada capa podada. Los embeddings y la lm_head no se podan. El resultado son 1.364.396.032 parámetros almacenados en float32 con los ceros incluidos, lo que ocupa unos 5,5 GB en el repositorio.

El modelo base HGRN es una arquitectura de red neuronal recurrente lineal (linear attention recurrente) desarrollada por el grupo FLA (flash-linear-attention), entrenada sobre 100.000 millones de tokens. Esta variante concreta no es un modelo nuevo entrenado desde cero, sino un artefacto de investigación sobre técnicas de compresión: el método EHWS (siglas del repositorio del autor) combina poda ADMM estilo ALPS en dos fases con un ajuste fino de los pesos conservados.

La relevancia de esta ficha es doble: por un lado, documenta un experimento reproducible de poda semi-estructurada sobre un transformer recurrente de 1.300 millones de parámetros; por otro, sirve como referencia de comparación frente a métodos alternativos (ELSA row-wise y ELSA unstructured) publicados por el mismo autor. El modelo está pensado para investigación en compresión de modelos, no como modelo de producción listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGRN (recurrente lineal / linear attention), transformer recurrente |
| Parametros totales | 1.364.396.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base entrena con secuencias de 2.048 tokens) |
| Tipos de cuantizacion | no disponible (pesos guardados en float32 con ceros) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (float32) |
| Poda | 80 % semi-estructurada, misma densidad por fila (79,99 % medido) |
| Capas podadas | 168 capas lineales |
| Modelo base | fla-hub/hgrn-1.3B-100B |
| Tamano del repo | 5,5 GB |

## Arquitectura y entrenamiento

El modelo base HGRN es una arquitectura recurrente lineal (linear attention) que sustituye la atención cuadrática de los transformers clásicos por una recurrencia de coste lineal en la longitud de secuencia. Esta variante conserva la arquitectura intacta y solo modifica los pesos de las capas lineales mediante poda. Los embeddings y la cabeza de lenguaje (lm_head) no se podan, y las normas tampoco se eliminan.

El proceso de poda EHWS consta de dos fases. La fase 1 poda cada capa de forma independiente hasta el 70 % usando ADMM estilo ALPS, con 256 secuencias de C4, y reajusta los pesos conservados. La fase 2 entrena el modelo completo con ADMM sobre una pérdida combinada de entropía cruzada y destilación de conocimiento (alpha 0,5), podando el resto hasta el 80 %. La configuración de la fase 2 es: 128 rondas de 32 pasos, batch 8, semilla 0, learning rate 6e-4 con decaimiento lineal, lambda 1e-2, Adam con beta2 0,95, pesos en fp32 y forward en bf16, sobre 32.768 secuencias de C4 de 2.048 tokens. Las normas, embeddings y lm_head también se entrenan durante esta fase. El entrenamiento completo duró 3,7 horas en una única A100 de 40 GB, con los mismos hiperparámetros para todos los modelos comparados, sin ajuste por modelo.

## Capacidades

- Generación de texto autorregresiva: el modelo es un causal language model y puede generar texto, aunque su calidad se ve degradada por la poda agresiva.
- Razonamiento básico y respuesta a preguntas: mantiene cierta capacidad en tareas de elección múltiple, con caídas notables respecto al modelo denso.
- Capacidades multilingües: no disponible; no se documentan idiomas soportados.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se documenta.
- Capacidades especiales (thinking mode, visión, audio): no disponible.
- Uso principal: artefacto de investigación para evaluar técnicas de poda semi-estructurada sobre arquitecturas recurrentes lineales.

## Casos de uso

- Investigación en compresión de modelos: sirve como punto de comparación reproducible frente a ELSA row-wise y ELSA unstructured, con métricas de perplejidad y precisión zero-shot documentadas. Es adecuado porque el autor publica el código y los resultados completos en `results.json`.
- Estudio de poda semi-estructurada por filas: permite analizar cómo afecta la restricción de densidad uniforme por fila al rendimiento en comparación con la poda no estructurada. Útil para investigadores que diseñan nuevos algoritmos de sparsity.
- Evaluación de arquitecturas recurrentes lineales bajo compresión: al estar basado en HGRN, permite estudiar si las arquitecturas de atención lineal toleran mejor o peor la poda que los transformers clásicos.
- Reproducción de experimentos con ADMM: el repositorio de GitHub del autor incluye el código del método EHWS, por lo que este modelo sirve como salida de referencia para validar implementaciones.
- Benchmarking de pipelines de evaluación: el modelo se ha evaluado con lm-evaluation-harness en 0-shot, lo que permite integrarlo en suites de evaluación comparativa de modelos comprimidos.
- Docencia y divulgación: ejemplo práctico de cómo la poda al 80 % degrada la perplejidad de 11,81 a 40,31 en WikiText-2, útil para explicar el coste real de la compresión agresiva.

## Benchmarks y rendimiento

Perplejidad con el código de evaluación de ELSA (WikiText-2 y C4, fp16), una ejecución con semilla 0:

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso (base) | 11,81 | 16,09 |
| Este modelo (EHWS row-wise) | 40,31 | 29,82 |
| ELSA row-wise | 58,79 | 40,30 |
| ELSA unstructured | 54,72 | 35,98 |
| EHWS fase 1 directa a 80 % (v1) | 46,49 | 34,58 |

Precisión zero-shot (lm-evaluation-harness, 0-shot):

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2432 | 0,1962 |
| arc_easy | 0,5644 | 0,4040 |
| boolq | 0,5758 | 0,6147 |
| hellaswag | 0,3828 | 0,2954 |
| openbookqa | 0,2300 | 0,1460 |
| rte | 0,5379 | 0,5162 |
| winogrande | 0,5288 | 0,4957 |
| media | 0,4376 | 0,3812 |

Densidad medida: 79,99 % de sparsity. Todas las filas tienen el mismo número de no nulos, verificado en las 168 capas podadas.

## Requisitos de hardware

- VRAM estimada para inferencia: al guardarse en float32 con los ceros, los pesos ocupan unos 5,5 GB; en la práctica, la VRAM necesaria ronda los 6-7 GB en fp32, y puede reducirse si se recomprime a bf16 o fp16 (aunque los ceros siguen ocupando espacio en el almacenamiento).
- GPU recomendadas: el entrenamiento se realizó en una A100 de 40 GB; para inferencia basta con una GPU consumer de gama media-alta.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores), siempre que se gestione correctamente el formato de pesos.
- Opciones de despliegue: requiere la librería `flash-linear-attention` y carga con `trust_remote_code=True` en Transformers. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WikiText-2 (ppl) | C4 (ppl) | Media zero-shot | Licencia |
|---|---|---|---|---|---|---|
| Este modelo (EHWS row-wise 80 %) | 1,36 B | no disponible | 40,31 | 29,82 | 0,3812 | no disponible |
| ELSA row-wise 80 % | 1,36 B (base) | no disponible | 58,79 | 40,30 | no disponible | no disponible |
| ELSA unstructured 80 % | 1,36 B (base) | no disponible | 54,72 | 35,98 | no disponible | no disponible |
| Denso (fla-hub/hgrn-1.3B-100B) | 1,36 B | no disponible | 11,81 | 16,09 | 0,4376 | no disponible |

## Limitaciones y advertencias

- Degradación severa del rendimiento: la perplejidad en WikiText-2 se multiplica por más de 3,4 respecto al modelo denso (de 11,81 a 40,31), y la media zero-shot cae 5,6 puntos (de 0,4376 a 0,3812). No es apto para producción sin una evaluación específica de la tarea.
- Poda semi-estructurada con ceros almacenados: los pesos se guardan en float32 con los ceros incluidos, por lo que el ahorro real de memoria y cómputo no es directo; se necesita hardware o librerías que exploten la sparsity estructurada para obtener ventajas.
- Riesgo de alucinación: no se documenta, pero es esperable un aumento del riesgo dada la degradación de la perplejidad.
- Sesgos conocidos: no disponibles; no se documenta ningún análisis de sesgos.
- Limitaciones de idioma: no se especifican idiomas soportados; el modelo base se entrena mayoritariamente con datos en inglés (C4), lo que probablemente limita el rendimiento en castellano.
- Restricciones de licencia: la licencia no está disponible, por lo que no puede confirmarse el uso comercial. Debe consultarse la licencia del modelo base fla-hub/hgrn-1.3B-100B antes de cualquier uso.
- Dependencia de código remoto: requiere `trust_remote_code=True` y la librería `flash-linear-attention`, lo que añade superficie de riesgo en entornos de producción.
- Un solo run con semilla 0: los resultados no incluyen intervalos de confianza ni múltiples semillas, por lo que la variabilidad no está cuantificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/HGRN-1.3B-semi-structured-EHWS-ALPS_phase1-p1t0.7-80pct
- Modelo base: https://huggingface.co/fla-hub/hgrn-1.3B-100B
- Variante ELSA row-wise: https://huggingface.co/ikimyaii/HGRN-1.3B-semi-structured-ELSA-80pct
- Variante ELSA unstructured: https://huggingface.co/ikimyaii/HGRN-1.3B-unstructured-ELSA-80pct-lam1e-3
- Variante EHWS v1 (fase 1 directa a 80 %): https://huggingface.co/ikimyaii/HGRN-1.3B-semi-structured-EHWS-80pct-v1
- Código del método EHWS: https://github.com/KimiaGholami/EHWS/tree/main/semi-structured
