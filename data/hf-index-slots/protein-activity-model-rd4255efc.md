# hf-index-slots/protein-activity-model-rd4255efc

## Resumen

protein-activity-model-rd4255efc es un modelo de prediccion de actividad enzimatica derivado de ESM-2 650M, la familia de modelos de lenguaje de proteinas desarrollada por Meta AI (FAIR). El modelo ha sido ajustado (fine-tuning) para la tarea de regresion de texto (text-regression), que en este contexto corresponde a predecir un valor numerico estandarizado de actividad a partir de la secuencia de una enzima.

El modelo se publica bajo el identificador hf-index-slots/protein-activity-model-rd4255efc en Hugging Face, con pesos en formato safetensors estandar de Transformers y sin codigo remoto, lo que simplifica su carga mediante AutoModel. Cuenta con 651.041.974 parametros (aproximadamente 651 millones), coherente con el checkpoint ESM-2 650M del que parte.

Su relevancia radica en que permite estimar actividad enzimatica sin ensayos de laboratorio, lo que resulta util en diseno de proteinas, ingenieria de enzimas y cribado computacional de variantes. La informacion publicada es minima: no se documentan datos de entrenamiento, conjunto de evaluacion ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ESM-2 650M) |
| Parametros totales | 651.041.974 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; cuantizacion no documentada) |
| Idiomas soportados | no aplica (modelo de secuencias de proteinas, no de texto natural) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (pesos estandar de Transformers, sin codigo remoto) |

## Arquitectura y entrenamiento

La arquitectura subyacente es ESM-2 (Evolutionary Scale Modeling 2), un transformer codificador (encoder-only) entrenado por Meta AI sobre grandes bases de datos de secuencias de proteinas mediante modelado de lenguaje enmascarado (masked language modeling). El checkpoint de partida tiene aproximadamente 650 millones de parametros, con representaciones contextuales por residuo.

El modelo se ha ajustado posteriormente para una tarea de regresion estandarizada de actividad enzimatica, de modo que produce una prediccion escalar continua por secuencia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste, el regimen de optimizacion ni si se aplicaron tecnicas como RLHF o DPO, que en cualquier caso no son habituales en modelos de proteinas. No se documentan innovaciones tecnicas adicionales ni detalles sobre el preprocesado de las etiquetas estandarizadas.

## Capacidades

- Prediccion de actividad enzimatica como regresion escalar a partir de la secuencia aminoacidica.
- Generacion de representaciones contextuales por residuo y por secuencia propias de ESM-2, utiles como embeddings para tareas derivadas.
- Codificacion de secuencias de proteinas mediante el tokenizador de ESM-2 (no aplica tokenizacion de lenguaje natural).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue ni multimodal (vision, audio).
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Cribado computacional de variantes enzimaticas: dado un panel de mutaciones de una enzima, el modelo asigna una puntuacion de actividad a cada secuencia, lo que permite priorizar unas pocas candidatas para validacion experimental en lugar de ensayar todas en laboratorio.
- Ingenieria de proteinas en pipelines de diseno: el modelo se integra como modulo de evaluacion (fitness predictor) dentro de bucles de optimizacion dirigida, filtrando secuencias generadas por otros modelos generativos.
- Priorizacion de hits en metagenomica: a partir de secuencias candidatas recuperadas de bases de datos ambientales, el modelo estima actividad y ordena la lista para seleccionar las que merecen caracterizacion.
- Clasificacion por umbral de actividad: usando la salida de regresion con un umbral calibrado, el modelo puede actuar como filtro binario (activa/inactiva) en procesos de seleccion de alto rendimiento.
- Extraccion de embeddings para aprendizaje supervisado: las representaciones de ESM-2 pueden reutilizarse como caracteristicas de entrada para clasificadores o regresores aguas abajo entrenados con datos propios.
- Analisis de sensibilidad a mutaciones: comparando la prediccion de la secuencia nativa frente a variantes puntuales se pueden localizar residuos criticos para la actividad de la enzima.
- Docencia e investigacion en bioinformatica: sirve como ejemplo reproducible de ajuste de un modelo de lenguaje de proteinas para una tarea de regresion estandarizada bajo licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GB en fp16 (651 M de parametros) y alrededor de 1,3 GB en int8; en fp32 se situaria en torno a 2,6-3 GB mas el overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en fp16; A100, H100 o L40S para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4090 o superiores, incluso con margen para lotes grandes.
- Opciones de despliegue: Transformers (AutoModel con pesos safetensors), vLLM para lotes de secuencias, TGI; llama.cpp u Ollama solo si se genera una conversion GGUF no documentada por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| protein-activity-model-rd4255efc | 651 M | no disponible | Regresion de actividad enzimatica | CC-BY-4.0 | Hugging Face |
| ESM-2 650M (base, Meta AI) | 650 M | ~1022 residuos (documentado en ESM-2) | Modelo de lenguaje de proteinas | MIT (ESM-2) | Hugging Face / GitHub |
| ESM-2 150M (Meta AI) | 150 M | no disponible | Modelo de lenguaje de proteinas | MIT (ESM-2) | Hugging Face |
| ESM-2 3B (Meta AI) | 3 B | no disponible | Modelo de lenguaje de proteinas | MIT (ESM-2) | Hugging Face |

La comparativa se limita a la familia ESM-2, ya que no se documentan otros modelos de regresion de actividad enzimatica con los que comparar directamente. El modelo ajustado hereda el tamano de ESM-2 650M y cambia la tarea de modelado de lenguaje por regresion supervisada, con licencia CC-BY-4.0 en lugar de la licencia MIT del modelo base.

## Limitaciones y advertencias

- Sesgos: el modelo puede heredar sesgos de las bases de datos de proteinas utilizadas en el preentrenamiento de ESM-2 (sobrerrepresentacion de organismos modelo y de familias enzimaticas bien estudiadas).
- Riesgo de alucinacion: al ser un regresor, puede producir predicciones de actividad fiables en apariencia para secuencias fuera de la distribucion de entrenamiento; no debe interpretarse como un resultado experimental.
- Contexto e idioma: no hay informacion sobre la longitud maxima de secuencia soportada ni sobre el rango de valores de actividad que el modelo cubre; secuencias muy largas o enzimas poco representadas pueden degradar la prediccion.
- Licencia: CC-BY-4.0 permite uso comercial con atribucion; es necesario citar al autor y conservar el aviso de licencia.
- Advertencia para produccion: no se documentan datos de entrenamiento, metrica de evaluacion, ni calibracion de la salida; las predicciones deberian validarse con un conjunto propio antes de usarse en decisiones experimentales.
- El repositorio no incluye codigo remoto, por lo que la carga depende de que la configuracion de Transformers sea compatible con la arquitectura ESM-2; no se documenta pipeline especifico.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre rendimiento medido en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/protein-activity-model-rd4255efc
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repos, demos) asociados a este modelo.
