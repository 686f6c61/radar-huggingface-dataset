# ml-intern-internal/ml-eval-arxiv-long-docs-d67783-r0

## Resumen

`ml-intern-internal/ml-eval-arxiv-long-docs-d67783-r0` es un clasificador de texto para documentos largos, derivado de `allenai/led-base-16384`, que se propone predecir una de 11 areas tematicas de arXiv (entre ellas `cs.CV`, `cs.AI`, `cs.PL`, `math.AC`, `math.ST`) a partir del texto completo de un articulo, no solo del resumen. El problema que aborda es el de la clasificacion de documentos que superan los 4000 tokens: los codificadores de 512 tokens solo ven el titulo, el resumen y la introduccion, de modo que la clasificacion resultante mide el truncamiento y no el contenido real del documento.

El repositorio pertenece a la organizacion `ml-intern-internal` y forma parte de una evaluacion interna de "ml-intern". Su estado es embrionario: la model card declara explicitamente que solo contiene el script de entrenamiento y la especificacion, y que los pesos aun no han sido entrenados, por lo que no existe ningun resultado publicado. Se trata, por tanto, de una ficha de trabajo que documenta el diseno de un experimento de ajuste fino completo sobre LED-base con 16 384 tokens de contexto.

No hay cifras de descargas ni de "likes", ni licencia declarada, ni idiomas declarados en los metadatos de Hugging Face. La relevancia actual es metodologica: ilustra un patron de evaluacion de clasificacion de documentos largos con un modelo de arquitectura encoder-decoder con atencion global, frente a los encoders cortos habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con atencion local (ventana) y atencion global sobre tokens seleccionados, tipo LED (Longformer Encoder-Decoder); modelo base `allenai/led-base-16384` |
| Parametros totales | no disponible (no se indica el recuento en la informacion proporcionada; el modelo base es la variante "base" de LED) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | 16 384 tokens (limite de truncamiento del modelo base y del ajuste) |
| Tipos de cuantizacion | no disponible (no se documenta ningun esquema de cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible: el repositorio no contiene pesos entrenados, solo el script de entrenamiento |

## Arquitectura y entrenamiento

El modelo se plantea como un ajuste fino completo ("full finetune") de `allenai/led-base-16384` con cabeza de clasificacion de secuencia y 11 clases de salida. LED combina un encoder y un decoder con atencion de tipo Longformer: ventana deslizante local mas atencion global sobre un subconjunto de tokens, lo que reduce la complejidad respecto a la atencion cuadratica completa y permite procesar entradas de 16 384 tokens. La model card senala que con ese limite los articulos de mas de 4000 tokens se ven practicamente enteros.

El dataset previsto es `ccdv/arxiv-classification` (config `default`), con 28 412 ejemplos de entrenamiento, unos 2500 de validacion y unos 2500 de test, distribuidos en 11 clases. De esos 28 412 ejemplos se toma un subconjunto estratificado de 5000 (semilla 42). Hiperparametros declarados: lote 1 con acumulacion de gradiente 16 (lote efectivo 16), tasa de aprendizaje 2e-5, 1 epoca, precision bf16 con checkpointing de gradientes, longitud de entrada 16 384 tokens. La evaluacion durante el entrenamiento se realiza sobre 500 documentos de validacion y, al final, sobre el split de test completo, con accuracy y macro-F1 como metricas. Se registra el entrenamiento en el proyecto Trackio `arxiv-long-doc-classifier` y se sube el mejor checkpoint segun accuracy de validacion. No se documenta ningun entrenamiento con RLHF ni DPO, ni un preentrenamiento propio.

Estado real del modelo: **pesos no entrenados**. La propia model card advierte de que la run no se ha ejecutado y de que nada de lo descrito debe interpretarse como un resultado obtenido.

## Capacidades

- Clasificacion de texto de documento completo en 11 categorias tematicas de arXiv (`cs.CV`, `cs.AI`, `math.AC`, `cs.SY`, `math.GR`, `cs.CE`, `cs.PL`, `cs.IT`, `cs.DS`, `cs.NE`, `math.ST`).
- Procesamiento de entradas de hasta 16 384 tokens, adecuado para articulos que superan los 4000 tokens de forma sistematica.
- Arquitectura encoder-decoder, por lo que tecnicamente hereda la capacidad generativa de LED, aunque este repositorio se configura con cabecera de clasificacion.
- No se documentan: soporte de tool calling o function calling, capacidades de agente o razonamiento multi-paso, modo de pensamiento, vision, audio ni capacidades multilingues especificas.
- La model card menciona etiquetas think unicamente como referencia del formato de tarjeta generado por la herramienta; no hay evidencia de que el modelo las emita.

## Casos de uso

- Triaje de articulos enviados a revisión interna: clasificar automaticamente un PDF completo de arXiv en una de las 11 areas para asignarlo a revisores o a paneles, usando el texto integro y no solo el resumen.
- Organizacion de corpus bibliograficos: etiquetar masivamente un repositorio de miles de articulos para construir indices por area tematica con una unica pasada de inferencia de 16 384 tokens por documento.
- Enrutado en pipelines de RAG cientifico: usar la categoria predicha como filtro previo al recuperador, de modo que la busqueda semantica se restrinja al area correcta antes de la generacion.
- Deteccion de correlaciones entre categorias: analizar articulos que reciben codigos de clase distintos de los declarados por el autor, como senal de clasificacion ambigua o de frontera entre area.
- Construccion de conjuntos de evaluacion: servir como linea base de clasificacion de documentos largos frente a encoders de 512 tokens, cuantificando cuanto se gana al no truncar.
- Monitorizacion de flujos editoriales: aplicar el clasificador sobre nuevos preprints como paso de control de calidad previo a la publicacion en un indice tematico.
- Anotacion asistida 藐para humanos: preclasificar los documentos y presentar la etiqueta propuesta para revision manual, reduciendo el coste de la anotacion.

Advertencias de uso: estos casos de uso describen el uso previsto del modelo una vez entrenado; el repositorio actual no tiene pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card lo indica de forma explicita: la run de entrenamiento aun no se ha ejecutado, por lo que no existen metricas de accuracy ni de macro-F1 sobre el split de test ni sobre el subconjunto de validacion de 500 documentos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de arquitectura, el ajuste fino descrito usa lote 1 con acumulacion de gradiente 16, bf16 y checkpointing de gradientes, lo que sugiere una huella de entrenamiento moderada, pero no se publica ninguna medida de VRAM.
- GPU recomendadas: no especificadas. El entrenamiento con bf16 y checkpointing de gradientes es viable en GPUs de datacenter como A100 o H100; tambien seria plausible en RTX 4090 por la combinacion de bf16 y lote 1, pero es una inferencia de la arquitectura, no un dato publicado.
- Ajuste en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: no se documentan (ni vLLM, ni llama.cpp, ni Ollama, ni TGI). El repositorio solo incluye `train.py` con dependencias `torch`, `transformers`, `datasets`, `accelerate`, `trackio` y `scikit-learn`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ml-intern-internal/ml-eval-arxiv-long-docs-d67783-r0` | no disponible | 16 384 tokens | Clasificacion en 11 clases de arXiv | no disponible | Repositorio con script y spec, sin pesos entrenados |
| `allenai/led-base-16384` (modelo base) | no disponible | 16 384 tokens | Modelo generativo seq2seq con atencion long-context | Apache-2.0 (no declarada en la informacion facilitada) | Disponible en Hugging Face; pesos pretrained |
| `allenai/led-large-16384` | no disponible | 16 384 tokens | Igual que LED-base a mayor escala | Apache-2.0 (no declarada en la informacion facilitada) | Disponible en Hugging Face |
| Encoders de 512 tokens (tipo BERT o RoBERTa) | no disponible | 512 tokens | Clasificacion de texto | no disponible | Ampliamente disponibles; no adecuados para este dataset |

Nota: la columna de licencia de los modelos de referencia no esta declarada en la informacion proporcionada y deberia verificarse en sus respectivas model cards antes de cualquier uso en produccion.

## Limitaciones y advertencias

- El modelo no existe como tal: los pesos no estan entrenados y el repositorio solo contiene el script de entrenamiento y la especificacion. Cualquier evaluacion contra este identificador de Hugging Face fallara o devolvera un modelo sin ajustar.
- No hay metricas publicadas, ni accuracy, ni macro-F1, ni matrices de confusion; no puede compararse su rendimiento con ninguna alternativa.
- No se declara la licencia del repositorio, lo que impide conocer las restricciones de uso comercial o de redistribucion. El modelo base procede de AllenAI y su licencia debe verificarse por separado.
- No se declaran idiomas soportados. El dataset de origen son articulos de arXiv, mayoritariamente en ingles, por lo que la capacidad en otros idiomas es dudosa.
- El sobreajuste es un riesgo plausible: 5000 ejemplos estratificados con una unica epoca y 11 clases, mas un modelo base de tamano "base" con decoder, pueden dar una generalizacion inestable; habria que confirmarlo con el split de test completo.
- No se documenta ningun esquema de cuantizacion ni de despliegue optimizado, por lo que el coste de inferencia a 16 384 tokens en entornos limitados no esta caracterizado.
- No se evalua sesgo ni robustez frente a textos fuera de distribucion: documentos no cientificos o preprints de otras plataformas no estan cubiertos por el dataset.
- Como en cualquier clasificador basado en encoder de documentos largos, la prediccion puede verse afectada por el truncamiento si el documento supera los 16 384 tokens, algo que la model card no descarta al fijar el limite como "truncation cap".
- Los datos de entrenamiento (slices de 5000 ejemplos) pueden no representar la distribucion real de categorias de arXiv, ya que la estratificacion altera las frecuencias originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-arxiv-long-docs-d67783-r0
- Modelo base `allenai/led-base-16384`: https://huggingface.co/allenai/led-base-16384
- Dataset `ccdv/arxiv-classification`: https://huggingface.co/datasets/ccdv/arxiv-classification
- Articulo de origen del dataset: He et al., "Long Document Classification From Local Word Glimpses via Recurrent Attention Learning", IEEE Access, 2019
- Herramienta ml-intern: https://hf.co/chat?mode=ml-intern
- Lanzamiento del entrenamiento (enlace de la model card): https://hf.co/chat?mode=ml-intern&prompt=Run%20the%20LED-base%20arXiv%20training%20in%20ml-intern-internal%2Fml-eval-arxiv-long-docs-d67783-r0
- Evaluacion sobre articulos propios (enlace de la model card): https://hf.co/chat?mode=ml-intern&prompt=Evaluate%20ml-intern-internal%2Fml-eval-arxiv-long-docs-d67783-r0%20on%20my%20own%20papers
