# MarBad/metaclip-2-worldwide-l14-eng-8192-coco-train

## Resumen

MarBad/metaclip-2-worldwide-l14-eng-8192-coco-train es un derivado de facebook/metaclip-2-worldwide-l14, el modelo de vision-lenguaje contrastivo (CLIP) multilingue de Meta. La unica modificacion respecto al modelo base es la reduccion del vocabulario del codificador de texto a 8.192 tokens, seleccionados por frecuencia de aparicion sobre el split coco-train. El resto de pesos es identico al original: no hay reentrenamiento ni ajuste fino de las capas.

El modelo es, por tanto, un CLIP de tipo ViT-L/14 con aproximadamente 396 millones de parametros totales, orientado a tareas de alineacion imagen-texto (zero-shot classification, retrieval, embeddings multimodales). Su interes practico esta en el ahorro de memoria y de calculo en la torre de texto: al recortar el vocabulario se reduce la matriz de embeddings y la cabeza de proyeccion, lo que abarata el despliegue en entornos con recursos limitados.

Es relevante para desarrolladores que ya usan MetaCLIP 2 y quieren una variante mas ligera sin cambiar el pipeline, aceptando la perdida de cobertura lexica fuera del dominio de COCO. El repositorio tiene cero descargas y cero likes en el momento de la consulta, y no declara licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP contrastivo imagen-texto, vision transformer ViT-L/14 y codificador de texto transformer |
| Parametros totales | 395.962.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no verificada por el autor) |
| Idiomas soportados | no disponible (el modelo base es multilingue; esta variante recorta el vocabulario a los tokens de coco-train, mayoritariamente ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | facebook/metaclip-2-worldwide-l14 |
| Tamano del repositorio | 1,6 GB |
| Vocabulario de texto | 8.192 tokens (frente al vocabulario completo del base) |
| Criterio de recorte | frecuencia de tokens en coco-train |

## Arquitectura y entrenamiento

La arquitectura es la de MetaCLIP 2 Worldwide L/14: un par de codificadores entrenados con objetivo contrastivo (InfoNCE) para alinear representaciones de imagen y texto en un espacio comun. La torre de vision es un ViT con parches de 14x14 y escala large; la torre de texto es un transformer que proyecta secuencias de tokens al mismo espacio. El autor no aporta detalles adicionales sobre el entrenamiento del modelo base en esta model card.

La unica intervencion de MarBad es el recorte de vocabulario: se conservan los 8.192 tokens mas frecuentes en coco-train y se descartan el resto, ajustando en consecuencia la matriz de embeddings y la proyeccion de salida. Segun la model card, los textos cuyos tokens estan completamente cubiertos por el vocabulario reducido producen exactamente los mismos vectores que el modelo base; los textos con tokens fuera del vocabulario no pueden representarse fielmente. No se documenta ningun proceso de RLHF, DPO ni ajuste fino adicional.

## Capacidades

- Generacion de embeddings de imagen y de texto en un espacio compartido, aptos para similitud coseno.
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Retrieval imagen-texto y texto-imagen (busqueda semantica multimodal).
- Descripcion y etiquetado de imagenes por comparacion con un conjunto cerrado de candidatos textuales.
- Capacidades multilingues heredadas del base, pero degradadas para cualquier texto que requiera tokens fuera del vocabulario recortado.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de representacion, no un modelo generativo de instrucciones.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Busqueda visual en catalogos: indexar embeddings de imagenes de producto y consultar por texto en lenguaje natural, aprovechando el espacio alineado del modelo. El recorte de vocabulario es aceptable si las consultas son cortas y de dominio comun.
- Moderacion y etiquetado automatico de imagenes: clasificacion zero-shot contra una lista fija de categorias, con la ventaja de que la torre de texto reducida abarata el calculo por etiqueta.
- Filtrado de datasets multimodales: calcular similitud imagen-texto para descartar pares mal emparejados en pipelines de curacion, donde el volumen hace critico el coste por muestra.
- Deduplicacion semantica de imagenes: agrupar imagenes por similitud de embedding sin depender de metadatos, usando solo la torre de vision.
- Prototipado rapido en equipos con GPU de consumo: al reducir el vocabulario, el modelo cabe y se ejecuta en tarjetas de gama media para pruebas de concepto de retrieval.
- Sistemas de recomendacion visual: generar embeddings de items y de descripciones de usuario para recuperacion aproximada en un motor vectorial.
- Investigacion sobre recorte de vocabulario: sirve como referencia para medir el impacto del vocabulary trimming en tareas downstream frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,6 GB solo para pesos; con activaciones y overhead de framework, prever 2-3 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0,8 GB de pesos, con 1,5-2 GB reales incluyendo runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia por lotes pequenos; A100 o H100 solo necesarias para throughput alto.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime tras exportacion, y servidores de embeddings propios; no se documenta soporte verificado en vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos generativos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario de texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-l14-eng-8192-coco-train | 395.962.624 | no disponible | 8.192 | no disponible | Hugging Face |
| facebook/metaclip-2-worldwide-l14 | no disponible en la informacion | no disponible | completo | no disponible en la informacion | Hugging Face |
| CLIP ViT-L/14 de OpenAI | no disponible en la informacion | no disponible | completo | no disponible en la informacion | Hugging Face |
| SigLIP ViT-L/14 | no disponible en la informacion | no disponible | completo | no disponible en la informacion | Hugging Face |

La comparativa cuantitativa de rendimiento no puede completarse porque no hay benchmarks publicados para esta variante ni datos de parametros del base en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de cobertura lexica: cualquier texto con tokens fuera de los 8.192 retenidos no se representa fielmente; el comportamiento en esos casos no esta documentado por el autor.
- Sesgo de dominio: el vocabulario se selecciono sobre coco-train, por lo que el modelo esta optimizado para el registro y el lexico de ese corpus, no para dominios especializados.
- Degradacion multilingue: aunque el base es multilingue, el recorte elimina tokens de otros idiomas, por lo que el uso fuera del ingles es arriesgado.
- Riesgo de alucinacion: al ser un modelo contrastivo no genera texto libre, pero sus similitudes pueden producir falsos positivos en clasificacion zero-shot con etiquetas ambiguas.
- Licencia no declarada: no se especifican terminos de uso comercial; hay que remitirse a la licencia del modelo base antes de cualquier despliegue en produccion.
- Sin validacion externa: cero descargas y cero likes, sin benchmarks ni evaluacion publicada; no debe asumirse paridad de rendimiento con el base sin medirla.
- Fecha de creacion futura en los metadatos (2026-12-08), lo que sugiere que el repositorio no ha pasado por un ciclo de revision de la comunidad.
- No apto para tareas generativas, agentes ni tool calling.

## Enlaces

- Repositorio del modelo: https://huggingface.co/MarBad/metaclip-2-worldwide-l14-eng-8192-coco-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-l14
