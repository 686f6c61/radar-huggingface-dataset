# GrimSqueaker/ProteinJEPA-ESMC600M-continued-MLM-only-compute-matched

## Resumen

ProteinJEPA-ESMC600M-continued-MLM-only-compute-matched es un checkpoint de un modelo de lenguaje de proteinas (protein language model) obtenido mediante preentrenamiento continuado de ESM-C 600M (publicado por Synthyra como `ESMplusplus_large`) sobre UniRef50. Lo desarrolla el usuario GrimSqueaker como parte del proyecto ProteinJEPA, presentado en un articulo de ICLR 2027 y en un preprint (arXiv:2605.07554). El modelo resuelve la tarea de masked language modeling (MLM) sobre secuencias de aminoacidos: predice el residuo correcto en el 15% de posiciones enmascaradas y produce embeddings de residuo y de proteina utiles para tareas downstream.

Este checkpoint concreto es el **control** del estudio: se entreno solo con MLM durante 83.070 actualizaciones (semilla 43), consumiendo 35,8 horas-GPU B300, frente a las 35,5 del modelo experimental MLM + JEPA. La comparacion a igualdad de computo muestra que anadir prediccion latente (JEPA) mejora el recall@1 en SCOPe-40 del 26,7% (este control) al 30,4% (variante MLM + JEPA). Es relevante ahora porque permite aislar el efecto de la objective JEPA respecto a un baseline MLM con presupuesto de computo equivalente.

El checkpoint tiene 575.036.992 parametros, un tamaño de repositorio de 2,3 GB y se distribuye en formato safetensors con codigo personalizado (`trust_remote_code`) bajo la libreria Transformers. La licencia es mixta: MIT del upstream ESM++ mas un aviso no comercial de Cambrian.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ESM++ (ESM-C), encoder de proteinas con atencion; requiere `attn_implementation="eager"` |
| Parametros totales | 575.036.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de residuos no especificada en la model card) |
| Tipos de cuantizacion | no disponible (no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no aplica: modela secuencias de aminoacidos, no lenguaje natural |
| Licencia | mixed-upstream (MIT upstream + aviso no comercial de Cambrian) |
| Formato de pesos | safetensors |
| Pipeline | fill-mask |
| Dimension de embedding por residuo | 1.152 |
| Modelo base | Synthyra/ESMplusplus_large (ESM-C 600M) |
| Dataset de entrenamiento | UniRef50 |
| Actualizaciones de entrenamiento | 83.070 (semilla 43) |
| Computo de entrenamiento | 35,8 horas-GPU B300 |
| Revision recomendada | cdfde5d2dec786cc49e093b30eeaa8c109421c95 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de ESM++ / ESM-C 600M, un encoder transformer de proteinas que produce representaciones por residuo de 1.152 dimensiones. El entrenamiento consistio en preentrenamiento continuado sobre UniRef50 con objective de masked language modeling: se enmascara el 15% de las posiciones y el modelo predice el aminoacido original. Se realizaron 83.070 actualizaciones con semilla 43, consumiendo 35,8 horas-GPU B300.

Este checkpoint es el brazo de control del experimento ProteinJEPA, disenado para igualar el computo del modelo MLM + JEPA (35,5 horas-GPU B300). La innovacion del estudio no esta en este checkpoint sino en su comparacion: la variante con prediccion latente JEPA alcanza 30,4% de recall@1 en SCOPe-40 frente al 26,7% de este baseline MLM puro, lo que sugiere que la objective JEPA complementa al MLM. La model card indica que el checkpoint se probo con Transformers 5.5.0 y que ejecuta el codigo ESM++ en la revision fijada.

## Capacidades

- Prediccion de aminoacidos enmascarados (fill-mask) sobre secuencias de proteinas.
- Extraccion de embeddings por residuo de 1.152 dimensiones mediante `output_hidden_states=True`.
- Generacion de embeddings de proteina completa por promedio (mean pooling) de las representaciones de residuo.
- Representaciones utiles para tareas downstream de proteinas: recuperacion por similitud estructural (recall@1 en SCOPe-40), clasificacion y anotacion funcional (uso implicito en la evaluacion del paper).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder de proteinas, no un modelo de chat.
- No soporta vision, audio ni lenguaje natural multilingue.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Recuperacion de proteinas por similitud estructural: extraer el embedding de proteina (promedio de residuos) y usar busqueda vectorial para recuperar homologos o estructuras relacionadas; el modelo se evalua precisamente con recall@1 en SCOPe-40.
- Anotacion funcional de proteinas: generar embeddings de residuo y entrenar una cabeza ligera de clasificacion (familia, funcion, localizacion) sobre un dataset etiquetado.
- Prediccion de mutaciones: usar fill-mask enmascarando posiciones concretas para estimar la probabilidad de aminoacidos alternativos y priorizar variantes en experimentos de mutagenesis.
- Filtrado de secuencias en pipelines genomicos: puntuar secuencias candidatas con la log-verosimilitud del MLM para descartar secuencias improbables antes de sintesis o expresion.
- Baseline reproducible para investigacion en protein language models: al ser un control con computo documentado (35,8 horas-GPU B300) y semilla fija, sirve para comparar nuevas objectives de entrenamiento a igualdad de presupuesto.
- Agrupamiento y analisis exploratorio de proteomas: proyectar embeddings de miles de secuencias y aplicar clustering para descubrir familias o detectar outliers.
- Extraccion de caracteristicas para modelos downstream: congelar el encoder y alimentar clasificadores o regresores en tareas de estructura, interaccion o estabilidad.

## Benchmarks y rendimiento

| Benchmark | Metrica | Este modelo (MLM only) | Variante MLM + JEPA |
|---|---|---|---|
| SCOPe-40 | recall@1 | 26,7% | 30,4% |
| Computo de entrenamiento | horas-GPU B300 | 35,8 | 35,5 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no aplican a un modelo de proteinas) en la informacion disponible. La unica comparacion documentada es la del estudio ProteinJEPA frente a su variante con objective JEPA.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,3 GB de pesos (575M parametros x 4 bytes), mas activaciones; en bf16/fp16 se reduce a unos 1,15 GB de pesos.
- Cabe en GPU de consumo: cualquier GPU con 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) puede ejecutar inferencia en bf16 para secuencias de longitud moderada.
- GPU recomendadas para entrenamiento o lotes grandes: A100, H100, B300 (el entrenamiento del estudio uso B300). Para inferencia, RTX 4090 o A100 son suficientes.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, `attn_implementation="eager"` y revision fijada; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ProteinJEPA-ESMC600M MLM only) | 575M | no disponible | SCOPe-40 recall@1 26,7% | mixed-upstream (MIT + no comercial Cambrian) | Hugging Face |
| ProteinJEPA-ESMC600M MLM + JEPA | no disponible (mismo backbone) | no disponible | SCOPe-40 recall@1 30,4% | mixed-upstream | Hugging Face (coleccion ProteinJEPA) |
| Synthyra/ESMplusplus_large (ESM-C 600M) | ~600M | no disponible | no disponible en esta ficha | MIT (upstream) | Hugging Face |

La comparativa se limita a estos tres porque la informacion proporcionada solo documenta el backbone ESM-C 600M y la variante experimental del mismo estudio. No se dispone de datos de otros protein language models (ESM-2, ProtGPT, etc.) en la fuente.

## Limitaciones y advertencias

- Es un modelo de control: su rendimiento (26,7% recall@1) es inferior al de la variante MLM + JEPA (30,4%) del mismo estudio; no debe elegirse si se busca el mejor checkpoint de la coleccion.
- Licencia mixta con aviso no comercial de Cambrian: revisar `NOTICE.txt` antes de cualquier uso comercial; el uso en produccion comercial puede estar restringido.
- Requiere `trust_remote_code=True` y una revision concreta del repositorio; el codigo personalizado ESM++ debe auditarse antes de desplegar en entornos de produccion.
- Solo procesa secuencias de aminoacidos; no es un modelo de lenguaje natural ni soporta chat, tool calling ni agentes.
- Riesgo de alucinacion en el sentido de predicciones de residuos plausibles pero incorrectas en posiciones enmascaradas; validar siempre con datos experimentales o estructurales.
- Longitud de contexto no documentada: secuencias muy largas pueden requerir truncado o estrategias de ventana.
- Sesgos de los datos: entrenado sobre UniRef50, por lo que hereda los sesgos de cobertura taxonomica y funcional de esa base de datos.
- Descargas y likes en el Hub: 0 en el momento de la consulta; no hay evidencia de adopcion comunitaria ni de validacion independiente.
- El articulo asociado es de ICLR 2027 y el preprint arXiv:2605.07554; verificar la vigencia de los resultados antes de citarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GrimSqueaker/ProteinJEPA-ESMC600M-continued-MLM-only-compute-matched
- Modelo base (ESM-C 600M): https://huggingface.co/Synthyra/ESMplusplus_large
- Variante MLM + JEPA: https://huggingface.co/GrimSqueaker/ProteinJEPA-ESMC600M-continued-MLM-JEPA
- Coleccion ProteinJEPA: https://huggingface.co/collections/GrimSqueaker/proteinjepa-6b2a6a8332507f1fad7f201d
- Paper ICLR 2027 (OpenReview): https://openreview.net/forum?id=Y5mutDGK8R
- Preprint (arXiv): https://arxiv.org/abs/2605.07554
- Aviso de licencia (NOTICE.txt): https://huggingface.co/GrimSqueaker/ProteinJEPA-ESMC600M-continued-MLM-only-compute-matched/blob/main/NOTICE.txt
- Licencia MIT upstream (LICENSE): https://huggingface.co/GrimSqueaker/ProteinJEPA-ESMC600M-continued-MLM-only-compute-matched/blob/main/LICENSE
- Codigo ESM++ (Synthyra/ESMplusplus_large): https://huggingface.co/Synthyra/ESMplusplus_large
