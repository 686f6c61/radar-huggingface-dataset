# MarBad/metaclip-2-worldwide-giant-378-eng-16384-coco-train

## Resumen

MarBad/metaclip-2-worldwide-giant-378-eng-16384-coco-train es un derivado de facebook/metaclip-2-worldwide-giant-378, el modelo de vision-lenguaje contrastivo (CLIP) de Meta publicado bajo el nombre MetaCLIP 2. Se trata de un ajuste fino que no modifica los pesos del codificador visual ni del codificador de texto, sino unicamente el vocabulario del tokenizador de texto, que se ha reducido a 16.384 tokens seleccionados por frecuencia sobre el corpus COCO-train. El resto de la arquitectura y de los pesos permanece identico al modelo base.

La relevancia de esta variante es de eficiencia de despliegue: al recortar el vocabulario de texto se reduce el tamano de la matriz de embeddings y, con ello, el numero de parametros del codificador de texto y el coste de memoria asociado. El autor indica que los textos cuyos tokens estan completamente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base, lo que permite sustituir el tokenizador sin recalcular embeddings para ese subconjunto de entradas.

El modelo cuenta con 2.498.083.456 parametros totales segun los pesos en safetensors, un repositorio de 10,0 GB y esta pensado para tareas de recuperacion imagen-texto, zero-shot classification y generacion de embeddings multimodales. No se dispone de informacion sobre licencia, idiomas soportados ni pipeline declarado en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP contrastivo imagen-texto (dos torres: codificador visual ViT y codificador de texto transformer), derivado de MetaCLIP 2 |
| Parametros totales | 2.498.083.456 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el sufijo "eng" del nombre sugiere enfoque en ingles, sin confirmacion en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base facebook/metaclip-2-worldwide-giant-378 es un CLIP de dos torres con un codificador visual de tipo ViT de variante "giant" y patch size 378, y un codificador de texto transformer. MetaCLIP 2 se entrena con pares imagen-texto a gran escala y un procedimiento de curado de datos que alinea la distribucion del corpus con una distribucion de referencia. La variante aqui descrita no reentrena el modelo: hereda integramente los pesos del base.

La unica modificacion es el recorte de vocabulario del tokenizador de texto a 16.384 tokens, seleccionados por frecuencia sobre el split de entrenamiento de COCO. Segun la model card, los textos cuyos tokens quedan todos dentro del vocabulario recortado generan exactamente los mismos vectores que el modelo original, lo que implica que la matriz de embeddings se ha reducido de forma consistente con el nuevo vocabulario. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo contrastivo de este tipo).

## Capacidades

- Generacion de embeddings conjuntos imagen-texto para busqueda y recuperacion multimodal.
- Clasificacion zero-shot de imagenes mediante prompts de texto.
- Similitud imagen-texto para filtrado y deduplicacion de datasets.
- Recuperacion texto-a-imagen e imagen-a-texto en indices vectoriales.
- Extraccion de caracteristicas visuales para tareas downstream (deteccion, segmentacion con cabezas adicionales).
- Vocabulario de texto reducido a 16.384 tokens, lo que limita el soporte lexico a las entradas cubiertas por ese vocabulario.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento multi-paso.
- No se documentan capacidades multilingues; el nombre del modelo sugiere enfoque en ingles pero no esta confirmado.

## Casos de uso

- Busqueda semantica de imagenes en un catalogo: se indexan los embeddings visuales del codificador de imagen y se consultan con embeddings de texto; el recorte de vocabulario reduce la memoria del codificador de texto en el servicio de consulta.
- Moderacion y filtrado de contenido visual: clasificacion zero-shot de imagenes contra categorias definidas por prompts, util para triaje previo a revision humana.
- Deduplicacion y curado de datasets multimodales: calculo de similitud coseno entre pares imagen-texto para descartar muestras mal emparejadas o redundantes.
- Etiquetado automatico de imagenes en pipelines de datos: asignacion de etiquetas mediante comparacion contra un conjunto fijo de descripciones, aprovechando el menor coste del tokenizador recortado.
- Generacion de embeddings para sistemas de recomendacion visual: representacion conjunta de productos e imagenes de usuario en un mismo espacio vectorial.
- Extraccion de caracteristicas para modelos downstream: uso del codificador visual como backbone congelado en tareas de clasificacion o recuperacion especificas de dominio.
- Despliegue en entornos con restricciones de memoria: la reduccion del vocabulario disminuye el tamano del codificador de texto, lo que puede facilitar servir la torre de texto en hardware mas limitado que el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recuperacion (Recall@K), zero-shot accuracy ni comparaciones numericas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 10 GB solo para pesos, mas activaciones; en fp16/bf16 el peso ronda los 5 GB.
- GPU recomendadas para inferencia comoda: A100 40 GB, H100 80 GB o L40S para lotes grandes; para lotes pequenos, una RTX 4090 (24 GB) es suficiente en fp16.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 o superiores en fp16; en GPUs de 8-12 GB requeriria cuantizacion, no documentada en la informacion disponible.
- Opciones de despliegue: no se documentan en la model card; al ser un modelo de tipo CLIP con pesos safetensors, es compatible con librerias de inferencia estandar para transformers, aunque no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-giant-378-eng-16384-coco-train | 2.498.083.456 | no disponible | no disponible | Hugging Face |
| facebook/metaclip-2-worldwide-giant-378 (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| CLIP ViT-L/14 de OpenAI | no disponible en la informacion | no disponible | no disponible | Hugging Face / OpenAI |

No se dispone de datos de rendimiento comparado entre estas alternativas en la informacion proporcionada. La diferencia principal frente al modelo base es el vocabulario de texto reducido a 16.384 tokens; el resto de pesos es identico.

## Limitaciones y advertencias

- El vocabulario recortado a 16.384 tokens puede provocar perdida de fidelidad en textos con tokens fuera de ese conjunto; la equivalencia exacta con el modelo base solo esta garantizada para textos completamente cubiertos por el vocabulario.
- No se documenta la licencia, por lo que el uso comercial no puede asumirse sin verificacion adicional.
- No se documentan sesgos conocidos; al heredar los pesos del modelo base, arrastra los sesgos de los datos de entrenamiento de MetaCLIP 2, no evaluados en esta ficha.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de falsos positivos en clasificacion zero-shot y recuperacion.
- No se documentan idiomas soportados; el uso fuera del ingles no esta validado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de validacion por parte de la comunidad.
- No se documentan requisitos de hardware, latencia ni compatibilidad con frameworks de inferencia concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-giant-378-eng-16384-coco-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-giant-378
