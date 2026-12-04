# AdleBenSalem/flowmt-ende-mmbert-small-tagger-correction

## Resumen

flowmt English-German mmBERT-small tagger-correction es un checkpoint de investigación para estimación de calidad (quality estimation, QE) a nivel de palabra y de frase en traducción automática, desarrollado por AdleBenSalem. El modelo parte del encoder jhu-clsp/mmBERT-small (licencia MIT) con los embeddings de tokens congelados y cabezas de edición añadidas, y se entrena sobre MLQE-PE v2 (inglés-alemán, 7.000 frases con post-edición humana). Su objetivo no es traducir, sino predecir dónde un borrador de traducción necesita edición y qué palabra de reemplazo corresponde.

Forma parte de un experimento factorial 2x2 que investiga si aprender a post-editar mejora la detección de errores de traducción. Esta celda (A0B1) se entrena solo con borradores sin editar y predice tanto las posiciones de edición como las palabras de reemplazo, a diferencia de la celda A0B0 (que predice solo posiciones) y de las celdas A1B0 y A1B1 (que incorporan estados intermedios de la ruta de edición según Edit Flows, Havasi et al., NeurIPS 2025).

Es relevante porque explora la intersección entre estimación de calidad, post-edición automática y discrete flow matching con un encoder pequeño (mmBERT-small), y porque publica resultados con tres semillas sobre los test sets de WMT 2020 y WMT 2021, lo que permite reproducir y comparar. No obstante, es un artefacto de investigación: los pesos no se cargan con transformers, sino con un código propio no publicado, y el modelo no está pensado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-small) con embeddings de tokens congelados y cabezas de edición superpuestas |
| Parametros totales | no disponible (el repo ocupa 1,7 GB, pero no se detalla el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precisión original) |
| Idiomas soportados | inglés y alemán (par de traducción en-de) |
| Licencia | Apache 2.0 (modelo base mmBERT-small bajo licencia MIT) |
| Formato de pesos | safetensors (model.safetensors) más configuración experiment.json |

## Arquitectura y entrenamiento

El modelo es un encoder mmBERT-small (familia de BERT multilingüe pequeño de JHU CLSP) con los embeddings de tokens congelados y cabezas de predicción de edición añadidas en la parte superior. Sobre cada token del borrador, el modelo produce una decisión de edición (mantener o sustituir) y, en esta celda, también la palabra de reemplazo. La innovación metodológica no está en la arquitectura, sino en el diseño experimental: cuatro celdas que comparten arquitectura, datos y presupuesto de entrenamiento para aislar el efecto de (a) entrenar sobre borradores o sobre la ruta de edición completa (Edit Flows) y (b) aprender o no las palabras de reemplazo.

Los datos son MLQE-PE versión 2 (licencia CC0), par inglés-alemán, con 7.000 frases de entrenamiento y sus post-ediciones humanas, leídas en el commit 2a670a1. El entrenamiento consta de 2.200 pasos de 16 frases (5 épocas), con learning rate de 4e-5 para el encoder y 6,25 veces esa tasa para las cabezas, seleccionado entre cinco tasas por MCC de palabra en desarrollo promediado sobre tres semillas, con warm-up y decaimiento coseno, y checkpoint con la menor pérdida de desarrollo. Se publican tres semillas en carpetas separadas (seed-0, seed-1, seed-2), cada una con los informes de evaluación completos (eval_dev.json, eval_test.json, eval_test21.json) y el log de entrenamiento (metrics.jsonl).

## Capacidades

- Estimación de calidad a nivel de palabra: identifica qué tokens del borrador de traducción necesitan edición.
- Predicción de palabras de reemplazo: en esta celda, además de señalar posiciones, propone la palabra corregida.
- Decisión OK/BAD a nivel de frase, con umbrales ajustados sobre el conjunto de desarrollo.
- Predicción de tasa de edición correlacionada con HTER (evaluada mediante correlación de Pearson).
- Post-edición automática incipiente: puede aplicarse como post-editor, aunque apenas modifica los borradores (ver limitaciones).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al par inglés-alemán.
- Capacidades especiales: ninguna adicional (sin visión, audio ni modo de razonamiento).

## Casos de uso

- Investigación en estimación de calidad de traducción: el modelo sirve como punto de comparación en experimentos académicos sobre QE a nivel de palabra, dado que publica resultados con tres semillas y evalúa sobre test20 y test21 de MLQE-PE.
- Estudio del efecto de la post-edición en la detección de errores: al ser una de las cuatro celdas del diseño 2x2, permite aislar si predecir las palabras de reemplazo (frente a solo las posiciones) mejora el MCC de palabra y la correlación con HTER.
- Análisis de flujos de edición discretos: sirve para contrastar la aproximación de borrador único (A0B1) con las variantes basadas en Edit Flows (A1B0, A1B1) y evaluar el coste/beneficio de modelar la ruta de edición.
- Señalización de errores en pipelines de traducción asistida: en un entorno de investigación, podría marcar tokens sospechosos de un borrador inglés-alemán para que un post-editor humano los revise, aunque no está validado para producción.
- Evaluación de modelos base pequeños: al partir de mmBERT-small con embeddings congelados, es útil para estudiar cuánto rendimiento se obtiene con un encoder pequeño y 7.000 frases en una tarea de QE.
- Reproducibilidad de experimentos: los checkpoints por semilla, los informes de evaluación y los logs permiten replicar los resultados y auditar el pipeline de entrenamiento en trabajos académicos.

## Benchmarks y rendimiento

Resultados de QE sobre los dos test sets de MLQE-PE con etiquetas gold, según la model card. Los umbrales OK/BAD se ajustan en desarrollo y el MCC se calcula como en la tarea WMT 2021.

| Semilla | test20 HTER r | test20 word MCC | test20 gap MCC | test21 HTER r | test21 word MCC | test21 gap MCC |
|---|---|---|---|---|---|---|
| 0 | 0,493 | 0,345 | 0,179 | 0,560 | 0,366 | 0,166 |
| 1 | 0,495 | 0,366 | 0,172 | 0,556 | 0,371 | 0,168 |
| 2 | 0,489 | 0,349 | 0,178 | 0,538 | 0,365 | 0,168 |
| Media ± sd | 0,492 ± 0,003 | 0,354 ± 0,011 | 0,176 ± 0,004 | 0,551 ± 0,011 | 0,368 ± 0,003 | 0,167 ± 0,001 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos de QE ni métricas de traducción (BLEU, COMET) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión, pero al tratarse de un encoder pequeño (mmBERT-small) el repo de 1,7 GB sugiere un modelo manejable en GPU de consumo; el peso exacto de los parámetros no se detalla.
- GPU recomendadas: no disponible. Por el tamaño del encoder, cabría esperar que una GPU de consumo media (por ejemplo, RTX 3060 o superior) fuese suficiente, pero no hay datos publicados que lo confirmen.
- ¿Cabe en GPU de consumo? Probablemente sí, dado el tamaño del encoder base, aunque no se especifica.
- Opciones de despliegue: no se puede usar vLLM, llama.cpp, Ollama ni TGI de forma estándar, porque los pesos no son un modelo transformers y requieren el código de investigación flowmt, que no es público.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros sistemas de QE comparables (por ejemplo, modelos basados en XLM-R o COMET-QE) ni resultados de las otras celdas del experimento (A0B0, A1B0, A1B1) que permitan una comparación numérica directa.

## Limitaciones y advertencias

- Los pesos se cargan con el código de investigación flowmt, que no es público; no son un modelo transformers y no se pueden usar con las herramientas habituales de inferencia.
- Son checkpoints de investigación entrenados con 7.000 frases de un único par de idiomas (inglés-alemán) y un único dominio (Wikipedia); no constituyen un sistema de QE de producción.
- Como post-editores apenas modifican los borradores: el TER en test20 es 17,39 (media de las tres semillas, decodificación greedy), frente a 17,38 de los borradores sin editar, por lo que la utilidad práctica como corrector es muy limitada.
- Riesgo de alucinación y de sustituciones incorrectas no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles, aunque el dominio restringido (Wikipedia) y el par de idiomas limitan la generalización.
- Restricciones de licencia: el modelo se distribuye bajo Apache 2.0 y el modelo base bajo MIT, pero los datos MLQE-PE v2 son CC0; conviene verificar las condiciones de uso comercial del pipeline completo.
- Limitaciones de contexto e idioma: solo inglés-alemán y sin longitud de contexto documentada.
- Advertencia para producción: al no publicarse el código de carga ni existir integración con transformers, el despliegue en producción no es viable en el estado actual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdleBenSalem/flowmt-ende-mmbert-small-tagger-correction
- Celda A0B0 (tagger): https://huggingface.co/AdleBenSalem/flowmt-ende-mmbert-small-tagger
- Celda A1B0 (path): https://huggingface.co/AdleBenSalem/flowmt-ende-mmbert-small-path
- Celda A1B1 (edit-flow): https://huggingface.co/AdleBenSalem/flowmt-ende-mmbert-small-edit-flow
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset MLQE-PE: https://github.com/sheffieldnlp/mlqe-pe
- Scripts de evaluación QE (WMT 2021): https://github.com/sheffieldnlp/qe-eval-scripts
