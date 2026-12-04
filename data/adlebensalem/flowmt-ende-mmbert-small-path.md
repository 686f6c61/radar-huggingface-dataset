# AdleBenSalem/flowmt-ende-mmbert-small-path

## Resumen

flowmt-ende-mmbert-small-path es un checkpoint de investigación para la estimación de calidad (quality estimation, QE) a nivel de palabra y de frase en traducción automática inglés-alemán. Lo desarrolla AdleBenSalem y se apoya en el encoder multilingüe jhu-clsp/mmBERT-small, sobre el que se añaden cabezas de edición. El modelo predice dónde hace falta una edición en un borrador de traducción, pero no genera las palabras de reemplazo. Forma parte de un experimento 2x2 que investiga si aprender a posteditar mejora la detección de errores de traducción.

La celda A1B0 que nos ocupa se entrena tanto con borradores sin editar como con estados intermedios a lo largo de la trayectoria de edición que va del borrador al postedit humano, siguiendo el planteamiento de Edit Flows (Havasi et al., NeurIPS 2025). Las otras tres celdas del experimento comparten arquitectura, datos y presupuesto de entrenamiento, lo que permite aislar el efecto de cada factor. El modelo se entrenó sobre 7.000 frases del corpus MLQE-PE en el dominio de Wikipedia.

Se trata de un artefacto estrictamente de investigación: los pesos no son un modelo de `transformers` y requieren el código `flowmt`, que aún no es público. No está pensado para producción. Su interés radica en la reproducibilidad del experimento y en los resultados de QE publicados con tres semillas, que sirven de referencia para quien investigue postedición automática y estimación de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (jhu-clsp/mmBERT-small) con cabezas de edición; token embeddings congelados |
| Parametros totales | no disponible (repo de 1,7 GB, tres carpetas de semilla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | inglés, alemán |
| Licencia | apache-2.0 (modelo base mmBERT-small bajo licencia MIT) |
| Formato de pesos | safetensors (`model.safetensors`) más `experiment.json`; no compatible con `transformers` |

## Arquitectura y entrenamiento

El modelo parte del encoder jhu-clsp/mmBERT-small, cuyos token embeddings permanecen congelados durante el ajuste fino, y añade cabezas de edición sobre la representación del encoder. La tarea es de etiquetado a nivel de palabra: se predice qué posiciones requieren edición, sin generar las palabras de reemplazo. El entrenamiento se realizó sobre MLQE-PE versión 2 (licencia CC0), par inglés-alemán, con 7.000 frases de entrenamiento y sus postedits humanos, leídas en el commit `2a670a1`.

El proceso constó de 2.200 pasos de 16 frases (5 épocas), con una tasa de aprendizaje de 2e-5 para el encoder y 6,25 veces esa tasa para las cabezas. La tasa se eligió entre cinco candidatas según la MCC de palabra en desarrollo promediada sobre tres semillas, con warm-up y decaimiento coseno, y se conservó el checkpoint con menor pérdida de desarrollo. Se entrenaron tres semillas, cada una en su carpeta (`seed-0`, `seed-1`, `seed-2`). La innovación metodológica es el uso de estados intermedios de la trayectoria de edición (Edit Flows) como entradas de entrenamiento, en lugar de solo borradores sin editar.

## Capacidades

- Estimación de calidad de traducción a nivel de palabra: identifica posiciones que necesitan edición.
- Estimación de calidad a nivel de frase: predicción de la tasa de edición y de HTER.
- Decisión OK/BAD por palabra con umbrales ajustados en el conjunto de desarrollo.
- Entrenamiento sobre estados intermedios de postedición (trayectoria borrador-postedit).
- No genera las palabras de reemplazo (a diferencia de la celda A1B1).
- Soporte limitado a un único par de idiomas: inglés-alemán.
- No soporta tool calling, agentes ni multimodalidad.
- No es un modelo de generación de texto libre; es un clasificador de etiquetas de edición.

## Casos de uso

- Investigación en estimación de calidad: reproducir el experimento 2x2 y comparar la celda A1B0 con A0B0, A0B1 y A1B1 para aislar el efecto de las entradas de trayectoria de edición.
- Evaluación de sistemas de traducción automática: usar las predicciones de edición como señal para detectar segmentos problemáticos en un pipeline de MT antes de la entrega.
- Postedición asistida en investigación: marcar posiciones candidatas a revisión humana en borradores de traducción inglés-alemán, sin proponer reemplazos.
- Estudio de correlación con HTER: emplear la tasa de edición predicha como proxy de calidad para analizar la fiabilidad de sistemas de MT en el dominio Wikipedia.
- Reproducibilidad de resultados: los informes `eval_dev.json`, `eval_test.json` y `eval_test21.json` de cada semilla permiten verificar métricas y comparar configuraciones.
- Análisis de variabilidad entre semillas: las tres carpetas permiten estudiar la estabilidad de las métricas de QE (desviaciones típicas de 0,001 a 0,023 en MCC).
- Docencia y experimentación con Edit Flows: servir de ejemplo concreto de aplicación de flujos discretos de edición a QE.

## Benchmarks y rendimiento

Resultados de QE sobre los conjuntos de test de MLQE-PE con etiquetas gold (`test20`, WMT 2020, y `test21`, WMT 2021). Los umbrales OK/BAD se ajustaron en desarrollo. MCC calculada como en la tarea WMT 2021; HTER r es la correlación de Pearson entre la tasa de edición predicha y el HTER gold.

| Semilla | test20 HTER r | test20 MCC palabra | test20 MCC gap | test21 HTER r | test21 MCC palabra | test21 MCC gap |
|---|---|---|---|---|---|---|
| 0 | 0,507 | 0,390 | 0,180 | 0,592 | 0,409 | 0,159 |
| 1 | 0,514 | 0,382 | 0,187 | 0,584 | 0,408 | 0,166 |
| 2 | 0,511 | 0,397 | 0,144 | 0,586 | 0,409 | 0,144 |
| Media ± sd | 0,511 ± 0,003 | 0,389 ± 0,008 | 0,170 ± 0,023 | 0,587 ± 0,004 | 0,409 ± 0,001 | 0,157 ± 0,011 |

Como posteditor, el modelo apenas modifica los borradores: el TER en `test20` es 17,39 (media de las tres semillas, decodificación greedy), frente a 17,38 de los borradores sin editar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 1,7 GB e incluye tres semillas, por lo que una sola semilla en fp32 ronda varios cientos de MB.
- GPU recomendadas: no disponible; al ser un encoder pequeño, cualquier GPU consumer reciente debería bastar para inferencia.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del encoder base, aunque no se especifica.
- Opciones de despliegue: ninguna estándar; requiere el código de investigación `flowmt`, no público, y no es compatible con `transformers`, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flowmt-ende-mmbert-small-path (A1B0) | no disponible (encoder small) | no disponible | QE a nivel de palabra y frase, en-de | apache-2.0 | Pesos públicos, código no público |
| flowmt-ende-mmbert-small-tagger (A0B0) | mismo encoder | no disponible | QE a nivel de palabra, solo borradores | apache-2.0 | Pesos públicos, código no público |
| flowmt-ende-mmbert-small-tagger-correction (A0B1) | mismo encoder | no disponible | QE y palabras de reemplazo, solo borradores | apache-2.0 | Pesos públicos, código no público |
| flowmt-ende-mmbert-small-edit-flow (A1B1) | mismo encoder | no disponible | Edit Flow completo: QE y reemplazos | apache-2.0 | Pesos públicos, código no público |

Las cuatro celdas comparten arquitectura, datos y presupuesto de entrenamiento, por lo que la comparación entre ellas es directa y controlada. No se dispone de comparación con sistemas de QE externos en la información proporcionada.

## Limitaciones y advertencias

- Los pesos no son un modelo de `transformers`; requieren el código `flowmt`, que no es público, lo que impide su uso directo.
- Checkpoints de investigación entrenados con 7.000 frases de un solo par de idiomas y un solo dominio (Wikipedia); no son un sistema de QE de producción.
- Como posteditor apenas cambia los borradores: TER de 17,39 frente a 17,38 del borrador sin editar.
- No genera palabras de reemplazo; solo señala posiciones a editar.
- Cobertura lingüística limitada a inglés-alemán.
- Riesgo de sesgo derivado del dominio Wikipedia y de los postedits humanos del corpus.
- Riesgo de alucinación no aplica en sentido estricto al ser un clasificador, pero las predicciones de edición pueden ser erróneas fuera de distribución.
- Licencia apache-2.0 para el modelo, aunque el modelo base mmBERT-small es MIT; verificar condiciones de uso comercial del código `flowmt` cuando se publique.
- Los resultados publicados corresponden a tres semillas con variabilidad no despreciable en MCC gap (sd hasta 0,023).

## Enlaces

- Hugging Face: https://huggingface.co/AdleBenSalem/flowmt-ende-mmbert-small-path
- Celda A0B0: https://huggingface.co/AdleBenSalem/flowmt-ende-mmbert-small-tagger
- Celda A0B1: https://huggingface.co/AdleBenSalem/flowmt-ende-mmbert-small-tagger-correction
- Celda A1B1: https://huggingface.co/AdleBenSalem/flowmt-ende-mmbert-small-edit-flow
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Corpus MLQE-PE: https://github.com/sheffieldnlp/mlqe-pe
- Scripts de evaluación WMT 2021: https://github.com/sheffieldnlp/qe-eval-scripts
