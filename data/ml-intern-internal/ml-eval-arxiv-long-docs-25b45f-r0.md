# ml-intern-internal/ml-eval-arxiv-long-docs-25b45f-r0

## Resumen

`ml-eval-arxiv-long-docs-25b45f-r0` es un repositorio de Hugging Face que contiene el script y la configuracion de un clasificador de articulos de arXiv, no un modelo entrenado y publicado. El objetivo declarado es predecir la categoria tematica de un paper (11 clases: `math.AC`, `cs.CV`, `cs.AI`, `cs.SY`, `math.GR`, `cs.CE`, `cs.PL`, `cs.IT`, `cs.DS`, `cs.NE`, `math.ST`) a partir de su texto completo, con una ventana de 16.384 tokens. El modelo base previsto es `allenai/led-base-16384` (LED, Longformer Encoder-Decoder), afinado sobre el dataset `ccdv/arxiv-classification`.

El estado del proyecto, segun la propia model card, es "script + dashboard ready, training not yet launched": el entrenamiento no se ha ejecutado, por lo que no existen pesos entrenados, metricas ni resultados de evaluacion. El repositorio tiene 0 descargas y 0 likes, y su licencia e idiomas no estan declarados.

Su relevancia es metodologica mas que practica: ilustra un flujo de trabajo reproducible para clasificacion de documentos largos con atencion global en el token CLS, e incluye una comprobacion de fuga de datos (leak check) sobre las cabeceras de arXiv que conviene revisar antes de fiarse de cualquier precision reportada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LED (Longformer Encoder-Decoder) para clasificacion de secuencias; atencion global solo en el token CLS |
| Parametros totales | no disponible (heredados de `allenai/led-base-16384`; el dato exacto no figura en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (el script usa `push_to_hub=True`; no se especifica el formato de los artefactos) |

## Arquitectura y entrenamiento

El modelo previsto es un `LEDForSequenceClassification` derivado de `allenai/led-base-16384`, con atencion global aplicada unicamente al token CLS. LED combina atencion local por ventanas con atencion global en posiciones seleccionadas, lo que permite procesar secuencias de 16.384 tokens con coste cuadratico solo en los tokens globales. La model card advierte de que las embeddings posicionales de 16k de LED se interpolaron desde BART sin preentrenamiento de contexto largo (segun la seccion 7 del paper de Longformer), y que la cabeza de clasificacion se inicializa desde cero, por lo que cabe esperar una convergencia mas lenta que con un encoder preentrenado nativamente en contexto largo.

El plan de entrenamiento contempla aproximadamente 4.000 documentos de entrenamiento (barajado con semilla), 1 epoca, padding dinamico a multiplos de 1.024 y truncado a 16.384 tokens. La evaluacion intermedia usa un subconjunto de 500 documentos de validacion, y la final calcula accuracy y macro-F1 sobre las particiones completas de validacion y test (2.500 documentos cada una). Hiperparametros: learning rate 3e-5, batch efectivo 16 (batch size 2 x acumulacion de gradientes 8), schedule lineal, warmup del 10 %, bf16 y activation checkpointing, siguiendo la receta de clasificacion del paper de Longformer/LED.

El script incluye una comprobacion de fuga de datos al inicio: el campo `text` del dataset comienza con la cabecera de arXiv del paper (por ejemplo, `arXiv:1611.03253v1 [cs.DS]`), cuya categoria entre corchetes puede coincidir con la etiqueta. Se puntuan los primeros 2.000 documentos para detectar este efecto antes de entrenar.

## Capacidades

- Clasificacion de texto largo en 11 clases tematicas de arXiv a partir del texto completo de un articulo.
- Procesamiento de documentos de hasta 16.384 tokens en una sola pasada, sin truncado agresivo.
- Prediccion de una unica etiqueta por documento (clasificacion multiclase).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (el dataset de arXiv es predominantemente en ingles, pero no se declara soporte de idiomas).
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificacion automatica de articulos cientificos: dado el texto completo de un paper, asignarle una de las 11 categorias de arXiv. El modelo es adecuado porque la ventana de 16.384 tokens cubre la mayor parte de articulos completos sin necesidad de dividirlos en fragmentos.
- Enrutado de revision por pares: asignar un paper entrante al area tematica correcta para seleccionar revisores o editores, usando la prediccion como primera capa de triaje.
- Indexacion y busqueda academica: etiquetar documentos de un corpus para construir filtros facetados por categoria antes de aplicar busqueda semantica o por palabras clave.
- Deteccion de errores de categoria: comparar la categoria declarada por el autor en la cabecera de arXiv con la predicha por el modelo para marcar posibles reclasificaciones.
- Analisis bibliometrico: clasificar grandes volumenes de preprints y estudiar la evolucion de areas tematicas a lo largo del tiempo.
- Filtrado de datos para entrenamiento: depurar un corpus mixto de papers separando dominios (por ejemplo, `cs.CV` frente a `math.ST`) antes de usarlo en otras tareas.
- Linea base de investigacion: servir como referencia reproducible para comparar estrategias de clasificacion de documentos largos (LED frente a modelos con atencion lineal o chunking).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El entrenamiento no se ha lanzado y la model card solo describe el plan de evaluacion (accuracy y macro-F1 sobre validacion y test de 2.500 documentos cada uno a 16k tokens).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el entrenamiento previsto con bf16 y activation checkpointing se plantea sobre una GPU de clase A10G (24 GB), con batch size 2 y acumulacion de gradientes 8.
- GPU recomendadas: el script indica ejecutarlo como trabajo de GPU en un sabor de clase A10G (24 GB); no se especifican otras GPU.
- Cabe en GPU de consumo: no disponible; con una ventana de 16.384 tokens y un encoder de tipo base, la inferencia en GPU de consumo exigiria cuantizacion o reduccion de contexto, y no se documenta ninguna opcion.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el flujo descrito es un script de entrenamiento con PyTorch, Transformers, Datasets, Accelerate y scikit-learn).
- Latencia y throughput estimados: no disponibles.
- Timeout recomendado del trabajo de entrenamiento: superior a 2,5 horas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ml-eval-arxiv-long-docs-25b45f-r0` | no disponible | 16.384 tokens | Clasificacion de papers de arXiv (11 clases) | no disponible | Script publicado; pesos no entrenados |
| `allenai/led-base-16384` | no disponible | 16.384 tokens | Base encoder-decoder para tareas de contexto largo | no disponible | Pesos publicados en Hugging Face |
| `allenai/longformer-base-4096` | no disponible | 4.096 tokens | Encoder para contexto largo | no disponible | Pesos publicados en Hugging Face |

La comparacion se limita al modelo base y a su alternativa de encoder; no se dispone de datos de rendimiento de ninguno de ellos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no esta entrenado: el repositorio contiene el script y el dashboard, pero no pesos afinados ni metricas.
- Riesgo de fuga de etiqueta: la cabecera de arXiv en el campo `text` puede contener la categoria entre corchetes, coincidente con la etiqueta. Hay que leer la salida del leak check antes de interpretar cualquier accuracy.
- Convergencia potencialmente lenta: las embeddings posicionales de 16k de LED se interpolaron desde BART sin preentrenamiento de contexto largo, y la cabeza de clasificacion es nueva.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica a una tarea de clasificacion, pero si existe riesgo de sobreajuste a sesgos del dataset `ccdv/arxiv-classification`.
- Limitaciones de contexto o idioma: contexto fijo de 16.384 tokens con truncado; no se declaran idiomas soportados.
- Restricciones de licencia para uso comercial: no disponibles; la licencia no esta declarada en el repositorio.
- Caveat para produccion: al no haber entrenamiento ni evaluacion publicados, no es apto para uso en produccion sin ejecutar el entrenamiento y validar los resultados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-arxiv-long-docs-25b45f-r0
- Modelo base: https://huggingface.co/allenai/led-base-16384
- Dataset: https://huggingface.co/datasets/ccdv/arxiv-classification
- Dashboard de metricas (reservado): https://huggingface.co/spaces/ml-intern-internal/ml-eval-arxiv-long-docs-trackio
- Paper de Longformer: https://arxiv.org/abs/2004.05150
- Paper de arXiv:1611.03253 (tag del repositorio): https://arxiv.org/abs/1611.03253
- ML Intern (herramienta con la que se construyo): https://hf.co/chat?mode=ml-intern
