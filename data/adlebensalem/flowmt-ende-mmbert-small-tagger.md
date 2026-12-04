# AdleBenSalem/flowmt-ende-mmbert-small-tagger

## Resumen

flowmt-ende-mmbert-small-tagger es un checkpoint de investigacion para estimacion de calidad (quality estimation, QE) a nivel de palabra en traduccion automatica, concretamente en el par ingles-aleman. Lo desarrolla AdleBenSalem y forma parte de un experimento 2x2 que investiga si aprender a posteditar mejora la deteccion de errores de traduccion. Este checkpoint concreto corresponde a la celda A0B0: un etiquetador (tagger) entrenado solo con borradores sin editar que predice donde hacen falta ediciones, pero no las palabras de reemplazo.

El modelo parte del encoder jhu-clsp/mmBERT-small, un transformer encoder multilingue de la familia mmBERT, con los embeddings de tokens congelados y cabezas de edicion anadidas por encima. Se entrena sobre MLQE-PE version 2 (dominio Wikipedia) con 7.000 frases en-aleman con sus postediciones humanas, durante 2.200 pasos de 16 frases (5 epocas) y tres semillas independientes.

Su relevancia es fundamentalmente metodologica: sirve como referencia base (baseline) dentro de un estudio controlado sobre Edit Flows y postedicion automatica, no como sistema de produccion. Los pesos solo se cargan con el codigo de investigacion `flowmt`, que aun no es publico, y no son un modelo de `transformers` estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-small) con cabezas de edicion; embeddings de tokens congelados |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin versiones cuantizadas publicadas) |
| Idiomas soportados | ingles, aleman |
| Licencia | Apache 2.0 (modelo base mmBERT-small bajo licencia MIT) |
| Formato de pesos | safetensors (`model.safetensors`) mas `experiment.json`; requiere el codigo `flowmt` |

## Arquitectura y entrenamiento

El modelo es un encoder transformer (mmBERT-small) con los embeddings de tokens congelados y cabezas de edicion anadidas para prediccion a nivel de palabra. La tarea es de etiquetado: identificar que tokens del borrador necesitan edicion (decision OK/BAD por palabra), sin generar las palabras de reemplazo. Los umbrales de decision OK/BAD se ajustan sobre el conjunto de desarrollo.

Los datos provienen de MLQE-PE version 2 (licencia CC0), par ingles-aleman, con 7.000 frases de entrenamiento y sus postediciones humanas (commit `2a670a1`). El entrenamiento consta de 2.200 pasos de 16 frases (5 epocas), con tasa de aprendizaje del encoder de 1e-5 y de las cabezas 6,25 veces mayor, elegida entre cinco tasas por MCC de palabra en desarrollo promediado sobre tres semillas, con warm-up y decaimiento coseno. Se publican tres semillas (`seed-0`, `seed-1`, `seed-2`). La innovacion conceptual del experimento global es el uso de estados intermedios de la trayectoria de edicion (Edit Flows, Havasi et al., NeurIPS 2025), aunque esta celda A0B0 solo usa borradores sin editar.

## Capacidades

- Estimacion de calidad a nivel de palabra en traduccion en-aleman: predice que tokens del borrador requieren edicion.
- Estimacion de calidad a nivel de frase: prediccion de HTER mediante la tasa de edicion estimada.
- Deteccion de errores de traduccion (decision OK/BAD por palabra).
- No genera palabras de reemplazo (eso corresponde a la celda A0B1 o A1B1).
- No soporta tool calling ni function calling.
- No esta orientado a agentes ni a razonamiento multi-paso.
- Capacidad multilingue limitada al par ingles-aleman.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.

## Casos de uso

- Investigacion en estimacion de calidad de traduccion: sirve como baseline A0B0 en el estudio 2x2 sobre Edit Flows, permitiendo comparar el efecto de entrenar con borradores frente a trayectorias de edicion.
- Analisis de errores en pipelines de traduccion automatica: dado un borrador en-aleman, marca las palabras sospechosas para revision humana priorizada.
- Priorizacion de revision humana: la prediccion de HTER por frase permite ordenar segmentos por riesgo y asignar esfuerzo de postedicion donde mas se necesita.
- Reproducibilidad de experimentos academicos: las tres semillas y los informes de evaluacion (`eval_dev.json`, `eval_test.json`, `eval_test21.json`) permiten replicar resultados con control de varianza.
- Estudio de correlacion con HTER: la salida de tasa de edicion predicha se puede correlacionar con HTER dorado para validar metricas de QE.
- Docencia y prototipado de QE: ejemplo compacto de etiquetado a nivel de palabra sobre un encoder pequeno para experimentos academicos.

## Benchmarks y rendimiento

Resultados de QE en los dos conjuntos de test de MLQE-PE con etiquetas doradas (`test20` de WMT 2020 y `test21` de WMT 2021), con umbrales OK/BAD ajustados en desarrollo. MCC calculado como en la tarea WMT 2021.

| Semilla | test20 HTER r | test20 MCC palabra | test20 MCC gap | test21 HTER r | test21 MCC palabra | test21 MCC gap |
|---|---|---|---|---|---|---|
| 0 | 0,511 | 0,381 | 0,136 | 0,594 | 0,418 | 0,139 |
| 1 | 0,503 | 0,378 | 0,168 | 0,580 | 0,408 | 0,158 |
| 2 | 0,508 | 0,363 | 0,116 | 0,570 | 0,386 | 0,111 |
| Media ± sd | 0,507 ± 0,004 | 0,374 ± 0,010 | 0,140 ± 0,026 | 0,582 ± 0,012 | 0,404 ± 0,017 | 0,136 ± 0,024 |

Como posteditor, apenas modifica los borradores: TER en `test20` de 17,40 (media de las tres semillas, decodificacion greedy) frente a 17,38 de los borradores sin editar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo ocupa 1,7 GB e incluye tres semillas, por lo que cada checkpoint individual es de menor tamano y cabe con holgura en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; un encoder pequeno de este tipo puede ejecutarse en CPU para inferencia por lotes.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna (RTX 3060 o superior) e incluso en CPU.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa; requiere el codigo de investigacion `flowmt`, no publico, para cargar `model.safetensors` y `experiment.json`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base jhu-clsp/mmBERT-small (encoder multilingue) es el unico punto de comparacion conocido, pero no se ofrecen sus metricas de QE en esta ficha. Las otras celdas del mismo experimento (A0B1, A1B0, A1B1) son las alternativas directas mas apropiadas para comparar, aunque sus resultados no se detallan aqui.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flowmt-ende-mmbert-small-tagger (A0B0) | no disponible | no disponible | QE palabra en-aleman | Apache 2.0 | Pesos publicos, codigo no publico |
| flowmt-ende-mmbert-small-tagger-correction (A0B1) | no disponible | no disponible | QE palabra + reemplazo | Apache 2.0 | Pesos publicos, codigo no publico |
| flowmt-ende-mmbert-small-path (A1B0) | no disponible | no disponible | QE palabra con trayectoria | Apache 2.0 | Pesos publicos, codigo no publico |
| flowmt-ende-mmbert-small-edit-flow (A1B1) | no disponible | no disponible | Edit Flow completo | Apache 2.0 | Pesos publicos, codigo no publico |

## Limitaciones y advertencias

- Pesos cargables unicamente con el codigo de investigacion `flowmt`, aun no publico; no es un modelo de `transformers`.
- Checkpoint de investigacion entrenado con solo 7.000 frases de un unico par de idiomas (Wikipedia); no es un sistema de QE de produccion.
- Como posteditor apenas cambia los borradores (TER 17,40 frente a 17,38 del borrador sin editar).
- Solo cubre ingles-aleman; no generaliza a otros pares sin reentrenamiento.
- No predice palabras de reemplazo, solo donde editar.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un etiquetador, el riesgo se traslada a falsos positivos/negativos en la deteccion de errores.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base mmBERT-small es MIT y el codigo necesario no es publico, lo que limita su uso practico en produccion.
- Dominio restringido (Wikipedia) y sin garantias de robustez fuera de ese registro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdleBenSalem/flowmt-ende-mmbert-small-tagger
- Celda A0B1: https://huggingface.co/AdleBenSalem/flowmt-ende-mmbert-small-tagger-correction
- Celda A1B0: https://huggingface.co/AdleBenSalem/flowmt-ende-mmbert-small-path
- Celda A1B1: https://huggingface.co/AdleBenSalem/flowmt-ende-mmbert-small-edit-flow
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset MLQE-PE: https://github.com/sheffieldnlp/mlqe-pe
- Scripts de evaluacion QE: https://github.com/sheffieldnlp/qe-eval-scripts
