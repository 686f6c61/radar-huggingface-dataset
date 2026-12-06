# ml-intern-internal/ml-eval-arxiv-long-docs-ffd8d5-r0

## Resumen

Este repositorio aloja un clasificador de texto derivado de answerdotai/ModernBERT-base, un transformer encoder de 149,7 millones de parametros con contexto nativo de 8192 tokens. El modelo se ha disenado para predecir la categoria tematica de arXiv (11 clases posibles) a partir del texto completo de un articulo cientifico, en lugar de limitarse al resumen o a los primeros 512 tokens como hacen los baselines clasicos basados en RoBERTa. El autor es el espacio de nombres interno ml-intern-internal, vinculado a la herramienta ML Intern de Hugging Face.

La relevancia tecnica esta en el enfoque de clasificacion de documentos largos: el dataset ccdv/arxiv-classification contiene documentos de mas de 4000 tokens por construccion, y la receta entrena a 4096 tokens aplicando truncamiento cabeza-cola (3584 tokens iniciales mas 512 finales), de modo que el modelo ve simultaneamente resumen, introduccion, conclusiones y referencias. ModernBERT aporta atencion con contexto extendido y atencion lineal alternativa, lo que hace viable procesar esa longitud en una sola GPU de 24 GB.

Es importante senalar que, segun la propia model card, el estado del repositorio es de configuracion de entrenamiento completada pero pesos pendientes de una ejecucion en GPU. No se han publicado resultados empiricos de este fine-tune concreto, y las cifras de rendimiento que se mencionan son expectativas derivadas del paper de ModernBERT, no mediciones de este modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), con cabeza de clasificacion de 11 etiquetas |
| Parametros totales | 149,7 millones (modelo base ModernBERT-base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens nativos en el modelo base; el entrenamiento usa 4096 tokens con truncamiento cabeza-cola (3584 + 512) |
| Tipos de cuantizacion | no disponible (no se documentan en la model card) |
| Idiomas soportados | no disponible (el dataset de entrenamiento es de articulos arXiv, predominantemente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible; el repositorio se publica con library_name transformers y pesos pendientes de entrenamiento |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-base, un encoder transformer que incorpora mejoras sobre BERT clasico: atencion con implementacion SDPA, soporte nativo de secuencias largas (hasta 8192 tokens) y una alternancia entre atencion global y atencion local que reduce el coste cuadratico en contextos extensos. Sobre ese backbone se anade una cabeza de clasificacion con num_labels=11, correspondiente a las clases math.AC, cs.CV, cs.AI, cs.SY, math.GR, cs.CE, cs.PL, cs.IT, cs.DS, cs.NE y math.ST.

La receta de entrenamiento documentada en train.py especifica: entrada de texto completo truncada a 4096 tokens (primeros 3584 mas ultimos 512), batch de 8 con acumulacion de gradiente de 4 (efectivo 32), optimizador AdamW con learning rate 2e-5, warmup del 10 por ciento, weight decay 0.01, precision bf16 y 2 epocas con evaluacion y guardado por epoca, cargando el mejor checkpoint por accuracy antes de publicar. El dataset ccdv/arxiv-classification aporta 28.388 documentos de entrenamiento, 2.500 de validacion y 2.500 de test. El hardware objetivo es una unica GPU de 24 GB (clase A10G o L4), con fallback a batch 4 y acumulacion 8 en caso de OOM. No se documenta RLHF, DPO ni tecnicas de alineacion, algo esperable en un clasificador supervisado.

## Capacidades

- Clasificacion de texto multietiqueta restringida a 11 clases tematicas de arXiv, con salida de logits por clase.
- Procesamiento de documentos largos: el truncamiento cabeza-cola permite capturar informacion del inicio (abstract, introduccion) y del final (conclusiones, referencias) en una sola pasada.
- Inferencia por articulo completo en lugar de por fragmentos, lo que evita perder senal de secciones finales.
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso ni modo thinking: es un encoder discriminativo.
- No se documentan capacidades multimodales (vision, audio) ni multilingues especificas.
- No se documenta soporte de agentes.

## Casos de uso

- Triaje automatico de articulos en repositorios preprint: dado un PDF convertido a texto, el modelo asigna la categoria arXiv mas probable, lo que permite enrutar el articulo al editor o revisor adecuado sin intervencion manual.
- Enriquecimiento de metadatos en bibliotecas cientificas: clasificar documentos ya almacenados para corregir o completar etiquetas tematicas, aprovechando que el modelo procesa el texto completo y no solo el abstract.
- Filtrado y recomendacion tematica: construir un sistema de suscripcion que muestre al investigador solo articulos de las clases de su interes (por ejemplo cs.CV y cs.AI), clasificando cada nuevo preprint a medida que llega.
- Analisis de tendencias por disciplina: agregar las predicciones sobre grandes volumenes de articulos para medir la evolucion temporal de la produccion por area, con la ventaja de que el modelo ve conclusiones y referencias.
- Deteccion de desalineacion entre categoria declarada y contenido: comparar la etiqueta oficial de arXiv con la prediccion del modelo para identificar articulos mal clasificados o interdisciplinares.
- Preprocesado para pipelines de RAG cientifico: usar la clase predicha como metadato de filtrado antes de la busqueda vectorial, de modo que las consultas se restrinjan a la disciplina relevante.
- Clasificacion por lotes en infraestructura modesta: al tratarse de un encoder de 149,7 millones de parametros, cabe en GPUs de 24 GB o incluso en consumer de gama alta con cuantizacion, lo que permite procesar corpus grandes con coste contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los pesos estan pendientes de una ejecucion en GPU y que no existe ningun fine-tune de ModernBERT sobre este dataset publicado en el Hub. Como referencia externa, la model card cita que el baseline del dataset es RoBERTa-base limitado a 512 tokens y que ModernBERT-base supera a RoBERTa-base en GLUE (79,4 frente a 78,3 de media, segun el paper de ModernBERT), por lo que el autor espera una accuracy en el rango alto de los 80, pero esa cifra es una expectativa, no una medicion.

| Benchmark | Este modelo | Referencia citada | Fuente |
|---|---|---|---|
| Accuracy en ccdv/arxiv-classification | no disponible (pesos pendientes) | no disponible | model card |
| GLUE (media) | no aplica | ModernBERT-base 79,4; RoBERTa-base 78,3 | paper ModernBERT (arXiv 2412.13663) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como estimacion orientativa para un encoder de 149,7 millones de parametros, la inferencia en bf16 requiere del orden de 1 a 2 GB de pesos mas memoria de activaciones dependiente de la longitud de secuencia; a 4096 tokens las activaciones elevan el consumo, por lo que se recomienda al menos 8 GB para trabajar con margen.
- GPU recomendadas: el entrenamiento se diseno para una GPU de 24 GB (A10G, L4 o similar). Para inferencia, cualquier GPU con 8 GB o mas es suficiente en la mayoria de configuraciones.
- Cabe en GPU consumer: si, previsiblemente en tarjetas como RTX 3060 de 12 GB, RTX 4070, RTX 4080 y RTX 4090, aunque no se han publicado mediciones especificas para este checkpoint.
- Opciones de despliegue: transformers con pipeline de text-classification (la libreria declarada), exportacion a ONNX, y servidores de inferencia compatibles con modelos de clasificacion como TGI o vLLM en modo encoder. No se documenta soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles. La model card menciona que el script de humo (SMOKE=1) reporta memoria pico e iteraciones por segundo al batch real, pero no se incluyen esos numeros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ModernBERT-base fine-tune) | 149,7 M | 4096 en entrenamiento (8192 nativo) | Clasificacion de 11 clases arXiv | Apache 2.0 | Pesos pendientes de entrenamiento |
| RoBERTa-base (baseline del dataset) | 125 M aprox. | 512 | Clasificacion de 11 clases arXiv | MIT | Disponible; referencia del dataset card |
| ModernBERT-base (sin fine-tune) | 149,7 M | 8192 | Representaciones generales | Apache 2.0 | Disponible en answerdotai/ModernBERT-base |
| DeBERTa-v3-base | 184 M aprox. | 512 | Clasificacion y NLU general | MIT | Disponible |

La ventaja diferencial frente a RoBERTa-base y DeBERTa-v3-base es la ventana de contexto: 4096 tokens efectivos frente a 512, lo que permite incorporar conclusiones y referencias en la decision. La desventaja es que, a fecha de la informacion disponible, este checkpoint concreto no tiene pesos entrenados publicados, por lo que no es utilizable en produccion todavia.

## Limitaciones y advertencias

- Los pesos no estan publicados: la model card indica que el estado es de configuracion de entrenamiento completada y pesos pendientes de una ejecucion en GPU. El repositorio no es desplegable tal cual.
- No hay mediciones empiricas de accuracy, latencia ni memoria para este fine-tune; cualquier cifra de rendimiento es una expectativa del autor.
- El truncamiento a 4096 tokens descarta la parte central del documento, de modo que articulos con informacion discriminativa en secciones intermedias pueden clasificarse peor.
- El modelo solo cubre 11 clases de arXiv; no generaliza a otras taxonomias ni a dominios fuera de las matematicas y la informatica seleccionadas.
- Sesgos conocidos: no documentados. Al entrenarse sobre arXiv, hereda la distribucion tematica y estilistica de ese corpus, predominantemente en ingles y con sesgo hacia las areas mas productivas.
- Riesgo de alucinacion: bajo en el sentido generativo, ya que es un clasificador y no genera texto; el riesgo se traslada a falsos positivos y confusion entre clases proximas (por ejemplo cs.AI frente a cs.NE).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del dataset ccdv/arxiv-classification y de los textos de arXiv subyacentes.
- El repositorio vive en el espacio de nombres ml-intern-internal porque el token disponible no permitia crear repos en GuillaumeSalouHF; la model card preve duplicarlo cuando se conceda acceso de escritura, lo que puede cambiar la URL canonica.
- Idiomas: no se declaran; el uso esperado es en ingles cientifico y el rendimiento en castellano no esta validado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-arxiv-long-docs-ffd8d5-r0
- Modelo base ModernBERT: https://huggingface.co/answerdotai/ModernBERT-base
- Paper de ModernBERT: https://arxiv.org/abs/2412.13663
- Dataset ccdv/arxiv-classification: https://huggingface.co/datasets/ccdv/arxiv-classification
- Articulo de origen del dataset (He et al., IEEE Access 2019): DOI 10.1109/ACCESS.2019.2903020
- ML Intern (herramienta de Hugging Face): https://hf.co/chat?mode=ml-intern
