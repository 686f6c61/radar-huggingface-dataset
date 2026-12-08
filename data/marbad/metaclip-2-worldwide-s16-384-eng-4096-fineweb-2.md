# MarBad/metaclip-2-worldwide-s16-384-eng-4096-fineweb-2

## Resumen

`MarBad/metaclip-2-worldwide-s16-384-eng-4096-fineweb-2` es un derivado del modelo multimodal de vision-lenguaje `facebook/metaclip-2-worldwide-s16-384` de Meta AI, en el que se ha aplicado una tecnica de poda de vocabulario (vocabulary trimming). El autor, identificado como MarBad, ha reducido el vocabulario del tokenizador de texto a 4.096 tokens seleccionados por su frecuencia en el corpus fineweb-2, manteniendo intactos el resto de pesos y la arquitectura del modelo original.

La relevancia de esta ficha es acotada: se trata de un experimento de eficiencia sobre el tokenizador, no de un modelo nuevo. El objetivo declarado es que los textos cuyos tokens esten completamente cubiertos por el vocabulario reducido produzcan exactamente los mismos vectores que el modelo base, lo que permitiria reducir el tamano de la capa de embeddings de texto y la matriz de salida del encoder textual sin alterar la representacion para ese subconjunto de entradas.

El modelo cuenta con 45.003.648 parametros en formato safetensors, un repositorio de 0,2 GB y arquitectura CLIP de tipo ViT-S/16 con resolucion de imagen de 384x384. No se dispone de informacion sobre licencia, idiomas soportados ni pipeline de inferencia declarado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP multimodal (ViT-S/16 + encoder de texto), base facebook/metaclip-2-worldwide-s16-384 |
| Parametros totales | 45.003.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el vocabulario podado se deriva de fineweb-2, sin lista de idiomas declarada) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Resolucion de imagen | 384x384 (segun nombre del modelo base) |
| Tamano del vocabulario | 4.096 tokens |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de MetaCLIP 2 en su variante worldwide S16/384: un transformer de vision tipo ViT-Small con parches de 16x16 a resolucion 384x384, emparejado con un encoder de texto transformer y entrenado con objetivo contrastivo de similitud imagen-texto. El modelo base fue desarrollado por Meta AI y entrena sobre pares imagen-texto a escala web con un esquema de curacion de datos basado en la distribucion de conceptos.

La intervencion de MarBad no reentrena el modelo: aplica una poda del vocabulario del tokenizador, conservando 4.096 tokens seleccionados como los mas frecuentes en el corpus fineweb-2. Segun la model card, los textos cuyos tokens estan completamente cubiertos por ese vocabulario producen los mismos vectores que el modelo base. No se documentan datos de entrenamiento adicionales, proceso de RLHF/DPO ni innovaciones de decodificacion; el resto de pesos es identico al modelo base.

## Capacidades

- Representacion conjunta imagen-texto para tareas de retrieval y zero-shot classification, heredadas del CLIP base.
- Generacion de embeddings de imagen y de texto normalizados para busqueda semantica multimodal.
- Calculo de similitud coseno entre imagenes y descripciones textuales.
- Soporte de zero-shot image classification mediante prompts textuales.
- Cobertura multilingue potencial heredada de la variante worldwide del modelo base, aunque no declarada en la model card del derivado.
- No incluye generacion de texto autoregresiva, tool calling, agentes ni modo thinking; es un modelo contrastivo, no un LLM.
- El vocabulario reducido limita la tokenizacion a un subconjunto de 4.096 tokens, lo que restringe los textos que pueden procesarse sin perdida de fidelidad respecto al base.

## Casos de uso

- Busqueda multimodal en un catalogo de imagenes: se indexan embeddings de imagen y se consultan con texto, usando el modelo como extractor de features en un pipeline de retrieval. Adecuado por su tamano reducido y su naturaleza contrastiva.
- Clasificacion zero-shot de imagenes en dominios acotados: se definen etiquetas como prompts de texto y se asigna la clase con mayor similitud. Util cuando no hay datos etiquetados y el vocabulario de las etiquetas cae dentro de los 4.096 tokens conservados.
- Moderacion o filtrado de contenido visual: comparacion de embeddings de imagenes contra descripciones de referencia para detectar contenido no deseado en pipelines de ingestion.
- Experimentos de eficiencia de tokenizadores: el modelo sirve como banco de pruebas para medir el impacto de la poda de vocabulario en tareas downstream, comparando contra el modelo base.
- Prototipado de sistemas de recomendacion visual: similitud entre imagenes de producto y descripciones de usuario en entornos con recursos limitados, dado el reducido tamano del checkpoint.
- Investigacion en compresion de modelos multimodales: analisis de hasta que punto la reduccion de la matriz de embeddings de texto afecta a la calidad de los embeddings finales en corpus de texto controlados.
- Despliegue en entornos con poca memoria: al ocupar 0,2 GB, puede cargarse en GPUs de gama baja o incluso en CPU para inferencia por lotes pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (45 millones de parametros, checkpoint de 0,2 GB); en fp16 aproximadamente 0,1 GB de pesos mas activaciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien viable en CPU para lotes pequenos.
- Cabe en cualquier GPU consumer, incluidas integradas con suficiente memoria compartida, y en entornos de inferencia en CPU.
- Opciones de despliegue: al ser un modelo CLIP en safetensors, puede cargarse con la libreria transformers de Hugging Face o con open_clip si el formato es compatible; no se documenta soporte especifico para vLLM, llama.cpp u Ollama, que estan orientados a LLMs.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-s16-384-eng-4096-fineweb-2 | 45,0 M | no disponible | 384x384 | no disponible | Hugging Face |
| facebook/metaclip-2-worldwide-s16-384 (base) | no disponible | no disponible | 384x384 | no disponible | Hugging Face |
| openai/clip-vit-base-patch16 | ~150 M | 77 tokens | 224x224 | MIT (segun modelo original) | Hugging Face |
| google/siglip-base-patch16-384 | ~200 M | 64 tokens | 384x384 | Apache 2.0 (segun modelo original) | Hugging Face |

La comparativa se limita a datos publicos de los modelos alternativos; no se dispone de resultados de rendimiento del derivado de MarBad para establecer comparaciones cuantitativas. El modelo base de MetaCLIP 2 y el derivado comparten arquitectura, por lo que la diferencia practica se reduce al vocabulario del tokenizador.

## Limitaciones y advertencias

- La poda de vocabulario puede degradar la tokenizacion de textos que contengan tokens fuera de los 4.096 conservados, produciendo embeddings distintos a los del modelo base.
- No se documenta la licencia del derivado; la licencia del modelo base de Meta tampoco se especifica en la informacion disponible, lo que impide confirmar el uso comercial.
- El modelo es contrastivo y no genera texto; no debe emplearse para tareas de generacion, razonamiento o agentes.
- No hay resultados de benchmarks ni evaluaciones publicadas que validen la fidelidad de los embeddings respecto al modelo base.
- Riesgo de sesgos heredados del corpus de entrenamiento del modelo base (pares imagen-texto de la web), no evaluados en este derivado.
- El repositorio no tiene descargas ni likes, y fue creado y actualizado el mismo dia, lo que sugiere que no ha sido validado por la comunidad.
- La model card esta redactada en frances y no incluye informacion sobre idiomas, contexto ni limitaciones adicionales.
- No se especifica el pipeline de inferencia ni la compatibilidad con librerias estandar, lo que puede requerir trabajo adicional de integracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-s16-384-eng-4096-fineweb-2
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-s16-384
- Corpus fineweb-2: no disponible en la informacion proporcionada
- Paper de MetaCLIP 2: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
