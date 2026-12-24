# Kilerd/mini-jev-opendal-v2

## Resumen

Mini-Jev `v2` es un par de modelos de decisión especializados en el etiquetado automático de issues y pull requests de GitHub para el proyecto Apache OpenDAL. Lo desarrolla Kilerd y se distribuye como modelos ONNX cuantizados en INT8 (QInt8), pensados para ejecutarse en una única CPU sin dependencias de PyTorch ni llamadas a APIs de LLM en la nube.

El modelo parte de los encoders Ettin de JHU CLSP (`jhu-clsp/ettin-encoder-32m` y `jhu-clsp/ettin-encoder-68m`) y se destila y afina específicamente para la tarea de clasificación de etiquetas (componentes, tipo de cambio, veto de ediciones incidentales) sobre el histórico de OpenDAL. Hay dos variantes: una destilada de 32M parámetros (33,15 MB) recomendada por defecto y una completa de 68M parámetros (70,02 MB) orientada a máxima precisión.

Su relevancia radica en que demuestra que un modelo compacto de menos de 70 MB puede acercarse al rendimiento de un LLM en la nube de 27B en una tarea acotada de triaje de repositorio, con latencias de 111-289 ms en un solo núcleo y un consumo de memoria inferior a 350 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (base Ettin de JHU CLSP) con cabeza de decisión en dos etapas (Stage-1 + Stage-2) en un único grafo ONNX |
| Parametros totales | 32,48M (variante 32m) / 69,20M (variante 68m) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QInt8 simétrico (cabeza `decision_head` en FP32) |
| Idiomas soportados | No disponible (entrenado sobre issues y PRs de OpenDAL, predominantemente en inglés) |
| Licencia | MIT |
| Formato de pesos | ONNX (`mini_jev_int8.onnx`), tokenizer Fast Hugging Face en JSON |

## Arquitectura y entrenamiento

El modelo se basa en los encoders Ettin de JHU CLSP (32,48M y 69,20M parámetros) y se exporta como un grafo ONNX único que integra las dos etapas de decisión (Stage-1 de selección de candidatos y Stage-2 de clasificación fina). La cuantización es QInt8 simétrico, manteniendo la cabeza de decisión en FP32 para reducir la deriva de logits (9-18 veces menor que la versión `v1` en QUInt8) y acelerar el forward pass un 36% en un solo núcleo de CPU.

El entrenamiento utiliza el histórico de OpenDAL con partición estricta sin fuga de datos: entrenamiento con los ítems `#3000-#9549` (6.026 ítems, 3.400 diffs de PR), calibración en `#9550-#9714` y test ciego reservado `#9715-#9925`. Se aplicó destilación de conocimiento de la variante 68m hacia la 32m. Entre las innovaciones destacan la inyección de evidencia por candidato (ficheros del PR, churn, señales de diff, roles de fichero) directamente en los tokens de opción de cada candidato, preservando equivarianza a permutaciones (3,22e-6 en 32m) e invarianza al número de candidatos, y la extracción de señales de diff y extensión en menos de 0,5 ms.

## Capacidades

- Clasificación de etiquetas de componentes para issues y pull requests de GitHub.
- Predicción del tipo de cambio en PRs (bug, feature, chore, build, test, docs, etc.).
- Veto de ediciones incidentales en PRs (detección de cambios no relacionados).
- Selección de candidatos con umbrales de tres niveles calibrados post-cuantización.
- Salida con temperatura escalada y métricas de confianza (ECE) para gating de precisión.
- Inferencia puramente en CPU con ONNX Runtime, sin `torch`, `transformers` ni `pandas`.
- No es un modelo generativo: no produce texto libre ni soporta tool calling, agentes o razonamiento multi-paso.

## Casos de uso

- Etiquetado automático de issues en CI: el modelo se integra en GitHub Actions sobre `ubuntu-slim` y asigna componentes y tipo a cada issue entrante sin secretos de API ni coste de nube, con latencia p50 de 111 ms en un núcleo.
- Triaje de pull requests en repositorios grandes: clasifica el tipo de cambio (bug, feature, chore, build, test, docs) y detecta ediciones incidentales para pedir revisión o separar PRs, usando las señales de diff extraídas en menos de 0,5 ms.
- Gating de precisión en pipelines de revisión: la calibración con temperatura y los umbrales de tres niveles permiten operar con `Cov@95%P` o `Cov@98%P`, derivando a revisión humana solo los casos de baja confianza.
- Clasificación de issues paraguas con múltiples componentes: la recuperación léxica de cuerpo completo elimina la truncación Top-K de `v1` y eleva el recall de Stage-1 del 68,6% al 98-100%.
- Despliegue en entornos con recursos mínimos: con 33-70 MB de disco y menos de 350 MB de RSS, cabe en runners de CI con un solo núcleo y sin GPU.
- Automatización de mantenimiento de repositorios Apache: el modelo está entrenado sobre el histórico real de OpenDAL, por lo que se adapta a sus convenciones de etiquetado y componentes.
- Filtrado previo antes de un LLM: puede actuar como primera etapa que resuelve la mayoría de los casos y solo escala a un modelo mayor los de baja confianza.

## Benchmarks y rendimiento

Test ciego auditado por humanos de 120 ítems de OpenDAL (`#9715-#9925`, 84 PRs y 36 issues):

| Modelo | Tamano / p50 1 nucleo / RSS | PR Choice Acc / Macro-F1 | PR ECE | PR Cov@95%P / Cov@98%P / Cov@100%P | PR Comp P / R / Micro-F1 | Issue Choice Acc / Macro-F1 |
|---|---|---|---|---|---|---|
| Reglas deterministas (B0) | ~0 / 1 ms / — | 91,7% / 75,8% | 0,032 | 53,6% / 9,5% / — | 81,0 / 97,0 / 88,3% | 83,3% / 33,0% |
| TF-IDF + LogReg (B1a) | ~4 MB / 1 ms / 65 MB | 88,1% / 72,2% | 0,290 | 88,1% / 82,1% / — | 80,3 / 97,0 / 87,9% | 91,7% / 35,3% |
| Mini-Jev v1 (32m, QUInt8) | 33,16 MB / 134 ms / 164 MB | 95,2% / 91,9% | 0,066 | 100,0% / 91,7% / 86,9% | 89,2 / 90,1 / 89,7% | 94,4% / 56,8% |
| Mini-Jev v2 (32m Distilled, QInt8) | 33,15 MB / 111 ms / 224 MB | 96,4% / 97,9% | 0,067 | 100,0% / 90,5% / 69,0% | 93,9 / 92,1 / 93,0% | 94,4% / 56,8% |
| Mini-Jev v2 (68m Full, QInt8) | 70,02 MB / 289 ms / 314 MB | 95,2% / 97,0% | 0,083 | 100,0% / 94,0% / 91,7% | 94,1 / 94,1 / 94,1% | 94,4% / 57,1% |
| Ref: Qwen 3.8 (27B, nube) | 27B / ~2,5 s / nube | 98,8% / 98,7% | N/A | N/A | 99,0 / 100,0 / 99,5% | 100,0% / 60,0% |

El Macro-F1 de issues tiene un techo teórico del 60,0% porque solo aparecen 3 de las 5 categorías en el test. En el test ciego completo de OpenDAL (`#9715-#9925`, 123 PRs etiquetados y 53 issues no nocturnos) los resultados están parcialmente truncados en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; se ejecuta en CPU con ONNX Runtime.
- Memoria: pico RSS de 223,6 MB (variante 32m) y 314,0 MB (variante 68m) en ORT puro.
- Disco: 33,15 MB (32m) y 70,02 MB (68m) para el fichero ONNX, más tokenizer y ficheros de calibración.
- CPU: un solo núcleo es suficiente; latencias E2E p50/p95 de 111,4/178,0 ms (32m) y 289,2/445,4 ms (68m).
- GPU recomendadas: no aplica; cualquier CPU moderna sirve.
- Despliegue: ONNX Runtime puro, sin dependencias de PyTorch ni Transformers; integrable en GitHub Actions `ubuntu-slim` con menos de 80 MB de disco, menos de 500 ms E2E y menos de 350 MB de RSS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (PR Acc / Macro-F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini-Jev v2 32m | 32,48M | No disponible | 96,4% / 97,9% | MIT | ONNX en Hugging Face |
| Mini-Jev v2 68m | 69,20M | No disponible | 95,2% / 97,0% | MIT | ONNX en Hugging Face |
| TF-IDF + LogReg (B1a) | ~4 MB | No aplica | 88,1% / 72,2% | No disponible | Baseline del propio repo |
| Qwen 3.8 (27B, nube) | 27B | No disponible | 98,8% / 98,7% | No disponible | API en la nube |

## Limitaciones y advertencias

- Ámbito muy restringido: entrenado exclusivamente sobre el histórico de Apache OpenDAL; el rendimiento fuera de ese repositorio o de sus convenciones de etiquetado no está validado.
- No es un modelo generativo: no produce texto, explicaciones ni código; solo emite decisiones de clasificación.
- Riesgo de alucinación bajo en el sentido generativo, pero puede asignar etiquetas incorrectas en casos ambiguos; los umbrales de confianza y el gating por cobertura mitigan este riesgo.
- Idiomas: la información disponible no detalla cobertura multilingüe; los datos de entrenamiento son issues y PRs de OpenDAL, mayoritariamente en inglés.
- Sesgo de dominio: el vocabulario y las señales de diff están ajustados a las convenciones de OpenDAL; otros proyectos pueden requerir reentrenamiento o calibración.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los modelos base Ettin de JHU CLSP.
- En producción, la variante 32m tiene menor cobertura a precisión 100% (69,0% frente al 91,7% de la 68m) en PRs; para gating estricto se recomienda la 68m.

## Enlaces

- Hugging Face: https://huggingface.co/Kilerd/mini-jev-opendal-v2
- Repositorio de código, pipeline y evaluación: https://github.com/Kilerd/jev-labeler
- Issue de referencia en Apache OpenDAL: https://github.com/apache/opendal/issues/9913
- Modelo base Ettin 32m: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Modelo base Ettin 68m: https://huggingface.co/jhu-clsp/ettin-encoder-68m
