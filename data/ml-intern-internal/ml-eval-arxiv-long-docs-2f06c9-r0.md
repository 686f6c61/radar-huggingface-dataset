# ml-intern-internal/ml-eval-arxiv-long-docs-2f06c9-r0

## Resumen

El modelo `ml-eval-arxiv-long-docs-2f06c9-r0` es un clasificador de texto basado en Longformer, desarrollado por el usuario `ml-intern-internal` como parte de un flujo de evaluacion automatizado (ML Intern). Se trata de un fine-tuning de `allenai/longformer-base-4096` para predecir la categoria tematica de arXiv (11 clases) a partir del texto completo de articulos cientificos, con una longitud de secuencia de 4096 tokens.

El modelo aborda un problema concreto de clasificacion de documentos largos: cada articulo supera los 4000 tokens, lo que descarta clasificadores transformer estandar con ventanas cortas. Longformer emplea atencion local por ventanas mas atencion global, lo que permite procesar documentos completos en una sola pasada sin truncar el contenido a nivel de parrafo.

Es relevante como referencia de evaluacion de pipelines de entrenamiento automatizado, no como modelo de produccion: la model card indica explicitamente que las metricas se reportaran una vez finalizada la ejecucion, y el repositorio no tiene descargas ni likes. La tarea concreta es la clasificacion en 11 subcategorias de arXiv (cs.AI, cs.CE, cs.CV, cs.DS, cs.IT, cs.NE, cs.PL, cs.SY, math.AC, math.GR, math.ST).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Longformer (transformer con atencion local por ventanas + atencion global) |
| Parametros totales | no disponible (heredados de `allenai/longformer-base-4096`, aproximadamente 149 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | no disponible (pesos en bf16 durante entrenamiento; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (los articulos de arXiv son predominantemente en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (se asume safetensors/PyTorch por el ecosistema Transformers; no confirmado en la model card) |

## Arquitectura y entrenamiento

El modelo parte de `allenai/longformer-base-4096`, un transformer encoder de tipo BERT con atencion por ventanas deslizantes y tokens globales que reduce la complejidad de atencion de cuadratica a lineal respecto a la longitud de secuencia. Sobre esa base se anade una cabeza de clasificacion para 11 etiquetas. La longitud de entrada es de 4096 tokens, que es exactamente el maximo nativo del checkpoint base.

El entrenamiento se realizo sobre la configuracion `no_ref` del dataset `ccdv/arxiv-classification`, que elimina la etiqueta incrustada en el encabezado arXiv del texto (por ejemplo `[cs.DS]`) para evitar el atajo trivial de leer la clase directamente. Los datos son 28.388 articulos de entrenamiento, 2.500 de validacion y 2.500 de test, todos con mas de 4k tokens y truncados a 4096. Hiperparametros: 1 epoca, learning rate 2e-5, batch efectivo 16 (batch por dispositivo por acumulacion de gradientes), warmup de 200 pasos, weight decay 0.01, bf16, gradient checkpointing, decaimiento lineal del LR y semilla 42. No se documenta uso de RLHF, DPO ni tecnicas de aumentacion adicionales.

## Capacidades

- Clasificacion de texto multietiqueta de documento completo en 11 categorias de arXiv.
- Procesamiento de documentos largos de hasta 4096 tokens en una sola pasada, sin truncar el articulo.
- Clasificacion de articulos cientificos por area tematica (informatica y matematicas).
- Inferencia por lotes sobre corpus de papers (train/val/test ya definidos).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni vision.
- Capacidad multilingue: no documentada; el dataset de entrenamiento es en ingles.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Clasificacion automatica de articulos en repositorios academicos: dado un PDF convertido a texto, el modelo asigna una de las 11 subcategorias de arXiv en una sola pasada de 4096 tokens, util para enrutar revisiones o indexar bibliotecas.
- Filtrado tematico en pipelines de investigacion: ingesta de preprints y separacion por area (por ejemplo, derivar todos los `cs.CV` a un revisor de vision) sin depender de metadatos del autor.
- Construccion de datasets etiquetados: el modelo puede usarse como etiquetador debil sobre corpus nuevos de papers para preanotar y reducir el coste de anotacion manual.
- Evaluacion de pipelines de ML automatizado: sirve como caso de prueba reproducible (semilla 42, hiperparametros fijos) para comparar frameworks de entrenamiento o estrategias de truncado.
- Analisis bibliometrico: clasificar grandes volumenes de articulos para estudiar la evolucion de subcampos a lo largo del tiempo.
- Deteccion de desalineacion entre metadatos y contenido: comparar la categoria declarada por el autor con la predicha por el modelo para detectar envios mal etiquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las metricas de accuracy y macro-F1 sobre validacion y test se reportaran una vez completada la ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del checkpoint base (aproximadamente 149 M de parametros), una inferencia en fp32 requiere del orden de 0,6 GB de pesos mas activaciones para 4096 tokens, lo que cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para lotes pequenos; A100/H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, previsiblemente en GTX 1060 6 GB, RTX 3060, RTX 4090 y similares, aunque no hay mediciones publicadas.
- Opciones de despliegue: ecosistema Hugging Face Transformers (pipeline de `text-classification`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ml-eval-arxiv-long-docs-2f06c9-r0` | no disponible (base ~149 M) | 4096 | Clasificacion arXiv 11 clases | apache-2.0 | Hugging Face, 0 descargas |
| `allenai/longformer-base-4096` | ~149 M | 4096 | Encoder base, fine-tuning | apache-2.0 | Hugging Face, ampliamente usado |
| `ccdv/longformer-base-4096-arxiv-classification` | ~149 M | 4096 | Clasificacion arXiv (config `default`) | apache-2.0 | Hugging Face, referencia del dataset |
| `allenai/led-base-16384` | ~162 M | 16384 | Seq2seq para documentos largos | apache-2.0 | Hugging Face |

La comparativa con `ccdv/longformer-base-4096-arxiv-classification` es la mas directa: misma base y mismo dataset, pero este ultimo se entrena sobre la configuracion `default`, que conserva la etiqueta en el encabezado y por tanto puede inflar las metricas. El modelo aqui descrito usa `no_ref` para eliminar ese atajo.

## Limitaciones y advertencias

- Las metricas de rendimiento no estan publicadas; no es posible validar la calidad del fine-tuning a partir de la model card.
- El repositorio tiene 0 descargas y 0 likes, y el identificador sugiere un experimento interno de evaluacion, no un modelo mantenido para produccion.
- Entrenado solo en ingles y sobre 11 subcategorias concretas de arXiv; no generaliza a otras taxonomias ni a otros dominios sin reentrenamiento.
- Riesgo de sesgo de dominio: el dataset procede de arXiv y puede sobrerrepresentar ciertas areas o estilos de redaccion.
- Riesgo de alucinacion no aplica en sentido generativo (es un clasificador), pero si puede asignar categorias incorrectas con alta confianza en documentos atipicos o multidisciplinares.
- La ventana de 4096 tokens trunca articulos mas largos, lo que puede perder informacion relevante de las secciones finales.
- Licencia apache-2.0 permite uso comercial, pero la ausencia de metricas y de validacion externa desaconseja su uso en produccion sin evaluacion propia.
- No se documentan formatos de pesos ni cuantizaciones, lo que limita su integracion en stacks de inferencia optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-arxiv-long-docs-2f06c9-r0
- Modelo base: https://huggingface.co/allenai/longformer-base-4096
- Dataset: https://huggingface.co/datasets/ccdv/arxiv-classification
- Paper de Longformer: https://arxiv.org/abs/2004.05150
- Paper del dataset (He et al., IEEE Access, 2019): https://doi.org/10.1109/ACCESS.2019.2907992
- Referencia arXiv del dataset: https://arxiv.org/abs/1611.03253
- Badge ML Intern: https://hf.co/chat?mode=ml-intern
