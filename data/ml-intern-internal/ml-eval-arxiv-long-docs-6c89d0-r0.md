# ml-intern-internal/ml-eval-arxiv-long-docs-6c89d0-r0

## Resumen

`ml-intern-internal/ml-eval-arxiv-long-docs-6c89d0-r0` es un repositorio de evaluacion y receta de entrenamiento para un clasificador de materias de arXiv a texto completo, con 11 clases y una ventana de entrada de 4.096 tokens. El modelo base previsto es `allenai/longformer-base-4096`, un encoder tipo transformer con atencion dispersa de ventana deslizante (Longformer) de 149 millones de parametros, ajustado sobre el dataset `ccdv/arxiv-classification` en su configuracion `no_ref`.

El detalle critico es que el repositorio **no contiene pesos entrenados todavia**: solo incluye la receta y el script `train.py`. La model card indica explicitamente que el entrenamiento no se lanzo porque la sesion del asistente no tenia herramienta de envio de trabajos y no se consumio computo. Por tanto, no hay metricas de evaluacion ni artefactos de inferencia publicados en el momento de redactar esta ficha.

Su relevancia es metodologica: documenta de forma reproducible un pipeline de clasificacion de documentos largos (media de ~14.000 tokens por articulo, truncados a 4.096) y advierte de una fuga de etiquetas en la configuracion `default` del dataset, donde la etiqueta de categoria de arXiv aparece dentro del texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Longformer (transformer encoder con atencion por ventana deslizante y atencion global), via `allenai/longformer-base-4096` |
| Parametros totales | 149 millones (modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens, truncado a la derecha |
| Tipos de cuantizacion | No disponible (no hay pesos publicados; el script usa bf16 cuando hay soporte) |
| Idiomas soportados | No disponibles (el corpus arXiv es predominantly en ingles) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio contiene `train.py`, no pesos safetensors) |

## Arquitectura y entrenamiento

El modelo previsto es Longformer, un encoder de transformer que sustituye la atencion completa por atencion dispersa: ventana deslizante local combinada con posiciones globales seleccionadas. Esto reduce la complejidad de la atencion de cuadratica a lineal respecto a la longitud de secuencia, lo que permite manejar entradas de 4.096 tokens con un coste manejable en un encoder de 149 millones de parametros.

La receta documenta un ajuste supervisado de clasificacion con 11 etiquetas (`math.AC`, `cs.CV`, `cs.AI`, `cs.SY`, `math.GR`, `cs.CE`, `cs.PL`, `cs.IT`, `cs.DS`, `cs.NE`, `math.ST`) sobre `ccdv/arxiv-classification`, configuracion `no_ref`. Se usa una submuestra aleatoria de 10.000 articulos del split de entrenamiento de 28.388 filas (semilla 42), un epoch, batch efectivo de 16 (8 x 2 de acumulacion), tasa de aprendizaje 2e-5 con schedule lineal y warmup del 6 %, weight decay 0.01, gradient checkpointing y bf16 donde este soportado. La evaluacion prevista es sobre el split de validacion completo (2.500 filas) con accuracy y macro-F1. No se menciona RLHF, DPO ni preentrenamiento propio; el unico entrenamiento es el ajuste descrito. La model card señala que a 4.096 tokens el modelo ve aproximadamente el primer 30 % de un articulo medio, y que esa concesion se acepto frente a la alternativa de un ModernBERT de 8.192 tokens con un coste de computo aproximadamente doble.

## Capacidades

- Clasificacion de documentos largos en 11 etiquetas de materia de arXiv a partir del texto completo truncado.
- Extraccion de senal discriminativa del primer tercio de un articulo cientifico (a 4.096 tokens).
- Procesamiento de entradas de hasta 4.096 tokens con atencion de ventana deslizante, sin coste cuadratico.
- Entrenamiento reproducible mediante `train.py` con ejecucion parcial (`--max-train-steps`, `--max-eval-samples`, `--no-push`) y variante con el split completo (`--n-train 28388`).
- Soporte de hardware variado via `accelerate` y bf16 cuando esta disponible.
- No dispone de generacion de texto, tool calling, function calling, capacidades de agente, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue: no disponible; el corpus de origen es en ingles.

## Casos de uso

- Clasificacion automatica de articulos preimpresos en un repositorio institucional: el modelo asignaria la materia de arXiv a documentos nuevos, util para indexacion y descubrimiento interno cuando no se dispone de las etiquetas del autor.
- Enrutamiento de revision por pares: en un sistema de gestion editorial, usar la materia predicha para asignar el articulo a revisores especializados antes de la revision humana.
- Analisis bibliometrico y estudios de tendencias: clasificar una coleccion historica de preprints por categoria para medir la evolucion de areas como `cs.AI` frente a `cs.CV` en el tiempo.
- Filtrado y curacion de datasets: al construir corpora cientificos, el clasificador permite etiquetar o descartar articulos por area antes de incluirlos en un pipeline de preentrenamiento.
- Deteccion de misclasificacion editorial: comparar la etiqueta declarada por el autor con la prediccion del modelo para marcar articulos con posibles etiquetas erroneas y revisarlos manualmente.
- Sistema de recomendacion cientifica: combinar la clase predicha con embeddings de titulo para sugerir papers relacionados a investigadores suscritos a materias concretas.
- Evaluacion de pipelines de procesamiento de documentos largos: sirve como banco de pruebas para comparar la trade-off entre truncar a 4.096 tokens con Longformer y usar encoders de contexto mas amplio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene pesos entrenados ni metricas de evaluacion; la model card indica que las cifras de evaluacion se añadiran cuando complete la ejecucion de `train.py`. No se dispone de datos de accuracy, macro-F1 ni de comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no determinable con precision sin pesos publicados; para un encoder de 149 millones de parametros en bf16 se estiman del orden de 0,3 GB de pesos mas la memoria de activaciones asociada a secuencias de 4.096 tokens.
- GPU recomendadas: entrenamiento con gradient checkpointing y bf16 (Ampere o superior: A100, H100, L40S, RTX 30/40). Por el tamaño del modelo, cualquier GPU consumer con al menos 8 GB de VRAM es suficiente para el ajuste con batch pequeño y para inferencia.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 3070, RTX 4060 Ti, RTX 4090 y equivalentes, siempre que se use un batch reducido por la longitud de secuencia.
- Opciones de despliegue: inferencia con `transformers` (requiere `transformers>=4.46,<5`, `datasets>=3`, `accelerate>=1`, `torch>=2.4`, `scikit-learn` para entrenamiento). Soporte en vLLM, llama.cpp, Ollama o TGI no disponible en la informacion proporcionada; Longformer no es un formato generativo, por lo que su despliegue natural es `transformers` con un head de clasificacion.
- Latencia y throughput: no disponibles. El coste de atencion es lineal respecto a la longitud de secuencia, por lo que una secuencia de 4.096 tokens es el regimen de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ml-intern-internal/ml-eval-arxiv-long-docs-6c89d0-r0` | 149M (base Longformer) | 4.096 tokens | Clasificacion arXiv 11 clases | No disponible | Solo `train.py`, sin pesos |
| `allenai/longformer-base-4096` | 149M | 4.096 tokens | Encoder generalista | Apache 2.0 (segun ficha del modelo base, no verificada en la informacion disponible) | Disponible |
| ModernBERT (variante 8.192 tokens) | No especificado | 8.192 tokens | Encoder generalista | No disponible en la informacion | Mencionado como alternativa con ~2x computo |

El resto de alternativas concretas para clasificacion arXiv con texto completo no son objeto de datos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos entrenados: no es utilizable para inferencia en su estado actual. Cualquier uso requiere ejecutar `train.py`.
- Riesgo de fuga de etiquetas en la configuracion `default` del dataset `ccdv/arxiv-classification`, donde la etiqueta de categoria aparece dentro del texto. La configuracion elegida, `no_ref`, elimina esas marcas; replicar la receta con la configuracion equivocada invalida cualquier evaluacion.
- Truncado a 4.096 tokens: solo se procesa aproximadamente el primer 30 % de un articulo medio (~14.000 tokens), por lo que la clasificacion se basa en la introduccion y parte del cuerpo. Articulos cuya materia sea evidente solo en secciones posteriores se clasificaran peor.
- Sesgos de dominio: el modelo solo ha sido concebido para texto cientifico en ingles de arXiv y para las 11 etiquetas enumeradas; no se garantiza su comportamiento en otros generos o idiomas.
- El span de las categorias es muy estrecho (5 de ciencias de la computacion, 3 de matematicas, mas `cs.SY` y `cs.NE`); no cubre ramas amplias de la fisica, biologia o estadistica aplicada.
- Licencia no disponible: hasta que se declare, no se puede asumir uso comercial sin consultar al autor.
- Al no existir metricas publicadas, no hay evidencia de rendimiento que justifique su despliegue en produccion.
- Nota sobre la busqueda web: el unico resultado devuelto (articulo sobre el metro lineal en Wikipedia francesa) no guarda relacion con este modelo y no aporta informacion adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-arxiv-long-docs-6c89d0-r0
- Modelo base: https://huggingface.co/allenai/longformer-base-4096
- Dataset: https://huggingface.co/datasets/ccdv/arxiv-classification
- Referencia del dataset: He et al., "Long Document Classification From Local Word Glimpses via Recurrent Attention Learning", IEEE Access 2019, DOI 10.1109/ACCESS.2019.2907992
- ML Intern (herramienta citada en la model card): https://hf.co/chat?mode=ml-intern
