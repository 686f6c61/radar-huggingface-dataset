# ExclusiveMoviesOfficial/mrex-dialect-xlm-roberta-full-278m

## Resumen

mrex-dialect-xlm-roberta-full-278m es un clasificador de dialectos arabigos de cinco clases (msa, egypt, gulf, levant, magreb) desarrollado por ExclusiveMoviesOfficial. Se trata de un fine-tune completo de `FacebookAI/xlm-roberta-base` con 278.047.493 parametros, entrenado sobre las etiquetas dialectales de ArSarcasm-v2 (11.294 filas de entrenamiento, 1.254 de dev y 3.000 de test). El modelo recibe un texto en arabe y devuelve cinco logits; no genera texto, no responde preguntas ni sigue instrucciones, ya que no dispone de cabeza de modelado de lenguaje ni de ajuste por instrucciones.

El modelo es relevante como punto de medida negativo en la linea de experimentos del autor: con 2,5 veces mas parametros que las variantes camelbert de 109M, obtiene un macro-F1(5) de 0,2726 en test, peor que todas las ejecuciones de 109M. La causa identificada es el limite de datos: 11.294 filas no bastan para aprovechar la capacidad adicional de un backbone de 278M. El conjunto ArSarcasm es muy desbalanceado (2.323 filas de msa frente a 47 de levant y 2 de magreb en test), lo que hunde la media de cinco clases.

La publicacion del modelo responde a una regla interna de la organizacion: tras un rechazo de subida privada por limite de almacenamiento, el artefacto se publico bajo licencia propia en lugar de quedar sin publicar. La licencia es propietaria (`proprietary-exclusive-movies-ltd`), no permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificacion de secuencia de 5 clases |
| Parametros totales | 278.047.493 (medidos construyendo el modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de la model card trunca a `max_length=64` |
| Tipos de cuantizacion | no disponible (checkpoint en `checkpoint.pt`, ejemplo de carga en bfloat16) |
| Idiomas soportados | arabe (ar) |
| Licencia | proprietary-exclusive-movies-ltd (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `checkpoint.pt` (state dict de PyTorch); backbone cargado desde `FacebookAI/xlm-roberta-base` en la revision `e73636d4f797dec63c3081bb6ed5c7b0bb3f2089` |
| Tamano del repo | 1,1 GB |
| Backbone | `FacebookAI/xlm-roberta-base` (revision fijada por SHA256 en `backbone_pin.json`) |
| Hardware de entrenamiento | Kaggle Tesla T4, 228,4 s para 1.059 pasos, 3 epocas, fp16 AMP |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-base`, un encoder transformer multilingue, y le sustituye la cabeza original por una cabeza de clasificacion de secuencia con `num_labels=5`. El fine-tune es completo: todos los parametros se entrenaron con learning rate 2e-5 durante 3 epocas (1.059 pasos) en una Tesla T4 de Kaggle con AMP en fp16. No hay RLHF, DPO ni ajuste por instrucciones; el objetivo es exclusivamente la clasificacion de dialecto.

Los datos provienen de ArSarcasm-v2, filtrados a las cinco etiquetas dialectales (msa, egypt, gulf, levant, magreb). El split de dev es una extraccion estratificada del 10% con semilla 13. Los tamanos y hashes SHA256 son: fit 11.294 filas (`c1c3d8905f43c747854bd781ab2cc51ac47b86571cc954c735738175aa249593`), dev 1.254 filas (`ef0fd834e08cbaf0b8b5aa2ccaf42e67150c66edad3c439c26e10924efa3515a`) y test 3.000 filas (`c2aec2d126d1840da7c623ba1b0333a782ded8885b2535c20f9ee098521c6df2`). El checkpoint se eligio con el split de dev y el de test se puntuo una sola vez.

La carga del modelo requiere precauciones: el ejemplo de la model card construye el backbone en bfloat16 con `low_cpu_mem_usage=True` y carga `checkpoint.pt` con `mmap=True`, porque en fp32 el modelo no cabe en un host de 1 GB. El `load_state_dict` se ejecuta con `strict=True` para verificar que todas las claves coinciden. `checkpoint.pt` incluye ademas `backbone_pin`, `labels`, `steps` y `lr`.

## Capacidades

- Clasificacion de texto arabe en cinco grupos dialectales: msa, egypt, gulf, levant y magreb.
- Salida de cinco logits por texto, convertibles a probabilidades con softmax.
- Entrada de un unico texto; el ejemplo de la model card usa truncado a 64 tokens.
- No genera texto.
- No responde preguntas ni sigue instrucciones.
- No dispone de cabeza de modelado de lenguaje ni de ajuste por instrucciones.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades de vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al arabe segun la etiqueta de idioma del modelo.

## Casos de uso

- Enrutamiento de contenido por dialecto: dado un texto arabe, el modelo devuelve la clase dialectal dominante para dirigir la peticion a un equipo, un modelo o un flujo de atencion especifico por region. Es adecuado porque la tarea es exactamente la clasificacion de cinco clases y el coste de inferencia es bajo (encoder de 278M).
- Analisis de sentimiento o sarcasmo segmentado por dialecto: el modelo puede etiquetar el dialecto antes de pasar el texto a un clasificador de sentimiento especifico, de modo que cada dialecto se procese con el modelo o las reglas adecuadas. Encaja porque ArSarcasm-v2, el dataset de origen, esta orientado a sarcasmo en arabe.
- Filtrado y monitorizacion de redes sociales: clasificar grandes volumenes de publicaciones arabes por dialecto para medir la distribucion regional de una campana o detectar cambios en la conversacion. El modelo es ligero y cabe en CPU, lo que permite procesar lotes sin GPU.
- Construccion de datasets balanceados: usar las predicciones para muestrear o equilibrar corpus por dialecto antes de entrenar otros modelos, ya que el propio autor documenta el desbalance extremo de ArSarcasm (2.323 filas de msa frente a 2 de magreb en test).
- Preprocesado en pipelines de NLP arabe: insertar el clasificador como primer paso de un pipeline (normalizacion, traduccion, resumen) para seleccionar el modelo o el tokenizador segun el dialecto detectado.
- Evaluacion comparativa de backbones: servir como fila de referencia en experimentos sobre el efecto de la capacidad del modelo con datos limitados, replicando la comparacion del autor entre 109M (camelbert) y 278M (xlm-roberta-base).

## Benchmarks y rendimiento

| Split | Accuracy | Macro-F1 (5 clases) | Macro-F1 (3 clases: msa/egypt/gulf) |
|---|---|---|---|
| dev antes de entrenar | 0,2137 | 0,0704 | 0,1174 |
| dev despues (checkpoint elegido aqui) | 0,7751 | 0,3859 | 0,6432 |
| test antes de entrenar | 0,102 | 0,037 | 0,0617 |
| test despues (puntuado una vez) | 0,6507 | 0,2726 | 0,4543 |

El autor advierte que el macro-F1 de cinco clases (0,2726) esta dominado por el desbalance: en test hay 2.323 filas de msa frente a 47 de levant y 2 de magreb, y la clase magreb obtiene F1 0,0. La cifra de tres clases (0,4543) refleja mejor lo aprendido. El modelo rinde peor que todas las ejecuciones de camelbert de 109M, lo que el autor atribuye al limite de datos (11.294 filas) y no a la arquitectura.

Prueba de carga documentada: sobre la frase egipcia fija `النهاردة نزلت السوق واشتريت حاجات كتير، الدنيا حر جدا`, el modelo devuelve `egypt` con probabilidades `[0.1372, 0.8277, 0.0219, 0.0119, 0.0012]`, medido el 2026-12-15 en un host CPU de 1 GB con cache vacia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El autor indica que en fp32 el modelo no cabe en un host de 1 GB; en bfloat16 con `low_cpu_mem_usage=True` y carga con `mmap=True` si cabe en ese entorno.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una Kaggle Tesla T4.
- Cabe en GPU consumer: si, por tamano (278M parametros, ~0,5-1 GB en bfloat16), aunque el autor no publica mediciones en GPU consumer.
- Opciones de despliegue: carga via `transformers` (`AutoModelForSequenceClassification` + `AutoTokenizer`) con el snippet de la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El unico dato temporal es el entrenamiento (228,4 s para 1.059 pasos en T4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1(5) en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mrex-dialect-xlm-roberta-full-278m | 278.047.493 | no disponible (ejemplo trunca a 64) | 0,2726 | proprietary-exclusive-movies-ltd | Hugging Face, publico |
| camelbert (variantes del mismo autor) | 109M | no disponible | superior a 0,2726 segun el autor | no disponible | no disponible |
| XLM-RoBERTa base (backbone sin fine-tune) | 278M | 512 tokens (estandar del backbone) | no disponible | MIT (backbone) | Hugging Face |

El autor afirma que el resultado de 0,2726 es peor que todas las ejecuciones de camelbert de 109M de la misma linea experimental. No se proporcionan cifras concretas de esas ejecuciones ni de otros clasificadores de dialecto arabe.

## Limitaciones y advertencias

- Sesgo de clase severo: el conjunto de test contiene 2.323 filas de msa frente a 47 de levant y 2 de magreb; la clase magreb obtiene F1 0,0. El modelo no es fiable para dialectos raros.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si hay riesgo de clasificacion erronea: la accuracy de test (0,6507) es enganosa porque el modelo acierta sobre todo en las clases mayoritarias.
- El autor recomienda juzgar por macro-F1 y no por accuracy, ya que una ejecucion con mayor accuracy puede ser la que dejo de distinguir dialectos.
- Limitacion de contexto: no se documenta la longitud maxima; el ejemplo trunca a 64 tokens, por lo que textos largos pueden perder informacion relevante.
- Idioma: solo arabe; no hay soporte declarado para otros idiomas.
- Licencia propietaria (`proprietary-exclusive-movies-ltd`): restricciones para uso comercial no detalladas en la informacion disponible; hay que consultar los terminos del titular antes de usarlo en produccion.
- Carga delicada: requiere fijar la revision del backbone por SHA256 (`backbone_pin.json`) y cargar con `mmap=True`; si el backbone en esa revision no coincide, la carga no reproduce el artefacto.
- El modelo no genera texto ni sigue instrucciones; no debe usarse como asistente ni en tareas generativas.
- Publicado por una regla interna de la organizacion tras un rechazo de subida privada; no hay senales de mantenimiento posterior (0 descargas, 0 likes en el momento de la ficha).

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-dialect-xlm-roberta-full-278m
- Backbone: https://huggingface.co/FacebookAI/xlm-roberta-base (revision `e73636d4f797dec63c3081bb6ed5c7b0bb3f2089`)
- Dataset de origen citado en la model card: ArSarcasm-v2 (no se proporciona enlace en la informacion disponible)
- Paper, blog, repositorio o demo adicionales: no disponible
