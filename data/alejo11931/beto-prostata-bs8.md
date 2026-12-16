# Alejo11931/BETO-Prostata-bs8

## Resumen

BETO-Prostata-bs8 es un modelo de clasificacion de tokens (token classification) en espanol, obtenido mediante ajuste fino (fine-tuning) del modelo base dccuchile/bert-base-spanish-wwm-uncased, tambien conocido como BETO. Lo desarrolla el usuario Alejo11931 y su proposito es el reconocimiento de entidades nombradas (NER) en textos clinicos relacionados con la prostata. El modelo se publica en Hugging Face bajo la libreria transformers con pesos en formato safetensors.

El modelo parte de la arquitectura BERT-base en espanol y se ha entrenado durante 10 epocas con un batch size de 8, un learning rate de 2e-5 y semilla 42, conservando el checkpoint con mejor F1 de validacion. Con 109.276.437 parametros, es un modelo compacto orientado a tareas de extraccion de informacion en el dominio biomedico y clinico en espanol, un nicho donde los modelos generalistas suelen tener un rendimiento inferior.

Es relevante porque aborda una tarea concreta y de alto valor practico: la extraccion estructurada de entidades clinicas sobre prostata a partir de texto libre en espanol. Su tamano reducido permite desplegarlo en hardware modesto, y su pipeline de token-classification lo hace directamente compatible con el ecosistema transformers y con endpoints de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, base_model: dccuchile/bert-base-spanish-wwm-uncased) |
| Parametros totales | 109.276.437 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (modelo base BERT-base, tipicamente 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (espanol) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Libreria | transformers |
| Tamano del repo | 0.4 GB |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo se basa en BETO (dccuchile/bert-base-spanish-wwm-uncased), un transformer encoder de tipo BERT entrenado con enmascaramiento de palabras completas (whole word masking) sobre un corpus en espanol. Sobre esta base se ha realizado un ajuste fino para clasificacion de tokens, la tarea tipica de reconocimiento de entidades nombradas (NER), en la que cada token recibe una etiqueta de entidad.

Los hiperparametros de entrenamiento indicados en la model card son: batch size 8, 10 epocas, learning rate 2e-5 y semilla 42. Se conservo el checkpoint con mayor F1 en el conjunto de validacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset clinico utilizado, ni si se aplicaron tecnicas como RLHF o DPO (poco habituales en modelos encoder de clasificacion). Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de tokens (token classification) para reconocimiento de entidades en textos clinicos sobre prostata.
- Extraccion de entidades nombradas en espanol dentro del dominio biomedico y clinico.
- Compatible con el pipeline token-classification de transformers y con endpoints de inferencia (endpoints_compatible).
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos especiales como thinking mode.
- Capacidad multilingue limitada al espanol (idioma declarado: es).
- No se declaran capacidades de vision, audio ni generacion de texto libre (es un modelo encoder de clasificacion, no un modelo generativo).

## Casos de uso

- Extraccion de entidades clinicas en informes de prostata: el modelo puede etiquetar tokens correspondientes a hallazgos, medidas, diagnosticos o localizaciones en informes medicos en espanol, facilitando la estructuracion de texto no estructurado.
- Poblado automatico de historiales o bases de datos clinicas: a partir de notas medicas en espanol, el modelo identifica entidades relevantes sobre prostata que luego se mapean a campos estructurados de un sistema de informacion hospitalaria.
- Apoyo a la codificacion clinica y facturacion: la extraccion de entidades permite asistir en la asignacion de codigos diagnosticos o procedimientos relacionados con patologia prostatica.
- Analisis de literatura cientifica en espanol: el modelo puede procesar resumenes o articulos sobre prostata para extraer entidades de interes en revisiones sistematicas o busquedas bibliograficas.
- Filtrado y clasificacion de documentos: en un pipeline de gestion documental, el modelo ayuda a detectar que documentos contienen menciones relevantes a prostata y que entidades concretas aparecen.
- Sistemas de alerta temprana en salud publica: la extraccion de entidades sobre prostata en registros clinicos agregados puede alimentar paneles de seguimiento epidemiologico.
- Despliegue en entornos con recursos limitados: al tratarse de un BERT-base de 109 millones de parametros, puede ejecutarse en CPU o en GPU consumer para procesamiento por lotes de documentos clinicos.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los del conjunto de prueba del propio modelo:

| Metrica | Valor |
|---|---|
| Precision | 0.960765 |
| Recall | 0.967579 |
| F1 | 0.964160 |
| Accuracy | 0.993466 |

La model card indica que la comparacion entre batches se encuentra en el archivo comparacion_batches.json. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo (109 millones de parametros, repo de 0.4 GB), la inferencia en precision completa requiere aproximadamente 0.5-1 GB de VRAM, y menos con cuantizacion.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; modelos como RTX 4090, A100 o H100 estan sobradamente capacitados, aunque el modelo es pequeno para ellas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (por ejemplo, GTX 1060 o superiores) y tambien en CPU.
- Opciones de despliegue: transformers (pipeline token-classification), endpoints de Hugging Face (endpoints_compatible); no se especifican otras opciones como vLLM, llama.cpp o Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BETO-Prostata-bs8 | 109.276.437 | no disponible (base BERT-base) | token-classification (NER clinico, es) | no disponible | Hugging Face |
| dccuchile/bert-base-spanish-wwm-uncased | no disponible en la informacion | no disponible | modelo base (encoder) | no disponible | Hugging Face |
| Otros modelos NER clinico en espanol | no disponible | no disponible | token-classification | no disponible | no disponible |

No se dispone de informacion suficiente en la busqueda para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Dominio muy especifico: el modelo esta ajustado para entidades clinicas sobre prostata; su rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion: al ser un modelo de clasificacion de tokens, no genera texto libre, pero puede asignar etiquetas erroneas a tokens ambiguos o fuera de distribucion.
- Limitacion de idioma: solo espanol; no se declara soporte para otros idiomas.
- Longitud de contexto: no disponible en la informacion proporcionada; al derivar de BERT-base, es previsible una ventana limitada (tipicamente 512 tokens), lo que puede requerir troceado de documentos largos.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Sin datos de sesgo ni evaluacion externa: no se han publicado analisis de sesgos ni evaluaciones independientes.
- Modelo con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion por parte de la comunidad.
- Los resultados de prueba (F1 0.964160) corresponden al conjunto de prueba del autor y no han sido verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Alejo11931/BETO-Prostata-bs8
- Modelo base: https://huggingface.co/dccuchile/bert-base-spanish-wwm-uncased
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
