# danish-foundation-models/DFM-Mimir-v1.5-Micro

## Resumen

DFM-Mimir-v1.5-Micro es un modelo de lenguaje de tipo causal para generacion de texto y uso conversacional, desarrollado por la organizacion danish-foundation-models dentro de la familia Mimir. Segun la model card, se trata del checkpoint final de la variante "Micro", entrenado durante tres epochs sobre una mezcla de datos en danes e ingles denominada DFM15. El paso final del optimizador fue 1.139.963, y la exportacion para inferencia emplea pesos promediados por media movil exponencial (EMA) junto con un tokenizador de 65.536 entradas.

El modelo utiliza la arquitectura propietaria Mimir2ForCausalLM y se distribuye a traves de la libreria transformers. Su relevancia actual es limitada como artefacto listo para produccion: el repositorio no contiene los pesos, ya que la organizacion afirma que el limite de almacenamiento del Hub impide publicar los pesos y el estado de entrenamiento distribuido. Actualmente solo se ofrece configuracion y metadatos del tokenizador.

La ficha se elabora, por tanto, con informacion parcial. Los datos de arquitectura interna, contexto, licencia, idiomas y rendimiento no estan publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mimir2ForCausalLM (transformer causal, detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | danes e ingles (segun la mezcla de entrenamiento DFM15; cobertura exacta no disponible) |
| Licencia | no disponible |
| Formato de pesos | no disponible (los pesos no estan publicados; solo configuracion y tokenizador) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Mimir2ForCausalLM, una clase de modelo causal propia de la familia Mimir. La model card no detalla el numero de capas, dimensiones ocultas, mecanismos de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa. El tokenizador cuenta con 65.536 entradas, un vocabulario relativamente amplio que probablemente busca cubrir de forma eficiente danes e ingles.

El entrenamiento se realizo durante tres epochs sobre la mezcla DFM15 danes-ingles, alcanzando el paso de optimizador 1.139.963. La exportacion final usa pesos EMA, lo que suele estabilizar la calidad del checkpoint. No se especifica el volumen de tokens, la composicion exacta del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se publica el estado distribuido del entrenamiento.

## Capacidades

- Generacion de texto causal en danes e ingles, segun la mezcla de entrenamiento declarada.
- Uso conversacional, dado que el pipeline es text-generation y el modelo esta etiquetado como conversational.
- Compatibilidad con endpoints, segun la etiqueta endpoints_compatible.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Generacion de texto en danes: el modelo puede emplearse para redactar borradores, resumenes o respuestas en danes, aprovechando que la mezcla DFM15 incluye datos en ese idioma. Requiere disponer de los pesos, que hoy no estan publicados.
- Traduccion danes-ingles: al haberse entrenado en una mezcla bilingue, es candidato para tareas de traduccion o parafraseo entre ambos idiomas, previa evaluacion empirica.
- Prototipado conversacional: su etiqueta conversational y su integracion con transformers permiten montar demos de chat una vez obtenidos los pesos.
- Investigacion sobre modelos nordicos: util para estudiar el comportamiento de la familia Mimir y comparar variantes Micro frente a checkpoints mayores.
- Evaluacion de tokenizadores bilingues: el tokenizador de 65.536 entradas puede analizarse para medir eficiencia de compresion en danes frente a ingles.
- Integracion en pipelines de transformers: la configuracion publicada permite validar la carga del modelo y la clase Mimir2ForCausalLM en entornos de desarrollo.
- Fine-tuning posterior: como checkpoint base para ajuste en tareas especificas en danes, siempre que se liberen los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al desconocerse el numero de parametros.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: transformers es la libreria declarada; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Los pesos no estan publicados: el repositorio solo contiene configuracion y metadatos del tokenizador, por lo que el modelo no es ejecutable tal cual.
- Licencia no especificada: no puede confirmarse el uso comercial ni las condiciones de redistribucion.
- Idiomas: la cobertura declarada se limita a danes e ingles; el comportamiento en castellano no esta documentado.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Longitud de contexto desconocida: limita la planificacion de aplicaciones con entradas largas.
- Ausencia de benchmarks: impide validar calidad frente a alternativas.
- Estado de publicacion: la model card indica que el limite de almacenamiento del Hub bloquea la subida de pesos y del estado de entrenamiento distribuido, lo que puede cambiar en el futuro.

## Enlaces

- Hugging Face: https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.5-Micro
