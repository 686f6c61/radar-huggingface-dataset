# iamscratches/iamscratches-1

## Resumen

iamscratches-1 es un checkpoint de encoder BERT publicado en Hugging Face por el usuario iamscratches. No es un modelo entrenado desde cero: segun la propia model card, se trata de una copia de los pesos y la configuracion de `bert-base-cased` guardada con Hugging Face Transformers mediante un script de ejemplo que no aplica ningún ajuste fino. El pipeline declarado es `feature-extraction` y el repositorio no incluye cabecera de clasificacion ni tokenizer.

El modelo hereda la arquitectura BERT-base de 12 capas y unos 108,3 millones de parametros, con representaciones contextuales bidireccionales y un maximo de 512 tokens de entrada determinado por sus embeddings posicionales. Su relevancia practica es limitada: sirve como punto de partida para anadir y entrenar una cabecera especifica o como encoder en flujos de Transformers, pero no aporta mejoras verificadas frente al checkpoint original de Google.

La licencia Apache 2.0 y el formato safetensors facilitan su integracion en pipelines existentes, aunque al no haber sido evaluado de forma independiente ni haber recibido ajuste alguno, cualquier uso en produccion deberia pasar por una evaluacion propia y, con toda probabilidad, por sustituirlo directamente por `google-bert/bert-base-cased`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional tipo BERT (BERT-base) |
| Parametros totales | 108.310.272 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (limitada por los embeddings posicionales configurados) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con PyTorch via transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT-base clasico: 12 capas de transformer con atencion bidireccional, dimension de ocultacion 768 y 12 cabezas de atencion. No dispone de decoder ni de cabecera de generacion o clasificacion, por lo que su salida es la secuencia de estados ocultos por token (`last_hidden_state`). Los embeddings posicionales configurados fijan el limite de 512 tokens de entrada.

Segun la model card, no se realizo ningun entrenamiento ni ajuste adicional por parte del autor: el repositorio contiene unicamente los pesos y la configuracion copiados de `bert-base-cased` mediante un script de subida de ejemplo. Por tanto, los datos de preentrenamiento (BookCorpus y Wikipedia en ingles, en el caso del modelo base original) no fueron modificados ni ampliados, y no hay informacion sobre RLHF, DPO ni otras tecnicas de alineacion en la informacion disponible. El repositorio tampoco incluye tokenizer; debe cargarse desde `bert-base-cased`.

## Capacidades

- Extraccion de caracteristicas: genera embeddings contextuales por token y representaciones agregadas (por ejemplo, pooling del token CLS) para texto en ingles.
- No es un modelo generativo: no produce texto, solo representaciones.
- No incluye cabecera de tarea: no realiza clasificacion, NER, QA ni similitud semantica sin anadir y entrenar una cabecera.
- Sin soporte de tool calling ni function calling.
- Sin capacidades de agente ni razonamiento multi-paso.
- Soporte multilingue limitado al ingles.
- Entrada maxima de 512 tokens; textos mas largos requieren truncado o troceado.
- Compatible con Text Embeddings Inference (etiqueta `text-embeddings-inference`) y con endpoints compatibles segun los metadatos del Hub.

## Casos de uso

- Busqueda semantica en corpus en ingles: usar los embeddings del modelo para indexar documentos y recuperar pasajes por similitud coseno, siempre que los textos se trunquen o dividan por debajo de 512 tokens.
- Clasificacion de texto tras ajuste fino: cargar el encoder y anadir una capa lineal sobre el token CLS para tareas como analisis de sentimiento o deteccion de spam en dominios en ingles.
- Reconocimiento de entidades nombradas: ajustar una cabecera de etiquetado por token sobre `last_hidden_state` para extraer entidades en documentos en ingles.
- Reranking en pipelines RAG: calcular la similitud entre consulta y candidatos recuperados para reordenar resultados antes de pasarlos a un modelo generativo.
- Clustering y deduplicacion de documentos: generar embeddings agregados y agrupar textos similares en tareas de curaduria de datos o deteccion de duplicados.
- Base para experimentacion academica: servir como punto de partida reproducible para comparar tecnicas de ajuste fino, dado que equivale al checkpoint original de BERT-base-cased bajo licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el checkpoint no ha sido evaluado de forma separada de `bert-base-cased`.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,4-0,5 GB para pesos, mas activaciones; en fp16 o bf16, alrededor de 0,22 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 funcionan sin problemas, aunque el modelo es demasiado pequeno para aprovechar GPUs de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para lotes pequenos.
- Opciones de despliegue: transformers en PyTorch, Text Embeddings Inference (etiqueta oficial del repositorio), endpoints compatibles del Hub; no se menciona soporte GGUF ni llama.cpp en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| iamscratches/iamscratches-1 | 108,3 M | 512 tokens | Apache 2.0 | Hugging Face (6 descargas) |
| google-bert/bert-base-cased | 108,3 M | 512 tokens | Apache 2.0 | Hugging Face (checkpoint original) |
| google-bert/bert-base-uncased | 108,3 M | 512 tokens | Apache 2.0 | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | ~22,7 M | 256 tokens | Apache 2.0 | Hugging Face (optimizado para embeddings de frase) |

El checkpoint es funcionalmente identico a `bert-base-cased` en pesos y configuracion, por lo que no presenta ventajas frente al original; all-MiniLM-L6-v2 es una alternativa mas ligera y especificamente entrenada para similitud semantica cuando el objetivo es generar embeddings de frase.

## Limitaciones y advertencias

- Al ser una copia sin ajuste de `bert-base-cased`, hereda todos los sesgos del corpus de preentrenamiento original (BooksCorpus y Wikipedia en ingles).
- Riesgo de alucinacion no aplicable en sentido generativo, pero si riesgo de representaciones pobres en dominios alejados del entrenamiento original.
- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado.
- Limite estricto de 512 tokens por entrada; no admite ventanas deslizantes nativas.
- No incluye tokenizer en el repositorio: hay que cargarlo desde `bert-base-cased`, lo que introduce una dependencia externa.
- No ha sido evaluado de forma independiente; no hay evidencia de que iguale o supere al checkpoint original en ninguna tarea.
- Uso comercial permitido por la licencia Apache 2.0, pero sin garantias de rendimiento en produccion.
- El numero de descargas (6) y la ausencia de validacion por la comunidad sugieren que no es un artefacto mantenido ni contrastado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iamscratches/iamscratches-1
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
- Paper original de BERT: https://arxiv.org/abs/1810.04805
