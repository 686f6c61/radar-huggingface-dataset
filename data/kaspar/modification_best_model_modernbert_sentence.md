# Kaspar/modification_best_model_modernbert_sentence

## Resumen

Kaspar/modification_best_model_modernbert_sentence es un clasificador binario de frases entrenado para detectar clausulas de modificacion en los terminos de servicio de plataformas en linea. Se trata de un fine-tuning del modelo encoder answerdotai/ModernBERT-base, publicado por el usuario Kaspar, que etiqueta cada frase de forma aislada como perteneciente (etiqueta 1) o no perteneciente a una clausula de modificacion del contrato.

El modelo resuelve un problema muy concreto dentro del analisis automatizado de contratos y condiciones legales: identificar los pasajes en los que la plataforma se reserva el derecho a cambiar unilateralmente los terminos. Es relevante para pipelines de extraccion de clausulas abusivas o de riesgo en textos legales, donde un clasificador rapido y ligero permite filtrar frases antes de un analisis mas costoso.

Con 149.606.402 parametros y una arquitectura encoder derivada de ModernBERT-base, el modelo esta pensado para inferencia de alta velocidad sobre frases individuales, no para generacion de texto. La model card reporta metricas de test muy altas (accuracy 0,986, F1 0,966), aunque el conjunto de evaluacion es pequeno y los datos de entrenamiento fueron etiquetados por modelos Claude, lo que condiciona su generalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base, fine-tuning para clasificacion) |
| Parametros totales | 149.606.402 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de ModernBERT-base; no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | Clasificacion binaria de frases (text-classification) |
| Modelo base | answerdotai/ModernBERT-base |
| Tamano del repositorio | 1,2 GB |
| Compatibilidad | text-embeddings-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo parte de answerdotai/ModernBERT-base, un encoder transformer de la familia ModernBERT, y anade una cabeza de clasificacion para una tarea binaria a nivel de frase. La entrada es unicamente la frase objetivo, sin contexto adicional del documento, y la salida es una etiqueta binaria (1 = la frase pertenece a una clausula de modificacion). No se trata de un modelo generativo ni de un modelo de embeddings, aunque el tag de Hugging Face incluya compatibilidad con text-embeddings-inference.

El entrenamiento se realizo sobre modification_annotations.csv, un conjunto de frases etiquetadas por modelos Claude con una etiqueta por frase distinta: 1229 ejemplos de entrenamiento y 218 de test (el 15 % de las frases distintas). No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Los hiperparametros de aplicacion del modelo se recogen en el archivo classifier_config.json del repositorio.

## Capacidades

- Clasificacion binaria de frases: determina si una frase pertenece a una clausula de modificacion en terminos de servicio.
- Procesamiento frase a frase: la entrada es la frase aislada, sin necesidad de contexto del documento.
- Inferencia rapida: al ser un encoder de 149,6 M de parametros, es adecuado para clasificar grandes volumenes de frases.
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face.
- No soporta generacion de texto, razonamiento multi-paso, tool calling ni function calling.
- No dispone de capacidades de vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles en la informacion (el entrenamiento se realizo sobre frases etiquetadas, idioma no documentado).

## Casos de uso

- Deteccion de clausulas de modificacion en terminos de servicio: el modelo clasifica cada frase de un contrato para marcar aquellas en las que la plataforma se reserva el derecho a cambiar los terminos, lo que permite a un equipo legal revisar solo los pasajes relevantes.
- Analisis de riesgo contractual a escala: integrado en un pipeline que segmenta documentos legales en frases y las pasa por el clasificador, se pueden procesar miles de contratos y priorizar los que contienen clausulas de modificacion potencialmente abusivas.
- Enriquecimiento de bases de datos legales: etiquetar automaticamente frases de un corpus de terminos de servicio para construir indices de busqueda filtrados por tipo de clausula.
- Prefiltrado antes de un LLM: usar el clasificador como primera etapa barata que descarta frases irrelevantes y reduce el coste de un modelo generativo que despues analiza en profundidad solo las frases candidatas.
- Monitorizacion de cambios en condiciones de plataformas: comparar versiones de terminos de servicio y detectar automaticamente las frases de modificacion introducidas en cada actualizacion.
- Investigacion academica sobre contratos: generar etiquetas de clausulas de modificacion para estudios empiricos sobre practicas contractuales de plataformas en linea.
- Moderacion de contenido legal en herramientas de consumo: alertar al usuario cuando un termino de servicio contiene una clausula que permite cambios unilaterales.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test (218 ejemplos):

| Metrica | Valor |
|---|---|
| Accuracy | 0,986 |
| Precision | 0,933 |
| Recall | 1,0 |
| F1 | 0,966 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 0,6 GB solo para pesos; en fp16/bf16, alrededor de 0,3 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para volumenes moderados.
- GPU recomendadas: no requiere GPU de datacenter; una A100 o H100 solo tendria sentido para procesar lotes muy grandes en paralelo.
- Opciones de despliegue: transformers, text-embeddings-inference, endpoints de Hugging Face; no se documenta soporte GGUF, llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kaspar/modification_best_model_modernbert_sentence | 149,6 M | no disponible | Clasificacion binaria de clausulas de modificacion | no disponible | Hugging Face, 37 descargas |
| answerdotai/ModernBERT-base | no disponible en la informacion | no disponible | Encoder base (fine-tuning) | no disponible en la informacion | Hugging Face |
| Clasificadores legales genericos (p. ej. modelos BERT fine-tuned para clausulas) | variable | variable | Clasificacion de clausulas | variable | Hugging Face |

No se dispone de datos de rendimiento de modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo clasifica frases aisladas: no dispone de contexto del documento, por lo que frases ambiguas fuera de su parrafo pueden clasificarse de forma incorrecta.
- El conjunto de test es muy pequeno (218 frases), lo que hace que las metricas reportadas tengan un intervalo de confianza amplio.
- Los datos de entrenamiento fueron etiquetados por modelos Claude, no por anotadores humanos, lo que puede introducir sesgos y errores sistematicos del etiquetador.
- Riesgo de alucinacion no aplica directamente (no es generativo), pero si riesgo de falsos positivos y negativos en frases limitrofes.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; el rendimiento fuera del idioma de entrenamiento es incierto.
- Licencia no disponible: antes de un uso comercial es necesario verificar los terminos del modelo base answerdotai/ModernBERT-base y del repositorio.
- El modelo esta especializado en un unico tipo de clausula (modificacion) y no debe usarse como clasificador legal general.
- Las fechas de creacion y actualizacion del repositorio (2026) no permiten confirmar el estado de mantenimiento del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kaspar/modification_best_model_modernbert_sentence
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Paper de ModernBERT: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
