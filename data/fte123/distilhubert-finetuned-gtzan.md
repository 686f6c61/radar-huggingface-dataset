# fte123/distilhubert-finetuned-gtzan

## Resumen

distilhubert-finetuned-gtzan es un modelo de clasificacion de audio derivado de ntu-spml/distilhubert, una version destilada de HuBERT, afinado por el usuario fte123 sobre el conjunto de datos GTZAN (generos musicales). El modelo resuelve una tarea concreta: asignar una de las etiquetas de genero musical del corpus GTZAN a un fragmento de audio, con una precision declarada del 60 % en el conjunto de evaluacion.

Se trata de un modelo pequeno (23,7 millones de parametros) y ligero (repositorio de 0,2 GB), lo que lo hace adecuado para prototipado rapido, experimentacion academica y despliegue en entornos con recursos limitados. Su relevancia actual es limitada: es un fine-tuning de un modelo base ya existente, con una model card generada automaticamente y sin documentacion adicional sobre usos previstos o limitaciones.

La arquitectura subyacente es un transformer de audio (familia HuBERT) destilado, entrenado con tecnicas de destilacion de conocimiento a partir de un modelo HuBERT de mayor tamano. El fine-tuning se realizo durante 2 epocas con un learning rate de 5e-05 y precision mixta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de audio (HuBERT destilado, familia DistilHuBERT) |
| Parametros totales | 23.691.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de ntu-spml/distilhubert, una version destilada de HuBERT orientada a reducir el coste computacional manteniendo la capacidad de representacion de audio. HuBERT es un transformer que procesa representaciones de audio (espectrogramas) mediante un mecanismo de enmascarado predictivo, similar a BERT pero en el dominio del audio. La destilacion reduce el numero de parametros hasta los 23,7 millones del modelo final.

El fine-tuning se realizo sobre el dataset GTZAN (configuracion "all", split de entrenamiento) durante 2 epocas, con batch size de 8, optimizador AdamW con betas (0,9; 0,999), epsilon 1e-08, scheduler lineal con warmup del 10 % de los pasos y precision mixta nativa (AMP). La perdida de validacion evoluciono de 1,7096 en la epoca 1 a 1,4542 en la epoca 2, con una precision que paso del 54 % al 60 %. No se documenta el numero de tokens de audio procesados ni la composicion exacta del dataset mas alla de la referencia a GTZAN.

## Capacidades

- Clasificacion de audio en generos musicales del corpus GTZAN (10 clases tipicas: blues, classical, country, disco, hiphop, jazz, metal, pop, reggae, rock).
- Procesamiento de representaciones de audio mediante el pipeline `audio-classification` de transformers.
- Inferencia ligera: 23,7 millones de parametros permiten ejecucion en CPU y GPU consumer.
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni vision.
- No se documenta soporte de tool calling, agentes ni multi-step reasoning.
- No se documenta soporte multilingue (es un modelo de audio, no de lenguaje).

## Casos de uso

- Clasificacion automatica de generos musicales en bibliotecas personales: el modelo puede etiquetar fragmentos de audio en una aplicacion de gestion musical, aprovechando su ligereza para ejecutarse en dispositivos con recursos limitados.
- Prototipado academico de pipelines de audio: sirve como punto de partida para experimentos de clasificacion de audio en cursos o investigaciones, dado su bajo coste de inferencia y su licencia permisiva.
- Filtrado preliminar en sistemas de recomendacion musical: puede actuar como clasificador rapido de genero para pre-filtrar candidatos antes de modelos mas costosos.
- Deteccion de genero en emisoras de radio o podcasts: integrable en pipelines de procesamiento por lotes para segmentar contenido audiovisual por estilo musical.
- Evaluacion comparativa de tecnicas de destilacion: util como baseline para medir el impacto de la destilacion de HuBERT en tareas downstream de clasificacion.
- Pruebas de integracion con transformers: el modelo es compatible con el pipeline `audio-classification` y sirve para validar flujos de despliegue en entornos de desarrollo.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Verificado |
|---|---|---|---|
| Accuracy | 0,60 | GTZAN (config all, split train) | No |
| Loss (validacion) | 1,4542 | GTZAN | No |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. Los datos anteriores provienen del model-index declarado por el autor y no estan verificados.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (23,7 millones de parametros, aproximadamente 95 MB en fp32), y menos de 50 MB en cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o integradas con suficiente memoria.
- Opciones de despliegue: transformers (pipeline `audio-classification`), y potencialmente ONNX Runtime o TorchScript tras conversion (no documentado).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, la inferencia en CPU deberia ser de milisegundos por fragmento, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy GTZAN | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilhubert-finetuned-gtzan | 23,7 M | no disponible | 0,60 (no verificado) | apache-2.0 | Hugging Face |
| ntu-spml/distilhubert (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| HuBERT base | ~95 M | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos verificados para otros modelos afinados en GTZAN en la informacion proporcionada. La comparativa se limita a la relacion con el modelo base y la familia HuBERT.

## Limitaciones y advertencias

- Precision del 60 % en GTZAN: es un rendimiento modesto para clasificacion de generos musicales; el estado del arte en GTZAN suele superar el 80-90 %, por lo que este modelo no es adecuado para produccion sin mejoras.
- Model card generada automaticamente: no hay documentacion sobre usos previstos, sesgos o limitaciones declaradas por el autor.
- Sesgos conocidos: no documentados; GTZAN es un dataset pequeno (1000 fragmentos de 30 segundos) con posibles sesgos de seleccion y etiquetado.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en clasificaciones erroneas de genero, especialmente en generos con caracteristicas acusticas solapadas (por ejemplo, rock y metal, o pop y disco).
- Limitaciones de contexto o idioma: no aplica; es un modelo de audio. La longitud de contexto (ventana de audio) no esta documentada.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base ntu-spml/distilhubert debe verificarse por separado.
- Caveat para produccion: el modelo tiene 33 descargas y 0 likes, lo que sugiere poca validacion comunitaria; no se recomienda su uso en produccion sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/fte123/distilhubert-finetuned-gtzan
- Modelo base: https://huggingface.co/ntu-spml/distilhubert
- Dataset GTZAN: https://huggingface.co/datasets/marsyas/gtzan
