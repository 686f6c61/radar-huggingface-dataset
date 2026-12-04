# AdleBenSalem/flowmt-ende-mmbert-small-edit-flow

## Resumen

flowmt-ende-mmbert-small-edit-flow es un checkpoint de investigación para estimación de calidad (QE) a nivel de palabra y de frase en traducción automática, desarrollado por AdleBenSalem. Se trata de un modelo de flujos de edición (Edit Flows, Havasi et al., NeurIPS 2025) que aprende a recorrer la trayectoria de edición desde un borrador de traducción hasta su posedición humana, prediciendo tanto dónde hace falta una edición como las palabras de reemplazo. Forma parte de un experimento factorial 2x2 que investiga si aprender a poseditar mejora la capacidad de detectar errores de traducción.

El modelo se construye sobre el encoder jhu-clsp/mmBERT-small, con los embeddings de tokens congelados y cabeceras de edición añadidas en la parte superior. Se entrena sobre MLQE-PE versión 2 (inglés-alemán, 7.000 frases con posediciones humanas) durante 2.200 pasos de 16 frases (5 épocas), con tres semillas independientes.

Es relevante como pieza de investigación reproducible en QE y posedición automática, no como sistema de producción: el código de inferencia (`flowmt`) todavía no es público, los pesos no son un modelo de `transformers` y el rendimiento como poseditor es prácticamente nulo (TER de 17,43 frente a 17,38 del borrador sin editar).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-small) con cabeceras de edición; flujos de edición (discrete flow matching) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | en, de (inglés-alemán) |
| Licencia | apache-2.0 (modelo base mmBERT-small bajo MIT) |
| Formato de pesos | safetensors (`model.safetensors`) + `experiment.json`; requiere el código de investigación `flowmt` |

## Arquitectura y entrenamiento

El modelo parte del encoder jhu-clsp/mmBERT-small, cuyos embeddings de tokens permanecen congelados, y añade cabeceras de edición sobre la representación del encoder. La innovación central es el uso de flujos de edición (Edit Flows): en lugar de entrenar solo sobre borradores sin editar, el modelo se entrena sobre estados intermedios a lo largo de la trayectoria de edición que va del borrador a su posedición humana, aprendiendo simultáneamente dónde insertar ediciones y qué palabras de reemplazo proponer. Esto se formaliza como un problema de discrete flow matching.

Los datos provienen de MLQE-PE versión 2 (licencia CC0), par inglés-alemán, con 7.000 frases de entrenamiento y sus posediciones humanas, leídas en el commit `2a670a1`, en dominio Wikipedia. El entrenamiento consta de 2.200 pasos de 16 frases (5 épocas), con learning rate del encoder de 2e-5 y de las cabeceras 6,25 veces mayor; la tasa se eligió entre cinco candidatas según el MCC de palabra en desarrollo promediado sobre tres semillas, con warm-up y decaimiento coseno, guardando el checkpoint con menor pérdida de desarrollo. Se publican tres semillas en carpetas separadas (`seed-0`, `seed-1`, `seed-2`), cada una con informes de evaluación completos (`eval_dev.json`, `eval_test.json`, `eval_test21.json`) y el log de entrenamiento (`metrics.jsonl`).

## Capacidades

- Estimación de calidad a nivel de palabra en traducción automática (decisión OK/BAD por token).
- Estimación de calidad a nivel de frase y predicción de la tasa de edición (correlación con HTER).
- Detección de errores de traducción en borradores inglés-alemán.
- Predicción de palabras de reemplazo para las posiciones que requieren edición (posedición automática).
- Posedición automática de borradores (con efecto muy limitado; ver limitaciones).
- Modelado de la trayectoria de edición mediante discrete flow matching.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada exclusivamente al par inglés-alemán.

## Casos de uso

- Investigación en estimación de calidad de traducción: sirve como celda A1B1 de un experimento controlado 2x2 para medir si el entrenamiento sobre trayectorias de edición mejora la detección de errores frente a entrenar solo con borradores.
- Reproducción de resultados académicos: las tres semillas con logs e informes de evaluación permiten replicar los valores de MCC y correlación HTER reportados en la model card.
- Análisis de posedición automática: permite estudiar por qué un poseditor basado en flujos de edición apenas modifica el borrador (TER 17,43 frente a 17,38), un resultado negativo relevante para el diseño de sistemas futuros.
- Evaluación comparativa de estrategias de QE: al compartir arquitectura, datos y presupuesto de entrenamiento con los otros tres checkpoints (tagger, tagger-correction y path), facilita comparaciones aisladas del factor estudiado.
- Prototipado de métricas de calidad en pipelines de TA: con el código `flowmt` podría integrarse como señal de confianza por palabra, aunque no está listo para producción.
- Estudio de correlación con HTER: útil para investigar qué señales del encoder capturan la tasa de edición real en el par inglés-alemán en dominio Wikipedia.

## Benchmarks y rendimiento

Resultados de QE sobre los dos conjuntos de test de MLQE-PE con etiquetas gold (`test20`, WMT 2020 v2; `test21`, WMT 2021), umbrales OK/BAD ajustados en desarrollo; MCC calculado como en la tarea WMT 2021:

| Semilla | test20 HTER r | test20 word MCC | test20 gap MCC | test21 HTER r | test21 word MCC | test21 gap MCC |
|---|---|---|---|---|---|---|
| 0 | 0,511 | 0,372 | 0,171 | 0,582 | 0,402 | 0,159 |
| 1 | 0,520 | 0,382 | 0,173 | 0,583 | 0,399 | 0,170 |
| 2 | 0,495 | 0,369 | 0,163 | 0,587 | 0,400 | 0,151 |
| Media ± sd | 0,509 ± 0,013 | 0,375 ± 0,007 | 0,169 ± 0,006 | 0,584 ± 0,002 | 0,400 ± 0,002 | 0,160 ± 0,009 |

Como poseditor, el TER en `test20` es de 17,43 (media de las tres semillas, decodificación greedy), frente a 17,38 del borrador sin editar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1,7 GB e incluye los pesos de las tres semillas, por lo que una sola semilla en safetensors es sustancialmente menor.
- GPU recomendadas: no disponible; al ser un encoder de tipo small, cabría en GPU de consumo, pero no se publican requisitos oficiales.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del modelo base, aunque no se confirma en la información disponible.
- Opciones de despliegue: no es un modelo de `transformers`; requiere el código de investigación `flowmt`, que no es público todavía. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flowmt-ende-mmbert-small-edit-flow (este) | no disponible | no disponible | Edit Flows sobre mmBERT-small, QE + posedición | apache-2.0 | Pesos públicos, código `flowmt` no público |
| flowmt-ende-mmbert-small-tagger (A0B0) | no disponible | no disponible | Tagger sobre borradores, solo detección | apache-2.0 | Pesos públicos |
| flowmt-ende-mmbert-small-tagger-correction (A0B1) | no disponible | no disponible | Tagger sobre borradores, detección + reemplazo | apache-2.0 | Pesos públicos |
| flowmt-ende-mmbert-small-path (A1B0) | no disponible | no disponible | Trayectoria de edición, solo detección | apache-2.0 | Pesos públicos |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa con alternativas externas.

## Limitaciones y advertencias

- Los pesos no son un modelo de `transformers`: se cargan con el código de investigación `flowmt`, que no es público, lo que impide su uso directo.
- Checkpoint de investigación entrenado con solo 7.000 frases de un único par de idiomas (inglés-alemán) y un único dominio (Wikipedia); no es un sistema de QE de producción.
- Como poseditor apenas modifica los borradores: TER de 17,43 frente a 17,38 del borrador sin editar, por lo que la posedición automática no es viable en la práctica con este checkpoint.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al tratarse de un encoder con cabeceras de clasificación y edición, el riesgo de generación libre es limitado, pero los sesgos del corpus MLQE-PE no se analizan.
- Limitación idiomática estricta al par inglés-alemán; no hay soporte para otras lenguas.
- Licencia apache-2.0 para el modelo, con el modelo base mmBERT-small bajo MIT; no se documentan restricciones adicionales para uso comercial, aunque el estado de investigación y la falta de código de inferencia lo desaconsejan en producción.
- Los resultados reportados proceden de un único autor y no se han replicado de forma independiente en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AdleBenSalem/flowmt-ende-mmbert-small-edit-flow
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Checkpoint A0B0 (tagger): https://huggingface.co/AdleBenSalem/flowmt-ende-mmbert-small-tagger
- Checkpoint A0B1 (tagger-correction): https://huggingface.co/AdleBenSalem/flowmt-ende-mmbert-small-tagger-correction
- Checkpoint A1B0 (path): https://huggingface.co/AdleBenSalem/flowmt-ende-mmbert-small-path
- Dataset MLQE-PE: https://github.com/sheffieldnlp/mlqe-pe
- Scripts de evaluación QE (WMT 2021): `sheffieldnlp/qe-eval-scripts` (referenciado en la model card)
- Paper Edit Flows (Havasi et al., NeurIPS 2025): no disponible en la información proporcionada
