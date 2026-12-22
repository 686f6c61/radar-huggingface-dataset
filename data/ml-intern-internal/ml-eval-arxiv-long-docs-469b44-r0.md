# ml-intern-internal/ml-eval-arxiv-long-docs-469b44-r0

## Resumen

`ml-eval-arxiv-long-docs-469b44-r0` es un fine-tune de `allenai/longformer-base-4096` publicado por la organizacion `ml-intern-internal` en Hugging Face, orientado a clasificacion de texto de documentos largos. Su tarea concreta es predecir la categoria tematica de arXiv (11 clases: `math.AC`, `cs.CV`, `cs.AI`, `cs.SY`, `math.GR`, `cs.CE`, `cs.PL`, `cs.IT`, `cs.DS`, `cs.NE`, `math.ST`) a partir del texto completo de un articulo.

El modelo se ha entrenado sobre la configuracion `no_ref` del dataset `ccdv/arxiv-classification`, elegida deliberadamente para evitar fuga de etiquetas, ya que la configuracion `default` incluye la cabecera de arXiv con la categoria real. El autor indica que todos los documentos superan los 4.000 tokens, lo que justifica el uso de Longformer con ventana de 4.096 tokens.

Es relevante como ejemplo de pipeline de evaluacion automatizada (etiqueta `ml-intern`) y de buenas practicas contra fuga de etiquetas en clasificacion de documentos largos. Sin embargo, el propio autor declara que el entrenamiento esta preparado pero no ejecutado: no existen pesos en el repositorio ni metricas de accuracy todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Longformer (transformer con atencion de ventana deslizante y atencion global), base de `allenai/longformer-base-4096` |
| Parametros totales | no disponible (heredados de Longformer-base; el autor no los declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (truncacion durante el entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dataset en ingles, no declarado explicitamente) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (los pesos no estan publicados en el repositorio) |

## Arquitectura y entrenamiento

El modelo parte de `allenai/longformer-base-4096`, un transformer encoder con atencion local de ventana deslizante combinada con atencion global, disenado para secuencias de hasta 4.096 tokens con coste lineal respecto a la longitud. Sobre esa base se aplica un fine-tune completo (full finetune) para clasificacion en 11 clases.

El entrenamiento se configura con truncacion a 4.096 tokens, 2 epocas, batch efectivo de 16 (4 x 4 de acumulacion de gradientes), learning rate 2e-5, warmup del 10 %, precision bf16, gradient checkpointing y batching agrupado por longitud. El conjunto de entrenamiento es un subconjunto barajado de 4.000 documentos de los 28.4k del split de train (semilla 42); la evaluacion usa el split de validacion completo de 2.500 filas y el split de test queda sin tocar. Como defensa adicional contra fuga de etiquetas, el script elimina cualquier cabecera residual del tipo `arXiv:....[category]` y registra los recuentos antes y despues. La metrica declarada es accuracy sobre validacion.

## Capacidades

- Clasificacion de texto en 11 clases tematicas de arXiv a partir de documentos largos (mas de 4.000 tokens).
- Procesamiento de contexto largo hasta 4.096 tokens mediante atencion de ventana deslizante.
- Inferencia de etiqueta unica por documento (text-classification).
- No se declara soporte de tool calling, agentes, razonamiento multi-paso ni modo thinking.
- No se declara capacidad multilingue ni multimodal.
- No disponible: generacion de texto, codigo, matematicas o vision.

## Casos de uso

- Clasificacion automatica de articulos cientificos: dado el texto completo de un preprint, asignar una de las 11 categorias de arXiv; el modelo es adecuado porque Longformer maneja documentos que superan los 4.000 tokens sin truncar la mayor parte del contenido.
- Enrutamiento de submissions en repositorios academicos: predecir la categoria antes de la revision humana para dirigir el articulo al area correcta y reducir el tiempo de triaje.
- Construccion de corpus tematicos: etiquetar lotes de documentos largos para filtrar o agrupar por area (`cs.CV`, `cs.AI`, `math.ST`, etc.) en pipelines de curaccion de datos.
- Deteccion de desalineacion de etiquetas: comparar la categoria declarada por el autor con la predicha para detectar articulos mal clasificados o interdisciplinares.
- Evaluacion de sistemas de clasificacion de documentos largos: servir como baseline reproducible (script `train.py`, splits fijos y semilla 42) en experimentos de investigacion.
- Analisis de tendencias por area: clasificar grandes volumenes de preprints para medir la evolucion de categorias a lo largo del tiempo.
- Filtrado previo a indexacion: descartar o priorizar documentos por area antes de alimentar un motor de busqueda o un sistema de recomendacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el entrenamiento esta preparado pero no ejecutado y que no existen cifras de accuracy para este modelo. La metrica prevista es accuracy sobre el split de validacion de 2.500 filas de `ccdv/arxiv-classification` (config `no_ref`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por la arquitectura base (Longformer-base, encoder de ~140M de parametros segun la referencia publica de `allenai/longformer-base-4096`) cabe en GPUs consumer de 8-16 GB en fp16, aunque el autor no publica cifras.
- GPU recomendadas: el autor usa `a10g-small` (AWS) para el entrenamiento, con una duracion estimada de ~50 minutos para la ejecucion completa y ~20 minutos para el smoke test de 12 pasos.
- Cabe en GPU consumer: previsiblemente si (gama RTX con 8 GB o mas), sin datos confirmados por el autor.
- Opciones de despliegue: no disponible; al ser un modelo de clasificacion tipo encoder, seria desplegable con librerias de transformers, pero no se documenta vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ml-intern-internal/ml-eval-arxiv-long-docs-469b44-r0` | no disponible (base Longformer) | 4.096 tokens | Clasificacion arXiv (11 clases) | Apache 2.0 | Pesos no publicados todavia |
| `allenai/longformer-base-4096` | no disponible en la informacion | 4.096 tokens | Encoder base para documentos largos | Apache 2.0 | Publicado en Hugging Face |
| Otros clasificadores de arXiv | no disponible | no disponible | Clasificacion tematica | no disponible | no disponible |

No se dispone de datos de rendimiento de ninguno de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a arquitectura, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo no tiene pesos publicados: el autor declara que el entrenamiento esta preparado pero no ejecutado, por lo que no es utilizable en produccion en su estado actual.
- No existen metricas de accuracy ni de ningun otro benchmark; cualquier evaluacion de rendimiento es desconocida.
- El entrenamiento usa solo 4.000 documentos de los 28.4k disponibles, lo que puede limitar la cobertura de clases minoritarias.
- El dataset esta en ingles; el soporte multilingue no esta declarado.
- Riesgo de sesgo derivado de la distribucion de categorias del dataset `ccdv/arxiv-classification` (no documentada en la informacion).
- Riesgo de alucinacion no aplica de forma directa al ser un clasificador, pero si el riesgo de predicciones erroneas en documentos ambiguos o interdisciplinares.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de pesos hace que la restriccion practica sea la no disponibilidad del modelo.
- El contexto maximo es de 4.096 tokens; documentos mas largos se truncan, lo que puede perder informacion relevante para la clasificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-arxiv-long-docs-469b44-r0
- Modelo base: https://huggingface.co/allenai/longformer-base-4096
- Dataset: https://huggingface.co/datasets/ccdv/arxiv-classification
- Dashboard de entrenamiento (Trackio): https://huggingface.co/spaces/GuillaumeSalouHF/arxiv-long-doc-classifier-trackio
- Referencia arXiv citada en los tags: https://arxiv.org/abs/1611.03253
- ML Intern (Hugging Face Chat): https://hf.co/chat?mode=ml-intern
