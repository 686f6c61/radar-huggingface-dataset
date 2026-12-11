# Juanpab07/beto-16-ner-spanish-2026_JP07

## Resumen

beto-16-ner-spanish-2026_JP07 es un modelo de reconocimiento de entidades nombradas (NER) en espanol obtenido mediante fine-tuning supervisado de dccuchile/bert-base-spanish-wwm-uncased, el conocido checkpoint BETO entrenado con whole word masking sobre corpus en castellano. Lo publica el usuario Juanpab07 en Hugging Face y la tarea declarada en el pipeline es token-classification, es decir, asignar una etiqueta BIO/BILOU a cada token de la entrada.

El modelo conserva la arquitectura encoder-only de BERT base, con 109.267.209 parametros reales en safetensors y un repositorio de 0,4 GB, por lo que es ligero y desplegable en hardware modesto. Se ha entrenado durante 6 epocas con AdamW fused, learning rate 2e-05, batch de 16 y precision mixta nativa, alcanzando en el conjunto de evaluacion una F1 de 0,8353, precision de 0,8316, recall de 0,8391 y accuracy de 0,9643.

Su relevancia es practica: ofrece un extractor de entidades en espanol con metricas razonables para tareas de extraccion de informacion, pero la model card esta generada automaticamente y no documenta el dataset de entrenamiento ("None dataset"), los idiomas, la licencia ni las limitaciones. Cualquier uso en produccion debe acompanarse de una evaluacion propia sobre el dominio objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT base), fine-tuning para token classification |
| Parametros totales | 109.267.209 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (arquitectura BERT base, tipicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion posterior a int8/fp16 con herramientas externas) |
| Idiomas soportados | no disponible (modelo base entrenado en espanol; la model card no lo declara) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de dccuchile/bert-base-spanish-wwm-uncased, un BERT base con 12 capas, atencion multi-cabeza y whole word masking entrenado originalmente sobre un corpus en espanol. La cabeza de clasificacion por token se anade sobre la salida del encoder y se entrena de forma supervisada para predecir etiquetas de entidad. No hay innovaciones arquitectonicas propias: es un ajuste estandar de token classification.

El entrenamiento uso 6 epocas, learning rate 2e-05 con scheduler lineal, batch de 16 en entrenamiento y evaluacion, semilla 42, optimizador AdamW fused (betas 0,9/0,999, epsilon 1e-08) y AMP nativo, con Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3. La perdida de entrenamiento cae de 0,2197 a 0,0211, mientras la perdida de validacion toca minimo en la epoca 2 (0,1357) y sube hasta 0,1771 en la epoca 6, senal de sobreajuste moderado. No se documenta el dataset, el esquema de etiquetas, el numero de tokens de entrenamiento ni si hubo aumentacion de datos.

## Capacidades

- Reconocimiento de entidades nombradas en espanol: clasificacion por token para extraer personas, organizaciones, lugares y demas etiquetas del esquema de entrenamiento (esquema no documentado).
- Extraccion de informacion estructurada a partir de texto libre en castellano.
- Clasificacion por token con salida compatible con el pipeline token-classification de Transformers.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No soporta generacion de texto, razonamiento multi-paso, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no declaradas; el modelo base es monolingue en espanol.

## Casos de uso

- Extraccion de entidades en documentos legales o administrativos: procesar contratos y expedientes en castellano para poblar bases de datos con nombres de personas, organismos y localidades, aprovechando la F1 de 0,8353 en evaluacion.
- Anonimizacion de datos personales (PII): detectar nombres y organizaciones antes de almacenar o compartir textos, como paso previo a un enmascarado previo al cumplimiento de RGPD.
- Enriquecimiento de noticias y articulos: etiquetar automaticamente menciones de entidades para sistemas de busqueda, recomendacion o analisis de medios.
- Procesamiento de correos y tickets de soporte: identificar clientes, empresas y ubicaciones mencionadas para enrutar incidencias o rellenar campos de un CRM.
- Analisis de opinion y monitorizacion de marca: extraer organizaciones y productos mencionados en resenas o redes sociales para agregar menciones por entidad.
- Preprocesado para pipelines de RAG o busqueda semantica: indexar entidades detectadas como metadatos para filtrar y recuperar documentos con mayor precision.
- Etiquetado asistido en proyectos de anotacion: usar el modelo como preanotador para reducir el esfuerzo manual de revisores humanos en corpus en espanol.

## Benchmarks y rendimiento

La model card no incluye resultados en el model-index (lista vacia). Los unicos datos disponibles son las metricas de evaluacion del entrenamiento:

| Metrica | Valor (epoca 6, final) | Mejor valor observado |
|---|---|---|
| Loss (evaluacion) | 0,1771 | 0,1357 (epoca 2) |
| Precision | 0,8316 | 0,8326 (epoca 5) |
| Recall | 0,8391 | 0,8459 (epoca 3) |
| F1 | 0,8353 | 0,8353 (epoca 6) |
| Accuracy | 0,9643 | 0,9643 (epocas 5 y 6) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con otros modelos NER en espanol.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo de pesos; en fp16 unos 0,22 GB. Con activaciones y overhead de runtime, cabe holgadamente en menos de 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en NVIDIA T4, RTX 3060, RTX 4090, A100 y H100 sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para cargas moderadas.
- Opciones de despliegue: pipeline de Transformers, Text Generation Inference no aplica (no es generativo), vLLM no aplica, llama.cpp/Ollama requeririan conversion a GGUF no oficial, y es compatible con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles; al ser un BERT base de 109 M de parametros, la inferencia por secuencia de 512 tokens es del orden de milisegundos en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beto-16-ner-spanish-2026_JP07 | 109,3 M | no disponible | NER en espanol | no disponible | Hugging Face |
| dccuchile/bert-base-spanish-wwm-uncased | ~110 M | 512 tokens (BERT base) | Modelo base en espanol | no disponible en la informacion | Hugging Face |
| Modelos NER en espanol de la familia BETO (variantes de la comunidad) | ~110 M | 512 tokens | NER en espanol | variable segun autor | Hugging Face |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card esta generada automaticamente y no documenta el dataset de entrenamiento ("None dataset"), el esquema de etiquetas ni el dominio de los datos.
- Licencia no disponible: no puede asumirse uso comercial sin confirmacion explicita del autor.
- Idiomas no declarados; el modelo base es monolingue en espanol, por lo que el rendimiento en otras lenguas es incierto.
- Sobreajuste moderado: la perdida de validacion sube de 0,1357 en la epoca 2 a 0,1771 en la epoca 6, aunque la F1 final es la mejor observada.
- Riesgo de alucinacion o falsos positivos en entidades: la precision de 0,8316 implica que aproximadamente un 17 % de las entidades predichas pueden ser incorrectas.
- Sin datos sobre sesgos: no se ha evaluado el comportamiento diferencial por genero, origen o tipo de texto.
- Longitud de contexto no confirmada; si se usa con textos largos, sera necesario trocear y gestionar entidades que cruzan fragmentos.
- No apta para generacion de texto, razonamiento, codigo ni tareas multimodales.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion externa ni de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Juanpab07/beto-16-ner-spanish-2026_JP07
- Modelo base: https://huggingface.co/dccuchile/bert-base-spanish-wwm-uncased
