# AletheiaAING/csw-evaluator-v3-v6

## Resumen

csw-evaluator-v3-v6 es un evaluador de calidad sin referencia (reference-free) para tareas de code-switching (csw) y reescritura rica en expresiones idiomaticas en 37 lenguas africanas. Lo desarrolla AletheiaAING y se construye sobre el encoder multilingue jhu-clsp/mmBERT-base, afinado como cabeza de regresion/classification para puntuar una salida candidata dada su texto fuente. Su proposito es doble: servir como componente del reward en un pipeline de RL y filtrar o clasificar datos generados por un modelo de 1B en el mismo pipeline csw.

El modelo no genera texto: es un clasificador de calidad. Predice una puntuacion global `q` en escala 1-10 y cinco dimensiones de rubrica (adecuacion, fluidez, integridad linguistica, naturalidad y dispositivos) en escala 1-5. La version v3 usa dos tokens especiales (`[M]` para `q` y `[H]` para las cinco dimensiones) y es la empleada en las ejecuciones de RL y en el scoring de 20k muestras; la v6 usa seis tokens con una cabeza escalar por dimension y no aporto mejoras, por lo que se conserva solo como registro.

Es relevante por su nicho: la evaluacion automatica de calidad en code-switching africano es un problema poco cubierto, y este modelo ofrece una via reproducible (pesos, meta.json, codigo de scoring) para rankear y filtrar datos en 37 lenguas base y sus pares de cambio de codigo. El repositorio pesa 2,5 GB, no tiene descargas ni likes registrados y se publico en noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (base jhu-clsp/mmBERT-base) con cabezas de prediccion sobre tokens especiales |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Fuente y candidato truncados a 160 tokens; lista de dispositivos a 60 tokens |
| Tipos de cuantizacion | no disponible (pesos en `best.pt`, state dict PyTorch) |
| Idiomas soportados | 37 lenguas base africanas y pares de cambio de codigo (ver model card); idiomas de HF no declarados |
| Licencia | commercial-use-with-attribution (uso comercial y no comercial con atribucion a AletheiaAING; respetar tambien la licencia de mmBERT-base) |
| Formato de pesos | `best.pt` (state dict PyTorch) + `meta.json` + ficheros de tokenizer |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder multilingue, y se afina como evaluador de calidad. La entrada del encoder sigue un formato estructurado: `[CLS] task | language | pin | grader: strict  source [SEP] candidate text [SEP] devices: device one | device two [SEP]` seguido de los tokens de prediccion. La tarea (`task`) es una de `eng_hm`, `m_hm`, `eng_ood`, `m_ood`, `hm_ood`; `language` es el nombre de la lengua (por ejemplo `Yoruba`); `pin` es el codigo base mas `+<switch code>` en tareas de code-switching (por ejemplo `yor+eng`). La fuente y el candidato se truncan a 160 tokens y la lista de dispositivos a 60.

La variante v3 usa dos tokens especiales: `[M]` predice la calidad global `q` (1-10) y `[H]` predice las cinco dimensiones de rubrica (1-5 cada una). La variante v6 usa seis tokens, uno por cabeza escalar (`q` y las cinco dimensiones). Segun la model card, v6 no supero a v3. La puntuacion `q` en escala 1-10 se mapea a la escala 1-5 del reward de RL mediante `1 + (q - 1) * 4 / 9`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO sobre el evaluador; el codigo de entrenamiento y preparacion de datos esta en `code/ev_train6.py` y `code/prep_sets.py`.

## Capacidades

- Puntuacion de calidad sin referencia de una salida candidata dada su fuente, en una escala global 1-10.
- Prediccion de cinco dimensiones de rubrica en escala 1-5: adecuacion, fluidez, integridad linguistica, naturalidad y dispositivos.
- Evaluacion de tareas `hm` (mezcla de lenguas estilo humano) y `ood` (reescritura rica en expresiones idiomaticas); no evalua `m_text` (traduccion plana).
- Soporte de 37 lenguas base africanas y pares de cambio de codigo entrenados (por ejemplo yoruba+ingles, bambara+frances, hausa+ingles/arabe, etc.).
- Uso como componente de reward en RL y para ranking o filtrado de datos generados.
- Deteccion implicita de fallos tipicos: copia de la fuente, repeticion y lengua incorrecta (segun los ejemplos de la model card).
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Filtrado de datos sinteticos en code-switching: puntuar cada candidato generado por el modelo de 1B del pipeline csw y descartar los que obtengan `q` bajo o mala integridad linguistica, antes de incluirlos en el corpus de entrenamiento.
- Reward modeling en RL: usar la puntuacion `q` mapeada a escala 1-5 como parte de la funcion de recompensa para afinar el generador en tareas `eng_hm`, `m_hm`, `eng_ood`, `m_ood` y `hm_ood`.
- Ranking de multiples candidatos: dada una fuente y varias reescrituras, ordenar por `q` y por las cinco dimensiones para seleccionar la mejor salida en un sistema de traduccion o reescritura con mezcla de lenguas.
- Control de calidad en pipelines de localizacion: verificar que una salida en yoruba, hausa o bambara mantiene la integridad linguistica y no deriva a otra lengua, usando la dimension correspondiente.
- Deteccion de degeneraciones: identificar copias literales de la fuente, repeticiones y respuestas en lengua equivocada mediante puntuaciones muy bajas, como muestran los ejemplos de la model card (1.0 para copia y repeticion, 1.89 para lengua incorrecta).
- Evaluacion comparativa de sistemas: medir de forma automatica y reproducible la calidad de distintos generadores sobre el mismo conjunto de fuentes en las 37 lenguas, sin necesidad de referencias humanas.
- Curacion de datasets idiomaticos: filtrar reescrituras `ood` que preserven las expresiones idiomaticas y los dispositivos estilisticos, usando la dimension de dispositivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona `meta.json` con metricas por carpeta, pero no se incluyen valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; al tratarse de un encoder de tipo mmBERT-base, la inferencia es ligera y cabe en CPU (la model card indica que se probo en CPU con torch 2.14 y transformers 4.57.6).
- GPU recomendadas: no disponibles; por tamano del encoder, cualquier GPU consumer moderna (por ejemplo RTX 4090) es sobredimensionada para este modelo.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con unos pocos GB de VRAM; no se especifica el minimo.
- Opciones de despliegue: codigo propio del repositorio (`ev2_scorer.py`, wrapper `csw/evaluator/qe_lib.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El repositorio pesa 2,5 GB y solo es necesario descargar la carpeta `v3_two_token` para puntuar; el base se obtiene del Hub en el primer uso.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de evaluacion de calidad en code-switching africano ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- No es un modelo generativo: solo puntua; no puede producir ni reescribir texto.
- No evalua la tarea `m_text` (traduccion plana); solo `hm` y `ood`.
- Ventana efectiva limitada: fuente y candidato se truncan a 160 tokens y la lista de dispositivos a 60, por lo que textos largos pierden informacion.
- Cobertura linguistica restringida a las 37 lenguas base y a los pares de cambio de codigo entrenados; fuera de ahi el comportamiento no esta garantizado.
- Riesgo de sesgo y de calibracion no documentado: no se detallan sesgos conocidos ni tasas de alucinacion (aqui, de puntuaciones erroneas).
- Licencia con atribucion obligatoria: cualquier uso del modelo, sus salidas o derivados en producto, servicio, articulo o dataset debe acreditar a AletheiaAING y conservar el aviso; ademas hay que cumplir la licencia de jhu-clsp/mmBERT-base.
- La variante v6 no aporta mejoras sobre v3 segun la model card; para produccion se recomienda v3.
- Sin descargas ni likes registrados y publicacion reciente (noviembre de 2026): no hay validacion externa ni comunidad que reporte comportamiento en produccion.
- El autor marca el modelo como "private" en el titulo de la model card, lo que conviene verificar antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/AletheiaAING/csw-evaluator-v3-v6
- Perfil del autor: https://huggingface.co/AletheiaAING
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
