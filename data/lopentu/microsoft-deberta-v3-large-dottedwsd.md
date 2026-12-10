# lopentu/microsoft-deberta-v3-large-DottedWSD

## Resumen

`lopentu/microsoft-deberta-v3-large-DottedWSD` es un ajuste fino del modelo encoder `microsoft/deberta-v3-large` (435 millones de parametros) desarrollado por el usuario `lopentu` para una tarea muy concreta de procesamiento del lenguaje natural en chino: la desambiguacion de sentidos de palabra (WSD, word sense disambiguation) sobre Chinese Wordnet (CWN), incluyendo la asignacion de tipos de polisemia regular (los denominados "dot types") a nombres propios. No es un modelo generativo, sino un clasificador de secuencias que se integra en la libreria CwnSenseTagger para etiquetar texto en mandarin de Taiwan.

El modelo se publica bajo licencia MIT y se distribuye en formato safetensors dentro de la libreria `transformers`, con un tamano de repositorio de 2,6 GB. Su relevancia es acotada pero clara: cubre una necesidad linguistica especifica (etiquetado de sentidos y polisemia regular en chino) que los modelos generativos generalistas no resuelven con la precision de un encoder afinado para una tarea de clasificacion supervisada.

La informacion disponible es escasa: la model card esta generada automaticamente por el Trainer de Hugging Face y deja sin rellenar las secciones de descripcion, datos de entrenamiento e hiperparametros del dataset. El unico dato de rendimiento declarado es una exactitud de 0,9474 en el conjunto de evaluacion (loss 0,1370).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3, variante large) |
| Parametros totales | 435.063.810 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DeBERTa-v3 soporta hasta 512 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | no disponible (por la tarea, orientado a chino mandarin de Taiwan) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-large`, un transformer encoder de tipo DeBERTa-v3 con atencion desacoplada y embeddings de posicion relativos, del que hereda la arquitectura completa. Sobre esa base se ha realizado un ajuste fino supervisado para clasificacion de sentidos de palabra y tipos de polisemia regular, tarea que se enmarca en el trabajo de Chen, Lian y Hsieh (2026) publicado en Natural Language Processing (DOI 10.1017/nlp.2026.10033).

Los hiperparametros de entrenamiento estan documentados: learning rate 5e-05, batch total de 512 (batch 16 con 32 pasos de acumulacion de gradiente), optimizador adamw_8bit con betas (0,9; 0,999) y epsilon 1e-08, scheduler coseno con warmup del 10 % y 3 epocas. El entrenamiento se ejecuto con Transformers 4.46.2, PyTorch 2.5.0+cu121, Datasets 3.0.1 y Tokenizers 0.20.1, con semilla 42. La composicion exacta del dataset de entrenamiento no se detalla en la model card (aparece como "None dataset"). No se documenta RLHF ni DPO, algo esperable en un clasificador encoder.

## Capacidades

- Clasificacion de sentidos de palabra (WSD) sobre inventario Chinese Wordnet (CWN): asigna un `sense_id` a cada palabra.
- Asignacion de tipos de polisemia regular ("dot types", `RP:<type>`) a nombres propios.
- Etiquetado de texto crudo mediante integracion con CKIP para segmentacion y POS-tagging (via `tag_text`).
- Etiquetado de texto ya segmentado y con POS asignado (`tag_tokens` o `--pretokenized`).
- Salida con probabilidad por candidato (`prob`), lo que permite umbralizar o comparar sentidos casi empatados.
- Inferencia en bfloat16 por defecto en GPU CUDA compatible, con opcion de forzar float32 (`precision="fp32"`) para reproducir la evaluacion del paper.
- Uso por linea de comandos mediante `cwn-sense-tagger`.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: es un clasificador discriminativo.

## Casos de uso

- Anotacion linguistica de corpus en chino: el modelo asigna sentidos CWN a cada palabra de un corpus de mandarin de Taiwan, lo que permite construir recursos anotados de forma semiautomatica y revisar solo los casos de baja probabilidad.
- Desambiguacion en pipelines de PLN: integrado via CwnSenseTagger, se puede insertar como etapa intermedia antes de tareas de traduccion automatica o analisis de sentimiento, donde el sentido de la palabra condiciona la salida.
- Normalizacion de nombres propios: la asignacion de tipos de polisemia regular a entidades permite agrupar menciones de una misma entidad bajo una categoria coherente en tareas de extraccion de informacion.
- Enriquecimiento de diccionarios y bases lexicas: el modelo puede proponer sentidos para entradas nuevas y verificar la coherencia de definiciones existentes en Chinese Wordnet.
- Investigacion en WSD y polisemia regular: el checkpoint y el repositorio `dotted-wsd-public` permiten reproducir los experimentos del paper de Chen, Lian y Hsieh (2026) y servir de baseline para comparaciones.
- Sistemas de busqueda semantica en chino: la desambiguacion previa mejora la correspondencia entre consulta y documentos cuando el termino consultado es polisemico.
- Herramientas de asistencia a traductores: el etiquetado de sentidos con probabilidad ayuda al traductor humano a decidir entre acepciones en textos de Taiwan.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluacion (datos del autor):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,1370 |
| Accuracy (evaluacion) | 0,9474 |

Evolucion durante el entrenamiento segun la model card:

| Epoca | Step | Training loss | Validation loss | Accuracy |
|---|---|---|---|---|
| 0,9997 | 770 | 0,1537 | 0,1504 | 0,9383 |
| 1,9994 | 1540 | 0,1285 | 0,1323 | 0,9470 |
| 2,9991 | 2310 | 0,1199 | 0,1370 | 0,9474 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros), ni el model-index contiene entradas. No se inventan cifras adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,7-1,8 GB solo para pesos (435 M de parametros), mas activaciones y overhead; en la practica, 2-3 GB son suficientes para batches pequenos.
- En bfloat16 (precision por defecto del tagger en GPU CUDA compatible): aproximadamente 0,9 GB de pesos, con huella total tipica por debajo de 2 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060, RTX 4060, RTX 4090 o superiores. En entornos de servidor, A100 o H100 son sobredimensionadas para este modelo, pero validas para alto throughput.
- Cabe holgadamente en GPU consumer e incluso en CPU para inferencia por lotes pequenos, aunque con mayor latencia.
- Opciones de despliegue: `transformers` con PyTorch, `text-embeddings-inference` (el repo incluye la etiqueta `text-embeddings-inference` y `endpoints_compatible`), y la propia libreria CwnSenseTagger con extra `[ckip]` para segmentacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lopentu/microsoft-deberta-v3-large-DottedWSD | 435 M | no disponible (heredado de DeBERTa-v3) | Clasificacion WSD + polisemia regular (chino) | MIT | Hugging Face |
| microsoft/deberta-v3-large | 435 M | 512 tokens (segun documentacion del modelo base) | Modelo base encoder, sin ajuste de tarea | MIT | Hugging Face |
| Modelos WSD especializados en chino | no disponible | no disponible | WSD | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados de benchmarks de alternativas comparables, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- La model card esta generada automaticamente y deja sin documentar la descripcion del modelo, los usos previstos, los datos de entrenamiento y las limitaciones: la trazabilidad del ajuste fino es limitada.
- El modelo esta disenado para chino mandarin de Taiwan y el inventario Chinese Wordnet; su utilidad fuera de ese dominio linguistico es dudosa y no esta documentada.
- La inferencia en bfloat16 puede alterar predicciones entre sentidos casi empatados; para reproducir la evaluacion del paper hay que usar `precision="fp32"`.
- Riesgo de alucinacion no aplica en el sentido generativo (es un clasificador), pero si existe riesgo de asignacion erronea de sentidos cuando el contexto es ambiguo o el termino no esta cubierto por CWN.
- Sesgos: no documentados. Al depender de CWN y de datos de Taiwan, puede reflejar sesgos del inventario lexico y de la variedad linguistica con la que se entreno.
- Restricciones de licencia: MIT permite uso comercial, pero conviene revisar las condiciones de los recursos derivados (Chinese Wordnet, CKIP) que el pipeline utiliza.
- Numero de descargas muy bajo (6) y ausencia de likes: no hay evidencia de validacion externa ni de uso en produccion por parte de la comunidad.
- El modelo no es generativo ni soporta tool calling; no debe emplearse en tareas para las que no fue entrenado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lopentu/microsoft-deberta-v3-large-DottedWSD
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
- Repositorio CwnSenseTagger: https://github.com/lopentu/CwnSenseTagger
- Documentacion de CwnSenseTagger: https://lopentu.github.io/CwnSenseTagger/
- Codigo para reproducir experimentos: https://github.com/lopentu/dotted-wsd-public
- Paper de referencia (Chen, Lian & Hsieh, 2026): https://doi.org/10.1017/nlp.2026.10033
